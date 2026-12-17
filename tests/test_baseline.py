"""The public comparison must agree with the matched runs, even on a partial rebuild."""
from hyperhyperllm.analysis import PAIRS
from hyperhyperllm.readme import opening
from hyperhyperllm.reporting import baseline_summary, comparison_label


def fixture():
    rows = {f"{i:02}": {"train": {"params": 100, "seconds": 30},
                         "eval": {"nll": 4.0 if i % 4 == 1 else 3.0,
                                  "accuracy": .25 if i % 4 == 1 else .32}}
            for i in range(1, 13)}
    comparisons = [{"name": name, "seeds": [0, 1, 2], "values": [1.] * 3,
                    "delta": 1., "low": .95, "high": 1.05}
                   for name in PAIRS if name.startswith("Prompt")]
    return rows, comparisons


def test_baseline_verdict_requires_full_evidence():
    rows, comparisons = fixture()
    assert not baseline_summary(rows, comparisons[:-1])
    assert not baseline_summary({**rows, "12": {}}, comparisons)
    comparisons[0]["seeds"] = [0, 1]
    assert not baseline_summary(rows, comparisons)


def test_arms_use_same_seeds_and_baseline_direction():
    rows, comparisons = fixture()
    report = baseline_summary(rows, comparisons)
    assert [a["key"] for a in report["arms"]] == ["two", "one", "direct", "matched"]
    assert report["arms"][0]["ids"] == ["01", "05", "09"]
    assert report["arms"][1]["minutes"] == .5
    assert report["arms"][2]["accuracy"] == .32
    assert "all three" in report["verdict"]
    comparisons[0]["values"][1] = -1.
    comparisons[0]["delta"] = 1 / 3
    rows["08"]["eval"]["nll"] = 5.
    assert "all three" not in baseline_summary(rows, comparisons)["verdict"]


def test_sweep_is_distinct_from_the_registered_ranking():
    rows, comparisons = fixture()
    rows["01"]["lr"] = .001
    before = baseline_summary(rows, comparisons)
    assert "higher rate" not in opening(before, rows, {})
    rows["14"] = {"lr": .002, "eval": {"nll": 2.5}}
    after = baseline_summary(rows, comparisons)
    intro = opening(after, rows, {})
    assert after["verdict"] == before["verdict"]
    assert intro.index("all three neural baselines") < intro.index("Loss ↓") < intro.index("2.5000")
    assert "first seed" in intro and "same sweep" in intro
    rows["14"]["eval"]["nll"] = 3.5
    assert not baseline_summary(rows, comparisons).get("reversal")


def test_paired_labels_name_the_correct_comparator():
    row = {"name": "Prompt vs matched", "verdict": "contradicts lower NLL"}
    assert comparison_label(row) == "Favors matched direct"
    assert comparison_label(dict(row, name="Token")) == "Favors one generator"
    assert comparison_label(dict(row, verdict="supports lower NLL")) == "Favors two generators"
    assert comparison_label(dict(row, verdict="inconclusive")) == "Inconclusive"
    assert comparison_label(dict(row, verdict="preliminary")) == "Preliminary"
