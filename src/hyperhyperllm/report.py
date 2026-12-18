"""One regeneration path for the public UI, paper, narrative and status tables."""
import html
import json
from pathlib import Path
import numpy as np
from .study import ROOT, DESIGN, RUNS, ORDER, RESULTS, name, read, save, now, groups, registered, unresolved
from .analysis import ARM_LABELS, T975, analyze, extension, needed, tuning
from . import crossover, evidence_motion, readme
from .reporting import (baseline_summary, comparison_label, completion, headline,
                        endpoint_table, costs, load_audit, resource_ranges, seed_interval, seed_table,
                        tuning_section)

DOC=ROOT/"docs"
REPORTS=ROOT/"reports"
# Absolute link: the same summary text is rendered from several folders.
AMENDMENT="https://github.com/BurnyCoder/HyperHyperLLM-hyperhypernetwork-for-language-generation/blob/main/reports/amendment-tuning.md"


ARM_COLORS = {"two": "#6646A7", "one": "#00766F", "direct": "#A84112", "matched": "#10253A"}


# Explicit 12-color palette so registered seed-0 curves never wrap matplotlib's 10-color cycle.
SERIES_COLORS = (
    "#00766F", "#6646A7", "#A84112", "#10253A",
    "#2E7D32", "#C2185B", "#0277BD", "#EF6C00",
    "#6D4C41", "#546E7A", "#8E24AA", "#00838F",
)


def tuning_figure(plt, tuned):
    """Development NLL against log2 peak rate: faint points per seed, line for the seed mean.

    Cells above the axis limit are drawn at the edge with an upward marker so a poor rate
    cannot flatten the informative range. Inline legend explains both arms and selection glyphs.
    """
    from matplotlib.lines import Line2D
    from matplotlib.patches import Patch

    grown = tuned.get("extension") or {}
    source = grown or tuned  # the extension's cells include every registered grid cell
    fig, axes = plt.subplots(1, 3, figsize=(12, 4.15), gridspec_kw=dict(width_ratios=(2, 1, 1)))
    any_clipped = False
    any_extended = False
    any_moved = False
    for ax, fam in zip(axes, ("primary", "static", "dense"), strict=True):
        cells = [c for c in source["cells"] if c["family"] == fam and c["dev"] is not None]
        if not cells:
            ax.set_axis_off()
            continue
        values = [c["dev"] for c in cells]
        top = min(max(values), min(values) + 1.0) + .02
        for arm, color in ARM_COLORS.items():
            own = [c for c in cells if c["arm"] == arm]
            if not own:
                continue
            rates = sorted({c["lr"] for c in own})
            ax.scatter([c["lr"] for c in own], [min(c["dev"], top) for c in own], s=14, alpha=.35,
                       color=color, marker="o", linewidths=0)
            means = [np.mean([c["dev"] for c in own if c["lr"] == lr]) for lr in rates]
            ax.plot(rates, np.minimum(means, top), color=color, marker="o", ms=4, lw=1.6,
                    label=ARM_LABELS[arm])
            pick = (tuned["selection"].get(fam) or {}).get(arm)
            if pick and pick.get("lr"):
                ax.scatter([pick["lr"]], [pick["dev"]], s=150, facecolors="none", edgecolors=color, lw=1.8, zorder=4)
            moved = (grown.get("selection", {}).get(fam) or {}).get(arm)
            if moved and moved.get("lr") and pick and moved["lr"] != pick.get("lr"):
                any_moved = True
                ax.scatter([moved["lr"]], [moved["dev"]], s=150, marker="s", facecolors="none",
                           edgecolors=color, lw=1.8, zorder=4)
            clipped = [lr for lr, m in zip(rates, means, strict=True) if m > top]
            if clipped:
                any_clipped = True
                ax.scatter(clipped, [top] * len(clipped), marker="^", color=color, s=40, zorder=4)
        failed = [c for c in source["cells"] if c["family"] == fam and c["status"] in ("failed", "no improvement")]
        ax.set_xscale("log", base=2)
        rates = sorted({c["lr"] for c in source["cells"] if c["family"] == fam})
        top_rate = max(tuned["grid"][fam])
        if rates[-1] > top_rate:  # shade the registered extension beyond the original grid
            any_extended = True
            ax.axvspan(top_rate * 2 ** .5, rates[-1] * 2 ** .5, color="0.5", alpha=.08, lw=0)
        ax.set_xticks(rates, [f"{r:g}" for r in rates], rotation=35, fontsize=8)
        ax.minorticks_off()
        ax.set_ylim(min(values) - .03, top)
        ax.grid(alpha=.2)
        ax.set_title({"primary": "Primary arms · seeds 0–2", "static": "Static · seed 0",
                      "dense": "Dense · seed 0"}[fam] + (f" · {len(failed)} failed" if failed else ""), fontsize=10)
        ax.set_xlabel("Peak learning rate (log scale)")
    axes[0].set_ylabel("Development NLL (nats per token)")
    handles, labels = axes[0].get_legend_handles_labels()
    # Add self-contained glyph legend entries so circle/square/clip/shading are readable standalone.
    handles.append(Line2D([0], [0], marker="o", linestyle="none", ms=9, mfc="none", mec="#475D70", mew=1.6))
    labels.append("Registered grid selection")
    if any_moved:
        handles.append(Line2D([0], [0], marker="s", linestyle="none", ms=9, mfc="none", mec="#475D70", mew=1.6))
        labels.append("Extended grid selection")
    if any_clipped:
        handles.append(Line2D([0], [0], marker="^", linestyle="none", ms=6, color="#475D70"))
        labels.append("Mean clipped above y-cap")
    if any_extended:
        handles.append(Patch(facecolor="0.5", alpha=.15, edgecolor="none"))
        labels.append("Extension rates")
    fig.legend(handles, labels, loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=4, frameon=False, fontsize=8.5)
    fig.tight_layout()
    fig.savefig(DOC / "tuning.png", dpi=135, bbox_inches="tight")
    plt.close(fig)


def figures(runs, comparisons, tuned=None):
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
    depth = [r for r in comparisons if r["name"] in ("Prompt", "Static", "Token", "Dense")]
    if depth and all(r["seeds"] == [0, 1, 2] for r in depth):
        # Plot seed variation separately from the story interval around the average.
        fig, ax = plt.subplots(figsize=(9, 3.8))
        y = np.arange(len(depth))
        ax.axvline(0, color="#475d70", lw=1.2)
        ax.grid(axis="x", alpha=.2)
        for seed, color in enumerate(("#00766f", "#6842a5", "#b5430a")):
            ax.scatter([r["values"][seed] for r in depth], y + .14 * (seed - 2),
                       label=f"Seed {seed}", color=color, s=36, zorder=3)
        ax.hlines(y + .19, [r["low"] for r in depth], [r["high"] for r in depth],
                  lw=2.5, color="#10253a")
        ax.scatter([r["delta"] for r in depth], y + .19, color="#10253a", marker="D",
                   label="Mean and 95% paired story interval", zorder=3)
        # The seed-level t-interval (df=2) also covers training variation, so it is much wider.
        seeds = [r for r in depth if r.get("seed_interval")]
        ax.hlines([y[depth.index(r)] + .31 for r in seeds], [r["seed_interval"]["low"] for r in seeds],
                  [r["seed_interval"]["high"] for r in seeds], lw=1.4, color="#475d70",
                  linestyles="dashed", label="95% seed interval (t, df = 2)")
        ax.set_yticks(y, [r["name"] for r in depth])
        ax.set_ylim(len(depth) - .55, -.65)
        ax.set_xlabel("Loss with two generators minus loss with one (nats per token)")
        ax.legend(loc="lower center", bbox_to_anchor=(.5, 1), frameon=False, ncol=5, fontsize=8.5)
        finish(fig, "seed-effects.png", "Loss difference by seed · positive values favor one generator")
    if tuned and any(c["status"] == "complete" for c in tuned["cells"] if c["lr"] != .001):
        tuning_figure(plt, tuned)
        charts.append(dict(url="tuning.png", title="Development loss by peak learning rate · selected rate circled"))
    for stage,path in ((False,"training.png"),(True,"reconstruction.png")):
        # Exclude tuning repeat-check duplicates (e.g., run 146) by requiring registered(r).
        selected=[r for r in trained if (r["mode"]=="staged")==stage and
                  (r["id"] in ("15","16","17","18") if stage
                   else registered(r) and r["seed"]==0 and r["lr"]==.001)]
        if not selected:
            continue
        fig,ax=plt.subplots(figsize=(9,4))
        for idx,r in enumerate(selected):
            h=r["train"]["history"]
            key="loss" if stage else "dev_loss"
            pts=[(x["step"],x[key]) for x in h if key in x]
            if pts:
                ax.plot(*zip(*pts),label=r["id"]+" "+r["name"],
                        color=SERIES_COLORS[idx % len(SERIES_COLORS)],
                        marker="." if not stage else None)
        if stage:
            ax.set_yscale("log")
        ax.set(xlabel="Optimizer update",ylabel="Normalized MSE" if stage else "Development NLL (32 stories)")
        ax.grid(alpha=.2)
        ax.legend(fontsize=7,ncol=2)
        finish(fig,path,"Reconstruction error" if stage else "Development loss on the same small panel")
    complete=[r for r in runs if "eval" in r and registered(r) and r["seed"]==0 and r["lr"]==.001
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
    selected = any(r.get("large") and (RESULTS/rid/"train.json").exists() for rid,r in RUNS.items())
    for rid,r in RUNS.items():
        status = "not selected" if selected and r.get("large") else "planned"
        row={**r,"name":name(r),"status":status}
        for k,status in (("train","trained"),("eval","evaluated")):
            value=read(RESULTS/rid/(k+".json"))
            if value:
                row[k]=value
                row["status"]=status
        if unresolved(RESULTS/rid):
            row["status"]="failed"
        elif r.get("extension")==2 and row["status"]=="planned" and needed(rid) is False:
            row["status"]="not needed"  # reports/amendment-tuning-extension.md rung-2 rule
        yield row


def seed_details(rows, comparisons):
    """Keep variability between fitted models separate from variation over test stories."""
    lines = ["## Seed sensitivity", "",
             "Signed NLL differences in nats per token. SD is the sample standard deviation "
             "of the three differences. Only the prompt depth comparison is confirmatory.", "",
             "|Comparison|Seed 0|Seed 1|Seed 2|SD|Range|", "|---|---:|---:|---:|---:|---:|"]
    for r in comparisons:
        values = "|".join(f"{n:+.5f}" for n in r["values"])
        lines.append(f"|{r['name']}|{values}|{r['sd']:.5f}|{r['minimum']:+.5f} to {r['maximum']:+.5f}|")
    lines.extend(["", "![Individual fits and paired story intervals](../docs/seed-effects.png)", "",
                  "### Reconstruction repeats", "",
                  "Read each column down for the same original. The last column gives the geometric "
                  "mean perplexity change relative to the three direct models. The registered "
                  "preservation test evaluates each target separately in run 18.", "",
                  "|Fits|Stage|A NLL|B NLL|C NLL|Mean PPL change|", "|---|---|---:|---:|---:|---:|"])
    direct = [rows[i]["eval"]["nll"] for i in ("02","06","10")]
    for ids, stage in [(("02","06","10"), "Original"), (("15","16","17"), "Inner · shared start"),
                       (("46","47","48"), "Inner · distinct starts"), (("18",), "Outer · original"),
                       (("49",), "Outer · new inner fits"), (("50",), "Outer · seed 1"), (("51",), "Outer · seed 2")]:
        if len(ids) == 1:
            ep = rows[ids[0]]["eval"]["endpoints"]
            values = [ep[f"E06.{j}"]["nll"] for j in range(3)]
        else:
            values = [rows[i]["eval"]["nll"] for i in ids]
        links = ", ".join(f"[{i}](../results/{i}/eval.json)" for i in ids)
        change = np.expm1(np.mean(np.subtract(values, direct)))
        lines.append(f"|{links}|{stage}|" + "|".join(f"{v:.5f}" for v in values) + f"|{change:+.2%}|")
    lines.extend(["", "### Token conditioning swaps", "",
                  "Each story uses its partner’s prefix in the generator. Decoder input stays unchanged. "
                  "Both accuracies use only positions valid for both stories. Loss is summed within each pair.", "",
                  "|Run|Common targets|Original accuracy|Swapped accuracy|Pairs with higher loss|",
                  "|---|---:|---:|---:|---:|"])
    for rid in ("60","62","64"):
        with np.load(RESULTS/rid/"E18.0.npz") as scores:
            n = scores["count"].sum()
            delta = (scores["loss"] - scores["reference_loss"]).reshape(-1, 2).sum(axis=1)
            lines.append(f"|[{rid}](../results/{rid}/E18.0.npz)|{n:,}|{scores['reference_correct'].sum()/n:.2%}|"
                         f"{scores['correct'].sum()/n:.2%}|{(delta>0).sum():,} / {len(delta):,}|")
    return "\n".join(lines)+"\n\n"


def documentation(runs,comparisons,preservation,plots,assignments,interventions,tuned=None,audit=None):
    """All experiment numbers originate in public JSON or design.json."""
    train=[r for r in runs if "train" in r]
    done=[r for r in runs if "eval" in r]
    # The registered counts exclude the learning-rate tuning amendment, reported separately.
    chosen=[r for r in runs if (not r.get("large") or "train" in r) and registered(r)]
    num=sum(len(r.get("eval",{}).get("endpoints",{})) for r in chosen if not r.get("large"))
    planned=sum(len(groups(r)) for r in chosen if not r.get("large"))
    t=sum(r["train"]["seconds"] for r in train)
    e=sum(r["eval"]["seconds"] for r in done)
    pending=[DESIGN["profiles"][r["profile"]] for r in chosen if "train" not in r]
    train=[r for r in train if registered(r)]
    done=[r for r in done if registered(r)]
    t=sum(r["train"]["seconds"] for r in train)
    e=sum(r["eval"]["seconds"] for r in done)
    summary=completion(len(train),len(chosen),len(done),num,planned,
                       any(r.get("large") for r in done),t,e,pending)
    extra=[r for r in runs if not registered(r) and not r.get("extension")]
    if extra:
        fits=[r for r in extra if "train" in r]
        scored=[r for r in extra if "eval" in r]
        failed=[r for r in extra if r["status"]=="failed"]
        summary+=(f"**[Learning-rate tuning amendment]({AMENDMENT}): {len(fits)}/{len(extra)} trained · "
                  f"{len(scored)} evaluated · {len(failed)} failed.** Recorded training "
                  f"{sum(r['train']['seconds'] for r in fits)/60:.2f} min and evaluation "
                  f"{sum(r['eval']['seconds'] for r in scored)/60:.2f} min.\n\n")
    grown=[r for r in runs if r.get("extension")]
    if any("train" in r for r in grown):
        fits=[r for r in grown if "train" in r]
        skipped=[r for r in grown if r["status"]=="not needed"]
        summary+=(f"**[Grid extension]({AMENDMENT.replace('amendment-tuning.md','amendment-tuning-extension.md')}): "
                  f"{len(fits)}/{len(grown)} trained · {len(skipped)} not needed under the rung-2 rule · "
                  f"{sum(r['status']=='failed' for r in grown)} failed.** Recorded training "
                  f"{sum(r['train']['seconds'] for r in fits)/60:.2f} min.\n\n")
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
        # Link the document that registered this run (keyed on the fields each amendment introduced).
        protocol=("amendment-tuning-extension.md" if RUNS[rid].get("extension") else
                  "amendment-tuning.md" if RUNS[rid].get("tuning") else
                  "amendment-initialization.md" if {"code_seed","code_roll"} & RUNS[rid].keys() else
                  "preregistration.md")
        entry=(f"# {rid} · {r['name']}\n\n[Protocol](../../{protocol}) · "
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
        shown=ev.get("examples",tr.get("examples",[]))
        targets=sorted({x.get("target_index",0) for x in shown})
        if len(targets)>1:
            # Multi-target staged runs: say which target the first three examples belong to.
            entry+=(f"\nThe examples below are the first three of {len(shown)} recorded, from target index "
                    f"{', '.join(map(str,sorted({x.get('target_index',0) for x in shown[:3]})))} "
                    f"(targets {', '.join(map(str,targets))} are in [eval.json](../../../results/{rid}/eval.json)).\n")
        for pair in shown[:3]:
            content="\n".join(f"**{k}**\n\n<pre>{html.escape(str(pair[k]))}</pre>\n" for k in ("prompt","output","reference") if k in pair)
            entry+="\n"+content
        if ev and ev.get("examples") and rid in ("01","02","03","04","15","18","52","60","68","69"):
            pair=ev["examples"][0]
            examples.append(f"### {rid} · {r['name']}\n\n<pre>"+html.escape(pair["prompt"]+" → "+pair["output"])+"</pre>")
        (folder/"experiment.md").write_text(entry,encoding="utf-8")
        (folder/"learnings.md").write_text(f"# {rid} · Observations\n\n{observation}\n\n[Evidence](experiment.md)\n",encoding="utf-8")
        notes.append(f"- [{rid} · {r['name']}]({rid}/experiment.md) — {observation}")
    contrasts=["|Comparison|Seeds|Δ NLL|95% paired story interval|95% seed interval (t, df=2)|Verdict|","|---|---|---:|---|---|---|"]
    for row in comparisons:
        contrasts.append(f"|{row['name']}|{row['seeds']}|{row['delta']:+.5f}|[{row['low']:+.5f}, {row['high']:+.5f}]|{seed_interval(row)}|{comparison_label(row)}|")
    inference="\n".join(contrasts) if comparisons else "Waiting for matched held-out scores."
    if preservation:
        inference+="\n\nFunctional preservation across known checkpoints — "+preservation["verdict"]+". See the [paired estimates](../results/analysis.json)."
    warning="\n\nNegative differences favor the first model. Intervals describe variation across stories conditional on the trained checkpoints. Single-seed results are preliminary. Accuracy is a fraction. GPU and CPU are sampled means. Memory is the measured peak, with VRAM from the PyTorch allocator.\n\n"
    by_id={r["id"]:r for r in runs}
    result = baseline_summary(by_id, comparisons, tuned)
    def lead(prefix=""):
        if not result:
            return ""
        text = ("**Main prompt test. " + result["verdict"] + "** The comparison includes "
                "one generator, a direct Transformer and a direct Transformer with matched starting weights. "
                f"[Protocol]({prefix}preregistration.md)\n\n")
        if result.get("reversal"):
            text += result["reversal"] + f" [Learning-rate comparison]({prefix}reviews/10-sensitivity.md)\n\n"
        return text

    body=lead()+headline(comparisons)+summary+costs(runs)+seed_table(by_id, comparisons, "../results")+inference+warning
    body+=tuning_section(tuned or {}, "../results", "amendment-tuning.md", "../docs/tuning.png")+("\n\n" if tuned else "")
    if len(done)==len(chosen) and len(comparisons)==7 and all(r["seeds"]==[0,1,2] for r in comparisons):
        body+="[Final review and limitations](reviews/11-final.md) · [Independent scientific audit](reviews/16-independent-audit.md)\n\n"
        body+=seed_details(by_id, comparisons)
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
    (exp/"experiments.md").write_text("# Experiments\n\n[Design and definitions](../plan.md) · [Registered objectives](../preregistration.md)\n\n"+lead("../")+summary+"\n".join(table)+"\n\n"+"\n".join(notes)+"\n",encoding="utf-8")
    # Hand-written lessons (lessons.md) lead; generated per-run observations follow.
    lessons=(exp/"lessons.md").read_text(encoding="utf-8").strip()+"\n\n" if (exp/"lessons.md").exists() else ""
    (exp/"learnings.md").write_text("# Observations by experiment\n\n[Methods and rationale](../standardized-methods-review.md)\n\n"+lessons+"## Per-run observations\n\n"+"\n".join(notes)+"\n",encoding="utf-8")
    panel="\n".join(table[:2]+[table[j+2] for j,r in enumerate(runs)
        if r["id"] in ("01","02","03","04","15","18","52","53","60","61","68","69")
        or (r.get("large") and "train" in r)])
    contrast=("\n".join(contrasts) if comparisons else "Waiting for matched held-out scores.")
    contrast+="\n\nEach difference subtracts the named baseline’s loss from the two-generator loss. "
    contrast+="Positive values favor the baseline. Unless a direct model is named, the baseline has one generator. "
    contrast+="The story intervals measure uncertainty across stories conditional on the fitted models. "
    contrast+="The seed interval is a paired t-interval over the three per-seed differences, "
    contrast+=f"mean ± {T975[2]:.3f}·SD/√3, so it includes variation from training [(NIST t-table)](https://www.itl.nist.gov/div898/handbook/eda/section3/eda3672.htm). "
    contrast+="The registered verdict uses the story interval only."
    page=readme.render(by_id, comparisons, assignments, preservation,
                       plots,summary+costs(runs),contrast,panel,interventions,tuned,audit)
    (ROOT/"README.md").write_text(page,encoding="utf-8")


def report():
    from .paper import render
    runs=list(raw_rows())
    comparisons,interventions,preservation=analyze()
    assignments=crossover.analyze()
    tuned=tuning()
    grown=extension()
    audit=load_audit(RESULTS)
    save(RESULTS/"analysis.json",dict(comparisons=comparisons,interventions=interventions,preservation=preservation,
                                    assignments=assignments,tuning=tuned,tuning_extension=grown))
    if tuned and grown:
        # Rendering reads the extension next to the grid it extends; analysis.json keeps them apart.
        tuned = dict(tuned, extension=dict(grown, contrasts=[dict(c, label=comparison_label(c))
                                                             for c in grown["contrasts"]]))
    plots=figures(runs, comparisons, tuned)
    display = [dict(c, label=comparison_label(c)) for c in comparisons]
    if tuned:
        tuned = dict(tuned, contrasts=[dict(c, label=comparison_label(c)) for c in tuned["contrasts"]])
    study=dict(updated=now(),runs=runs,order=ORDER,profiles=DESIGN["profiles"],comparisons=display,
               preservation=preservation,interventions=interventions,figures=plots,
               initialization=read(RESULTS/"initialization.json"),assignments=assignments,tuning=tuned,
               audit=audit)
    study["baseline"]=baseline_summary({r["id"]:r for r in runs}, comparisons, tuned)
    study["motion"]=evidence_motion.render(study,DOC)
    save(DOC/"study.json",study)
    documentation(runs,comparisons,preservation,plots,assignments,interventions,tuned,audit)
    render(study)
    return study
