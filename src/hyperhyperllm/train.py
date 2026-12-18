"""Optimize only the registered root (outermost generator and any prompt encoder). Keep resumable state separate from public tensors."""
import math
import random
import time

import numpy as np
import torch
import torch.nn.functional as F
from safetensors.torch import save_file

from . import data
from .model import decode, decoder_sizes, normalized_mse, reconstruction_precision
from .networks import directory, make, targets, samples,verify
from .runtime import DEVICE, Monitor, log, live, sync
from .study import DATA, RESULTS, name, now, save, steps, digest, manifest_digest, read, check_budget


def schedule(step,total):
    """Linear warm-up then cosine decay. Steps are one-based."""
    warm=max(1,round(.05*total))
    if step<=warm:
        return step/warm
    return .5*(1+math.cos(math.pi*(step-warm)/(total-warm)))


def snapshot(path,net,opt,state):
    """Save CPU, generator and CUDA states together with the next data cursor."""
    tmp=path.with_suffix(".tmp")
    torch.save(dict(net=net.state_dict(),opt=opt.state_dict(),state=state,
        torch=torch.get_rng_state(),cpu=random.getstate(),np=np.random.get_state(),
        gpu=torch.cuda.get_rng_state_all() if torch.cuda.is_available() else []),tmp)
    tmp.replace(path)


def restore(path,net,opt):
    # Trusted local restart only. Never read a downloaded pickle here.
    saved=torch.load(path,map_location="cpu",weights_only=False)
    net.load_state_dict(saved["net"])
    opt.load_state_dict(saved["opt"])
    torch.set_rng_state(saved["torch"])
    random.setstate(saved["cpu"])
    np.random.set_state(saved["np"])
    if saved["gpu"]:
        torch.cuda.set_rng_state_all(saved["gpu"])
    return saved["state"]


def export(net,path):
    tmp=path.with_suffix(".tmp")
    save_file({k:v.detach().contiguous().cpu() for k,v in net.state_dict().items()},str(tmp))
    tmp.replace(path)


def batch_loss(logits,y):
    """Sum, then divide once by the full effective batch's supervised token count."""
    loss=F.cross_entropy(logits.reshape(-1,logits.size(-1)),y.reshape(-1),ignore_index=0,reduction="sum")
    return loss,((logits.argmax(-1)==y)&(y!=0)).sum()


def language(r,net,rows,micro,train=False,trace=False):
    """Do not average individual microbatch means. Last target is position 127."""
    total=rows[:,32:].ne(0).sum()
    token=r["mode"]=="token"
    accum=rows.new_zeros(2,dtype=torch.float)
    gradients={}
    for b in rows.split(micro):
        for t in (range(32,128) if token else [32]):
            prefix=b[:,:t]
            second,third=net.generate_weights(prefix)
            if trace:
                for v in (second,third):
                    if v is not None and v.requires_grad:
                        v.retain_grad()
            logits=decode(prefix if token else b[:,:-1],third,large=r.get("large",False),last=token)
            pred,truth=(logits,b[:,t]) if token else (logits[:,31:],b[:,32:])
            loss,correct=batch_loss(pred,truth)
            if train:
                (loss/total).backward()
            accum+=torch.stack([loss.detach(),correct])
            if trace:
                gradients["decoder_stds"]=[float(x.std()) for x in third[0].detach().split(decoder_sizes(r.get("large",False)))]
                gradients["logit_rms"]=float(logits.detach().square().mean().sqrt())
                for key,v in (("generator_grad",second),("decoder_grad",third)):
                    if v is not None and v.grad is not None:
                        gradients[key]=float(v.grad.norm())
                trace=False
    return accum/total,total,gradients


def objective(pred,target,sizes,precision,kind):
    if kind=="mse":
        return F.mse_loss(pred,target)
    value=normalized_mse(pred,target,sizes,precision=precision)
    if kind=="cosine":
        value=value+.1*(1-F.cosine_similarity(pred,target,dim=1)).mean()
    return value


def train(r,micro=32):
    """Atomic restart at a completed optimizer step. Dataloader order is seed-deterministic."""
    rid=r["id"]
    out=RESULTS/rid
    folder=directory(r)
    folder.mkdir(exist_ok=True,parents=True)
    if (out/"train.json").exists():
        verify(r)
        log(f"{rid} already trained. Keeping previous checkpoint.")
        return
    budget=steps(r)
    torch.manual_seed(r["seed"])
    np.random.seed(r["seed"])
    random.seed(r["seed"])
    staged=r["mode"]=="staged"
    net=make(r)
    opt=torch.optim.AdamW(net.parameters(),lr=r["lr"],weight_decay=0 if staged else .01,
                          fused=DEVICE.type=="cuda")
    if staged:
        target,sizes=targets(r)
        precision=reconstruction_precision(target,sizes)
    else:
        stream=torch.as_tensor(data.load(DATA,"train",r["seed"]),device=DEVICE,dtype=torch.long)
    dev=data.load(DATA,"dev")
    dv=torch.as_tensor(dev[:32],device=DEVICE,dtype=torch.long)
    manifest=read(DATA/"manifest.json")
    if manifest!=read(RESULTS/"data.json"):
        raise ValueError("Data manifest changed since preparation")
    fingerprint=manifest_digest(manifest)
    parents={k:read(RESULTS/k/"train.json")["sha256" if "source_step" not in r else "checkpoints"]
             for k in r.get("parents",[])}
    restart=folder/"restart.pt"
    state=dict(id=rid,step=0,history=[],elapsed=0.,units=0,manifest=fingerprint,config=r,
               started=now(),micro=micro,parents=parents)
    if restart.exists():
        state=restore(restart,net,opt)
        if state["config"]!=r or state["manifest"]!=fingerprint or state["parents"]!=parents:
            raise ValueError("Refusing to resume a different configuration or dataset")
        micro=min(micro,state["micro"])
    else:
        export(net,folder/"step-0.safetensors")
    monitor=Monitor()
    hist=state["history"]
    sync()
    start=time.monotonic()-state["elapsed"]
    log(f"{rid} {name(r)} on {DEVICE}, resume step={state['step']} of {budget}")
    examples=[]
    try:
        @torch.no_grad()
        def development():
            return language(r,net,dv,micro)[0].tolist()
        if not hist and not staged:
            initial,accuracy=development()
            hist.append(dict(step=0,loss=initial,accuracy=accuracy,dev_loss=initial,
                             dev_accuracy=accuracy,elapsed=time.monotonic()-start))
            log(f"{rid} initial dev on 32 stories {initial:.5f}")
        previous=state["step"]
        last_log=time.monotonic()
        calibration=20 if r["mode"]=="token" else 100
        for step in range(previous+1,budget+1):
            check_budget()
            opt.param_groups[0]["lr"]=r["lr"]*schedule(step,budget)
            trace=step in (1,calibration,budget) or step%256==0
            while True:
                opt.zero_grad(set_to_none=True)
                if staged:
                    prediction=net()
                    loss=objective(prediction,target,sizes,precision,r.get("loss","normalized"))
                    loss.backward()
                    units=target.numel()
                    grads={}
                    break
                try:
                    scores,n,grads=language(r,net,stream[(step-1)*32:step*32],micro,True,trace)
                    loss,accuracy=scores
                    units=int(n)
                    break
                except torch.cuda.OutOfMemoryError:
                    if micro<=1:
                        raise
                    micro//=2
                    state["micro"]=micro
                    log(f"Retrying update {step} at {micro} simultaneous stories")
                torch.cuda.empty_cache()
            # Identical clipping for finite norms. A nonfinite norm is a divergence, reported as
            # ArithmeticError so the tuning driver can count it as +inf development loss.
            # https://docs.pytorch.org/docs/stable/generated/torch.nn.utils.clip_grad_norm_.html
            norm=torch.nn.utils.clip_grad_norm_(net.parameters(),1.,error_if_nonfinite=False)
            if not torch.isfinite(norm):
                raise ArithmeticError(f"Nonfinite gradient norm at update {step}")
            if step==1 and (float(norm)==0 or (r["levels"]==2 and not staged and
                    any(grads.get(k,0)<=0 for k in ("generator_grad","decoder_grad")))):
                raise ArithmeticError("No learning signal through the weight chain")
            opt.step()
            state["units"]+=units
            elapsed=time.monotonic()-start
            save_step=step in (256,512,1024,2048,budget)
            if trace or save_step or step%32==0 or time.monotonic()-last_log>=15:
                sync()
                elapsed=time.monotonic()-start
                row=dict(step=step,loss=float(loss.detach()),grad=float(norm),elapsed=elapsed,
                         lr=opt.param_groups[0]["lr"],**grads)
                if staged:
                    row["weights_per_second"]=state["units"]/elapsed
                else:
                    row.update(accuracy=float(accuracy),tps=state["units"]/elapsed)
                    if save_step or step==calibration:
                        row["dev_loss"],row["dev_accuracy"]=development()
                if step in (256,1024,budget):
                    examples=samples(r,net,dev,count=2,limit=96 if step==budget else 32)
                if not math.isfinite(row["loss"]):
                    raise ArithmeticError("Nonfinite objective")
                hist.append(row)
                msg=f"{rid} {step}/{budget} loss={row['loss']:.5f} grad={row['grad']:.4g} ETA {elapsed*(budget-step)/step:.0f}s {monitor.latest}"
                log(msg)
                live(r,hist,monitor,examples,budget,msg)
                last_log=time.monotonic()
            if save_step:
                export(net,folder/f"step-{step}.safetensors")
            if save_step or step%128==0 or (r["mode"]=="token" and step%16==0):
                state.update(step=step,elapsed=time.monotonic()-start)
                snapshot(restart,net,opt,state)
        export(net,folder/"model.safetensors")
        sync()
    finally:
        hardware=monitor.finish()
    if not examples:
        examples=samples(r,net,dev,count=2)
    if not staged and hist[-1]["dev_loss"]>=hist[0]["dev_loss"]:
        raise ArithmeticError("No development improvement. Preserve attempt for review.")
    save(folder/"run.json",r)
    save(out/"train.json",dict(id=rid,updates=budget,started=state["started"],finished=now(),
        seconds=time.monotonic()-start,params=sum(p.numel() for p in net.parameters()),
        history=hist,hardware=hardware,device=torch.cuda.get_device_name() if DEVICE.type=="cuda" else "cpu",
        torch=str(torch.__version__),manifest=fingerprint,examples=examples,micro=micro,
        supervised_tokens=None if staged else state["units"],weights_fitted=state["units"] if staged else None,
        config=r,parents=parents,sha256=digest(folder/"model.safetensors"),
        checkpoints={str(j):digest(folder/f"step-{j}.safetensors") for j in sorted({0,256,512,1024,2048,budget})}))
