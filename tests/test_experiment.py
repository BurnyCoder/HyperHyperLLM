"""Tests for the frozen schedule, supervised tokens and repeatable recovery."""
import numpy as np
import torch

from hyperhyperllm.study import RUNS, ORDER, steps, groups
from hyperhyperllm.train import schedule, batch_loss, restore, snapshot
from hyperhyperllm.analysis import paired


def test_order():
    required = [x for x in ORDER if x != "L"]
    assert sorted(map(int,required)) == list(range(1,82))
    assert required[9:19]==["18","74","75","76","77","78","79","80","81","19"]
    assert required[50:57] == ["13","14","45","58","59","66","67"]
    assert required[-1] == "73"
    for i, rid in enumerate(required):
        assert set(RUNS[rid].get("parents",[])) <= set(required[:i])
        assert steps(RUNS[rid]) == (4096 if 15 <= int(rid) <= 51 or int(rid)>=74 else 2048)
    assert sum(len(groups(RUNS[r])) for r in required) == 199
    assert sum(len(groups(RUNS[r])) for r in required if int(r)<74)==187


def test_staged_assignment_keeps_projections_identical():
    from hyperhyperllm.networks import make
    from hyperhyperllm.model import _decoder_stats, CODE_STD
    center,scale=_decoder_stats(False)
    for level,variants in [(1,["15","75","79"]),(2,["18","80","81"])]:
        ref=make(RUNS[variants[0]],"cpu")
        for i,k in enumerate(variants):
            net=make(RUNS[k],"cpu")
            assert torch.equal(net.first,ref.first) and torch.equal(net.second,ref.second)
            if level==2:
                assert torch.equal(net.codes,ref.codes.roll(i,dims=0))
            else:
                direct=make(RUNS[RUNS[k]["parents"][0]],"cpu").direct
                assert torch.equal(direct,center+scale*(net.codes.flatten()/CODE_STD))
                for other in ("74","75","76") if i==1 else ("77","78","79") if i==2 else ("15","16","17"):
                    assert torch.equal(net.codes,make(RUNS[other],"cpu").codes)


def test_mask():
    # The first logit predicts position 32, the last predicts 127.
    y = torch.tensor([[2,0],[1,2]])
    logits = torch.tensor([[[0.,0.,1.],[0.,9.,0.]],[[0.,1.,0.],[0.,0.,1.]]],requires_grad=True)
    total, correct = batch_loss(logits,y)
    assert correct == 3
    assert torch.allclose(total,3*torch.log(torch.tensor(1+2/np.e)))
    total.backward()
    assert logits.grad[0,1].abs().sum()==0


def test_restore(tmp_path):
    a = torch.nn.Linear(2,1)
    opt = torch.optim.AdamW(a.parameters())
    def advance():
        opt.zero_grad()
        a(torch.rand(2,2)).sum().backward()
        opt.step()
    advance()
    path = tmp_path / "restart.pt"
    snapshot(path,a,opt,{"step":1,"id":"01"})
    advance()
    target=a.weight.clone()
    assert restore(path,a,opt)["step"] == 1
    advance()
    assert torch.equal(target,a.weight)
    assert schedule(1,100) < schedule(5,100)
    assert schedule(100,100)==0


def test_paired():
    # Ratio of sums, not the unweighted mean of story-level means.
    d = paired(np.array([1.,-2.]),np.array([2.,10.]))
    assert np.isclose(d["delta"],-1/12)
    assert d["low"] < 0 < d["high"]
    assert d==paired(np.array([1.,-2.]),np.array([2.,10.]))
