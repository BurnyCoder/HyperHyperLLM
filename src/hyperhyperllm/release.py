"""Owner-only, serial milestone publication. Explicit paths exclude private logs and restart state."""
import hashlib
import os
from pathlib import Path
import subprocess
import sys
import time

from .study import ROOT, HOME, LOGS, RESULTS, DATA, ORDER, RUNS, read, save, now, name, groups

REPO="BurnyCoder/HyperHyperLLM"
BASE="https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation"
ALLOWED={".md",".svg",".html",".png",".jpg",".css",".js",".json",".npz",".pdf",".py",".toml",".lock"}


def git(*args):
    return subprocess.check_output(["git",*args],text=True,encoding="utf-8").strip()


def owner():
    remote=git("remote","get-url","--push","origin").removesuffix(".git")
    if remote!=BASE or git("branch","--show-current")!="main":
        raise RuntimeError("Publication requires the registered GitHub repository on main")
    if git("status","--porcelain","--","src","tests","pyproject.toml","uv.lock","design.json"):
        raise RuntimeError("Commit implementation changes before releasing")
    if git("diff","--cached","--name-only"):
        raise RuntimeError("Unrelated staged changes present")


def paths():
    """Only public code, docs and measurement artifacts, no symlinks or hidden paths."""
    for directory in ("src","tests","docs","reports","results"):
        for path in sorted(Path(directory).rglob("*")):
            if (path.is_file() and path.suffix in ALLOWED and not path.is_symlink() and
                not any(p.startswith((".","__")) for p in path.parts) and
                path.resolve().is_relative_to(ROOT/directory)):
                yield path
    for filename in ["pyproject.toml","uv.lock","design.json","README.md"]:
        yield Path(filename)


def upload(rid=None):
    """Ship a verified root-only export and the source, evidence and card together."""
    from huggingface_hub import HfApi,CommitOperationAdd
    api=HfApi()
    if api.whoami()["name"]!="BurnyCoder":
        raise RuntimeError("Wrong Hub owner")
    release=read(ROOT/"docs/study.json")
    rows=[r for r in release["runs"] if "train" in r]
    card=["---","language:","- en","datasets:","- roneneldan/TinyStories","tags:",
          "- hypernetwork","- text-generation","- pytorch","---","# HyperHyperLLM","",
          "A research collection of full weight generators for short English stories. "
          "Only the optimized root is stored, along with a byte-level tokenizer and the run configuration. "
          "Direct controls store the decoder. Models can repeat text or produce incoherent continuations.",
          "",f"[Code]({BASE}) · [Paper]({BASE}/blob/main/reports/paper.pdf) · "
          f"[Reproduction and data attribution]({BASE}/blob/main/docs/guide.md) · "
          "[Live study](https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/)","",
          "For each released ID, use the repository CLI with the downloaded runs/ID folder. "
          "No remote code is required. Inference for staged models requires only the selected final root. "
          "Metrics are held-out averages. Single-seed outcomes are preliminary.","",
          f"Source revision [{git('rev-parse','--short','HEAD')}]({BASE}/tree/{git('rev-parse','HEAD')}).",""]
    if not rows:
        card.append("Registered design, no trained weights yet.")
    for row in rows:
        i=row["id"]
        e=row.get("eval",{})
        card.extend([f"## [{i} · {name(row)}](https://huggingface.co/{REPO}/tree/main/runs/{i})","",
                     f"Seed {row['seed']}, continuation NLL {e.get('nll','pending')}, accuracy {e.get('accuracy','pending')}.",""])
        for x in e.get("examples",row["train"]["examples"])[:1]:
            import html
            card.extend(["<pre>"+html.escape(x["prompt"]+" → "+x["output"])+"</pre>",""])
    add=CommitOperationAdd
    ops=[add(path_in_repo="README.md",path_or_fileobj=("\n".join(card)+"\n").encode())]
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
        for file in ("model.safetensors","run.json","tokenizer.json"):
            src=DATA/file if file=="tokenizer.json" else HOME/"checkpoints"/i/file
            dst=f"runs/{i}/{file}"
            include(src,dst)
            if file=="model.safetensors" and current[dst]!=r["train"]["sha256"]:
                raise RuntimeError("Checkpoint does not match the recorded digest")
    ref=api.create_commit(repo_id=REPO,operations=ops,commit_message=f"Publish {rid or 'initial'} study evidence and reproducibility files")
    info=api.model_info(REPO,revision=ref.oid)
    if info.private or info.sha!=ref.oid:
        raise RuntimeError("Hub publication not verified")
    save(marker,current)
    print(ref.commit_url,flush=True)


def publish(rid=None):
    owner()
    from .report import report
    report()
    public=[p.as_posix() for p in paths() if p.parts[0] in ("reports","docs","results","README.md")]
    for i in range(0,len(public),100):
        git("add","--",*public[i:i+100])
    if git("diff","--cached","--name-only"):
        phase="evaluation" if rid and (RESULTS/rid/"eval.json").exists() else "training"
        git("commit","-m",f"Publish run {rid} {phase} record and regenerate study" if rid else "Refresh study materials")
    git("push","origin","main")
    if git("ls-remote","origin","refs/heads/main").split()[0]!=git("rev-parse","HEAD"):
        raise RuntimeError("GitHub revision mismatch")
    upload(rid)
    if rid:
        status="eval" if (RESULTS/rid/"eval.json").exists() else "train"
        save(LOGS/f"{rid}-{status}.published.json",{"at":now(),"commit":git("rev-parse","HEAD")})


def choose_large():
    """Prefer the registered prompt architecture if dev and time permit."""
    decision=LOGS/"large.json"
    if decision.exists():
        return read(decision)["id"]
    choice=None
    for source,lid in (("01","L01"),("52","L02"),("60","L03")):
        hist=read(RESULTS/source/"train.json")["history"]
        if hist[-1]["dev_loss"] < hist[0]["dev_loss"]:
            choice=lid
            break
    save(decision,{"id":choice,"at":now()})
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
            if slot=="L" and time.time()+30*3600>=read(budget)["deadline"]:
                if not (LOGS/"large.json").exists():
                    save(LOGS/"large.json",{"id":None,"reason":"reserve mandatory runs"})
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
                    subprocess.run([sys.executable,"-m","hyperhyperllm.cli",cmd,"--run",rid],check=True)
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
