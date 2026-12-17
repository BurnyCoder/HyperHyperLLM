"""Short interpretations and detailed tables generated only from observed outcomes."""
from statistics import mean

from .analysis import PAIRS

LABELS={
    "E01":"Add-one bigram", "E02":"Direct", "E03":"Static", "E04":"Untrained",
    "E05":"Recreated decoder", "E06":"Recreated hierarchy", "E07":"Untrained generator",
    "E08":"Static noise", "E09":"Prompt", "E10":"Untrained prompt model",
    "E11":"Swapped prompt", "E12":"Frozen at prompt", "E13":"Prompt noise",
    "E14":"Token, one generator", "E15":"Untrained token, one generator",
    "E16":"Token, two generators", "E17":"Untrained token, two generators",
    "E18":"Swapped prefix", "E19":"Token noise", "E21":"Dense, two generators",
    "E22":"Dense, one generator", "E23":"Swapped prompt", "scale":"Larger decoder",
}


def completion(trained, total, evaluated, num, planned, scale, train_s, eval_s, pending):
    """Count optional models separately from the mandatory endpoint denominator."""
    text = (f"**{trained}/{total} trained · {evaluated} models evaluated · "
            f"{num}/{planned} scheduled evaluations completed.** ")
    if scale:
        text += "We also evaluated one additional model at a larger scale. "
    if pending:
        lo, hi = (sum(p[i] for p in pending) for i in (0, 1))
        text += (f"Remaining training forecast {lo}–{hi} min ({lo/60:.2f}–{hi/60:.2f} h) "
                 "from the original estimates, excluding reviews, uploads and debugging. ")
    return (text + f"Recorded training {train_s/60:.2f} min and evaluation {eval_s/60:.2f} min. "
            "All runs used local hardware with no GPU rental fees.\n\n")


def seed_table(rows, comparisons, base="results"):
    """Show each arm once and give each of the three matched fits equal weight."""
    complete = {r["name"] for r in comparisons if r["seeds"] == [0, 1, 2]}
    lines = []
    for name in ("Prompt", "Prompt vs direct", "Prompt vs matched", "Static", "Token", "Dense"):
        if name not in complete:
            continue
        labels = {"Prompt vs direct": "Direct", "Prompt vs matched": "Direct · matched"}
        for side in ([1] if name in labels else [0, 1]):
            label = labels.get(name, name + (" · one generator" if side else " · two generators"))
            ids = [f"{pair[side]:02}" for pair in PAIRS[name]]
            fits = [rows[i] for i in ids]
            links = ", ".join(f"[{i}]({base}/{i}/eval.json)" for i in ids)
            nll = mean(r["eval"]["nll"] for r in fits)
            acc = mean(r["eval"]["accuracy"] for r in fits)
            minutes = mean(r["train"]["seconds"] for r in fits) / 60
            lines.append(f"|{label}|{links}|{nll:.4f}|{acc:.2%}|{fits[0]['train']['params']:,}|{minutes:.2f}|")
    if not lines:
        return ""
    return ("### Results across three training seeds\n\n"
            "Each row averages three fits with equal weight. Lower negative log likelihood (NLL) "
            "means the model assigned more probability to the actual next tokens. Accuracy counts "
            "correct top guesses. Parameter counts cover the weights updated by the optimizer. "
            "Training time is the mean per fit on this machine.\n\n"
            "|Model|Runs|Mean NLL ↓|Accuracy ↑|Optimized parameters|Training min|\n"
            "|---|---|---:|---:|---:|---:|\n" + "\n".join(lines) + "\n\n")


def headline(comparisons):
    """Keep the registered contrast first regardless of direction or significance."""
    for row in comparisons:
        if row["name"]!="Prompt":
            continue
        delta=row["delta"]
        effect=f"{abs(delta):.4f} nats per token "+("higher" if delta>0 else "lower")
        if delta==0:
            effect="equal"
        count=len(row["seeds"])
        label="is preliminary" if count<3 else {"inconclusive":"is inconclusive"}.get(row["verdict"],row["verdict"]+" with two generators")
        return (f"**Prompt conditioning** — Across {count} matched training "
                f"{'seed' if count==1 else 'seeds'}, the loss with two generators was "
                f"{effect} compared with one generator (95% paired story interval "
                f"{row['low']:+.4f} to {row['high']:+.4f}). "
                f"The result {label}. Lower loss means the model assigned more probability "
                "to the observed continuation on average. This does not measure story coherence.\n\n")
    return ""


def endpoint_table(endpoints):
    """Avoid hiding the three separate staged targets behind an aggregate score."""
    rows=["|ID|Condition|Original|Tokens|NLL ↓|PPL ↓|Accuracy ↑|Seconds|",
          "|---|---|---|---:|---:|---:|---:|---:|"]
    for label,metric in endpoints.items():
        if "nll" not in metric:
            continue
        group,_,index=label.removeprefix("early:").partition(".")
        condition=LABELS[group]
        if group in ("E08","E13","E19"):
            condition+=" on Network "+("2" if index=="0" else "3")
        if label.startswith("early:"):
            condition+=" at update 1,024"
        rows.append(f"|{label}|{condition}|{metric.get('original_id','—')}|{metric['tokens']:,}|"
                    f"{metric['nll']:.5f}|{metric['ppl']:.3f}|{metric['accuracy']:.2%}|{metric['seconds']:.2f}|")
    return "\n".join(rows)+"\n"


def resource_ranges(runs):
    """Distinguish peaks from stage means, and model footprint from device totals."""
    lines=["## Measured resources", "",
           "|Stage|Runs|Minutes|Mean GPU %|Tensor peak GiB|Device peak GiB|Mean CPU %|Process RAM peak GiB|",
           "|---|---:|---:|---:|---:|---:|---:|---:|"]
    for kind in ("train","eval"):
        stages=[r[kind] for r in runs if kind in r]
        if not stages:
            continue
        fields=[kind,str(len(stages)),f"{sum(s['seconds'] for s in stages)/60:.2f}"]
        for field in ("gpu_pct","vram_gib","device_gib","cpu_pct","ram_gib"):
            values=[s["hardware"][field] for s in stages if field in s["hardware"]]
            digits=1 if field.endswith("pct") else 3
            fields.append(f"{min(values):.{digits}f}–{max(values):.{digits}f}" if values else "—")
        lines.append("|"+"|".join(fields)+"|")
    lines.extend(["","Ranges span completed runs. GPU activity and device memory include other workloads. "
                  "CPU is system-wide. Tensor peaks include allocations tracked by PyTorch. "
                  "Recorded seconds omit environment startup, publication, review and discarded work. "
                  "For an interrupted stage, the hardware measurements can cover only the latest process.",""])
    return "\n".join(lines)+"\n"


def costs(runs):
    """Board energy combines measured stages. No assumption about local electricity price."""
    stages=[r[k] for r in runs for k in ("train","eval") if k in r]
    energy=[s["hardware"]["board_kwh"] for s in stages if "board_kwh" in s["hardware"]]
    if not energy:
        return ""
    return (f"Sampled GPU board energy was {sum(energy):.4f} kWh across {len(energy)} measured "
            f"stages out of {len(stages)}. This includes other GPU activity and excludes the rest "
            "of the computer. Power before a process restart may be missing.\n\n")
