"""Owner-only, serial milestone publication. Explicit paths exclude private logs and restart state."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import time

from .study import ROOT, HOME, LOGS, RESULTS, DATA, ORDER, RUNS, DESIGN, TUNING, EXTENSION, read, save, now, name, groups, unresolved

REPO="BurnyCoder/HyperHyperLLM"
BASE="https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation"
ALLOWED={".md",".svg",".html",".png",".jpg",".css",".js",".json",".npz",".pdf",".py",".toml",".lock",".gif",".mp4"}


def git(*args):
    return subprocess.check_output(["git",*args],text=True,encoding="utf-8").strip()


def owner():
    if RESULTS!=ROOT/"results":
        raise RuntimeError("Private reproductions cannot be published with this command")
    remote=git("remote","get-url","--push","origin").removesuffix(".git")
    if remote!=BASE or git("branch","--show-current")!="main":
        raise RuntimeError("Publication requires the registered GitHub repository on main")
    if git("status","--porcelain","--","src","tests","scripts","templates","pyproject.toml","uv.lock","design.json"):
        raise RuntimeError("Commit implementation changes before releasing")
    if git("diff","--cached","--name-only"):
        raise RuntimeError("Unrelated staged changes present")


def paths():
    """Only public code, docs and measurement artifacts, no symlinks or hidden paths."""
    for directory in ("src","tests","scripts","docs","reports","results"):
        for path in sorted(Path(directory).rglob("*")):
            if (path.is_file() and path.suffix in ALLOWED and not path.is_symlink() and
                not any(p.startswith((".","__")) for p in path.parts) and
                path.resolve().is_relative_to(ROOT/directory)):
                yield path
    for filename in ["pyproject.toml","uv.lock","design.json","README.md","templates/README.md.in"]:
        yield Path(filename)


def checkpoint_digests(row):
    """Release final roots and only the extra tensor exports used in the two audits."""
    i, train = row["id"], row["train"]
    exports = {"model.safetensors": train["sha256"]}
    if (i in {"02", "06", "10", "15", "16", "17", "18"} or "46" <= i <= "51"
            or "code_seed" in row or "code_roll" in row):
        exports["step-0.safetensors"] = train["checkpoints"]["0"]
    # Run 45 targets early 15–17 and also evaluates the early outer model from 18.
    if i in {"15", "16", "17", "18"}:
        exports["step-1024.safetensors"] = train["checkpoints"]["1024"]
    return exports


def _context(interventions, tuned=None):
    """Data-derived summary of how much generated decoders depended on their input."""
    from .reporting import swap_range
    prompt, token = swap_range(interventions, "E11"), swap_range(interventions, "E18")
    if not (prompt and token):
        return ""
    extra = ""
    if tuned and tuned.get("swaps"):
        e11_hi = max((v["delta"] for k, v in tuned["swaps"].items() if k.endswith("-E11.0")), default=None)
        e23_hi = max((v["delta"] for k, v in (tuned.get("extension") or tuned).get("swaps", {}).items()
                      if k.endswith("-E23.0")), default=None)
        if e11_hi is not None:
            extra = f" Prompt dependence grew with learning rate (chunked up to {e11_hi:+.4f}"
            if e23_hi is not None:
                extra += f", dense two-generator up to {e23_hi:+.4f}"
            extra += ")."
    return (f"At the registered 0.001 learning rate, swapping story openings between prompt-conditioned "
            f"two-generator models changed loss by only {prompt['low']:+.4f} to {prompt['high']:+.4f} nats "
            f"per token; swapping per-token inputs raised it by {token['low']:+.2f} to {token['high']:+.2f}. "
            "At 0.001 the prompt-conditioned decoders were nearly static across stories." + extra)


def model_card(release):
    """The Hub model card, built only from the regenerated study record (docs/study.json)."""
    rows=[r for r in release["runs"] if "train" in r]
    card=["---","language:","- en","datasets:","- roneneldan/TinyStories","tags:",
          "- hypernetwork","- text-generation","- pytorch","---","# HyperHyperLLM",""]
    if result := release.get("baseline"):
        from .reporting import main_table
        card.extend([f"**Main prompt test. {result['verdict']}**",
                     "", main_table(result, BASE+"/blob/main/results"), "",
                     "Lower loss is better. Accuracy counts correct next-token predictions. "
                     "Each row averages three training seeds. The decoder size and stories match. "
                     "The optimized parameter count and training time differ.", "",
                     result.get("reversal", ""), "", _context(release.get("interventions", {}), release.get("tuning")),
                     f"[Registered comparison]({BASE}/blob/main/reports/preregistration.md) · "
                     f"[Learning-rate caveat]({BASE}/blob/main/reports/reviews/10-sensitivity.md) · "
                     f"[Independent scientific audit]({BASE}/blob/main/reports/reviews/16-independent-audit.md)", ""])
    if release.get("tuning"):
        from .reporting import tuning_section
        raw = BASE.replace("https://github.com/", "https://raw.githubusercontent.com/") + "/main/docs/tuning.png"
        card.extend([tuning_section(release["tuning"], BASE+"/blob/main/results",
                                    BASE+"/blob/main/reports/amendment-tuning.md", raw), ""])
    if release.get("audit"):
        from .reporting import audit_verification_summary
        card.extend([audit_verification_summary(
            release["audit"], BASE+"/blob/main/results",
            BASE+"/blob/main/reports/reviews/16-independent-audit.md"), ""])
    card.extend([
          "A research collection of full weight generators for short English stories. "
          "Only the optimized root is stored, along with a byte-level tokenizer and the run configuration. "
          "Direct controls store the decoder. Models can repeat text or produce incoherent continuations.",
          "",f"[Code]({BASE}) · [Paper]({BASE}/blob/main/reports/paper.pdf) · "
          f"[Reproduction and data attribution]({BASE}/blob/main/docs/guide.md) · "
          "[Live study](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/)","",
          "For each released ID, use the repository CLI with the downloaded runs/ID folder. "
          "No remote code is required. Inference for staged models requires only the selected final root. "
          "Metrics are held-out averages. Single-seed outcomes are preliminary.","",
          f"Source revision [{git('rev-parse','--short','HEAD')}]({BASE}/tree/{git('rev-parse','HEAD')}).",""])
    if not rows:
        card.append("Registered design, no trained weights yet.")
    if release.get("comparisons"):
        from .reporting import headline
        card.extend([headline(release["comparisons"]), f"[Seed comparisons and limitations]({BASE}/blob/main/reports/reviews/11-final.md)", ""])
    if release.get("initialization"):
        card.extend(["**Reconstruction caveat.** Direct model A and the first code tables at both "
                     "generator levels share initial random draws. Per-target results confound "
                     "identity and initialization. [See the post hoc audit]("+BASE+
                     "/blob/main/reports/reviews/04-reconstruction.md).",""])
    for row in rows:
        i=row["id"]
        e=row.get("eval",{})
        card.extend([f"## [{i} · {name(row)}](https://huggingface.co/{REPO}/tree/main/runs/{i})","",
                     f"Seed {row['seed']}, continuation NLL {e.get('nll','pending')}, accuracy {e.get('accuracy','pending')}.",""])
        for x in e.get("examples",row["train"]["examples"])[:1]:
            import html
            card.extend(["<pre>"+html.escape(x["prompt"]+" → "+x["output"])+"</pre>",""])
    return "\n".join(card)+"\n"


def upload(rid=None, card_only=False):
    """Ship a verified root-only export and the source, evidence and card together.

    card_only=True replaces only README.md on the Hub (no checkpoint or study files are read or sent),
    for wording corrections that change no measured record. API: https://huggingface.co/docs/huggingface_hub/package_reference/hf_api#huggingface_hub.HfApi.create_commit
    """
    from huggingface_hub import HfApi,CommitOperationAdd
    api=HfApi()
    if api.whoami()["name"]!="BurnyCoder":
        raise RuntimeError("Wrong Hub owner")
    release=read(ROOT/"docs/study.json")
    rows=[r for r in release["runs"] if "train" in r]
    add=CommitOperationAdd
    ops=[add(path_in_repo="README.md",path_or_fileobj=model_card(release).encode())]
    if card_only:
        ref=api.create_commit(repo_id=REPO,operations=ops,commit_message="Correct model card wording (CPU-only fact-check)")
        print(ref.commit_url,flush=True)
        return
    marker=LOGS/"hub-files.json"
    before=read(marker,{})
    current={}
    def include(src,dst):
        digest=hashlib.sha256(src.read_bytes()).hexdigest()
        current[dst]=digest
        if before.get(dst)!=digest:
            ops.append(add(path_in_repo=dst,path_or_fileobj=src))
    for path in paths():
        include(path,"study/"+path.as_posix())
    for r in rows:
        i=r["id"]
        exports=checkpoint_digests(r)
        for file in (*exports,"run.json","tokenizer.json"):
            src=DATA/file if file=="tokenizer.json" else HOME/"checkpoints"/i/file
            dst=f"runs/{i}/{file}"
            include(src,dst)
            if file in exports and current[dst]!=exports[file]:
                raise RuntimeError(f"Checkpoint digest mismatch for {dst}")
    ref=api.create_commit(repo_id=REPO,operations=ops,commit_message=f"Publish {rid or 'updated'} study evidence and reproducibility files")
    info=api.model_info(REPO,revision=ref.oid)
    if info.private or info.sha!=ref.oid:
        raise RuntimeError("Hub publication not verified")
    save(marker,current)
    print(ref.commit_url,flush=True)


def publish(rid=None, message=None):
    owner()
    from .report import report
    report()
    public=[p.as_posix() for p in paths() if p.parts[0] in ("reports","docs","results","README.md")]
    for i in range(0,len(public),100):
        git("add","--",*public[i:i+100])
    if git("diff","--cached","--name-only"):
        phase="evaluation" if rid and (RESULTS/rid/"eval.json").exists() else "training"
        git("commit","-m",message or (f"Publish run {rid} {phase} record and regenerate study" if rid else "Refresh study materials"))
    git("push","origin","main")
    if git("ls-remote","origin","refs/heads/main").split()[0]!=git("rev-parse","HEAD"):
        raise RuntimeError("GitHub revision mismatch")
    upload(rid)
    if rid and not unresolved(RESULTS/rid):
        status="eval" if (RESULTS/rid/"eval.json").exists() else "train"
        save(LOGS/f"{rid}-{status}.published.json",{"at":now(),"commit":git("rev-parse","HEAD")})


def eligible(train,free,seconds):
    """Conservative forecast at a quarter batch, allowing for a larger decoder and retiming."""
    history=train["history"]
    return (history[-1]["dev_loss"]<history[0]["dev_loss"]
            and free>1+2*train["hardware"].get("vram_gib",float("inf"))
            and seconds>max(1800,train["seconds"]*10))


def choose_large():
    """Prefer the registered prompt architecture if dev and time permit."""
    decision=LOGS/"large.json"
    if decision.exists():
        return read(decision)["id"]
    import torch
    free=torch.cuda.mem_get_info()[0]/2**30 if torch.cuda.is_available() else 0
    # Reserve twice the longest measured training + evaluation by profile, plus releases.
    times={}
    remaining=[]
    for rid in ORDER:
        if rid=="L":
            continue
        profile=RUNS[rid]["profile"]
        ev=read(RESULTS/rid/"eval.json")
        if ev:
            seconds=read(RESULTS/rid/"train.json")["seconds"]+ev["seconds"]
            times[profile]=max(times.get(profile,0),seconds)
        else:
            remaining.append(profile)
    reserve=sum(180+2*times.get(p,60*DESIGN["profiles"][p][1]) for p in remaining)
    seconds=read(LOGS/"budget.json")["deadline"]-time.time()-reserve
    choice=None
    for source,lid in (("01","L01"),("52","L02"),("60","L03")):
        if eligible(read(RESULTS/source/"train.json"),free,seconds):
            choice=lid
            break
    record=dict(id=choice,at=now(),free_gib=free,reserve_seconds=reserve,usable_seconds=seconds)
    save(decision,record)
    save(RESULTS/"scaling.json",record)
    return choice


def queue(until=None):
    """A single lock across process restarts. Every completed stage must be published."""
    owner()
    import filelock
    LOGS.mkdir(exist_ok=True)
    with filelock.FileLock(str(LOGS/"queue.lock"),timeout=0):
        budget=LOGS/"budget.json"
        if not budget.exists():
            save(budget,{"deadline":time.time()+168*3600})
        for slot in ORDER:
            rid=choose_large() if slot=="L" else slot
            if not rid:
                continue
            for stage,cmd in (("train","train"),("eval","evaluate")):
                published=LOGS/f"{rid}-{stage}.published.json"
                if published.exists() and (RESULTS/rid/(stage+".json")).exists():
                    continue
                if (LOGS/"PAUSE").exists() or time.time()>=read(budget)["deadline"]:
                    print("Queue paused before",rid,cmd,flush=True)
                    return
                save(LOGS/"queue.json",dict(id=rid,stage=stage,at=now()))
                if not (RESULTS/rid/(stage+".json")).exists():
                    # Each process exits before the next, releasing all CUDA allocations.
                    args=[sys.executable,"-m","hyperhyperllm.cli",cmd,"--run",rid]
                    if slot=="L":
                        args+=["--micro","8"]
                    child=subprocess.run(args,env={**os.environ,"HH_DEADLINE":str(read(budget)["deadline"])})
                    failure=RESULTS/rid/"failure.json"
                    if child.returncode:
                        live=read(LOGS/"live.json",{})
                        info={k:live[k] for k in ("step","updates","elapsed","loss","accuracy")
                              if k in live and live.get("id")==rid}
                        attempts=read(failure,[])
                        attempts.append(dict(id=rid,stage=stage,at=now(),code=child.returncode,
                                             attempt=len(attempts)+1,**info))
                        save(failure,attempts)
                        save(LOGS/"queue.json",dict(id=rid,stage="failed",at=now()))
                        publish(rid)
                        child.check_returncode()
                if stage=="eval":
                    actual=read(RESULTS/rid/"eval.json")["endpoints"]
                    if set(actual)!=set(groups(RUNS[rid])):
                        raise RuntimeError(f"Incomplete evaluation {rid}")
                for attempt in range(4):
                    try:
                        publish(rid)
                        break
                    except Exception:
                        if attempt==3:
                            raise
                        time.sleep(20*(attempt+1))
            save(LOGS/"queue.json",dict(id=rid,stage="published",at=now()))
            if rid==until or (slot=="L" and until=="L"):
                return
        save(LOGS/"queue.json",dict(stage="complete",at=now()))


TUNING_CAP=120*60  # GPU wall-clock seconds, reports/amendment-tuning.md stop rule.
EXTENSION_CAP=45*60  # reports/amendment-tuning-extension.md stop rule, separate ledger.


def _child(cmd, rid, ledger):
    """Run one stage in a fresh process and charge its wall-clock time to the GPU budget."""
    start=time.monotonic()
    code=subprocess.run([sys.executable,"-m","hyperhyperllm.cli",cmd,"--run",rid]).returncode
    ledger["seconds"]+=time.monotonic()-start
    save(LOGS/ledger["file"],{k:v for k,v in ledger.items() if k!="file"})
    return code


def _publish_rung(label):
    for attempt in range(4):
        try:
            publish(message=f"Publish learning-rate tuning {label} and regenerate study")
            return
        except Exception:
            if attempt==3:
                raise
            time.sleep(20*(attempt+1))


def extend():
    """Run the registered upward extension; rung-2 runs only where analysis.needed() requires."""
    tune(EXTENSION, "extension-budget.json", EXTENSION_CAP)


def tune(ids=TUNING, budget="tuning-budget.json", cap=TUNING_CAP):
    """Run a registered tuning grid serially, publishing once per learning-rate rung.

    Divergence (exit code 3) is a result and is not retried. Other failures get one retry.
    No selection happens here: analysis.tuning() applies the dev-only rule afterwards. The
    only decision is the extension's registered rung-2 rule (analysis.needed).
    """
    owner()
    import filelock
    from .analysis import needed
    LOGS.mkdir(exist_ok=True)
    with filelock.FileLock(str(LOGS/"tuning.lock"),timeout=0):
        ledger=dict(read(LOGS/budget,{"seconds":0.,"started":now()}),file=budget)
        from .analysis import family
        baseline=[rid for rid,r in RUNS.items() if not r.get("tuning") and family(r)]
        for rid in baseline:
            if not (RESULTS/rid/"dev.json").exists() and _child("dev",rid,ledger):
                raise RuntimeError(f"Development scoring failed for registered run {rid}")
        if baseline:
            _publish_rung("baseline development scores")
        rung=None
        for i,rid in enumerate(ids):
            r=RUNS[rid]
            key=(r.get("tuning","check"),r["lr"])
            if ledger["seconds"]>=cap:
                print(f"GPU budget reached before {rid}. Remaining tuning runs are not started.",flush=True)
                save(LOGS/budget,{**{k:v for k,v in ledger.items() if k!="file"},"stopped_before":rid,"at":now()})
                break
            if r.get("extension")==2 and not needed(rid):
                print(f"{rid} not needed: its arm did not select the rung-1 rate.",flush=True)
                continue
            rung=key
            for stage,cmd in (("train","train"),("eval","evaluate"),("dev","dev")):
                folder=RESULTS/rid
                if (folder/(stage+".json")).exists():
                    continue
                attempts=read(folder/"failure.json",[])
                if attempts and attempts[-1].get("kind")=="diverged":
                    break
                if sum(a["stage"]==stage for a in attempts)>=2:
                    break
                save(LOGS/"queue.json",dict(id=rid,stage=stage,at=now(),tuning=True))
                code=_child(cmd,rid,ledger)
                if code==0:
                    continue
                attempts.append(dict(id=rid,stage=stage,at=now(),code=code,attempt=len(attempts)+1,
                                     kind="diverged" if code==3 and stage=="train" else "error"))
                save(folder/"failure.json",attempts)
                if code==3 or sum(a["stage"]==stage for a in attempts)>=2:
                    break
                code=_child(cmd,rid,ledger)
                if code:
                    attempts.append(dict(id=rid,stage=stage,at=now(),code=code,attempt=len(attempts)+1,
                                         kind="diverged" if code==3 and stage=="train" else "error"))
                    save(folder/"failure.json",attempts)
                    break
            following=ids[i+1] if i+1<len(ids) else None
            if following is None or (RUNS[following].get("tuning","check"),RUNS[following]["lr"])!=key:
                _publish_rung(f"{key[0]} rate {key[1]}")
        save(LOGS/"queue.json",dict(stage="tuning complete",at=now(),gpu_minutes=ledger["seconds"]/60))
