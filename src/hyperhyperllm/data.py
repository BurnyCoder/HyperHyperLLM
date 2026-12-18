"""Reproduce the preregistered TinyStories windows without publishing training or test stories.

Three fixed development windows are published as greedy-sample prompts and references.

Only the selected training texts fit the final BPE. A vocabulary that exposes an
overlapping truncated window is discarded and refitted after exclusions.
"""

import hashlib
import heapq
import json
import logging
import os
from collections import Counter, defaultdict
from itertools import batched
from pathlib import Path

import numpy as np
from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

REVISION = "f54c09fd23315a6f9c86f9dc80f725de7d8f9c64"
REPO = "roneneldan/TinyStories"
# Hub LFS SHA-256 values, not Git blob hashes. Verify both cached and new files.
# https://huggingface.co/api/datasets/roneneldan/TinyStories/tree/f54c09fd23315a6f9c86f9dc80f725de7d8f9c64/data
FILES = {
    "train-00000-of-00004-2d5a1467fff1081b.parquet": "77cf780cebe52b6e83e3a2ac84bc56d8059363113e41d17a023f1d8b2ed0fc0b",
    "train-00001-of-00004-5852b56a2bd28fd9.parquet": "e2f173a6dcc2b5895183e8ad376e115bd5c06764eb0cfc01ce1add156b2d017f",
    "train-00002-of-00004-a26307300439e943.parquet": "cac73cd1a0973a7fccde022a5a5c78f8ba58ea6849541835c58e7c5fc747f2ef",
    "train-00003-of-00004-d243063613e5a057.parquet": "862514ae75723ddd339337f1ef7617b88f82290dcddd57445e1d38d257ca7891",
    "validation-00000-of-00001-869c898b519ad725.parquet": "33406a6206554cfc279c29c11f4df51528af487aa1a602b075566fc83c49dcab",
}
PAD, BOS, EOS = range(3)
SPECIAL = ["<pad>", "<bos>", "<eos>"]
LOG = logging.getLogger(__name__)


def _sha(path):
    """Hash a file in blocks, including the complete NumPy file header."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def _verify(path, expected):
    """Refuse a damaged source shard, stale vocabulary or changed experiment split."""
    if _sha(path) != expected:
        raise ValueError(f"SHA-256 mismatch for {path.name}")


def _stories(source, split):
    """Stream Arrow batches rather than loading the full training corpus into RAM."""
    # https://huggingface.co/docs/huggingface_hub/guides/download
    # https://arrow.apache.org/docs/python/generated/pyarrow.parquet.ParquetFile.html
    import pyarrow.parquet as pq
    from huggingface_hub import hf_hub_download

    for name, digest in FILES.items():
        if not name.startswith(split + "-"):
            continue
        LOG.info("Verifying and reading %s", name)
        path = source / "data" / name
        if not path.is_file():
            hf_hub_download(REPO, "data/" + name, repo_type="dataset",
                            revision=REVISION, local_dir=source)
        _verify(path, digest)
        with pq.ParquetFile(path) as shard:
            for batch in shard.iter_batches(batch_size=4096, columns=["text"]):
                yield from batch.column(0).to_pylist()


def _digest(text):
    """Use normalized text for split membership while preserving original BPE input."""
    return hashlib.sha256(" ".join(text.casefold().split()).encode()).digest()


def _shingles(text):
    """Distinct contiguous five-word spans, retaining punctuation with its word."""
    words = text.casefold().split()
    return {" ".join(words[i:i + 5]) for i in range(len(words) - 4)}


class _Near:
    """Exact Jaccard >= 4/5 against indexed held-out texts by prefix filtering.

    Xiao et al. https://doi.org/10.1145/1367497.1367516
    The match must share at least ceil(4n/5) items with each set of size n.
    Its first shared item in a common total order must therefore be in the first
    n - ceil(4n/5) + 1 = floor(n/5) + 1 positions of both sets.
    """

    def __init__(self):
        self.postings = defaultdict(list)
        self.sets = []

    @staticmethod
    def _prefix(grams):
        """Use the same lexical order for index and query, independent of hash seed."""
        return sorted(grams)[:len(grams) // 5 + 1]

    def add(self, grams):
        """Index held-out stories only, bounding memory by the evaluation panel."""
        for key in self._prefix(grams):
            self.postings[key].append(len(self.sets))
        self.sets.append(grams)

    def contains(self, grams):
        """Verify candidates by exact set intersection, without MinHash sampling."""
        candidates = {i for key in self._prefix(grams) for i in self.postings.get(key, ())}
        for i in candidates:
            other = self.sets[i]
            a, b = len(grams), len(other)
            if 5 * min(a, b) >= 4 * max(a, b) and 9 * len(grams & other) >= 4 * (a + b):
                return True
        return False


def _pool(stories, count, stats):
    """Keep spare candidates for exclusions. Fail if extra rows ever run out."""
    def eligible():
        for text in stories:
            stats["rows"] += 1
            if not text or len(text.split(maxsplit=31)) < 32:
                stats["too_short"] += 1
                continue
            yield _digest(text), text

    # The lexical text tie-break for exact normalized duplicates is deterministic.
    return heapq.nsmallest(2 * count, eligible())


def _fit(texts):
    """Byte coverage makes unseen Unicode representable without consulting validation."""
    # https://huggingface.co/docs/tokenizers/v0.22.1/en/training_from_memory
    tok = Tokenizer(models.BPE())
    tok.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
    tok.decoder = decoders.ByteLevel()
    trainer = trainers.BpeTrainer(vocab_size=1024, show_progress=False, special_tokens=SPECIAL,
                                  initial_alphabet=pre_tokenizers.ByteLevel.alphabet())
    tok.train_from_iterator(texts, trainer=trainer, length=len(texts))
    if tok.get_vocab_size() != 1024 or [tok.token_to_id(t) for t in SPECIAL] != [PAD, BOS, EOS]:
        raise ValueError("Unexpected vocabulary size or special token IDs")
    tok.encode_special_tokens = True  # Literal strings such as <pad> remain ordinary text.
    return tok


def _window(ids):
    """Crop after adding EOS so truncated stories do not teach artificial endings."""
    tokens = [BOS, *ids[:127], EOS][:128]
    return tokens + [PAD] * (128 - len(tokens))


def _iter_windows(pool, tok):
    """Encode modest batches in Rust; the first pass screens whole stories only."""
    for batch in batched(pool, 512):
        if tok is None:
            for key, text in batch:
                yield key, text, None, None
            continue
        enc = tok.encode_batch_fast([text for _, text in batch], add_special_tokens=False)
        rows = [_window(item.ids) for item in enc]
        for (key, text), row, visible in zip(batch, rows, tok.decode_batch(rows), strict=True):
            yield key, text, row, visible


def _select(pools, sizes, banned, tok=None):
    """Choose validation first; reject collisions with either held-out split.

    Track exact story and window duplicates across all selected rows. Both
    shingle indexes also screen dev versus test and duplicates within either.
    """
    seen, windows = set(), set()
    full_index, visible_index = _Near(), _Near()
    selected, exclusions = {}, {}
    for kind in ("validation", "train"):
        counts = exclusions[kind] = Counter()
        rows = selected[kind] = []
        for key, text, row, visible in _iter_windows(pools[kind], tok):
            if key in banned[kind]:
                counts["earlier_window_exclusion"] += 1
                continue
            if key in seen:
                counts["story_exact"] += 1
                continue
            full = _shingles(text)
            if full_index.contains(full):
                counts["story_near"] += 1
                continue
            if tok is not None:
                window = _digest(visible)
                grams = _shingles(visible)
                if row[32] == PAD or not grams:
                    reason = "window_short"
                elif window in windows:
                    reason = "window_exact"
                elif visible_index.contains(grams):
                    reason = "window_near"
                else:
                    reason = None
                if reason:
                    # Do not let a collision re-enter after changing the BPE.
                    banned[kind].add(key)
                    counts[reason] += 1
                    continue
                windows.add(window)
                if kind == "validation":
                    visible_index.add(grams)
            seen.add(key)
            if kind == "validation":
                full_index.add(full)
            rows.append((key, text, row))
            if len(rows) == sizes[kind]:
                break
        if len(rows) != sizes[kind]:
            raise ValueError(f"Insufficient eligible {kind} stories after deduplication")
    return selected, exclusions


def _build(root, train, validation, n_train, n_dev, n_test):
    """Build split commitments from any two story iterators, including test fixtures."""
    root.mkdir(exist_ok=True, parents=True)
    sizes = {"train": n_train, "validation": n_dev + n_test}
    stats = {kind: Counter() for kind in sizes}
    pools = {kind: _pool(stream, sizes[kind], stats[kind])
             for kind, stream in (("validation", validation), ("train", train))}
    banned = {kind: set() for kind in sizes}
    LOG.info("Screening full stories against the held-out panel")
    selected, _ = _select(pools, sizes, banned)
    passes = []
    while True:
        LOG.info("Fitting train-only byte BPE and auditing visible windows, pass %d", len(passes) + 1)
        texts = [text for _, text, _ in selected["train"]]
        tok = _fit(texts)
        selected, excluded = _select(pools, sizes, banned, tok)
        passes.append(excluded)
        if texts == [text for _, text, _ in selected["train"]]:
            break
    # Commit the manifest last. Partially written output cannot pass hash checks.
    tok.save(str(root / "tokenizer.json"))
    manifest = {
        "repo": REPO, "revision": REVISION, "source_sha256": FILES,
        "source_counts": stats, "excluded": passes[0], "refit_exclusions": passes[1:],
        "audit": "Normalized exact all splits. Five-word Jaccard >= 0.8 heldout-heldout and train-heldout, full stories and decoded windows.",
        "tokenizer": {"vocab_size": tok.get_vocab_size(), "sha256": _sha(root / "tokenizer.json"),
                      "fit_stories": len(texts), "fit_passes": len(passes)},
        "splits": {},
    }
    val = selected["validation"]
    for name, records in (("train", selected["train"]), ("dev", val[:n_dev]), ("test", val[n_dev:])):
        rows = np.asarray([row for _, _, row in records], dtype="<u2")
        story_ids = b"".join(key.hex().encode() + b"\n" for key, _, _ in records)
        (root / f"{name}.sha256").write_bytes(story_ids)
        path = root / f"{name}.npy"
        np.save(path, rows, allow_pickle=False)
        manifest["splits"][name] = {
            "stories": len(records), "story_ids_sha256": hashlib.sha256(story_ids).hexdigest(),
            "sha256": _sha(path), "targets": int(np.count_nonzero(rows[:, 32:])),
        }
    temp = root / "manifest.tmp"
    temp.write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temp.replace(root / "manifest.json")
    return manifest


def prepare(root: Path):
    """Download only pinned parquet shards, then build the matched corpus."""
    source = Path(os.getenv("TINYSTORIES_DIR", root.parent.parent / "shared" / "TinyStories")) / REVISION
    return _build(root, _stories(source, "train"), _stories(source, "validation"), 65536, 512, 2048)


def load(root: Path, split: str, seed: int = 0) -> np.ndarray:
    """Load verified windows. Only the training split is permuted, once per seed."""
    if split not in ("train", "dev", "test"):
        raise ValueError(f"Unknown split: {split}")
    manifest = json.loads((root / "manifest.json").read_text(encoding="utf-8"))
    if manifest["revision"] != REVISION:
        raise ValueError("Incompatible TinyStories revision")
    path = root / f"{split}.npy"
    _verify(path, manifest["splits"][split]["sha256"])
    _verify(root / "tokenizer.json", manifest["tokenizer"]["sha256"])
    rows = np.load(path, mmap_mode="c", allow_pickle=False)
    if split == "train":
        rng = np.random.Generator(np.random.PCG64(seed))
        return rows[rng.permutation(len(rows))]
    return rows


def encode(root: Path, text: str) -> list[int]:
    """Start an arbitrary prompt with BOS, without automatically terminating it."""
    tok = Tokenizer.from_file(str(root / "tokenizer.json"))
    tok.encode_special_tokens = True
    return [BOS, *tok.encode(text, add_special_tokens=False).ids]


def decode(root: Path, ids) -> str:
    """Decode byte BPE output, suppressing the three special tokens."""
    tok = Tokenizer.from_file(str(root / "tokenizer.json"))
    return tok.decode([int(i) for i in ids], skip_special_tokens=True)
