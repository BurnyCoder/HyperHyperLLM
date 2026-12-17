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
