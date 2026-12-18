"""Regression tests for scientific rigor, statistical accuracy, and reporting hygiene.

Global context:
    Added during the independent scientific audit (reports/reviews/16-independent-audit.md)
    to lock in fixes for tie-aware Spearman correlation, blockwise orthogonal invariance of
    matched direct initialization, non-omission of dense E23 swaps, removal of stale
    pre-tuning caveats, exclusion of duplicate check run 146 from registered figures, and
    sequential non-duplicate paper section numbering.
"""

from __future__ import annotations

import math
import re

import numpy as np
import pymupdf
import torch

from hyperhyperllm import analysis, model, release, reporting
from hyperhyperllm.study import ROOT, RUNS, read, registered


def test_spearman_handles_ties_with_midranks():
    """Verify _spearman uses average ranks on ties rather than arbitrary tie-breaking order.

    Reference: https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html
    """
    # Ties at both values: x = [1, 2, 2, 4] -> midranks [1, 2.5, 2.5, 4]
    # y = [10, 20, 30, 40] -> ranks [1, 2, 3, 4]
    x = [1.0, 2.0, 2.0, 4.0]
    y = [10.0, 20.0, 30.0, 40.0]
    expected_rx = np.array([1.0, 2.5, 2.5, 4.0])
    expected_ry = np.array([1.0, 2.0, 3.0, 4.0])
    expected = float(np.corrcoef(expected_rx, expected_ry)[0, 1])
    got = analysis._spearman(x, y)
    assert math.isclose(got, expected, abs_tol=1e-12)
    # Swapping tied entries must leave the correlation unchanged when y is also symmetric.
    assert math.isclose(analysis._spearman([2.0, 2.0, 1.0, 4.0], [30.0, 20.0, 10.0, 40.0]), expected, abs_tol=1e-12)
    # Tie-free monotone sequences remain exact +1.0 / -1.0.
    assert math.isclose(analysis._spearman([1, 2, 3, 4], [10, 20, 30, 40]), 1.0, abs_tol=1e-12)
    assert math.isclose(analysis._spearman([1, 2, 3, 4], [40, 30, 20, 10]), -1.0, abs_tol=1e-12)


def test_direct_and_matched_differ_by_a_blockwise_orthogonal_matrix():
    """Verify Chain(levels=0, matched=True) equals center + scale * (Z @ M) with M orthogonal (to FP32 tolerance).

    M may be a rotation (det +1) or a reflection (det -1); the published text says "orthogonal" for that reason.
    """
    center, scale = model._decoder_stats(False)
    for seed in (0, 1, 2):
        wd = model.Chain(mode="static", levels=0, seed=seed, matched=False).direct.detach()
        wm = model.Chain(mode="static", levels=0, seed=seed, matched=True).direct.detach()
        zd = ((wd - center) / scale).view(-1, model.CODE)
        zm = ((wm - center) / scale).view(-1, model.CODE)
        # Solve Z_d M = Z_m by least squares and verify M is orthogonal and exact.
        m_est = torch.linalg.lstsq(zd, zm).solution
        ortho_err = float((m_est.T @ m_est - torch.eye(model.CODE)).abs().max())
        recon_err = float((zd @ m_est - zm).abs().max())
        assert ortho_err < 2e-5
        assert recon_err < 2e-5
        assert abs(abs(float(torch.linalg.det(m_est))) - 1) < 1e-3


def test_swap_by_rate_includes_chunked_and_dense():
    """Ensure swap_by_rate surfaces both E11.0 (chunked) and E23.0 (dense) swap tables."""
    swaps = {
        "01-E11.0": {"lr": 0.001, "seed": 0, "delta": 0.0011, "raised": 570, "units": 1024},
        "106-E11.0": {"lr": 0.008, "seed": 0, "delta": 0.0112, "raised": 740, "units": 1024},
        "68-E23.0": {"lr": 0.001, "seed": 0, "delta": 0.0005, "raised": 551, "units": 1024},
        "157-E23.0": {"lr": 0.008, "seed": 0, "delta": 0.0227, "raised": 805, "units": 1024},
    }
    text = "\n".join(reporting.swap_by_rate(swaps))
    assert "E11.0" in text
    assert "E23.0" in text
    assert "+0.0227" in text


def test_registered_filter_excludes_repeat_check_run_146():
    """Confirm repeat-check run 146 is excluded by study.registered() so figures never duplicate 02."""
    assert "146" in RUNS
    assert not registered(RUNS["146"])
    assert registered(RUNS["02"])


def test_baseline_summary_updates_reversal_when_tuned():
    """Confirm baseline_summary removes stale pre-tuning caveat once tuning contrasts exist."""
    study = read(ROOT / "docs" / "study.json")
    if not study or not study.get("tuning", {}).get("contrasts"):
        return
    rows = {r["id"]: r for r in study["runs"]}
    summary_untuned = reporting.baseline_summary(rows, study["comparisons"], tuned=None)
    summary_tuned = reporting.baseline_summary(rows, study["comparisons"], tuned=study["tuning"])
    assert "did not receive the same sweep" in summary_untuned.get("reversal", "")
    assert "did not receive the same sweep" not in summary_tuned.get("reversal", "")
    assert "equal development-set learning-rate tuning" in summary_tuned.get("reversal", "")


def test_rendered_paper_headings_sequential_and_no_stale_claims():
    """Verify reports/paper.pdf has sequential Section 4.1-4.5 headings and no stale sweep text."""
    pdf_path = ROOT / "reports" / "paper.pdf"
    if not pdf_path.is_file():
        return
    with pymupdf.open(pdf_path) as doc:
        full_text = "\n".join(page.get_text("text") for page in doc)
    # Find numbered Section 4.x headings in document order.
    sec4 = re.findall(r"^(4\.\d)\s{2,}", full_text, flags=re.MULTILINE)
    assert sec4 == ["4.1", "4.2", "4.3", "4.4", "4.5"], f"Unexpected Section 4 headings: {sec4}"
    assert "Baselines had no rate sweep" not in full_text
    assert "did not receive the same sweep" not in full_text


def test_readme_no_stale_claims_and_no_antigravity_attribution():
    """Verify README.md has no stale pre-tuning wording and follows attribution policy."""
    readme_path = ROOT / "README.md"
    if not readme_path.is_file():
        return
    text = readme_path.read_text(encoding="utf-8")
    assert "The baselines did not receive the same sweep" not in text
    assert "Antigravity" not in text
    assert "reports/reviews/16-independent-audit.md" in text


def test_rendered_paper_zero_bbox_overlaps_and_footer_collisions():
    """Verify every page of reports/paper.pdf has zero line overlaps and zero footer collisions."""
    pdf_path = ROOT / "reports" / "paper.pdf"
    if not pdf_path.is_file():
        return
    overlaps = []
    footer_hits = []
    with pymupdf.open(pdf_path) as doc:
        for pno, page in enumerate(doc, 1):
            lines = []
            for block in page.get_text("dict")["blocks"]:
                if block["type"] != 0:
                    continue
                for ln in block["lines"]:
                    txt = "".join(s["text"] for s in ln["spans"]).strip()
                    if not txt:
                        continue
                    x0, y0, x1, y1 = ln["bbox"]
                    if y1 > 736 and y0 < 746 and "81 of 81" not in txt:
                        footer_hits.append((pno, round(y0, 1), round(y1, 1), txt[:40]))
                    lines.append((x0, y0, x1, y1, txt))
            for i, (x0, y0, x1, y1, t1) in enumerate(lines):
                for ax0, ay0, ax1, ay1, t2 in lines[i + 1 :]:
                    ox = min(x1, ax1) - max(x0, ax0)
                    oy = min(y1, ay1) - max(y0, ay0)
                    if ox > 2.5 and oy > 2.5:
                        overlaps.append((pno, round(ox, 1), round(oy, 1), t1[:32], t2[:32]))
    assert not overlaps, f"PDF text bounding-box overlaps found: {overlaps[:5]}"
    assert not footer_hits, f"PDF footer collisions found: {footer_hits[:5]}"


def test_guide_ui_and_release_card_no_stale_sweep_text():
    """Verify docs/guide.md, docs/index.html, and release._context() contain no stale sweep claims."""
    for rel in ("docs/guide.md", "docs/index.html"):
        text = (ROOT / rel).read_text(encoding="utf-8")
        assert "The baselines did not receive the same sweep" not in text, rel
        assert "Baselines had no rate sweep" not in text, rel
        assert "16-independent-audit.md" in text, rel
    study = read(ROOT / "docs" / "study.json")
    if study:
        ctx = release._context(study.get("interventions", {}), study.get("tuning"))
        assert "0.001" in ctx
        assert "dense two-generator up to" in ctx
        assert "The baselines did not receive the same sweep" not in ctx
        assert "The baselines did not receive the same sweep" not in study.get("baseline", {}).get("reversal", "")
