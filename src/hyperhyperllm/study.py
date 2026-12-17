"""The registered design is the source of truth for training and publication."""
import json
import os
from pathlib import Path
from datetime import datetime, timezone

from dotenv import load_dotenv

ROOT = Path.cwd()
load_dotenv(ROOT / ".env")
HOME = Path(os.getenv("HH_HOME", str(ROOT / ".private"))).resolve()
DATA = HOME / "data"
RESULTS = ROOT / "results"
LOGS = ROOT / "logs"
DESIGN = json.loads((ROOT / "design.json").read_text(encoding="utf-8"))
RUNS = {r["id"]: r for r in DESIGN["runs"]}
ORDER = DESIGN["order"]


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def read(path, default=None):
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return default


def save(path, record):
    """Atomic replacement avoids partially written dashboard and checkpoint records."""
    path.parent.mkdir(parents=True,exist_ok=True)
    temp = path.with_suffix(path.suffix+".tmp")
    temp.write_text(json.dumps(record,ensure_ascii=False,allow_nan=False,indent=2)+"\n",encoding="utf-8")
    temp.replace(path)


def steps(run):
    return 4096 if run["mode"]=="staged" else 2048


def name(r):
    if r["mode"]=="staged":
        kind = "HN" if r["levels"]==1 else "HHN"
        return f"{kind} ← {','.join(r['parents'])}"+(" early" if "source_step" in r else "")+(
            " "+r["loss"] if "loss" in r else "")+(
            f" width {r['hidden']}" if "hidden" in r else "")+(
            f" chunk {r['chunk']}" if "chunk" in r else "")
    if r["levels"]==0:
        return "Direct · matched" if r.get("matched") else "Direct Transformer"
    return "Hyper"*r["levels"]+"LLM "+r["mode"]+(" dense" if r.get("generator") else "")+(
        " large" if r.get("large") else "")+(f" LR {r['lr']}" if r["lr"]!=.001 else "")


def groups(r):
    """Each entry is one planned evaluation. Suffixes are unique within a run."""
    rid=r["id"]
    if r.get("large"):
        return ["scale"]
    n=int(rid)
    out=[]
    def add(idx,items=1):
        for j in range(items):
            out.append(f"E{idx:02d}.{j}")
    if r["mode"]=="staged":
        count=len(r["parents"])
        add(4+r["levels"],count)
        if n in (15,16,17,18):
            add(7,count)
            add(20,count)
        if n==45:
            # Early HN and early HHN comparisons only after completing all methods.
            out.extend(f"early:{idx}.{j}" for idx in ("E05","E06") for j in range(3))
        return out
    if n in (2,6,10):
        add(1)
    if r["mode"]=="direct":
        add(2)
        add(4)
    elif n>=68:
        add(21 if r["levels"]==2 else 22)
        if r["levels"]==2:
            add(23)
        if n<70:
            add(24)
    elif r["mode"]=="static":
        add(3)
        if n<58:
            add(4)
            if r["levels"]==2:
                add(8,2)
    elif r["mode"]=="prompt":
        add(9)
        if n<13:
            add(10)
            if r["levels"]==2:
                add(11)
                add(13,2)
    elif r["levels"]==1:
        add(14)
        add(15)
    else:
        add(16)
        if n<66:
            add(17)
            add(18)
            add(19,2)
            add(12)
    if n in (1,2,3,4,52,53,60,61):
        add(20)
    return out
