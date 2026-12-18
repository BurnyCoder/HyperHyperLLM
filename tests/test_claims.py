"""Regression tests for the CPU-only fact-check (reports/reviews/17-independent-fact-check.md).

Global context: README, paper, explorer data and the Hub card are generated from results/**.
These tests pin (1) the independent recomputation in scripts/audit_claims.py, (2) the scoped
wording that replaced claims the records did not support, and (3) that every number in that
wording is read from the audit records rather than typed by hand. They read committed files
only, load no checkpoint and never touch a GPU.
"""
import json
import re
from pathlib import Path

import pymupdf

from hyperhyperllm.reporting import ablation_note, audit_bullets, latency_note, load_audit
from hyperhyperllm.study import RESULTS

# Phrases the fact-check removed because a committed record contradicts them (review 17, D1-D17).
RETRACTED = ("9e-7", "orthogonal rotation", "uncontaminated", "erased 100%", "erasing the entire",
             "ruling out", "verified exact", "scored once", "was an optimization bottleneck",
             "same weights for every story", "strongly prompt-dependent", "all verdicts replicated",
             "SEALED TEST", "won every", "resolves the registered", "exact KV", "1.7%",
             "gives every arm the same search", "When every arm later", "Haar-rotated")


def _audit():
    return load_audit(RESULTS)


def test_independent_recomputation_has_no_discrepancies():
    claims = json.loads((RESULTS / "audit" / "claims_check.json").read_text(encoding="utf-8"))
    assert claims["checks"] >= 200 and claims["discrepancies"] == []


def test_readme_and_template_drop_every_retracted_phrase():
    for path in ("README.md", "templates/README.md.in", "docs/index.html", "reports/experiments/lessons.md"):
        text = Path(path).read_text(encoding="utf-8")
        for phrase in RETRACTED:
            assert phrase not in text, (path, phrase)


def test_paper_drops_retracted_phrases_and_scopes_the_abstract():
    with pymupdf.open("reports/paper.pdf") as doc:
        text = " ".join(" ".join(page.get_text() for page in doc).split())
    for phrase in RETRACTED:
        assert phrase not in text, phrase
    assert "At the registered 0.001 rate, the outer generator raised perplexity" in text
    assert "never entered the selection" in text


def test_orthogonality_wording_reads_the_offline_record():
    audit = _audit()
    off = audit["offline"]
    text = " ".join(audit_bullets(audit))
    assert f"{off['orthogonal_max_err']:.1e}" in text and off["orthogonal_max_err"] > 9e-7
    assert ("reflection" in text) == bool(off["reflection_seeds"])


def test_initialization_bullet_reports_both_200_step_checks():
    audit = _audit()
    b = audit["v1b_paradox_resolution"]["bisect_200step"]
    text = " ".join(audit_bullets(audit))
    assert f"{b['s0_11_200step_lr001']['mean_direct_minus_matched']:+.4f}" in text
    assert f"{b['s100_111_200step_lr001']['pytorch_direct_minus_matched']['mean']:+.4f}" in text


def test_dense_bullet_separates_one_and_two_generator_seeds_and_states_the_fraction():
    audit = _audit()
    text = " ".join(audit_bullets(audit))
    for key in ("157-E23", "dense_L2_s1-E23", "dense_L2_s2-E23"):
        assert f"{audit['v2_dense_swaps'][key]['delta']:+.4f}" in text
    k = audit["v2_dense_multiseed"]["seed0_const_prompt_control"]
    share = (k["const_nll"] - k["prompt_nll"]) / (k["direct16_nll"] - k["prompt_nll"])
    assert f"{share:.0%}" in text and "0.032" in text and "0.016" in text


def test_staged_bullet_reports_the_stage3_only_failure_and_the_confound():
    audit = _audit()
    text = " ".join(audit_bullets(audit))
    for t in audit["v4_staged_lr"]["s3_18_lr016"]["targets"]:
        if t["rel_ppl_change"]["high"] > .05:
            assert f"{t['rel_ppl_change']['high']:+.2%}" in text
    assert "does not isolate" in text


def test_v3_bullet_counts_intervals_and_reports_the_sign_change():
    audit = _audit()
    text = " ".join(audit_bullets(audit))
    signs = audit["claims"]["v3_signs"]
    flips = [n for n, v in signs.items() if not v["same_sign"]]
    assert all(n in text for n in flips)
    assert "were not re-scored" in text and "Every registered" not in text


def test_ablation_share_and_latency_counts_come_from_code_and_records():
    from hyperhyperllm.model import CODE
    rows = {p.name: {"eval": json.loads((p / "eval.json").read_text(encoding="utf-8")),
                     "train": json.loads((p / "train.json").read_text(encoding="utf-8"))}
            for p in RESULTS.iterdir() if (p / "eval.json").exists() and (p / "train.json").exists()}
    share = 2 * 64 * CODE / rows["15"]["train"]["params"]
    assert f"{share:.1%}" in ablation_note(rows)
    assert "not tested in isolation" in ablation_note(rows)
    reps = len(rows["01"]["eval"]["endpoints"]["E20.0"]["traces"])
    assert re.search(rf"time {reps} batch-1 repetitions of \d+ forced", latency_note(rows))


def test_every_paper_reference_is_cited_in_the_body():
    """Each entry of the paper's reference list carries at least one in-text number (C1-C10 follow-up)."""
    from hyperhyperllm.paper import REFS
    with pymupdf.open("reports/paper.pdf") as doc:
        text = " ".join(" ".join(page.get_text() for page in doc).split())
    body = text.split("References and AI statement")[0]
    uncited = [n for n in range(1, len(REFS) + 1) if not re.search(rf"\[(?:\d+, )*{n}(?:, \d+)*\]", body)]
    assert uncited == []
