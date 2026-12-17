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
    assert "06" in table and "195,000" in table and "E20" not in table


def test_resource_ranges():
    from hyperhyperllm.reporting import resource_ranges
    runs=[{"train":{"hardware":{"vram_gib":v,"cpu_pct":11},"seconds":1.5}} for v in (.04,.23)]
    assert "0.040–0.230" in resource_ranges(runs)
    assert "11.0–11.0" in resource_ranges(runs)
