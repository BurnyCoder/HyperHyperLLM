"""Published conclusions must follow the archived endpoints and their signs."""
from hyperhyperllm.reporting import headline, endpoint_table


def test_headline_uses_only_registered_contrast():
    row={"name":"Prompt","delta":.04,"seeds":[0],"low":.02,"high":.06}
    assert not headline([{**row,"name":"Static"}])
    assert "higher" in headline([row])
    assert "preliminary" in headline([row])
    assert "lower" in headline([{**row,"delta":-.04,"low":-.06,"high":-.02}])


def test_staged_id_table():
    arms={"E06.1":dict(accuracy=.2,nll=4.,ppl=54.6,original_id="06",tokens=195000,seconds=4),
          "E20.0":dict(seconds=2)}
    table=endpoint_table(arms)
    assert "06" in table and "195,000" in table and "|E20" not in table  # no loss row for latency
    assert "(latency traces): E20.0." in table  # but the note names it


def test_resource_ranges():
    from hyperhyperllm.reporting import resource_ranges
    runs=[{"train":{"hardware":{"vram_gib":v,"cpu_pct":11},"seconds":1.5}} for v in (.04,.23)]
    assert "0.040–0.230" in resource_ranges(runs)
    assert "11.0–11.0" in resource_ranges(runs)


def test_seed_table_requires_complete_pairs_and_uses_equal_seed_weights():
    from hyperhyperllm.reporting import seed_table
    arms = {"01": .2, "05": .3, "09": .4, "04": .3, "08": .4, "12": .5}
    runs = {i: {"train": {"seconds": 120, "params": 1000},
                "eval": {"accuracy": a, "nll": 4 - a}} for i, a in arms.items()}
    comparison = {"name": "Prompt", "seeds": [0, 1, 2]}
    text = seed_table(runs, [comparison])
    assert "30.00%" in text and "40.00%" in text and "3.7000" in text
    assert "1,000" in text and "2.00" in text
    assert not seed_table(runs, [dict(comparison, seeds=[0, 1])])


def test_final_summary_separates_optional_evaluation():
    from hyperhyperllm.reporting import completion
    summary = completion(82, 82, 82, 199, 199, 1, 3600, 60, [])
    assert "199/199" in summary and "one additional" in summary
    assert "forecast" not in summary and "60.00 min" in summary
