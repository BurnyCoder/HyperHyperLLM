"""Short interpretations and detailed tables generated only from observed outcomes."""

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
                f"{effect} compared with one generator. The paired difference was "
                f"{delta:+.4f} (95% story interval {row['low']:+.4f} to {row['high']:+.4f}). "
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


def costs(runs):
    """Board energy combines measured stages. No assumption about local electricity price."""
    stages=[r[k] for r in runs for k in ("train","eval") if k in r]
    energy=[s["hardware"]["board_kwh"] for s in stages if "board_kwh" in s["hardware"]]
    if not energy:
        return ""
    return (f"Sampled GPU board energy was {sum(energy):.4f} kWh across {len(energy)} measured "
            f"stages out of {len(stages)}. This includes other GPU activity and excludes the rest "
            "of the computer. Power before a process restart may be missing.\n\n")
