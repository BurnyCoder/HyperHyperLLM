"""Recompute the post hoc assignment checks from exported data, without any model imports.

Run from the study root using --checkpoints DIR, where DIR is a downloaded Hub
runs/ directory or the local checkpoints/ directory. Optionally add --data DIR
for an independent check against prepared test windows. No files are modified.
"""
import argparse
import hashlib
import io
import json
import math
from pathlib import Path

import numpy as np
from safetensors.numpy import load

DIRECT = ("02", "06", "10")
HN = (("15", "16", "17"), ("74", "75", "76"), ("77", "78", "79"))
HHN = ("18", "80", "81")


def require(ok, message):
    """Keep consistency checks active even under python -O."""
    if not ok:
        raise ValueError(message)


def verified(path, digest):
    """Hash the exact bytes that are inspected."""
    raw = path.read_bytes()
    require(hashlib.sha256(raw).hexdigest() == digest, f"Digest mismatch at {path}")
    return raw


def decoder_draw(codes):
    """Apply the FP32 initialization affine directly to the scaled Gaussian draws.

    The codes already include 1/8. Most decoder matrices use that scale. Residual
    projections instead use 1/16 and 1/32, and normalization gains start near 1.
    No neural network output is computed.
    """
    x = codes.flatten()
    pos = 1024 * 64
    for _ in range(2):
        x[pos:pos+64] = 1 + np.float32(.16) * x[pos:pos+64]
        pos += 64 + 3 * 64**2
        x[pos:pos+64**2] /= 2
        pos += 64**2
        x[pos:pos+64] = 1 + np.float32(.16) * x[pos:pos+64]
        pos += 64 + 256 * 64
        x[pos:pos+256*64] /= 4
        pos += 256 * 64
    x[pos:pos+64] = 1 + np.float32(.16) * x[pos:pos+64]
    require(x.size == pos + 64 + 1024 * 64, "Unexpected decoder width")
    return x


def inspect_initial(w):
    """Identify draws and blocks by raw equality before using outcomes."""
    for grid in (sum(HN, ()), HHN):
        for rid in grid:
            if rid not in w:
                continue
            for name in ("first", "second"):
                require(np.array_equal(w[rid][name], w[grid[0]][name]), f"{rid} changed {name}")
    for seed, row in enumerate(HN):
        for rid in row:
            if rid not in w:
                continue
            codes = w[rid]["codes"]
            require(np.array_equal(codes, w[row[0]]["codes"]), f"Draw mismatch in {rid}")
            estimate = decoder_draw(codes)
            matches = [int(np.count_nonzero(estimate == w[d]["direct"])) for d in DIRECT]
            require(matches[seed] == estimate.size and matches.count(estimate.size) == 1, rid)
            print(f"HN {rid} affine matches by decoder {matches}")
    for rid, indices in zip(HHN, [(0, 1, 2), (2, 0, 1), (1, 2, 0)], strict=True):
        if rid not in w:
            continue
        for j, index in enumerate(indices):
            block = w[rid]["codes"][j]
            require(np.array_equal(block, w["18"]["codes"][index]), f"Block {j} mismatch in {rid}")
            codes = w[HN[0][j]]["codes"].ravel()
            require(np.array_equal(block.ravel()[:codes.size], codes) == (index == 0), rid)
        print(f"HHN {rid} verified original block order {indices}")


def records(args):
    """Bind all losses, ordered identities, parent edges and exported tensors by digest."""
    cfg = {r["id"]: r for r in json.loads(Path("design.json").read_bytes())["runs"]}
    manifest = json.loads((args.results / "data.json").read_bytes())
    fingerprint = hashlib.sha256(json.dumps(manifest, sort_keys=True, separators=(",", ":")).encode()).hexdigest()
    test = manifest["splits"]["test"]
    count = None
    if args.data:
        verified(args.data / "tokenizer.json", manifest["tokenizer"]["sha256"])
        ids = verified(args.data / "test.sha256", test["story_ids_sha256"]).splitlines()
        require(ids == sorted(set(ids)) and len(ids) == test["stories"], "Invalid test identifiers")
        raw = verified(args.data / "test.npy", test["sha256"])
        count = np.count_nonzero(np.load(io.BytesIO(raw))[:, 32:], axis=1)

    initial, hashes, losses = {}, {}, {}
    for rid in DIRECT + sum(HN, ()) + HHN:
        folder, source = args.results / rid, args.checkpoints / rid
        if args.partial and not (folder / "train.json").exists():
            continue
        tr = json.loads((folder / "train.json").read_bytes())
        r = cfg[rid]
        require(r == tr["config"] == json.loads((source / "run.json").read_bytes()), rid)
        require(tr["id"] == rid and tr["manifest"] == fingerprint, f"Provenance mismatch in {rid}")
        if rid in DIRECT:
            parents, labels = (), ("E02.0",)
            require(r["mode"] == "direct" and r["seed"] == DIRECT.index(rid), rid)
        elif rid in HHN:
            parents, labels = HN[0], ("E06.0", "E06.1", "E06.2")
            require(r.get("code_roll", 0) == HHN.index(rid), rid)
        else:
            seed, j = divmod(sum(HN, ()).index(rid), 3)
            parents, labels = (DIRECT[j],), ("E05.0",)
            require(r.get("code_seed", 0) == seed, rid)
        require(tuple(r.get("parents", [])) == parents, f"Wrong targets in {rid}")
        require(tr["parents"] == {p: hashes[p] for p in parents}, f"Parent mismatch in {rid}")
        budget = 4096 if parents else 2048
        require(tr["updates"] == tr["history"][-1]["step"] == budget, rid)
        if parents:
            require(r["seed"] == 0 and r["lr"] == .001 and r.get("loss", "normalized") == "normalized", rid)
            require(tr["weights_fitted"] == budget * (233792 * 3 if rid in HHN else 229696), rid)
        hashes[rid] = tr["sha256"]
        require(hashes[rid] == tr["checkpoints"][str(budget)], rid)
        verified(source / "model.safetensors", hashes[rid])
        initial[rid] = load(verified(source / "step-0.safetensors", tr["checkpoints"]["0"]))
        if args.partial and not (folder / "eval.json").exists():
            continue
        ev = json.loads((folder / "eval.json").read_bytes())
        require(ev["id"] == rid and ev["lineage"] == dict(
            manifest=fingerprint, model=hashes[rid], stories=test["story_ids_sha256"],
            tokenizer=manifest["tokenizer"]["sha256"], windows=test["sha256"]), rid)
        for j, label in enumerate(labels):
            filename = label + ".npz"
            ep = ev["endpoints"][label]
            if parents:
                require(ep["target_id"] == parents[j], rid)
                require(ep["original_id"] == (DIRECT[j] if rid in HHN else parents[j]), rid)
            raw = verified(folder / filename, ev["scores"][filename])
            with np.load(io.BytesIO(raw)) as scores:
                n, x = scores["count"], scores["loss"]
            if count is None:
                count = n
            require(x.shape == n.shape == (test["stories"],) and np.array_equal(n, count), rid)
            require(n.sum() == test["targets"] and np.all(n > 0), rid)
            nll = math.fsum(x) / int(n.sum())
            require(abs(ep["nll"] - nll) < 1e-12, f"NLL mismatch in {rid}/{label}")
            losses[rid, j] = x
            print(f"{rid} {label} {nll:.9f}")
    inspect_initial(initial)
    print(f"Verified {len(initial)} checkpoint pairs, {len(losses)} endpoints, {count.size} stories, {count.sum()} tokens")
    return losses, count


def interval(cells, count, targets, published):
    """Bootstrap cell NLLs first via story multiplicities, independently of crossover.py."""
    # Shape [stories, assignments, targets]. Each draw has its own token denominator.
    cube = np.moveaxis(np.asarray(cells), -1, 0)
    base = cube.sum(axis=0) / count.sum()
    rng = np.random.Generator(np.random.PCG64(20261217))
    samples = []
    for _ in range(80):
        ids = rng.integers(len(count), size=(125, len(count)))
        m = np.array([np.bincount(draw, minlength=len(count)) for draw in ids])
        numerator = np.einsum("bs,sij->bij", m, cube)
        samples.append(numerator / (m * count).sum(axis=1)[:, None, None])
    all_cells = np.concatenate([base[None], *samples])
    # For each target subtract half of each off-diagonal cell from its designated row.
    d = (all_cells * (1.5 * np.eye(3) - .5)).sum(axis=1)
    d = np.column_stack((d, d.mean(axis=1)))
    summary = np.vstack([d[0], np.percentile(d[1:], [2.5, 97.5], axis=0)]).T
    print("NLL grid", base, sep="\n")
    print("Targets and mean, columns delta/low/high", summary, sep="\n")
    if published:
        rows = [published["per_target"][t] for t in targets] + [published]
        reported = np.array([[r[k] for k in ("delta", "low", "high")] for r in rows])
        error = max(abs(base - published["nll_grid"]).max(), abs(summary - reported).max())
        require(error < 1e-12, f"Published estimates differ by {error}")
        print(f"Maximum absolute discrepancy {error:.3g}")


def main():
    """Operate on local evidence exclusively. Partial mode skips unfinished grids."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoints", type=Path, required=True)
    parser.add_argument("--results", type=Path, default=Path("results"))
    parser.add_argument("--data", type=Path)
    parser.add_argument("--partial", action="store_true")
    args = parser.parse_args()
    losses, counts = records(args)
    report = json.loads((args.results / "analysis.json").read_bytes())["assignments"]
    if not args.partial:
        require(report["inner"] and report["outer"], "Missing final analysis")
    if all((rid, 0) in losses for row in HN for rid in row):
        interval([[losses[r, 0] for r in row] for row in HN], counts, DIRECT, report["inner"])
    if all((rid, 2) in losses for rid in HHN):
        interval([[losses[r, j] for j in range(3)] for r in HHN], counts, HN[0], report["outer"])


if __name__ == "__main__":
    main()
