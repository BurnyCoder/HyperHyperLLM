"""Construction, standalone restoration and inference for all registered architectures."""
import math
from pathlib import Path
import torch
from torch.func import functional_call
from safetensors.torch import load_file
from .study import RUNS, HOME, DATA, RESULTS, read, lineage, digest
from .runtime import DEVICE, log
from .model import Chain, Generator, decode, decoder_sizes, CODE_STD
from . import data


def make(r,device=DEVICE):
    torch.manual_seed(r["seed"])
    if r["mode"]!="staged":
        kw={k:r[k] for k in ("levels","generator","large","seed","matched") if k in r}
        return Chain(mode="static" if r["mode"]=="direct" else r["mode"],**kw).to(device)
    inner=r["levels"]==1
    base={} if inner else RUNS[r["parents"][0]]
    width=base.get("hidden",64)
    chunk=base.get("chunk",32)
    count=sum(decoder_sizes())
    if not inner:
        count=sum(p.numel() for p in template(r).parameters())
        torch.manual_seed(r["seed"])
    net=Generator(count,hidden=r.get("hidden",64),chunk=r.get("chunk",32),
        targets=len(r["parents"]),stage=r["levels"]+1,target_hidden=width,target_chunk=chunk)
    # Post hoc randomization controls. Change only the code table before any fitting.
    # https://docs.pytorch.org/docs/stable/generated/torch.Generator.html
    with torch.no_grad():
        if "code_seed" in r:
            stream=torch.Generator(device="cpu").manual_seed(r["code_seed"])
            net.codes.copy_(torch.randn(net.codes.shape,generator=stream)*CODE_STD)
        if "code_roll" in r:
            net.codes.copy_(net.codes.roll(r["code_roll"],dims=0))
    return net.to(device)


def template(r):
    """Initialize a functional HN shell. Every learnable value will be supplied by G."""
    parent=RUNS[r["parents"][0]]
    return Generator(sum(decoder_sizes()),hidden=parent.get("hidden",64),
                     chunk=parent.get("chunk",32),stage=2)


def flatten(net):
    return torch.cat([p.reshape(-1) for p in net.parameters()])


def materialize(r,net,index=0):
    """No original HN or LM weights are needed for a staged language model."""
    row=net()[index]
    if r["levels"]==1:
        return row[None,:]
    inner=template(r).to(row.device)
    shapes=dict(inner.named_parameters())
    pieces=row.split([p.numel() for p in shapes.values()])
    named={k:v.view_as(shapes[k]) for k,v in zip(shapes,pieces,strict=True)}
    return functional_call(inner,(named,dict(inner.named_buffers())),(),strict=True)


def directory(r):
    return HOME/"checkpoints"/r["id"]


def verify(r,step=None):
    """Require the original export, run settings and exact data manifest for local reuse."""
    path=directory(r)
    if not (path/"run.json").exists():
        raise FileNotFoundError("Missing local checkpoint. Set HH_RESULTS to a fresh directory for reproduction or use --folder for a downloaded model.")
    train=read(RESULTS/r["id"]/"train.json")
    data=read(DATA/"manifest.json")
    if not train or not data or data!=read(RESULTS/"data.json") or r!=read(path/"run.json"):
        raise ValueError("Mismatched study manifest or local checkpoint configuration")
    identity=lineage(data,train,r)
    file=path/("model.safetensors" if step is None else f"step-{step}.safetensors")
    expected=identity["model"] if step is None else train["checkpoints"][str(step)]
    if digest(file)!=expected:
        raise ValueError(f"Digest mismatch on {file.name}")
    return identity


def load(r,step=None,folder=None):
    """Read tensor-only exports. Restart pickles stay on the original machine."""
    path=Path(folder) if folder else directory(r)
    file=path/("model.safetensors" if step is None else f"step-{step}.safetensors")
    if folder is None:
        verify(r,step)
    net=make(r)
    net.load_state_dict(load_file(str(file),device=str(DEVICE)),strict=True)
    return net.eval()


def targets(r):
    rows=[]
    for parent in r["parents"]:
        src=RUNS[parent]
        ref=load(src,r.get("source_step"))
        if r["levels"]==1:
            w=ref.generate_weights(torch.ones(1,32,device=DEVICE,dtype=torch.long))[1]
            sizes=decoder_sizes()
        else:
            w=flatten(ref)
            sizes=[p.numel() for p in ref.parameters()]
        rows.append(w.detach().flatten())
    return torch.stack(rows),sizes


def next_token(logits,temperature,top_k,stream):
    """Keep EOS but exclude padding and BOS. Greedy remains the evaluation default."""
    if temperature<0 or not math.isfinite(temperature) or top_k<1:
        raise ValueError("Provide a nonnegative finite temperature and a positive top-k")
    valid=logits[:,2:]
    if temperature==0:
        return valid.argmax(-1,keepdim=True)+2
    # https://docs.pytorch.org/docs/stable/generated/torch.multinomial.html
    values,ids=valid.float().topk(min(top_k,valid.size(1)),dim=-1)
    probs=((values-values[:,:1])/temperature).softmax(-1)
    return ids.gather(1,torch.multinomial(probs,1,generator=stream))+2


@torch.no_grad()
def complete(r,net,prompts,limit=96,index=0,root=DATA,temperature=0.,top_k=40,sample_seed=0):
    """Batch prompts of equal length and freeze prompt weights during decoding."""
    ids=torch.tensor(prompts,dtype=torch.long,device=DEVICE)
    stream=torch.Generator(device=DEVICE).manual_seed(sample_seed) if temperature else None
    start=ids.shape[1]
    if not 1<=start<128:
        raise ValueError("A prompt must contain 1 to 127 tokens including BOS")
    if r["mode"]=="staged":
        w=materialize(r,net,index)
    elif r["mode"]!="token":
        w=net.generate_weights(ids)[1]
    outputs=[]
    for _ in range(min(limit,128-start)):
        if r["mode"]=="token":
            w=net.generate_weights(ids)[1]
        logits=decode(ids,w,large=r.get("large",False),last=True)
        nxt=next_token(logits,temperature,top_k,stream)
        ids=torch.cat((ids,nxt),1)
    for prefix,row in zip(prompts,ids[:,start:].tolist(),strict=True):
        eos=2 in row
        row=row[:row.index(2)] if eos else row
        p=data.decode(root,list(prefix))
        out=data.decode(root,row)
        log(f"run {r['id']} target {index} temperature={temperature} top_k={top_k} sampling_seed={sample_seed} prompt={p!r} output={out!r} eos={eos}")
        outputs.append({"prompt":p,"output":out,"eos":eos,"ids":row})
    return outputs


def samples(r,net,dev,index=0,count=3,limit=96):
    rows=dev[:count].tolist()
    generated=complete(r,net,[x[:32] for x in rows],limit,index)
    for item,row in zip(generated,rows,strict=True):
        item["reference"]=data.decode(DATA,row[32:])
        item.pop("ids")
    return generated
