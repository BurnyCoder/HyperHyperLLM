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


def baseline_summary(rows, comparisons, tuned=None):
    """Share one data-derived answer across the paper, guide, website and model card.

    Local explanation: computes three-seed arm means and verifies them against
    paired story contrasts. When equal development-set tuning is complete, updates
    the exploratory seed-0 reversal caveat so stale pre-tuning wording never leaks.
    """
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
    sweep = rows.get("14", {})
    tuned_rows = (tuned or {}).get("contrasts", [])
    tuned_done = len(tuned_rows) == 3 and all(c["verdict"] == "contradicts lower NLL" for c in tuned_rows)
    if (min(signs) > 0 and sweep.get("eval") and sweep["lr"] > rows["01"]["lr"]
            and all(sweep["eval"]["nll"] < rows[a["ids"][0]]["eval"]["nll"] for a in arms)):
        if tuned_done:
            result["reversal"] = (
                f"On the first seed, raising only HyperHyperLLM’s peak learning rate from {rows['01']['lr']} "
                f"to {sweep['lr']} lowered its loss from {rows['01']['eval']['nll']:.4f} to "
                f"{sweep['eval']['nll']:.4f}, beating the baselines at their original 0.001 settings "
                "(exploratory, scored on test). When the four primary arms later received equal development-set "
                "learning-rate tuning, all three baselines again beat HyperHyperLLM.")
        else:
            result["reversal"] = (
                f"On the first seed, raising HyperHyperLLM’s peak learning rate from {rows['01']['lr']} "
                f"to {sweep['lr']} lowered its loss from {rows['01']['eval']['nll']:.4f} to "
                f"{sweep['eval']['nll']:.4f}. That beat all three baselines at their original settings. "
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
    # Endpoints without a loss (the E20 latency traces) are named so the note does not hide them.
    other=[label for label,metric in endpoints.items() if "nll" not in metric]
    if other:
        rows.append(f"\nAlso recorded without a loss (latency traces): {', '.join(other)}.")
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


def _count_word(n):
    """Spell small counts at the start of a sentence ('Six arms ...')."""
    words = ("No", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine", "Ten")
    return words[n] if n < len(words) else str(n)


def swap_by_rate(swaps):
    """Prompt-swap effect of two-generator prompt fits (chunked E11.0 and dense E23.0) by rate.

    Local explanation: previously filtered only `-E11.0`, hiding dense prompt-swap growth
    (`-E23.0`). Renders both chunked (seeds 0-2) and dense (seed 0) tables when present.
    """
    chunked, dense = {}, {}
    for key, v in swaps.items():
        if key.endswith("-E11.0"):
            chunked.setdefault(v["lr"], []).append(v)
        elif key.endswith("-E23.0"):
            dense.setdefault(v["lr"], []).append(v)
    if not chunked and not dense:
        return []
    lines = ["", "**Does prompt use depend on the learning rate?** Exploratory: the swap endpoint was scheduled "
             "for every two-generator prompt fit, but the amendment registered no prediction for it. Positive "
             "values mean loss rose when each story received another story’s opening."]
    if chunked:
        lines += ["", "|Chunked 2-gen peak rate|Swap Δ NLL by seed (E11.0)|Swap pairs with higher loss, by seed|",
                  "|---:|---|---|"]
        for lr, fits in sorted(chunked.items()):
            fits = sorted(fits, key=lambda v: v["seed"])
            lines.append(f"|{_rate(lr)}|{', '.join(f'{v['delta']:+.4f}' for v in fits)}|"
                         f"{', '.join(f'{v['raised']}/{v['units']}' for v in fits)}|")
    if dense:
        lines += ["", "|Dense 2-gen peak rate (seed 0)|Swap Δ NLL (E23.0)|Swap pairs with higher loss|",
                  "|---:|---:|---:|"]
        for lr, fits in sorted(dense.items()):
            fit = sorted(fits, key=lambda v: v["seed"])[0]
            lines.append(f"|{_rate(lr)}|{fit['delta']:+.4f}|{fit['raised']}/{fit['units']}|")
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
    top = sum(pick["lr"] == max(tuned["grid"][fam]) for fam, arms in tuned["selection"].items()
              for pick in arms.values() if pick)
    lines = ["", "#### Extending the grid upward", "",
             f"{_count_word(top)} arms selected the largest rate in their grid. A [second registration]({amendment}), written "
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
            f"The [registered amendment]({amendment}) gives the four primary arms the same search: peak learning rates "
            f"{', '.join(_rate(x) for x in tuned['grid']['primary'])} on seeds 0–2 (static and dense arms on seed 0; "
            "token-conditioned arms were not tuned). Each arm's rate was chosen "
            "by mean NLL on 512 development stories. Test NLL was computed for every cell for transparency, as "
            "registered, but never entered the selection. "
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
                 f"H1, each primary arm selects a rate above 0.001: {verdict(hyp['H1'])} "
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
                 + (f"Development and test NLL rank the {agree['cells']} primary cells with "
                    f"[Spearman ρ](https://docs.scipy.org/doc/scipy/reference/generated/scipy.stats.spearmanr.html) = {agree['spearman']:.3f}." if agree else ""))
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


def example_diagnostics(ev):
    """Average repeated-trigram and train-8gram fractions across recorded greedy examples."""
    exs = ev.get("examples") or []
    rep = mean(x["repeated_trigram_fraction"] for x in exs if "repeated_trigram_fraction" in x) if exs else 0.0
    ov = mean(x["train_8gram_fraction"] for x in exs if "train_8gram_fraction" in x) if exs else 0.0
    return ev.get("eos_rate", 0.0), rep, ov


def _latency_endpoint(ev):
    """The preregistered latency record (E24 for staged runs, E20 otherwise), or None."""
    eps = ev.get("endpoints", {})
    m = eps.get("E24.0") or eps.get("E20.0")
    return m if m and "median" in m else None


def latency_note(rows):
    """How the latency endpoints were timed, read from the recorded traces (evaluate._latency)."""
    m = _latency_endpoint(rows["01"]["eval"])
    reps = len(m["traces"])
    steps = round(m["tokens_per_second"] * m["median"][1])
    counts = sorted({len(rows[r]["eval"].get("examples") or []) for r in ("01", "02", "04")})
    staged = len(rows["18"]["eval"].get("examples") or []) if rows.get("18", {}).get("eval") else None
    return (f"Preregistered latency endpoints (`E20`/`E24`) time {reps} batch-1 repetitions of {steps} forced "
            "next-token steps without [KV caching](https://huggingface.co/docs/transformers/en/cache_explanation) (so static and direct models also recompute the prefix at each "
            f"step). Text diagnostics summarize the {counts[0]} greedy development samples of each model in the table"
            + (f" ({staged} across 3 targets for run 18)." if staged else "."))


def latency_and_generation_summary(rows, audit=None):
    """Data-derived summary of preregistered latency (E20/E24) and generation diagnostics.

    Local explanation: surfaces metrics already recorded in `eval.json` (materialization
    and uncached decode latency from `median` seconds, EOS termination rate, repeated
    trigram fraction, and training 8-gram overlap) alongside KV-cached latency measurements
    from `audit` if available.
    """
    panel = ("01", "04", "02", "03", "15", "18", "52", "60", "68", "69")
    lat_rows = []
    for rid in panel:
        ev = rows.get(rid, {}).get("eval")
        m = _latency_endpoint(ev) if ev else None
        if not m:
            continue
        eos_r, rep_3, tr_8 = example_diagnostics(ev)
        lat_rows.append(
            f"|{rid} · {rows[rid]['name']}|{m['median'][0] * 1000.0:.2f}|"
            f"{m['median'][1] * 1000.0:.1f}|{m['tokens_per_second']:.1f}|"
            f"{eos_r:.0%}|{rep_3:.1%}|{tr_8:.1%}|"
        )
    if not lat_rows:
        return ""
    lines = ["### Latency and generation diagnostics (seed 0)", "", latency_note(rows), "",
             "|Run|Materialize ms|Uncached 96-tok ms|Uncached tok/s|EOS rate|Repeated 3-gram|Train 8-gram|",
             "|---|---:|---:|---:|---:|---:|---:|", *lat_rows]
    if kv := kv_sentence(audit):
        lines += ["", kv]
    return "\n".join(lines) + "\n"


def kv_sentence(audit):
    """KV-cached latency (audit V5c). Agreement with uncached decoding is numerical, not bitwise."""
    kv = (audit or {}).get("v5_confounders", {}).get("v5c_kv_cache_latency")
    if not kv:
        return ""
    d_kv, p_kv, t_un = kv["direct_02_kv_cached"], kv["prompt_01_kv_cached"], kv["token_60_uncached"]
    return (f"With a [KV cache](https://huggingface.co/docs/transformers/en/cache_explanation) whose logits match uncached decoding to `{kv['kv_vs_uncached_fp32_cpu_max_logit_diff']:.1e}` "
            f"(FP32, CPU; `{kv['kv_vs_uncached_bf16_max_logit_diff']:.1e}` in BF16), batch-1 total latency is "
            f"**{d_kv['total_median_ms']:.1f} ms** ({d_kv['tokens_per_second_total']:.0f} tok/s) for direct (`02`) and "
            f"**{p_kv['total_median_ms']:.1f} ms** ({p_kv['tokens_per_second_total']:.0f} tok/s) for prompt "
            f"two-generator (`01`), versus **{t_un['total_median_ms']:.1f} ms** ({t_un['tokens_per_second_total']:.0f} "
            "tok/s) for per-token (`60`), which cannot reuse KV states.")


ABLATIONS = (
    ("15", "Stage 2 · baseline (norm. MSE, w=64, c=32, A)"),
    ("19", "Stage 2 · plain MSE (A)"),
    ("24", "Stage 2 · norm. MSE + cosine (A)"),
    ("29", "Stage 2 · width=128 (A)"),
    ("34", "Stage 2 · chunk=64 (2:1 compression, A)"),
    ("18", "Stage 3 · baseline 3-target (norm. MSE, w=64, c=32)"),
    ("23", "Stage 3 · plain MSE (3 targets)"),
    ("28", "Stage 3 · norm. MSE + cosine (3 targets)"),
    ("33", "Stage 3 · width=128 (3 targets)"),
    ("38", "Stage 3 · chunk=64 (2:1 compression, 3 targets)"),
    ("39", "Stage 3 · single target A only"),
    ("40", "Stage 3 · single target B only"),
    ("41", "Stage 3 · single target C only"),
    ("45", "Stage 3 · early checkpoint step 1,024"),
)


def ablation_note(rows, audit=None, preservation=None):
    """Single-seed reading of the staged ablations; the projection share is a hypothesis, not a cause.

    The share counts the shared `first`/`second` projection parameters (two 64×32 matrices, model.py)
    against all optimized parameters of the inner generator (run 15). Under the per-tensor variance
    normalization each optimized parameter's error carries equal weight, so this is their loss share.
    """
    from .model import CODE
    chunk = [rows[r]["eval"]["nll"] for r in ("34", "35", "36", "37", "38") if rows.get(r, {}).get("eval")]
    share = 2 * 64 * CODE / rows["15"]["train"]["params"]
    text = (f"At the registered `0.001` learning rate (one seed each), 2:1 chunk compression (`chunk=64`, runs `34–38`) "
            f"collapsed language predictions (`NLL {min(chunk):.2f}` to `{max(chunk):.2f}`), while plain MSE (`23`) and "
            f"wider hidden width (`33`, `w=128`) beat variance-normalized MSE (`18`) at Stage 3. One candidate "
            f"explanation, not tested in isolation, is that variance normalization gives the shared `first`/`second` "
            f"projections only {share:.1%} of the loss weight although they multiply every chunk.")
    bal = (audit or {}).get("v4_staged_lr", {}).get("s3_18_lr001_balanced")
    if bal:
        moves = ", ".join(f"{t['original_id']} `{t['rel_ppl_change']['delta']:+.1%}`" for t in bal["targets"])
        reg = [(t["original_id"], preservation[t["original_id"]]["delta"]) for t in bal["targets"]
               if t["original_id"] in (preservation or {})]
        better = sum(t["rel_ppl_change"]["delta"] < dict(reg)[t["original_id"]] for t in bal["targets"]) if reg else None
        text += (f" Rebalancing the loss per tensor at `0.001` (audit V4, one fit) gave final perplexity changes of "
                 f"{moves}" + (f", against " + ", ".join(f"{i} `{d:+.1%}`" for i, d in reg) + " for registered run `18`: "
                 f"lower for {better} of {len(reg)} targets" if reg else "") + ".")
    return text


def staged_ablation_summary(rows, audit=None, preservation=None):
    """Concise table of registered staged reconstruction ablations (runs 19-45)."""
    body = [f"|[{rid}](results/{rid}/eval.json)|{desc}|{rows[rid]['eval']['nll']:.4f}|{rows[rid]['eval']['ppl']:.2f}|"
            f"{rows[rid]['eval']['accuracy']:.2%}|" for rid, desc in ABLATIONS if rows.get(rid, {}).get("eval")]
    if not body:
        return ""
    return "\n".join(["### Registered reconstruction ablations (runs 19–45)", "", ablation_note(rows, audit, preservation), "",
                      "|Run|Variant|NLL ↓|PPL ↓|Accuracy ↑|", "|---|---|---:|---:|---:|", *body]) + "\n"


def load_audit(results):
    """Verification summary plus the offline integrity, orthogonality and claim-check facts the prose quotes."""
    from .study import read
    audit = read(results / "audit" / "summary.json")
    if not audit:
        return None
    offline = read(results / "audit" / "offline_audit.json")
    if offline:
        inv = offline["math_and_antihack"]["direct_vs_matched_orthogonal_invariance"]
        audit = dict(audit, offline=dict(
            checkpoints=offline["integrity"]["local_checkpoints_verified"],
            dev_records=offline["integrity"]["dev_records_verified"],
            orthogonal_max_err=max(r["blockwise_linear_max_err"] for r in inv),
            reflection_seeds=[r["seed"] for r in inv if r["matrix_det"] < 0],
            seeds=[r["seed"] for r in inv]))
    claims = read(results / "audit" / "claims_check.json")
    if claims:
        signs = next((r["value"] for r in claims["records"] if r["name"] == "V3 vs original-test point estimates"), {})
        audit = dict(audit, claims=dict(checks=claims["checks"], discrepancies=len(claims["discrepancies"]), v3_signs=signs))
    return audit


def _ci(si):
    return f"[{si['low']:+.4f}, {si['high']:+.4f}]"


def _excludes_zero(si):
    return si["low"] > 0 or si["high"] < 0


def _v3_shift(signs):
    """How far each V3 point estimate moved from the same contrast on the original test (claims_check.json)."""
    if not signs:
        return ""
    flips = [n for n, v in signs.items() if not v["same_sign"]]
    moved = max(abs(v["v3"] - v["original"]) for v in signs.values())
    return (f" Against the same pairs on the original test, point estimates moved by at most `{moved:.4f}` nats; "
            + ("the sign changed only for " + "; ".join(f"{n} (`{signs[n]['original']:+.4f}` → `{signs[n]['v3']:+.4f}`)"
                                                         for n in flips) if flips else "no sign changed") + ".")


def audit_bullets(audit):
    """Markdown sentences for the verification experiments, each scoped to what its record shows.

    Shared by the README, the Hub card and the paper so one wording exists. Every number is read
    from results/audit/*.json; see reports/reviews/17-independent-fact-check.md for each claim.
    """
    out = []
    v3, v3_m = audit.get("v3_fresh_test_contrasts") or {}, audit.get("v3_fresh_test_manifest") or {}
    if v3:
        both = [n for n, c in v3.items() if _excludes_zero(c) and _excludes_zero(c["seed_interval"])]
        story = [n for n in v3 if _excludes_zero(v3[n]) and not _excludes_zero(v3[n]["seed_interval"])]
        if len(both) + len(story) != len(v3):
            raise ValueError("A V3 contrast has a story interval that includes 0; extend this summary")
        reg, tun, ext = (v3[k] for k in ("Registered Prompt (2 vs 1, 0.001)", "Tuned Prompt (0.008 vs 0.016)",
                                          "Extended Prompt vs Direct (0.032)"))
        same = all(v3[n]["verdict"] == "contradicts lower NLL" for n in both)
        out.append(
            f"**Previously unused validation stories (`V3`, {v3_m['stories']:,} stories disjoint from the training, "
            f"development and test sets, {v3_m['targets']:,} targets):** in {len(both)} of {len(v3)} re-scored contrasts "
            "both the story and seed intervals excluded 0"
            + (", each favoring the comparator over the two-generator model as on the original test" if same else "")
            + f" — e.g. registered prompt `{reg['delta']:+.4f}`, tuned prompt `{tun['delta']:+.4f}` (seed t-CI "
            f"`{_ci(tun['seed_interval'])}`), extended prompt vs direct `{ext['delta']:+.4f}`. In the other {len(story)}, "
            "the story interval excluded 0 but the seed interval did not: "
            + "; ".join(f"{n} `{v3[n]['delta']:+.4f}` (seed t-CI `{_ci(v3[n]['seed_interval'])}`)" for n in story)
            + "." + _v3_shift((audit.get("claims") or {}).get("v3_signs"))
            + " The registered static, per-token and dense contrasts at 0.001 were not re-scored.")
    v2, sw = audit.get("v2_dense_multiseed") or {}, audit.get("v2_dense_swaps") or {}
    if v2.get("contrasts_3seed"):
        one = [sw[k]["delta"] for k in ("158-E23", "dense_L1_s1-E23", "dense_L1_s2-E23") if k in sw]
        two = [sw[k]["delta"] for k in ("157-E23", "dense_L2_s1-E23", "dense_L2_s2-E23") if k in sw]
        k = v2["seed0_const_prompt_control"]
        gain = k["direct16_nll"] - k["prompt_nll"]
        c16 = v2["contrasts_3seed"]["Dense 1-gen (0.008) minus Direct (0.016)"]
        c32 = v2["contrasts_3seed"]["Dense 1-gen (0.008) minus Direct (0.032)"]
        out.append(
            f"**Tuned dense prompt dependence (`V2`, lr 0.008, seeds 0–2):** swapping prompts raised dense one-generator "
            f"loss on every seed (`{min(one):+.4f}` to `{max(one):+.4f}` nats), but dense two-generator loss by "
            + ", ".join(f"`{d:+.4f}`" for d in two) + " on seeds 0, 1 and 2, so its prompt use depends on the seed. "
            f"On seed 0, freezing the one-generator prompt raised NLL from `{k['prompt_nll']:.4f}` to `{k['const_nll']:.4f}`, "
            f"removing {(k['const_nll'] - k['prompt_nll']) / gain:.0%} of its `{gain:.4f}`-nat advantage over direct at "
            f"0.016 (`{k['direct16_nll']:.4f}`). Across seeds, dense one-generator (`{v2['dense_1gen_008_mean_nll']:.4f}`) "
            f"was below direct at its development-selected 0.032 by `{c32['delta']:+.4f}` (seed t-CI `{_ci(c32['seed_interval'])}`) "
            f"and below direct at 0.016 by `{c16['delta']:+.4f}` (seed t-CI `{_ci(c16['seed_interval'])}`).")
    v4, v4b = audit.get("v4_staged_lr") or {}, (audit.get("v4b_staged_e2e") or {})
    if v4b.get("stage3"):
        s3, s2 = v4b["stage3"], v4b.get("stage2", {})
        only = v4.get("s3_18_lr016")
        lead = ""
        if only:
            fails = [t for t in only["targets"] if t["rel_ppl_change"]["high"] > .05]
            lead = (f"Raising only Stage 3 to {only['lr']:g} on the registered Stage-2 generators still failed the +5% "
                    "rule (upper bounds " + ", ".join(f"{t['original_id']} `{t['rel_ppl_change']['high']:+.2%}`" for t in fails)
                    + "). ")
        seeds = sorted(v["seed"] for v in s2.values())
        out.append(
            f"**Staged reconstruction at a higher learning rate (`V4`/`V4b`, exploratory, one fit):** {lead}Refitting Stage 2 "
            f"at {s3['lr']:g} from seeds not shared with the targets ({seeds[0]}–{seeds[-1]}) and then Stage 3 at {s3['lr']:g} "
            f"(seed {s3['seed']}) gave final perplexity changes of "
            + ", ".join(f"{t['original_id']} `{t['rel_ppl_change']['delta']:+.2%}` (upper `{t['rel_ppl_change']['high']:+.2%}`)"
                        for t in s3["targets"])
            + f", verdict **{s3['verdict']}** under the +5% rule. This changed both the learning rate and the Stage-2 "
            "initialization, so it is consistent with, but does not isolate, an optimization bottleneck at 0.001.")
    v1b, off = audit.get("v1b_paradox_resolution") or {}, audit.get("offline") or {}
    if v1b.get("combined_12seed"):
        c001, c032 = v1b["combined_12seed"]["0.001"], v1b["combined_12seed"]["0.032"]
        pa = v1b["part_a"]["0.001"]
        b = v1b.get("bisect_200step") or {}
        old, new = b.get("s0_11_200step_lr001"), (b.get("s100_111_200step_lr001") or {}).get("pytorch_direct_minus_matched")
        init = ""
        if off:
            refl = off["reflection_seeds"]
            init = (f"At step 0, `Direct · matched` is `Direct`'s Gaussian draw transformed blockwise by a 32×32 orthogonal "
                    f"matrix with the same per-tensor scale (max FP32 error `{off['orthogonal_max_err']:.1e}` over seeds "
                    f"{off['seeds'][0]}–{off['seeds'][-1]}"
                    + (f"; determinant −1, a reflection, on seed {', '.join(map(str, refl))}" if refl else "") + "). ")
        bis = ""
        if old and new:
            bis = (f" After 200 steps at 0.001 the gap was already present on seeds 0–11 (`{old['mean_direct_minus_matched']:+.4f}`, "
                   f"t = {old['t_stat']:+.2f}, {old['pos_count']}/{old['n']} positive) but not on 12 fresh seeds 100–111 "
                   f"(`{new['mean']:+.4f}`, t = {new['t_stat']:+.2f}, {new['pos_count']}/{new['n']} positive), so the 0.001 "
                   "gap is specific to the seed set used and remains unexplained.")
        out.append(
            f"**Direct vs Direct · matched initialization (`V1`/`V1b`, 12 seeds):** {init}Across seeds 0–11, Direct − Matched "
            f"averaged `{c001['all_12seeds']['mean']:+.4f}` (p = {c001['all_12seeds']['p_two_sided']:.4f}, "
            f"{c001['direct_gt_matched_count']}/12 positive) at lr 0.001 and `{c032['all_12seeds']['mean']:+.4f}` "
            f"(p = {c032['all_12seeds']['p_two_sided']:.4f}) at lr 0.032. On seeds 0–3 at 0.001, independently drawn "
            f"`Direct` averaged `{pa['indep_mean_s0_3']:.4f}` and `Direct` transformed by a [Haar-random orthogonal matrix](https://arxiv.org/abs/math-ph/0609050) `{pa['numpy_ortho_mean_s0_3']:.4f}`, "
            f"against `{pa['direct_mean_s0_3']:.4f}` (Direct) and `{pa['matched_mean_s0_3']:.4f}` (Matched)." + bis)
    v5 = audit.get("v5_confounders") or {}
    if v5.get("v5a_norm_weight_decay") and v5.get("v5d_reproduction_run04"):
        a16, a32 = v5["v5a_norm_weight_decay"]["0.016"], v5["v5a_norm_weight_decay"]["0.032"]
        repro = v5["v5d_reproduction_run04"]
        out.append(
            f"**Confounders and reproducibility (`V5`):** exempting 1-D [RMSNorm](https://arxiv.org/abs/1910.07467) gains from Direct's weight decay changed "
            f"NLL by `{a16['seed_interval']['mean']:+.4f}` at lr 0.016 (story interval `{_ci(a16['story_bootstrap'])}`, "
            f"seed t-CI `{_ci(a16['seed_interval'])}`) and `{a32['seed_interval']['mean']:+.4f}` at 0.032 (seed t-CI "
            f"`{_ci(a32['seed_interval'])}`), small next to the tuned contrasts above. Retraining run `04` end to end "
            f"reproduced its published test NLL within `{repro['nll_diff']:+.2e}` (not bitwise: max |Δw| = "
            f"`{repro['max_parameter_abs_diff']:.2e}`).")
    return out


def audit_verification_summary(audit, base="results", review_path="reports/reviews/16-independent-audit.md"):
    """Summarize the independent audit's verification experiments (V1-V5, V1b, V4b) from its records."""
    if not audit:
        return ""
    off, claims = audit.get("offline") or {}, audit.get("claims") or {}
    review17 = review_path.replace("16-independent-audit.md", "17-independent-fact-check.md")
    lead = (f"An [independent NeurIPS-style audit]({review_path}) re-verified "
            + (f"{off['checkpoints']} checkpoints and {off['dev_records']} development records by SHA-256, " if off else "")
            + "the preregistration git chronology, FP64 finite-difference gradients and the statistical contrasts "
            f"([offline audit]({base}/audit/offline_audit.json)), then ran exploratory GPU verification experiments "
            f"({audit.get('gpu_minutes_used', 0):.1f} GPU-min; [verification summary]({base}/audit/summary.json)).")
    if claims:
        lead += (f" A later CPU-only [fact-check]({review17}) recomputed {claims['checks']} published numbers from the "
                 f"per-story loss files with SciPy and found {claims['discrepancies']} discrepancies "
                 f"([claims check]({base}/audit/claims_check.json)); it corrected wording that went beyond these records.")
    return "\n".join(["### Independent scientific audit and verification experiments", "", lead, "",
                      *(f"- {b}" for b in audit_bullets(audit))]) + "\n"
