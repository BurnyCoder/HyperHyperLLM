"""One regeneration path for the public UI, paper, narrative and status tables."""
import html
import json
from pathlib import Path
import numpy as np
from .study import ROOT, DESIGN, RUNS, ORDER, RESULTS, name, read, save, now, groups, unresolved
from .analysis import analyze
from . import crossover
from .reporting import headline, endpoint_table, costs, resource_ranges

DOC=ROOT/"docs"
REPORTS=ROOT/"reports"
MARK="<!-- live-report -->"


def figures(runs):
    """Use only dated measurement records. Intentionally omit pending charts."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    charts=[]
    def finish(fig,path,title):
        fig.tight_layout()
        fig.savefig(DOC/path,dpi=135,bbox_inches="tight")
        plt.close(fig)
        charts.append(dict(url=path,title=title))
    trained=[r for r in runs if "train" in r]
    if not trained:
        return charts
    for stage,path in ((False,"training.png"),(True,"reconstruction.png")):
        selected=[r for r in trained if (r["mode"]=="staged")==stage and
                  (r["id"] in ("15","16","17","18") if stage else r["seed"]==0 and r["lr"]==.001)]
        if not selected:
            continue
        fig,ax=plt.subplots(figsize=(9,4))
        for r in selected:
            h=r["train"]["history"]
            key="loss" if stage else "dev_loss"
            pts=[(x["step"],x[key]) for x in h if key in x]
            if pts:
                ax.plot(*zip(*pts),label=r["id"]+" "+r["name"],marker="." if not stage else None)
        if stage:
            ax.set_yscale("log")
        ax.set(xlabel="Optimizer update",ylabel="Normalized MSE" if stage else "Development NLL (32 stories)")
        ax.grid(alpha=.2)
        ax.legend(fontsize=7,ncol=2)
        finish(fig,path,"Reconstruction error" if stage else "Development loss on the same small panel")
    complete=[r for r in runs if "eval" in r and r["seed"]==0 and r["lr"]==.001
              and (r["mode"]!="staged" or r["id"] in ("15","18"))]
    if complete:
        fig,ax=plt.subplots(figsize=(9,max(2,len(complete)*.4)))
        ax.barh([r["id"]+" "+r["name"] for r in complete],[r["eval"]["nll"] for r in complete],color="#00766f")
        ax.set(xlabel="Continuation NLL (nats per token, lower is better)")
        finish(fig,"comparison.png","First-seed held-out scores · descriptive")
    for rid in ["01","18","60","68"]:
        maps=read(RESULTS/rid/"maps.json",{})
        if not maps:
            continue
        matrices=[(k,np.asarray(v)) for k,v in maps.items() if isinstance(v,list) and np.ndim(v)==2]
        if not matrices:
            continue
        fig,axes=plt.subplots(1,len(matrices),figsize=(4*len(matrices),3.3),squeeze=False)
        for ax,(key,arr) in zip(axes[0],matrices):
            lim=max(np.abs(arr).max(),1e-8)
            im=ax.imshow(arr,cmap="RdBu_r",aspect="auto",vmin=-lim,vmax=lim)
            fig.colorbar(im,ax=ax,fraction=.04)
            ax.set_title(key,fontsize=9)
        finish(fig,"maps-"+rid+".png",f"Run {rid} · weight samples")
    return charts


def fmt(x,places=3):
    return "—" if x is None else f"{x:.{places}f}"


def raw_rows():
    for rid,r in RUNS.items():
        row={**r,"name":name(r),"status":"planned"}
        for k,status in (("train","trained"),("eval","evaluated")):
            value=read(RESULTS/rid/(k+".json"))
            if value:
                row[k]=value
                row["status"]=status
        if unresolved(RESULTS/rid):
            row["status"]="failed"
        yield row


def documentation(runs,comparisons,preservation,plots,assignments):
    """All experiment numbers originate in public JSON or design.json."""
    train=[r for r in runs if "train" in r]
    done=[r for r in runs if "eval" in r]
    chosen=[r for r in runs if not r.get("large") or "train" in r]
    num=sum(len(r.get("eval",{}).get("endpoints",{})) for r in chosen if not r.get("large"))
    planned=sum(len(groups(r)) for r in chosen if not r.get("large"))
    t=sum(r["train"]["seconds"] for r in train)
    e=sum(r["eval"]["seconds"] for r in done)
    pending=[DESIGN["profiles"][r["profile"]] for r in chosen if "train" not in r]
    remaining=[sum(p[i] for p in pending) for i in [0,1]]
    summary=(f"**{len(train)}/{len(chosen)} trained · {len(done)} models evaluated · {num}/{planned} scheduled evaluations completed.** "
            f"{len(pending)} mandatory training runs remain. The optional scaling slot is counted once selected. "
            f"Recorded training {t/60:.2f} min and evaluation {e/60:.2f} min. Remaining training forecast "
            f"{remaining[0]}–{remaining[1]} min ({remaining[0]/60:.2f}–{remaining[1]/60:.2f} h) from the original estimates, excluding reviews, uploads and debugging. Local compute, no rented GPU.\n\n")
    table=["|Run|Model|Seed|Status|NLL ↓|PPL ↓|Accuracy ↑|Training min|GPU %|VRAM GiB|CPU %|RAM GiB|",
           "|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    examples=[]
    notes=[]
    exp=REPORTS/"experiments"
    exp.mkdir(exist_ok=True)
    for r in runs:
        rid=r["id"]
        tr=r.get("train",{})
        ev=r.get("eval",{})
        hw=tr.get("hardware",{})
        values=[rid,r["name"],str(r["seed"]),r["status"],fmt(ev.get("nll")),fmt(ev.get("ppl")),
                fmt(ev.get("accuracy")),fmt(tr["seconds"]/60,2) if tr else "—"]
        values.extend(fmt(hw.get(key),2) for key in ("gpu_pct","vram_gib","cpu_pct","ram_gib"))
        table.append("|"+"|".join(values)+"|")
        if not tr:
            continue
        folder=exp/rid
        folder.mkdir(exist_ok=True)
        config=json.dumps(RUNS[rid],indent=2)
        entry=(f"# {rid} · {r['name']}\n\n[Protocol](../../preregistration.md) · "
               f"[Training record](../../../results/{rid}/train.json) · [Observations](learnings.md)\n\n"
               f"\n```json\n{config}\n```\n\n"+"\n".join(table[:2]+[table[-1]])+"\n")
        if ev:
            entry+=f"\n[Endpoint metrics](../../../results/{rid}/eval.json)\n\n"+endpoint_table(ev["endpoints"])
            if r["mode"]=="staged":
                entry+="\nAggregate perplexity is the geometric mean across target identities.\n"
        history=tr["history"]
        if (RESULTS/rid/"failure.json").exists():
            entry+=f"\n[Earlier interrupted attempt](../../../results/{rid}/failure.json). Resource samples cover the latest process only.\n"
        if r["mode"]=="staged":
            observation=f"Regression objective from first logged {fmt(history[0]['loss'],6)} to {fmt(history[-1]['loss'],6)}. Weight error alone cannot establish functional preservation."
        else:
            observation=f"Small development panel NLL from {fmt(history[0]['dev_loss'])} to {fmt(history[-1]['dev_loss'])}. Inspect held-out comparisons before interpreting this trajectory."
        for pair in ev.get("examples",tr.get("examples",[]))[:3]:
            content="\n".join(f"**{k}**\n\n<pre>{html.escape(str(pair[k]))}</pre>\n" for k in ("prompt","output","reference") if k in pair)
            entry+="\n"+content
        if ev and ev.get("examples") and rid in ("01","02","03","04","15","18","52","60","68","69"):
            pair=ev["examples"][0]
            examples.append(f"### {rid} · {r['name']}\n\n<pre>"+html.escape(pair["prompt"]+" → "+pair["output"])+"</pre>")
        (folder/"experiment.md").write_text(entry,encoding="utf-8")
        (folder/"learnings.md").write_text(f"# {rid} · Observations\n\n{observation}\n\n[Evidence](experiment.md)\n",encoding="utf-8")
        notes.append(f"- [{rid} · {r['name']}]({rid}/experiment.md) — {observation}")
    contrasts=["|Comparison|Seeds|Δ NLL|95% paired story interval|Verdict|","|---|---|---:|---|---|"]
    for row in comparisons:
        contrasts.append(f"|{row['name']}|{row['seeds']}|{row['delta']:.5f}|[{row['low']:.5f}, {row['high']:.5f}]|{row['verdict']}|")
    inference="\n".join(contrasts) if comparisons else "Waiting for matched held-out scores."
    if preservation:
        inference+="\n\nFunctional preservation across known checkpoints — "+preservation["verdict"]+". See the [paired estimates](../results/analysis.json)."
    warning="\n\nNegative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.\n\n"
    body=headline(comparisons)+summary+costs(runs)+inference+warning
    body+=crossover.markdown(assignments)+"\n"
    if (RESULTS/"initialization.json").exists():
        body+=("**Reconstruction caveat** — A post hoc [initialization audit](../results/initialization.json) "
               "found shared starting draws between source A and the first code tables at both levels. "
               "A’s advantage cannot be attributed to model identity alone. See the "
               "[reconstruction review](reviews/04-reconstruction.md).\n\n")
    waiting=[rid for rid in ORDER if rid!="L" and rid not in {r["id"] for r in done}]
    upcoming=" → ".join(waiting) or "No mandatory runs remaining"
    queue=("## Remaining mandatory runs in order\n\n"+upcoming+
           "\n\n[Run definitions and forecasts](runs.md) · [Real-time local progress](http://127.0.0.1:8765/)"
           "\n\n## Individual results\n\n")
    (REPORTS/"progress.md").write_text("# Progress\n\n"+body+resource_ranges(runs)+queue+"\n".join(table)+"\n",encoding="utf-8")
    (REPORTS/"summary.md").write_text("# Findings\n\n"+body+"\n\n".join(examples)+"\n",encoding="utf-8")
    (exp/"experiments.md").write_text("# Experiments\n\n[Design and definitions](../plan.md) · [Registered objectives](../preregistration.md)\n\n"+summary+"\n".join(table)+"\n\n"+"\n".join(notes)+"\n",encoding="utf-8")
    (exp/"learnings.md").write_text("# Observations by experiment\n\n[Methods and rationale](../standardized-methods-review.md)\n\n"+"\n".join(notes)+"\n",encoding="utf-8")
    path=ROOT/"README.md"
    original=path.read_text(encoding="utf-8").split(MARK)[0].rstrip()
    panel="\n".join(table[:2]+[table[j+2] for j,r in enumerate(runs) if r["id"] in ("01","02","03","04","15","18","52","53","60","61","68","69")])
    imgs="\n\n".join(f"![{p['title']}](docs/{p['url']})" for p in plots)
    screen="\n\n![Explorer screenshot](docs/screenshot.png)" if (DOC/"screenshot.png").exists() else ""
    section=(MARK+"\n## Live study record\n\n"+body.replace("../results/","results/").replace("(reviews/","(reports/reviews/")+panel+
        "\n\n[All runs](reports/progress.md) · [Experiment notes](reports/experiments/experiments.md) · [Held-out analysis](results/analysis.json)\n\n"+imgs+
        "\n\n"+"\n\n".join(examples)+"\n\n## Visual guide\n\n![Study overview](docs/social.png)\n\n![Research poster](docs/poster.png)"+screen+"\n")
    path.write_text(original+"\n\n"+section,encoding="utf-8")


def report():
    from .paper import render
    runs=list(raw_rows())
    comparisons,interventions,preservation=analyze()
    assignments=crossover.analyze()
    save(RESULTS/"analysis.json",dict(comparisons=comparisons,interventions=interventions,preservation=preservation,
                                    assignments=assignments))
    plots=figures(runs)
    study=dict(updated=now(),runs=runs,order=ORDER,profiles=DESIGN["profiles"],comparisons=comparisons,
               preservation=preservation,interventions=interventions,figures=plots,
               initialization=read(RESULTS/"initialization.json"),assignments=assignments)
    save(DOC/"study.json",study)
    documentation(runs,comparisons,preservation,plots,assignments)
    render(study)
    return study
