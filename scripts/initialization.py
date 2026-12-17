"""Post hoc check for common initialization draws in the staged experiment.

Run from the repository root. Pass --checkpoints DIR for a Hub snapshot where
DIR/02/step-0.safetensors, DIR/02/model.safetensors, etc. mirror local exports.
Only read frozen tensors and training metadata. No model or dataset is needed.
"""

import argparse
import hashlib
import json
import os
from pathlib import Path

import numpy as np
from dotenv import load_dotenv
from safetensors.numpy import load


def weights(folder, name, expected):
    """Hash the same bytes we inspect. See https://huggingface.co/docs/safetensors/en/api/numpy"""
    raw = (folder / f"{name}.safetensors").read_bytes()
    if hashlib.sha256(raw).hexdigest() != expected:
        raise ValueError(f"{folder.name}/{name} differs from train.json")
    return load(raw)


def calibration():
    """Reconstruct the small decoder layout and affine in src/hyperhyperllm/model.py."""
    # Embedding, then two blocks (RMS gain, Q/K/V, output, gain, expand, reduce),
    # then final gain and vocabulary. The two residual projections include a 1/2 factor.
    embedding = (1024 * 64, 0, 1 / 8)
    gain = (64, 1, 0.02)
    block = [gain, (3 * 64**2, 0, 1 / 8), (64**2, 0, 1 / 16),
             gain, (4 * 64**2, 0, 1 / 8), (4 * 64**2, 0, 1 / 32)]
    layout = [embedding, *block, *block, gain, embedding]
    return [np.concatenate([np.full(row[0], row[i], dtype=np.float32) for row in layout])
            for i in (1, 2)]


def correlation(x, y):
    """Pearson r across aligned coordinates, descriptive only. https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html"""
    return float(np.corrcoef(x.ravel(), y.ravel(), dtype=np.float64)[0, 1])


def analyze(checkpoints, results):
    """Compare initial code tables with their corresponding frozen targets."""
    initial, final, records = {}, {}, {}
    for rid in ("02", "06", "10", "15", "16", "17", "18"):
        row = json.loads((results / rid / "train.json").read_text(encoding="utf-8"))
        records[rid] = row
        initial[rid] = weights(checkpoints / rid, "step-0", row["checkpoints"]["0"])
        final[rid] = weights(checkpoints / rid, "model", row["sha256"])
        if row["parents"] != {k: records[k]["sha256"] for k in row["config"].get("parents", [])}:
            raise ValueError(f"{rid} has inconsistent parent hashes")

    center, scale = calibration()
    outer = initial["18"]["codes"].reshape(3, -1)
    rows = []
    for i, hn in enumerate(records["18"]["config"]["parents"]):
        source, = records[hn]["config"]["parents"]
        codes = initial[hn]["codes"].ravel()
        # The codes store Gaussian draws scaled by 1/8. Reapply the direct affine
        # in FP32 before comparing, avoiding rounding error from inverting gains.
        predicted = center + scale * (np.float32(8) * codes)
        direct = initial[source]["direct"].ravel()
        standardized = (direct.astype(float) - center) / scale
        target = np.concatenate([final[hn][k].ravel() for k in ("codes", "first", "second")])
        rows.append({
            "direct": source, "hypernetwork": hn, "outer_index": i,
            "direct_coordinates": int(direct.size),
            "direct_matches_after_affine": int(np.count_nonzero(predicted == direct)),
            "initial_codes_vs_standardized_initial_direct_r": correlation(codes, standardized),
            "initial_codes_vs_trained_direct_r": correlation(codes, final[source]["direct"]),
            "outer_prefix_matches_initial_codes": int(np.count_nonzero(outer[i, :codes.size] == codes)),
            "outer_coordinates_per_identity": int(outer[i].size),
            "initial_outer_codes_vs_trained_hypernetwork_r": correlation(outer[i], target),
        })
    return {
        "post_hoc": True,
        "shared_hypernetwork_initialization": len({records[k]["checkpoints"]["0"]
                                                  for k in ("15", "16", "17")}) == 1,
        "targets": rows,
    }


if __name__ == "__main__":
    load_dotenv(".env")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--checkpoints", type=Path,
                        default=Path(os.getenv("HH_HOME", ".private")) / "checkpoints")
    parser.add_argument("--results", type=Path, default=Path(os.getenv("HH_RESULTS", "results")))
    args = parser.parse_args()
    report = analyze(args.checkpoints, args.results)
    path = args.results / "initialization.json"
    path.write_text(json.dumps(report, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(f"Wrote {path.name}")
