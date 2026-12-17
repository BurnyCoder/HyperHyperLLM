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
