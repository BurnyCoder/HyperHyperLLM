"""Short interpretations and detailed tables generated only from observed outcomes."""
from math import expm1, isclose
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


def _arm(rows, name, side):
    """Use one score and one training time per fit, in the registered seed order."""
    ids = [f"{pair[side]:02}" for pair in PAIRS[name]]
    fits = [rows[i] for i in ids]
    return dict(ids=ids, nll=mean(r["eval"]["nll"] for r in fits),
                accuracy=mean(r["eval"]["accuracy"] for r in fits),
                minutes=mean(r["train"]["seconds"] for r in fits) / 60,
                params=fits[0]["train"]["params"])


def baseline_summary(rows, comparisons):
    """Share one data-derived answer across the paper, guide, website and model card."""
    tests = {c["name"]: c for c in comparisons if c["seeds"] == [0, 1, 2]}
    arms = []
    signs = []
    for key, label, name, side in (
        ("two", "HyperHyperLLM · two generators", "Prompt", 0),
        ("one", "HyperLLM · one generator", "Prompt", 1),
        ("direct", "Direct Transformer", "Prompt vs direct", 1),
        ("matched", "Direct · matched start", "Prompt vs matched", 1),
    ):
        if name not in tests or any(not rows.get(f"{p[side]:02}", {}).get("eval") for p in PAIRS[name]):
            return {}
        arm = dict(key=key, label=label, **_arm(rows, name, side))
        if side:
            diffs = [rows[a]["eval"]["nll"] - rows[b]["eval"]["nll"]
                     for a, b in zip(arms[0]["ids"], arm["ids"], strict=True)]
            if not all(isclose(v, w, abs_tol=1e-10) for v, w in zip(diffs, tests[name]["values"], strict=True)):
                raise ValueError(f"{name} disagrees with the verified story scores")
            signs.extend(diffs)
        arms.append(arm)
    if min(signs) > 0:
        verdict = "At the registered learning rate, all three neural baselines beat HyperHyperLLM on every seed."
    elif max(signs) < 0:
        verdict = "At the registered learning rate, HyperHyperLLM beat all three neural baselines on every seed."
    else:
        verdict = "The comparison varied by baseline or training seed."
    result = dict(arms=arms, verdict=verdict, primary=tests["Prompt"],
                  ppl_change=expm1(tests["Prompt"]["delta"]))
    # Keep the one-sided learning-rate sweep out of the three-seed estimate.
    tuned = rows.get("14", {})
    if (min(signs) > 0 and tuned.get("eval") and tuned["lr"] > rows["01"]["lr"]
            and all(tuned["eval"]["nll"] < rows[a["ids"][0]]["eval"]["nll"] for a in arms)):
        result["reversal"] = (
            f"On the first seed, raising HyperHyperLLM’s peak learning rate from {rows['01']['lr']} "
            f"to {tuned['lr']} lowered its loss from {rows['01']['eval']['nll']:.4f} to "
            f"{tuned['eval']['nll']:.4f}. That beat all three baselines at their original settings. "
            "The baselines did not receive the same sweep, and these rates were compared on the "
            "test stories, so this is exploratory.")
    return result


def main_table(summary, base="results"):
    """Keep the main comparison short enough for the start of the README and Hub card."""
    if not summary:
        return ""
    arms = summary["arms"]
    best = min(a["nll"] for a in arms)
    most_correct = max(a["accuracy"] for a in arms)
    lines = ["|Prompt experiment|Loss ↓|Accuracy ↑|Parameters|Min/fit|Runs|", "|---|---:|---:|---:|---:|---|"]
    for arm in arms:
        links = " · ".join(f"[{i}]({base}/{i}/eval.json)" for i in arm["ids"])
        loss = f"{arm['nll']:.4f}"
        if arm["nll"] == best:
            loss = f"**{loss}**"
        accuracy = f"{arm['accuracy']:.2%}"
        if arm["accuracy"] == most_correct:
            accuracy = f"**{accuracy}**"
        lines.append(f"|{arm['label']}|{loss}|{accuracy}|{arm['params']:,}|{arm['minutes']:.2f}|{links}|")
    return "\n".join(lines)


def seed_table(rows, comparisons, base="results", include_main=True):
    """Show each arm once and give each of the three matched fits equal weight."""
    complete = {r["name"] for r in comparisons if r["seeds"] == [0, 1, 2]}
    lines = []
    for name in ("Prompt", "Prompt vs direct", "Prompt vs matched", "Static", "Token", "Dense"):
        if name not in complete or (not include_main and name.startswith("Prompt")):
            continue
        labels = {"Prompt vs direct": "Direct", "Prompt vs matched": "Direct · matched"}
        for side in ([1] if name in labels else [0, 1]):
            label = labels.get(name, name + (" · one generator" if side else " · two generators"))
            arm = _arm(rows, name, side)
            links = ", ".join(f"[{i}]({base}/{i}/eval.json)" for i in arm["ids"])
            lines.append(f"|{label}|{links}|{arm['nll']:.4f}|{arm['accuracy']:.2%}|{arm['params']:,}|{arm['minutes']:.2f}|")
    if not lines:
        return ""
    title = "Results across three training seeds" if include_main else "Alternative methods across three training seeds"
    return (f"### {title}\n\n"
            "Each row averages three fits with equal weight. Lower negative log likelihood (NLL) "
            "means the model assigned more probability to the actual next tokens. Accuracy counts "
            "correct top guesses. Parameter counts cover the weights updated by the optimizer. "
            "Training time is the mean per fit on this machine.\n\n"
            "|Model|Runs|Mean NLL ↓|Accuracy ↑|Optimized parameters|Training min|\n"
            "|---|---|---:|---:|---:|---:|\n" + "\n".join(lines) + "\n\n")


def comparison_label(row):
    """Translate the preregistered decision without changing the saved analysis.

    The registered rule reads the story bootstrap, which holds the three fits fixed.
    When the seed-level t-interval includes zero, the label says the direction is not
    established across training seeds.
    """
    if row["verdict"] == "contradicts lower NLL":
        # Registered names and their tuned counterparts ("Tuned prompt vs direct", ...).
        name = row["name"]
        comparator = ("matched direct" if name.endswith("vs matched") else
                      "direct" if name.endswith("vs direct") else "one generator")
        label = "Favors " + comparator
    elif row["verdict"] == "supports lower NLL":
        label = "Favors two generators"
    else:
        return row["verdict"].capitalize()
    seed = row.get("seed_interval")
    if seed and seed["low"] <= 0 <= seed["high"]:
        label += " across stories; seed interval includes 0"
    return label


def seed_interval(row):
    """Format the seed-level paired t-interval stored with each comparison."""
    seed = row.get("seed_interval")
    return f"[{seed['low']:+.4f}, {seed['high']:+.4f}]" if seed else "—"


def swap_range(interventions, kind):
    """Range of one swap endpoint over the registered seeds, read from the analysis record."""
    rows = [v for k, v in sorted(interventions.items()) if k.endswith(f"-{kind}.0")]
    if not rows or any("raised" not in r for r in rows):
        return None
    return dict(low=min(r["delta"] for r in rows), high=max(r["delta"] for r in rows),
                raised=[r["raised"] for r in rows], units=rows[0]["units"], fits=len(rows))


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
        label = "preliminary" if count < 3 else comparison_label(row).lower()
        if not label.startswith("favors"):
            label = "is " + label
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


ARM_NAMES = {"two": "two-generator", "one": "one-generator", "direct": "direct", "matched": "matched direct"}


def grid_status(cells):
    """'All 80 grid cells were scored; none failed.' once complete, else the running count."""
    failed = sum(c["status"] in ("failed", "no improvement") for c in cells)
    done = sum(c["status"] != "pending" for c in cells)
    if done < len(cells):
        return f"{done}/{len(cells)} grid cells are scored or failed."
    return f"All {len(cells)} grid cells were scored; " + (f"{failed} failed." if failed else "none failed.")


def _series(words):
    """'a', 'a and b', 'a, b and c'."""
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


def _rate(lr):
    """Print learning rates without float noise (0.002, 0.00025)."""
    return f"{lr:g}"


def swap_by_rate(swaps):
    """Prompt-swap effect of the two-generator prompt fits at each rate (exploratory, not registered)."""
    rows = {}
    for key, v in swaps.items():
        if key.endswith("-E11.0"):
            rows.setdefault(v["lr"], []).append(v)
    if not rows:
        return []
    lines = ["", "**Does prompt use depend on the learning rate?** Exploratory: the swap endpoint was scheduled "
             "for every two-generator prompt fit, but the amendment registered no prediction for it. Positive "
             "values mean loss rose when each story received another story’s opening.", "",
             "|Peak rate|Swap Δ NLL by seed|Swap pairs with higher loss, by seed|", "|---:|---|---|"]
    for lr, fits in sorted(rows.items()):
        fits = sorted(fits, key=lambda v: v["seed"])
        lines.append(f"|{_rate(lr)}|{', '.join(f'{v['delta']:+.4f}' for v in fits)}|"
                     f"{', '.join(f'{v['raised']}/{v['units']}' for v in fits)}|")
    return lines


FAMILY_NAMES = {"primary": "", "static": "Static · ", "dense": "Dense · "}


def extension_section(grown, tuned, base, amendment):
    """Markdown lines for the registered upward grid extension (runs 147-170)."""
    if not grown:
        return []
    added = {}
    for c in grown["cells"]:
        if c["lr"] not in tuned["grid"][c["family"]]:
            added.setdefault((c["family"], c["arm"]), set()).add(c["lr"])
    pending = sum(c["status"] == "pending" for c in grown["cells"])
    skipped = sorted((k for k, v in grown.get("needed", {}).items() if v is False), key=int)
    lines = ["", "#### Extending the grid upward", "",
             f"Six arms selected the largest rate in their grid. A [second registration]({amendment}), written "
             "before its runs, doubled their rate once, and a second time only for arms that then selected "
             "the new rate. The two-generator arms already had a rate above their optimum and got no new runs. "
             + (f"{pending} extension cells are still pending. " if pending else "")
             + (f"Runs {', '.join(skipped)} were not needed under the rung-2 rule." if skipped else ""), "",
             "|Arm|Added rates (dev NLL, mean)|Selected rate: grid → extended|Test NLL: grid → extended|",
             "|---|---|---|---|"]
    for fam in ("primary", "static", "dense"):
        for arm in ("two", "one", "direct", "matched"):
            if (fam, arm) not in added:
                continue
            pick, old = grown["selection"][fam].get(arm), tuned["selection"][fam][arm]
            means = (pick or {}).get("means", {})
            rates = ", ".join(f"{_rate(lr)} ({means[str(lr)] if str(lr) in means else means.get(lr, float('nan')):.4f})"
                              for lr in sorted(added[(fam, arm)]))
            new_arm = grown["arms"].get(fam, {}).get(arm)
            after = (f"{_rate(pick['lr'])}{' (grid edge)' if pick['edge'] else ''}" if pick else "pending")
            test = (f"{tuned['arms'][fam][arm]['test']:.4f} → **{new_arm['test']:.4f}**" if new_arm else "pending")
            name = ARM_LABELS_TEXT[arm] if fam == "primary" else FAMILY_NAMES[fam] + ARM_LABELS_TEXT[arm].lower()
            lines.append(f"|{name}|{rates}|{_rate(old['lr'])} → {after}|{test}|")
    if grown.get("contrasts"):
        lines += ["", "|Extended comparison|Rates|Δ NLL|95% story interval|95% seed interval (t, df=2)|Verdict|",
                  "|---|---|---:|---|---|---|"]
        for row in grown["contrasts"]:
            lines.append(f"|{row['name'].replace('Tuned', 'Extended')}|{_rate(row['lr'][0])} vs {_rate(row['lr'][1])}|"
                         f"{row['delta']:+.5f}|[{row['low']:+.5f}, {row['high']:+.5f}]|{seed_interval(row)}|"
                         f"{comparison_label(row)}|")
    hyp = grown.get("hypotheses") or {}
    if hyp:
        verdict = lambda h: "**holds**" if h["holds"] else "**falsified**"
        lines += ["", "**Predictions registered for the extension.** "
                  f"P1, all three verdicts still favor the comparator: {verdict(hyp['P1'])}. "
                  f"P2, no primary arm selects 0.064: {verdict(hyp['P2'])} "
                  f"({', '.join(f'{k} {_rate(v)}' for k, v in hyp['P2']['selected'].items())}). "
                  f"P3, both dense arms select at least 0.008: {verdict(hyp['P3'])} "
                  f"({', '.join(f'{k} {_rate(v)}' for k, v in hyp['P3']['selected'].items())}).",
                  "", f"[Review of the extension]({amendment.replace('amendment-tuning-extension.md', 'reviews/15-extension-review.md')}): "
                  "the rung-2 decisions, the near-tie that moved the direct model and every number traced."]
    return lines


ARM_LABELS_TEXT = {"two": "Two generators", "one": "One generator", "direct": "Direct Transformer",
                   "matched": "Direct · matched start"}


def tuning_section(tuned, base="results", amendment="reports/amendment-tuning.md", figure="docs/tuning.png"):
    """Markdown for the learning-rate tuning amendment, generated only from analysis.json."""
    if not tuned:
        return ""
    cells = tuned["cells"]
    done = sum(c["status"] != "pending" for c in cells)
    head = ("### Does the ranking survive equal learning-rate tuning?\n\n"
            f"The [registered amendment]({amendment}) gives every arm the same search: peak learning rates "
            f"{', '.join(_rate(x) for x in tuned['grid']['primary'])} on seeds 0–2. Each arm's rate was chosen "
            "by mean NLL on 512 development stories. The test stories were scored once, after the choice. "
            f"**{grid_status(cells)}**\n")
    main = tuned["arms"].get("primary", {})
    if {"two", "one", "direct", "matched"} - set(main):
        return head + "\nThe tuned comparison appears when every primary cell is scored.\n"
    lines = [head,
             "|Arm|Selected rate|Dev NLL (mean)|Test NLL tuned|Test NLL at 0.001|Runs|",
             "|---|---:|---:|---:|---:|---|"]
    for key in ("two", "one", "direct", "matched"):
        arm, pick = main[key], tuned["selection"]["primary"][key]
        edge = " (grid edge)" if pick["edge"] else ""
        links = ", ".join(f"[{i}]({base}/{i}/eval.json)" for i in arm["ids"])
        lines.append(f"|{arm['label']}|{_rate(arm['lr'])}{edge}|{pick['dev']:.4f}|**{arm['test']:.4f}**|"
                     f"{arm['registered_test']:.4f}|{links}|")
    lines += ["", "|Tuned comparison|Rates|Δ NLL|95% story interval|95% seed interval (t, df=2)|Verdict|",
              "|---|---|---:|---|---|---|"]
    for row in tuned["contrasts"]:
        lines.append(f"|{row['name']}|{_rate(row['lr'][0])} vs {_rate(row['lr'][1])}|{row['delta']:+.5f}|"
                     f"[{row['low']:+.5f}, {row['high']:+.5f}]|{seed_interval(row)}|{comparison_label(row)}|")
    edge = [ARM_NAMES[k] for k in ("two", "one", "direct", "matched") if tuned["selection"]["primary"][k]["edge"]]
    lines += ["", "Positive differences favor the comparator, as in the registered table. "
              "Selection used development stories only."
              + (f" The {_series(edge)} arm{'s' if len(edge) > 1 else ''} selected an edge of the grid. As "
                 "registered, no runs were added, so those arms might improve further at other rates."
                 if edge else ""), ""]
    hyp = tuned["hypotheses"]
    verdict = lambda h: "**holds**" if h["holds"] else "**falsified**"
    lines.append("**Prespecified predictions.** "
                 f"H1, every arm selects a rate above 0.001: {verdict(hyp['H1'])} "
                 f"({', '.join(f'{k} {_rate(v)}' for k, v in hyp['H1']['selected'].items())}). "
                 f"H2, the spread of arm test NLL shrinks: {verdict(hyp['H2'])} "
                 f"({hyp['H2']['registered']:.4f} at 0.001 → {hyp['H2']['tuned']:.4f} tuned). "
                 f"H3, tuned direct reaches ≤ {hyp['H3']['threshold']:.4f}, half-way to the dense one-generator "
                 f"mean {hyp['H3']['dense_one']:.4f}: {verdict(hyp['H3'])} (tuned direct "
                 f"{hyp['H3']['direct_tuned']:.4f}).")
    checks = "; ".join(f"run {c['id']} vs {c['reference']} " + ("identical test NLL" if c["difference"] == 0
                       else f"Δ {c['difference']:+.4f}")
                       + ("" if c["holds"] else " (outside ±0.005)") for c in tuned["checks"])
    agree = tuned.get("agreement")
    lines.append("")
    lines.append(f"**Checks.** Repeated configurations: {checks or 'pending'}. "
                 + (f"Development and test NLL rank the {agree['cells']} primary cells with Spearman "
                    f"ρ = {agree['spearman']:.3f}." if agree else ""))
    side = []
    for fam in ("static", "dense"):
        for key, arm in sorted(tuned["arms"].get(fam, {}).items(), reverse=True):
            pick = tuned["selection"][fam][key]
            side.append(f"|{fam.capitalize()} · {'two' if key == 'two' else 'one'} generator"
                        f"{'s' if key == 'two' else ''}|{_rate(arm['lr'])}{' (grid edge)' if pick['edge'] else ''}|"
                        f"{arm['test']:.4f}|{arm['registered_test']:.4f}|{arm['ids'][0]}|")
    if side:
        lines += ["", "Static and dense arms were tuned on seed 0 only and are descriptive.", "",
                  "|Arm (seed 0)|Selected rate|Test NLL tuned|Test NLL at 0.001|Run|", "|---|---:|---:|---:|---|", *side]
    lines += swap_by_rate(tuned.get("swaps", {}))
    lines += extension_section(tuned.get("extension"), tuned, base,
                               amendment.replace("amendment-tuning.md", "amendment-tuning-extension.md"))
    lines += ["", f"![Development loss against peak learning rate for every tuned arm]({figure})", ""]
    if tuned.get("extension"):
        lines += ["Circles mark selections in the registered grid. Squares mark selections that moved after the "
                  "extension, whose rates are shaded.", ""]
    if all(c["status"] != "pending" for c in cells):
        review = amendment.replace("amendment-tuning.md", "reviews/14-tuning-review.md")
        lines += [f"[Adversarial review of the tuning]({review}): registration timing, selection leakage, "
                  "grid edges, the run 98 retry and every number traced.", ""]
    return "\n".join(lines)

