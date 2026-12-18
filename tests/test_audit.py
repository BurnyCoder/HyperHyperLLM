"""Checks for the reporting changes made in the independent audit (reports/reviews/13-independent-audit.md)."""
from hyperhyperllm.reporting import comparison_label, swap_range


def _row(low, high, verdict="contradicts lower NLL", name="Dense"):
    return dict(name=name, verdict=verdict, seed_interval=dict(low=low, high=high))


def test_label_flags_a_seed_interval_that_includes_zero():
    # Dense in the registered panel: story interval excludes 0, seed interval does not.
    assert comparison_label(_row(-0.0205, 0.0578)) == "Favors one generator across stories; seed interval includes 0"
    assert comparison_label(_row(0.0235, 0.0675, name="Prompt")) == "Favors one generator"
    assert comparison_label(_row(0.08, 0.2, name="Prompt vs direct")) == "Favors direct"


def test_label_keeps_rows_without_a_seed_interval():
    assert comparison_label(dict(name="Prompt", verdict="inconclusive")) == "Inconclusive"
    assert comparison_label(dict(name="Prompt", verdict="supports lower NLL")) == "Favors two generators"


def test_swap_range_reads_only_the_named_endpoint():
    rows = {"01-E11.0": dict(delta=.0015, raised=596, units=1024),
            "05-E11.0": dict(delta=.0025, raised=634, units=1024),
            "60-E18.0": dict(delta=1.7, raised=1024, units=1024),
            "01-E13.0": dict(delta=.3, raised=2000, units=2048)}
    assert swap_range(rows, "E11") == dict(low=.0015, high=.0025, raised=[596, 634], units=1024, fits=2)
    assert swap_range(rows, "E23") is None
    # Records written before the audit lack counts and must not produce a sentence.
    assert swap_range({"01-E11.0": dict(delta=.001)}, "E11") is None


def _tuned(verdict="contradicts lower NLL"):
    """A complete primary family with made-up but internally consistent numbers."""
    from hyperhyperllm.analysis import ARM_LABELS
    lrs = {"two": .004, "one": .004, "direct": .008, "matched": .008}
    tests = {"two": 2.60, "one": 2.55, "direct": 2.50, "matched": 2.49}
    arms = {k: dict(label=ARM_LABELS[k], lr=lrs[k], ids=["90", "91", "92"], test=tests[k],
                    registered_test=3.0, registered_ids=["01", "05", "09"]) for k in lrs}
    row = dict(name="Tuned prompt", seeds=[0, 1, 2], verdict=verdict, delta=.05, low=.04, high=.06,
               values=[.04, .05, .06], lr=[.004, .004], seed_interval=dict(low=.025, high=.075))
    return dict(grid=dict(primary=[.001, .002, .004, .008, .016], static=[], dense=[]),
                cells=[dict(status="complete")] * 60 + [dict(status="pending")] * 20,
                selection=dict(primary={k: dict(lr=lrs[k], dev=tests[k] + .01, edge=k in ("direct", "matched"))
                                        for k in lrs}),
                arms=dict(primary=arms), contrasts=[row], checks=[],
                hypotheses=dict(H1=dict(selected=lrs, holds=True), H2=dict(registered=.175, tuned=.11, holds=True),
                                H3=dict(threshold=2.674, dense_one=2.43, direct_tuned=2.50, holds=True)),
                agreement=dict(cells=60, spearman=.99))


def test_tuning_section_reports_every_arm_and_flags_edge_rates():
    from hyperhyperllm.reporting import tuning_section
    text = tuning_section(_tuned())
    assert "**60/80 grid cells are scored or failed.**" in text
    assert "|Direct Transformer|0.008 (grid edge)|2.5100|**2.5000**|3.0000|" in text
    assert "|Tuned prompt|0.004 vs 0.004|+0.05000|[+0.04000, +0.06000]|[+0.0250, +0.0750]|Favors one generator|" in text
    assert "H3" in text and "**holds**" in text
    assert tuning_section({}) == ""


def test_plain_paragraph_follows_the_tuned_verdict():
    from hyperhyperllm.readme import plain_tuning
    assert "don’t yet know" in plain_tuning({})
    text = plain_tuning(_tuned())
    assert "The single generator still beat HyperHyperLLM." in text
    assert text.index("the directly trained storyteller that started") < text.index("HyperHyperLLM.")
    assert "could no longer be told apart" in plain_tuning(_tuned("inconclusive"))


def test_extension_section_reports_moves_skips_and_predictions():
    """reports/amendment-tuning-extension.md: added rates, selections before and after, P1-P3."""
    from hyperhyperllm.reporting import extension_section
    tuned = _tuned()
    tuned["selection"]["primary"]["direct"] = dict(lr=.016, dev=2.37, edge=True)
    row = dict(_tuned()["contrasts"][0], lr=[.004, .032])
    grown = dict(cells=[dict(family="primary", arm="direct", lr=.032, seed=s, status="complete") for s in (0, 1, 2)],
                 needed={"160": False, "163": False},
                 selection=dict(primary=dict(direct=dict(lr=.032, dev=2.36, edge=False,
                                                         means={"0.016": 2.37, "0.032": 2.36}))),
                 arms=dict(primary=dict(direct=dict(tuned["arms"]["primary"]["direct"], lr=.032, test=2.35))),
                 contrasts=[row],
                 hypotheses=dict(P1=dict(holds=True), P2=dict(selected={"direct": .032}, holds=True),
                                 P3=dict(selected={"one": .004}, holds=False)))
    text = "\n".join(extension_section(grown, tuned, "results", "reports/amendment-tuning-extension.md"))
    assert "|Direct Transformer|0.032 (2.3600)|0.016 → 0.032|2.5000 → **2.3500**|" in text
    assert "Runs 160, 163 were not needed under the rung-2 rule." in text
    assert "|Extended prompt|0.004 vs 0.032|" in text
    assert "P3, both dense arms select at least 0.008: **falsified** (one 0.004)." in text
    assert extension_section({}, tuned, "results", "x") == []


def test_paper_discussion_reports_the_tuned_dense_gap_and_the_start_effect():
    from types import SimpleNamespace
    from hyperhyperllm.paper import _dense_gap, _start_sentence
    cell = dict(family="primary", arm="direct", seed=0, lr=.032, test=2.3664)
    grown = dict(arms=dict(dense=dict(one=dict(test=2.3285))), selection=dict(primary=dict(direct=dict(lr=.032))),
                 cells=[cell, {**cell, "lr": .016, "test": 2.3628}])
    assert _dense_gap(grown) == (2.3285, 2.3664) and _dense_gap({}) is None
    runs = {i: dict(eval=dict(nll=v)) for i, v in dict(a=2.93, b=2.90, c=2.91, d=2.89).items()}
    arms = [dict(key="direct", ids=["a", "c"]), dict(key="matched", ids=["b", "d"])]
    assert _start_sentence(SimpleNamespace(baseline=dict(arms=arms), runs=runs)).endswith(
        "by 0.020–0.030 nats on each registered seed at 0.001. ")
    # With the audit's fresh-seed 200-step check on record, the sentence must say the gap is seed-specific.
    audit = dict(v1b_paradox_resolution=dict(bisect_200step=dict(s100_111_200step_lr001={})))
    assert "fresh seeds 100–111" in _start_sentence(SimpleNamespace(baseline=dict(arms=arms), runs=runs, audit=audit))
    runs["d"]["eval"]["nll"] = 2.95  # one seed favors direct: no "every seed" claim
    assert _start_sentence(SimpleNamespace(baseline=dict(arms=arms), runs=runs)) == ""
