"""The registered design is the source of truth for training and publication."""
import hashlib
import json
import os
import time
from pathlib import Path
from datetime import datetime, timezone

from dotenv import load_dotenv

ROOT = Path.cwd()
load_dotenv(ROOT / ".env")
HOME = Path(os.getenv("HH_HOME", str(ROOT / ".private"))).resolve()
DATA = HOME / "data"
RESULTS = (ROOT / os.getenv("HH_RESULTS","results")).resolve()
LOGS = ROOT / "logs"
DESIGN = json.loads((ROOT / "design.json").read_text(encoding="utf-8"))
RUNS = {r["id"]: r for r in DESIGN["runs"]}
ORDER = DESIGN["order"]
# Learning-rate tuning amendment (reports/amendment-tuning.md). Kept out of ORDER so the
# registered queue, its counts and its stopping rules stay exactly as preregistered.
TUNING = DESIGN.get("tuning", [])
# Upward grid extension (reports/amendment-tuning-extension.md), run after TUNING.
EXTENSION = DESIGN.get("extension", [])


def registered(r):
    """True for the originally registered runs, false for tuning cells and repeat checks."""
    return not r.get("tuning") and "check" not in r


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
    # Windows readers may briefly deny rename until the file handle closes.
    # https://learn.microsoft.com/windows/win32/api/fileapi/nf-fileapi-createfilea
    for attempt in range(10):
        try:
            temp.replace(path)
            return
        except PermissionError:
            if attempt==9:
                # A missed live refresh can recover on the next step. Evidence must not be lost.
                if path == LOGS/"live.json":
                    print("Live dashboard is busy. Skipping one refresh.",flush=True)
                    return
                raise
            time.sleep(min(.01*2**attempt,.25))


def steps(run):
    return 4096 if run["mode"]=="staged" else 2048


def digest(path):
    """Hash a tensor file or score archive without deserializing it."""
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,"sha256").hexdigest()


def manifest_digest(data):
    """The same manifest can have different whitespace on Windows and Linux."""
    return hashlib.sha256(json.dumps(data,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def lineage(data,train,r):
    """Freeze model and test identities for standalone reanalysis of archived scores."""
    if (train["id"]!=r["id"] or train["config"]!=r or train["updates"]!=steps(r)
            or train["manifest"]!=manifest_digest(data)):
        raise ValueError(f"Stale training record for {r['id']}")
    test=data["splits"]["test"]
    return dict(manifest=train["manifest"],model=train["sha256"],windows=test["sha256"],
                stories=test["story_ids_sha256"],tokenizer=data["tokenizer"]["sha256"])


def check_budget():
    """Interrupt between complete units of work. The queue sets an absolute deadline."""
    if time.time() >= float(os.getenv("HH_DEADLINE","inf")):
        raise TimeoutError("Local experiment budget reached")


def unresolved(folder):
    """Keep the original failure record after recovery without marking later success failed."""
    attempts=read(folder/"failure.json",[])
    return bool(attempts and not (folder/(attempts[-1]["stage"]+".json")).is_file())


def name(r):
    if r["mode"]=="staged":
        kind = "HN" if r["levels"]==1 else "HHN"
        return f"{kind} ← {','.join(r['parents'])}"+(" early" if "source_step" in r else "")+(
            " "+r["loss"] if "loss" in r else "")+(
            f" width {r['hidden']}" if "hidden" in r else "")+(
            f" chunk {r['chunk']}" if "chunk" in r else "")+(
            f" code seed {r['code_seed']}" if "code_seed" in r else "")+(
            f" code roll +{r['code_roll']}" if "code_roll" in r else "")
    if r["levels"]==0:
        base = "Direct · matched" if r.get("matched") else "Direct Transformer"
        return base+(f" LR {r['lr']}" if r["lr"]!=.001 else "")+(
            f" · repeat of {r['check']}" if "check" in r else "")
    return "Hyper"*r["levels"]+"LLM "+r["mode"]+(" dense" if r.get("generator") else "")+(
        " large" if r.get("large") else "")+(f" LR {r['lr']}" if r["lr"]!=.001 else "")+(
        f" · repeat of {r['check']}" if "check" in r else "")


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
    # Tuning cells and repeat checks score only the primary endpoint, plus the
    # generator-input swap for two-generator prompt models (reports/amendment-tuning.md).
    light = not registered(r)
    if n in (2,6,10):
        add(1)
    if r["mode"]=="direct":
        add(2)
        if not light:
            add(4)
    elif r.get("generator")=="dense":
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
        elif light and r["levels"]==2:
            add(11)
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


# Codes of each run's primary held-out endpoint, shared by analysis, dev scoring and reports.
PRIMARY = ("E02","E03","E05","E06","E09","E14","E16","E21","E22")


def primary(r):
    """The first scheduled primary endpoint label of a run (the score used for comparisons)."""
    return next(x for x in groups(r) if x[:3] in PRIMARY)
