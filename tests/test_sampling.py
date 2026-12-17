"""Interactive sampling is isolated from the registered greedy completions."""
import pytest
import torch

from hyperhyperllm.networks import next_token


def test_greedy_and_seeded_sampling():
    logits=torch.tensor([[100.,99.,1.,3.,5.,4.]]).expand(64,-1)
    assert (next_token(logits,0,50,None)==4).all()
    before=torch.get_rng_state()
    a,b=[next_token(logits,1,2,torch.Generator().manual_seed(7)) for _ in range(2)]
    assert torch.equal(a,b) and set(a.flatten().tolist())=={4,5}
    assert torch.equal(before,torch.get_rng_state())


@pytest.mark.parametrize("temperature,k",[(float("nan"),5),(-1,5),(1,0)])
def test_invalid_sampling(temperature,k):
    with pytest.raises(ValueError):
        next_token(torch.ones((1,10)),temperature,k,None)
