"""Reproduce the registered endpoints. Publish numeric story scores, never test text."""
import math
import time

import numpy as np
import torch
from torch.nn import functional as F

from . import data
from .model import VOCAB, decode, decoder_sizes, normalized_mse, reconstruction_precision
from .networks import complete, load, materialize, targets, verify
from .runtime import DEVICE, Monitor, log, sync
from .study import DATA, RESULTS, RUNS, LOGS, groups, name, now, primary, read, save, digest, check_budget


def _scores(logits, truth):
    """Keep tokenwise scores until padding and paired masks have been applied."""
    loss = F.cross_entropy(logits.flatten(0, 1), truth.flatten(), reduction="none")
    return loss.view_as(truth), logits.argmax(-1).eq(truth)


def _donor(rows):
    """Exchange adjacent whole stories in sorted order, independent of microbatch size."""
    if len(rows) % 2:
        raise ValueError("Swaps require an even number of stories")
    return rows.reshape(-1, 2, rows.size(1)).flip(1).reshape_as(rows)


def _mask(truth, code):
    """A token donor must still have a valid target at this prefix length."""
    use = truth.ne(data.PAD)
    return use & _donor(use) if code == "E18" else use


def _summarize(folder, label, loss, hit, use, reference=None):
    """Save additive sufficient statistics for paired story/pair bootstrap sampling."""
    def totals(x):
        return x.masked_fill(~use, 0).sum(1, dtype=torch.float64).cpu().numpy()

    raw = {"loss": totals(loss), "count": use.sum(1).cpu().numpy(), "correct": totals(hit)}
    if reference is not None:
        raw.update(reference_loss=totals(reference[0]), reference_correct=totals(reference[1]))
    count = int(raw["count"].sum())
    nll = float(raw["loss"].sum() / count)
    if not math.isfinite(nll):
        raise ArithmeticError(f"Nonfinite loss for {label}")
    path = folder / (label.replace(":", "-") + ".npz")
    temp = path.with_suffix(".tmp.npz")
    np.savez_compressed(temp, **raw)
    temp.replace(path)
    return dict(nll=nll, accuracy=float(raw["correct"].sum()/count), ppl=math.exp(nll),
                tokens=count, stories=len(use), scores=path.name)


def _bigram(train):
    """Fit add-one conditionals on exactly the training continuation transitions."""
    right = train[:, 32:].astype(np.int64)
    left = train[:, 31:-1].astype(np.int64)
    index = (left * VOCAB + right)[right != data.PAD]
    counts = np.bincount(index, minlength=VOCAB**2).reshape(VOCAB, VOCAB) + 1
    return torch.from_numpy(np.log(counts / counts.sum(axis=1, keepdims=True)))


def _noise(sizes, device, stream_id=0):
    """Use one fixed standard normal direction per tensor for every story and prefix."""
    stream = torch.Generator(device=device).manual_seed(20261217 + stream_id)
    return [torch.randn(n, generator=stream, device=device) for n in sizes]


def _perturb(x, noise):
    """Apply 1% RMS noise separately to each tensor of each generated network."""
    pieces = x.split([e.numel() for e in noise], dim=-1)
    return torch.cat([w + .01 * w.square().mean(-1, keepdim=True).sqrt() * e
                      for w, e in zip(pieces, noise, strict=True)], dim=-1)


def _kl(original, reconstructed):
    """KL(original || reconstructed) in nats at each teacher-forced position."""
    logp = original.log_softmax(-1)
    return (logp.exp() * (logp - reconstructed.log_softmax(-1))).sum(-1)


def _errors(pred, target, sizes, precision=None):
    """Report tensor and whole-vector fidelity independently from functional quality."""
    delta = (pred - target).square()
    return dict(mse=float(delta.mean()), normalized_mse=float(normalized_mse(pred, target, sizes, precision)),
                cosine=float(F.cosine_similarity(pred.flatten(), target.flatten(), dim=0)),
                tensor_mse=[float(group.mean()) for group in delta.split(sizes, -1)])


def _map(vector):
    """A fixed contiguous 16 by 16 excerpt with no data-dependent channel selection."""
    return vector.flatten()[:256].reshape(16, 16).cpu().tolist()


def _spectrum(weights):
    """Singular values via the small story Gram matrix, centered over prompts (at most n-1 are nonzero)."""
    x = weights.double()
    x = x - x.mean(0)
    singular = torch.linalg.eigvalsh(x @ x.T).clamp_min(0).sqrt().flip(0)
    variance = singular.square()
    prob = variance / variance.sum().clamp_min(1e-30)
    return dict(singular_values=singular.cpu().tolist(),
                participation_ratio=float(1 / prob.square().sum()) if variance.sum() else 0.)


def _inspect(r, net, dev, micro, maps):
    """Compare two held-out development prompts and a one-token prefix extension."""
    prompts = torch.as_tensor(dev[:32, :33], device=DEVICE, dtype=torch.long)
    w2, w3 = net.generate_weights(prompts[:2, :32])
    stats = {}
    for level, w in [(2, w2), (3, w3)]:
        if w is None:
            continue
        maps[f"Network {level} · prompt A"] = _map(w[0])
        stats[f"level_{level}"] = {"mean": float(w.mean()), "std": float(w.std())}
        if len(w) > 1:
            maps[f"Network {level} · prompt B"] = _map(w[1])
            stats[f"level_{level}"]["prompt_difference_rms"] = float((w[0]-w[1]).square().mean().sqrt())
    if r["mode"] == "token":
        after = net.generate_weights(prompts[:2])[1]
        maps["Decoder · token change"] = _map(after[0] - w3[0])
        stats["token_change_rms"] = float((after-w3).square().mean().sqrt())
    if r.get("generator") == "dense":
        # Bound GPU memory by offloading rows before computing the small Gram matrix.
        sets = [tuple(None if w is None else w.cpu() for w in net.generate_weights(b))
                for b in prompts[:, :32].split(micro)]
        for i in [0, 1]:
            if sets[0][i] is not None:
                spectrum = _spectrum(torch.cat([row[i] for row in sets]))
                maps[f"Network {i+2} · singular values"] = [spectrum["singular_values"]]
                stats[f"level_{i+2}"].update(spectrum)
    return stats


def _staged(r, net, index, weights, maps):
    """Describe HN and decoder errors. For comparison, load originals only after synthesis."""
    target, sizes = targets(r)
    parent = r["parents"][index]
    direct = parent if r["levels"] == 1 else RUNS[parent]["parents"][0]
    original = load(RUNS[direct]).direct
    output = net()[index]
    maps[f"Original · {direct}"] = _map(original)
    maps[f"Reconstructed · {direct}"] = _map(weights)
    maps[f"Absolute error · {direct}"] = _map((original - weights).abs())
    # An individual ID's contribution uses the same pooled denominator as training.
    precision = reconstruction_precision(target, sizes)
    result = dict(original_id=direct, target_id=parent,
                  target_error=_errors(output, target[index], sizes, precision),
                  decoder_error=_errors(weights[0], original, decoder_sizes()))
    once = None
    if r["levels"] == 2:
        once = load(RUNS[parent], r.get("source_step"))()[0]
        result["vs_one_stage"] = _errors(weights[0], once, decoder_sizes())
        maps[f"HN absolute error · {parent}"] = _map((output - target[index]).abs())
    return result, once


def _predict(r, net, rows, donor, code, index, noise, fixed):
    """Scores at indices 31…126 predict targets 32…127. Never reuse stale KV states."""
    large = r.get("large", False)
    dynamic = r["mode"] == "token" and code != "E12"
    outputs = []
    for pos in range(32, rows.size(1)) if dynamic else [32]:
        w = fixed
        if w is None:
            w2, w = net.generate_weights(donor[:, :pos])
            if noise is not None:
                w = net.from_w2(_perturb(w2, noise)) if index == 0 else _perturb(w, noise)
        if not dynamic:
            return decode(rows[:, :-1], w, large)[:, 31:]
        outputs.append(decode(rows[:, :pos], w, large, last=True))
    return torch.stack(outputs, dim=1)


def _measure(r, net, rows, label, folder, micro, reference, maps):
    """Compute one sealed endpoint, with explicit controls and matched story units."""
    code, _, suffix = label.removeprefix("early:").partition(".")
    index = int(suffix or 0)
    early = label.startswith("early:")
    if early:
        r = RUNS[str(15 + index) if code == "E05" else "18"]
        net = load(r, 1024)
        if code == "E05":
            index = 0
    if code in {"E04", "E07", "E10", "E15", "E17"}:
        net = load(r, 0)
    if code == "E01":
        table = _bigram(data.load(DATA, "train", r["seed"])).to(rows.device)
        x, y = rows[:, 31:-1], rows[:, 32:]
        loss, hit = -table[x, y], table.argmax(1)[x].eq(y)
        return _summarize(folder, label, loss, hit, y.ne(0)), None

    noise = None
    if code in {"E08", "E13", "E19"}:
        sizes = decoder_sizes() if index else [sum(decoder_sizes()), 2048, 2048]
        noise = _noise(sizes, rows.device, stream_id=index)
    extra, references, totals = {}, {}, {}
    fixed = None
    if r["mode"] == "staged":
        fixed = materialize(r, net, index)
        extra, once = _staged(r, net, index, fixed, {} if early or code == "E07" else maps)
        # Compare all target identities, including the two incorrect IDs.
        references = {k: load(RUNS[k]).direct[None] for k in ("02", "06", "10")}
        if once is not None:
            references["one_stage"] = once[None]
        totals = {k: torch.zeros(3, device=rows.device, dtype=torch.float64) for k in references}
    elif r["mode"] in ("direct", "static") and noise is None:
        fixed = net.generate_weights(None)[1]
    donor = _donor(rows) if code in ("E11", "E18", "E23") else rows
    use = _mask(rows[:, 32:], code)
    parts = []
    for start in range(0, len(rows), micro):
        check_budget()
        batch = rows[start:start+micro]
        logits = _predict(r, net, batch, donor[start:start+micro], code, index, noise, fixed)
        parts.append(_scores(logits, batch[:, 32:]))
        for key, weights in references.items():
            ref = decode(batch[:, :-1], weights)[:, 31:]
            kl = _kl(ref, logits)
            agree = ref.argmax(-1).eq(logits.argmax(-1))
            mask = use[start:start+micro]
            ref_loss, _ = _scores(ref, batch[:, 32:])
            totals[key] += torch.stack([(kl * mask).sum(), (agree & mask).sum(), (ref_loss * mask).sum()])
    loss, hit = [torch.cat(items) for items in zip(*parts, strict=True)]
    stats = _summarize(folder, label, loss, hit, use, reference if code == "E18" else None)
    if references:
        extra["vs_original"] = {
            key: dict(kl=float(value[0]/use.sum()), agreement=float(value[1]/use.sum()),
                      delta_nll=stats["nll"] - float(value[2]/use.sum()))
            for key, value in totals.items()
        }
        if "one_stage" in references:
            extra["vs_one_stage"].update(extra["vs_original"].pop("one_stage"))
    return {**stats, **extra}, (loss, hit)


def _latency(r, net, trace, index):
    """Three warmups then 32 forced batch-one traces, timed at synchronized boundaries."""
    timings = []
    for iteration in range(35):
        sync()
        start = time.perf_counter()
        w = (materialize(r, net, index) if r["mode"] == "staged"
             else net.generate_weights(trace[:, :32])[1])
        sync()
        ready = time.perf_counter()
        for t in range(32, 128):
            if r["mode"] == "token" and t > 32:
                w = net.generate_weights(trace[:, :t])[1]
            decode(trace[:, :t], w, r.get("large", False), last=True)
        sync()
        if iteration >= 3:
            timings.append([ready-start, time.perf_counter()-ready])
    values = np.asarray(timings)
    return dict(traces=timings, units="seconds", columns=["materialization", "96 forced tokens"],
                median=np.median(values, axis=0).tolist(), p95=np.percentile(values, 95, axis=0).tolist(),
                tokens_per_second=96/float(np.median(values[:, 1])))


def _examples(r, net, dev, index, corpus):
    """Greedy completions on a fixed dev panel. Match exact eight-token spans in train."""
    panel = dev[:3].tolist()
    items = complete(r, net, [row[:32] for row in panel], index=index)
    for item, row in zip(items, panel, strict=True):
        tokens = item.pop("ids")
        grams = [tuple(tokens[i:i+3]) for i in range(len(tokens)-2)]
        item["repeated_trigram_fraction"] = 1 - len(set(grams)) / len(grams) if grams else None
        # Align the little-endian uint16 match to token boundaries within a story.
        overlap = []
        for i in range(len(tokens)-7):
            span = np.asarray(tokens[i:i+8], dtype="<u2").tobytes()
            pos = corpus.find(span)
            while pos >= 0 and (pos % 2 or pos % 256 > 240):
                pos = corpus.find(span, pos+1)
            overlap.append(pos >= 0)
        item["train_8gram_fraction"] = sum(overlap) / len(overlap) if overlap else None
        item.update(reference=data.decode(DATA, row[32:]), target_index=index, length=len(tokens))
    return items


@torch.no_grad()
def evaluate(r, micro=32):
    """Publish a complete run atomically only after every scheduled endpoint succeeds."""
    rid = r["id"]
    folder = RESULTS / rid
    identity = verify(r)
    if (folder / "eval.json").exists():
        previous = read(folder / "eval.json")
        if previous["lineage"] != identity or any(digest(folder/f) != sha for f,sha in previous["scores"].items()):
            raise ValueError("Archived scores do not correspond to this checkpoint and dataset")
        return previous
    folder.mkdir(parents=True, exist_ok=True)
    monitor, start = Monitor(), time.monotonic()
    try:
        net = load(r)
        dev = data.load(DATA, "dev")
        test = torch.as_tensor(data.load(DATA, "test"), device=DEVICE, dtype=torch.long)
        trace = torch.as_tensor(dev[dev[:, -1] != 0][:1], device=DEVICE, dtype=torch.long)
        maps, endpoints, reference = {}, {}, None
        staged = r["mode"] == "staged"
        stats = {} if staged else _inspect(r, net, dev, micro, maps)
        examples = []
        corpus = data.load(DATA, "train").astype("<u2", copy=False).tobytes()
        for j in range(len(r["parents"]) if staged else 1):
            examples.extend(_examples(r, net, dev, j, corpus))
        main = []
        for label in groups(r):
            check_budget()
            log(f"{rid} evaluating {label}")
            save(LOGS/"live.json",dict(id=rid,name=name(r),phase="evaluation",time=now(),
                step=len(endpoints),updates=len(groups(r)),log=[f"Measuring {label}"],
                examples=examples,hardware=monitor.latest,elapsed=time.monotonic()-start))
            stamp = time.monotonic()
            if label.startswith(("E20.", "E24.")):
                metric = _latency(r, net, trace, int(label.split(".")[1]))
            else:
                metric, values = _measure(r, net, test, label, folder, micro, reference, maps)
                if label.startswith("E16."):
                    reference = values
                if label.startswith(("E02.", "E03.", "E05.", "E06.", "E09.", "E14.",
                                     "E16.", "E21.", "E22.", "scale")):
                    main.append(metric)
            metric["seconds"] = time.monotonic() - stamp
            endpoints[label] = metric
            log(f"{rid} {label} finished in {metric['seconds']:.2f}s, nll={metric.get('nll')}")
        # All staged target identities have the same valid story positions.
        nll = sum(m["nll"] for m in main) / len(main)
        accuracy = sum(m["accuracy"] for m in main) / len(main)
        save(folder / "maps.json", maps)
        sync()
    finally:
        hardware = monitor.finish()
    result = dict(id=rid, nll=nll, ppl=math.exp(nll), accuracy=accuracy, lineage=identity,
                  scores={f.name:digest(f) for f in folder.glob("*.npz")},
                  examples=examples, eos_rate=sum(e["eos"] for e in examples)/len(examples),
                  weights=stats, endpoints=endpoints, seconds=time.monotonic()-start,
                  hardware=hardware, finished=now())
    save(folder / "eval.json", result)
    save(LOGS/"live.json",dict(id=rid,name=name(r),phase="evaluation",time=now(),
         step=len(endpoints),updates=len(endpoints),log=["Evaluation complete"],
         examples=examples,hardware=hardware,elapsed=result["seconds"],accuracy=accuracy,loss=nll))
    return result


@torch.no_grad()
def development(r, micro=32):
    """Score the primary endpoint on all 512 development stories, for selection only.

    Learning-rate selection (reports/amendment-tuning.md) must never read test scores.
    The story totals go to results/<id>/dev/, outside the eval.json score manifest, so
    registered evaluation records and their digests stay unchanged.
    """
    rid = r["id"]
    folder = RESULTS / rid / "dev"
    record = RESULTS / rid / "dev.json"
    identity = verify(r)
    manifest = read(DATA / "manifest.json")
    if record.exists():
        previous = read(record)
        if (previous["model"] != identity["model"]
                or previous["windows"] != manifest["splits"]["dev"]["sha256"]
                or any(digest(folder / f) != sha for f, sha in previous["scores"].items())):
            raise ValueError("Archived development scores do not match this checkpoint")
        return previous
    folder.mkdir(parents=True, exist_ok=True)
    start = time.monotonic()
    net = load(r)
    rows = torch.as_tensor(data.load(DATA, "dev"), device=DEVICE, dtype=torch.long)
    label = primary(r)
    # Same masks, decoding path and token weighting as the held-out primary endpoint.
    metric, _ = _measure(r, net, rows, label, folder, micro, None, {})
    sync()
    result = dict(id=rid, label=label, nll=metric["nll"], accuracy=metric["accuracy"],
                  tokens=metric["tokens"], stories=metric["stories"], model=identity["model"],
                  windows=manifest["splits"]["dev"]["sha256"],
                  stories_sha256=manifest["splits"]["dev"]["story_ids_sha256"],
                  scores={metric["scores"]: digest(folder / metric["scores"])},
                  seconds=time.monotonic() - start, finished=now())
    save(record, result)
    log(f"{rid} development {label} nll={result['nll']:.5f} on {result['stories']} stories")
    return result
