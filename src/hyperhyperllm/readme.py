"""Assemble the public guide from a stable template and the measured study records."""
import html
import math
import re

from . import crossover
from .reporting import (audit_verification_summary, baseline_summary, headline,
                        latency_and_generation_summary, main_table, seed_table,
                        staged_ablation_summary, swap_range, tuning_section)
from .study import ROOT

SITE = "https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/"


def opening(result, rows, preservation, interventions=None, tuned=None, audit=None):
    """Lead with the registered test, keeping the bigram and separate fits in scope."""
    interventions = interventions or {}
    if not result:
        return "The full comparison with one generator and both direct models is pending."
    pair = result["primary"]
    ratio = result["ppl_change"]
    change = f"{abs(ratio):.2%} {'higher' if ratio > 0 else 'lower'}" if ratio else "unchanged"
    lines = [
        f"**{result['verdict']}** The [main test](reports/preregistration.md) asked whether adding "
        "a second weight generator helps a small Transformer predict the next token in a short English "
        "story. We compared it with one generator and two directly trained Transformers.",
        "HyperHyperLLM reads a story opening and writes every weight of a second network. That network "
        "writes every weight of the Transformer that continues the story. We held the decoder size and "
        "training stories fixed. The number of parameters we trained and the time each model took differed.",
        "### Results across three training seeds",
        main_table(result),
        "**Lower loss is better.** It means the model gave more probability to the actual next tokens. "
        "Accuracy counts correct top guesses. Each row averages three runs with different random seeds. "
        "Parameters count the weights the optimizer updated. The matched direct model started with the "
        "same decoder weights as HyperHyperLLM.",
        f"**The main comparison** was two generators against one. Adding the second changed loss by "
        f"**{pair['delta']:+.4f} nats per token** (95% paired story interval {pair['low']:+.4f} to "
        f"{pair['high']:+.4f}). Geometric mean perplexity was **{change}**. The interval describes "
        "variation across test stories for these fitted models. [Paired analysis](results/analysis.json)",
    ]
    arms = {a["key"]: a for a in result["arms"]}
    start = [rows[d]["eval"]["nll"] - rows[m]["eval"]["nll"]
             for d, m in zip(arms["direct"]["ids"], arms["matched"]["ids"], strict=True)]
    if all(v > 0 for v in start):
        v1_note = ""
        v1b = (audit or {}).get("v1b_paradox_resolution", {}).get("combined_12seed")
        if v1b:
            c001, c032 = v1b["0.001"]["all_12seeds"], v1b["0.032"]["all_12seeds"]
            bisect = audit["v1b_paradox_resolution"].get("bisect_200step", {})
            old = bisect.get("s0_11_200step_lr001")
            new = (bisect.get("s100_111_200step_lr001") or {}).get("pytorch_direct_minus_matched")
            # Report both 200-step checks: the gap appears on seeds 0-11 and not on fresh seeds 100-111.
            bis_s = (f". After 200 steps at 0.001 the gap was already present on seeds 0–11 "
                     f"({old['mean_direct_minus_matched']:+.4f}, {old['pos_count']}/{old['n']} positive) but not on "
                     f"12 fresh seeds 100–111 ({new['mean']:+.4f}, {new['pos_count']}/{new['n']}), so it is specific "
                     "to the seeds used and remains unexplained") if old and new else ""
            v1_note = (f" Extending this check to seeds 0–11 gave mean Direct − Matched = "
                       f"{c001['mean']:+.4f} (p = {c001['p_two_sided']:.4f}) at 0.001 and "
                       f"{c032['mean']:+.4f} (p = {c032['p_two_sided']:.4f}) at 0.032{bis_s}.")
        lines.append("**Starting values alone moved loss by a similar amount.** The two direct models differ "
                     "only in their starting weights: the matched draw is the direct draw transformed blockwise by a "
                     "32×32 orthogonal matrix with the same per-tensor scale. Starting from HyperHyperLLM’s initial "
                     "decoder lowered loss on all three "
                     f"registered seeds at 0.001, by {min(start):.4f} to {max(start):.4f} nats per token.{v1_note} "
                     "Effects of the main comparison’s size can therefore arise from initialization sensitivity. "
                     "[Independent audit](reports/reviews/16-independent-audit.md)")
    if result.get("reversal"):
        tuned_rows = (tuned or {}).get("contrasts", [])
        link = (" ([equal tuning](#does-the-ranking-survive-equal-learning-rate-tuning))."
                if len(tuned_rows) == 3 and all(c["verdict"] == "contradicts lower NLL" for c in tuned_rows) else "")
        body = result["reversal"].rstrip(".") + link if link else result["reversal"]
        lines.append("**Did tuning change the ranking?** " + body +
                     " [Learning-rate comparison](reports/reviews/10-sensitivity.md) · [Run 14](results/14/eval.json)")
    bigram = rows["02"]["eval"].get("endpoints", {}).get("E01.0")
    if bigram and rows["01"]["eval"]["nll"] < bigram["nll"]:
        lines.append(f"**What worked?** On the first seed, HyperHyperLLM beat the [bigram baseline]"
                     f"(results/02/eval.json), which uses only the previous token "
                     f"({rows['01']['eval']['accuracy']:.2%} versus {bigram['accuracy']:.2%} accuracy). "
                     "The generated stories still repeated phrases.")
    token, prompt = swap_range(interventions, "E18"), swap_range(interventions, "E11")
    if token and prompt:
        dense = swap_range(interventions, "E23")
        lines.append(
            "**Did the generated weights use context?** Only weakly at the registered 0.001 learning rate, "
            "unless the generators rebuilt weights at every token. There, "
            f"[swapping their input between stories](results/analysis.json) raised loss by "
            f"{token['low']:+.2f} to {token['high']:+.2f} nats per token, on {_share(token)} story pairs. "
            "At 0.001, swapping the opening given to the "
            f"prompt-conditioned two-generator models changed loss by only {prompt['low']:+.4f} to "
            f"{prompt['high']:+.4f} nats per token, raising it on {min(prompt['raised'])/prompt['units']:.0%}–"
            f"{max(prompt['raised'])/prompt['units']:.0%} of pairs"
            + (f" (dense generators at 0.001: at most {dense['high']:+.4f})" if dense else "") +
            ". So at the registered learning rate the prompt-conditioned decoders were nearly static across "
            "stories. At higher tuned learning rates prompt dependence grew, by an amount that differed between "
            "models and, for the dense two-generator model, between seeds. The decoder still saw the original "
            "text in every swap." + _swap_growth(tuned, audit))
    if preservation.get("verdict") == "contradicted":
        v4b_note = ""
        s3 = (audit or {}).get("v4b_staged_e2e", {}).get("stage3")
        if s3:
            ppls = ", ".join(f"{t['original_id']}: {t['rel_ppl_change']['delta']:+.2%}" for t in s3["targets"])
            only = audit.get("v4_staged_lr", {}).get("s3_18_lr016")
            only_s = (f" Raising only the second round to {only['lr']:g} still failed "
                      f"({', '.join(t['original_id'] + ' ' + format(t['rel_ppl_change']['delta'], '+.2%') for t in only['targets'])}).") if only else ""
            v4b_note = (f" In one exploratory audit fit at learning rate {s3['lr']:g}, refitting the first round from "
                        f"seeds not shared with the targets and then the second round gave perplexity changes of {ppls} "
                        f"({s3['verdict']}).{only_s} That fit changed both the learning rate and the starting values, "
                        "so it is consistent with an optimization bottleneck at 0.001 but does not isolate one.")
        lines.append("**Could we rebuild trained models instead?** After two rounds of [weight reconstruction]"
                     "(#what-survives-reconstruction) at the registered 0.001 learning rate, the models failed "
                     "the prespecified +5% perplexity preservation test. In a post hoc follow-up, shared starting "
                     "values explained most of the unusually close first-round fits." + v4b_note)
    return "\n\n".join(lines)


def overview(rows, comparisons, assignments, preservation, interventions=None, *, show_primary=True, tuned=None, audit=None):
    """Distinguish the fixed seed-zero illustration from the primary multi-seed test."""
    interventions = interventions or {}
    pair = next((p for p in comparisons if p["name"] == "Prompt"), None)
    if not pair:
        return "The paired prompt comparison is pending. The study tracks both prediction quality and training cost."
    lines = []
    complete = pair["seeds"] == [0, 1, 2]
    if complete and show_primary:
        ratio = math.expm1(pair["delta"])
        change = f"{abs(ratio):.2%} {'higher' if ratio > 0 else 'lower'}" if ratio else "unchanged"
        same = all(v > 0 for v in pair["values"])
        title = "One generator predicted the next token better on all three seeds." if same else "Three seeds tested."
        lines.append(f"**{title}** In the main prompt experiment, the geometric mean perplexity "
                     f"across seeds was {change} with two generators. Lower perplexity means the model "
                     "assigned more probability to the actual story. The [paired analysis](results/analysis.json) "
                     "tests next-token prediction. Story quality also depends on coherence over many sentences.")
    if all(rows.get(i, {}).get("eval") for i in ("01", "02", "03", "04")):
        scores = {i: rows[i]["eval"] for i in ("01", "02", "03", "04")}
        ratio = scores["01"]["ppl"] / scores["04"]["ppl"] - 1
        direction = "higher" if ratio > 0 else "lower" if ratio < 0 else "the same"
        direct = all(scores[i]["nll"] < scores["01"]["nll"] for i in ("02", "03"))
        finding = " Both directly trained models scored better." if direct else ""
        lines.append(f"**The model learned to continue stories.** In the main prompt comparison on the [first training seed](reports/reviews/03-comparisons.md), "
                     f"the two-generator model guessed {scores['01']['accuracy']:.2%} of the next tokens correctly. "
                     f"Its perplexity, a measure of prediction error, was {abs(ratio):.2%} {direction} than with one generator."
                     f"{finding} The greedy examples contain repetition and incoherent phrases.")
        if not complete:
            lines[-1] += f" The [paired analysis](results/analysis.json) covers {len(pair['seeds'])} of the three planned training seeds."
    if all(rows.get(i, {}).get("eval") for i in ("68", "69", "L01")):
        dense = rows["68"]
        large = rows["L01"]
        ratio = dense["train"]["params"] / large["train"]["params"]
        lines.append(f"**What changed when we generated all weights in one pass?** On the first seed, "
                     f"the two-generator model reached {dense['eval']['accuracy']:.2%} accuracy and the "
                     f"one-generator model reached {rows['69']['eval']['accuracy']:.2%}. "
                     f"The two-generator model trained {ratio:.1f} times as many parameters as the larger "
                     f"chunked model, which reached {large['eval']['accuracy']:.2%}. "
                     + _dense_caveat(rows, interventions, tuned, audit))
    if preservation and assignments.get("inner") and assignments.get("outer"):
        verdict = "failed" if preservation["verdict"]=="contradicted" else preservation["verdict"]
        lines.append(f"**Starting weights mattered.** The [separate reconstruction experiment](reports/reviews/04-reconstruction.md) "
                     f"{verdict} its test of preserving language quality. In a [follow-up](reports/reviews/05-initialization.md), "
                     "each individual generator did best when it started with the same random numbers as its target. "
                     "Moving the outer generator’s first block of starting values helped two targets and hurt the third.")
    return "\n\n".join(lines) or "The initial comparison is available in the paired results below."


NAMES = {"two": "HyperHyperLLM", "one": "the single generator", "direct": "the directly trained storyteller",
         "matched": "the directly trained storyteller that started from HyperHyperLLM’s weights"}


def plain_tuning(tuned):
    """Plain-English paragraph on the tuning amendment, from the analysis record only."""
    text = ("HyperHyperLLM pulled ahead in one trial when we [let it make larger changes as it learned]"
            "(reports/reviews/10-sensitivity.md). ")
    main = (tuned or {}).get("arms", {}).get("primary", {})
    contrasts = {c["name"]: c for c in (tuned or {}).get("contrasts", [])}
    if len(main) < 4 or "Tuned prompt" not in contrasts:
        return text + ("We don’t yet know which model would win if we gave the simpler models the same chance "
                       "to improve. We are [testing that](reports/amendment-tuning.md) by tuning every model’s "
                       "learning rate on separate development stories.")
    order = sorted(main, key=lambda k: main[k]["test"])
    ranked = ", then ".join(NAMES[k] for k in order)
    primary = contrasts["Tuned prompt"]
    if primary["verdict"] == "contradicts lower NLL":
        depth = "The single generator still beat HyperHyperLLM."
    elif primary["verdict"] == "supports lower NLL":
        depth = "With tuning, HyperHyperLLM beat the single generator."
    else:
        depth = "HyperHyperLLM and the single generator could no longer be told apart."
    return (text + "So we [gave every model the same chance](#does-the-ranking-survive-equal-learning-rate-tuning): "
            "each tried the same learning rates, and we picked each model’s best setting on separate practice "
            f"stories before testing. After this tuning, from best to worst, the order was {ranked}. "
            + depth + _plain_extension(tuned, order))


def _plain_extension(tuned, order):
    """One plain sentence on the upward extension once all of its predictions are decided."""
    grown = tuned.get("extension") or {}
    main = grown.get("arms", {}).get("primary", {})
    if not grown.get("hypotheses") or len(main) < 4:
        return ""
    after = sorted(main, key=lambda k: main[k]["test"])
    same = "did not change" if after == order else "changed"
    return (" Several models had picked the highest learning rate we tried, so we [tried higher ones too]"
            f"(reports/amendment-tuning-extension.md). That {same} the order"
            + ("." if after == order else ": " + ", then ".join(NAMES[k] for k in after) + "."))


def _swap_growth(tuned, audit=None):
    """How chunked and dense prompt swaps change at tuned learning rates, with the dense seed spread."""
    pick = ((tuned or {}).get("selection", {}).get("primary") or {}).get("two")
    swaps = [v for k, v in (tuned or {}).get("swaps", {}).items()
             if k.endswith("-E11.0") and pick and v["lr"] == pick["lr"]]
    dense_swaps = {v["lr"]: v["delta"] for k, v in ((tuned or {}).get("extension") or tuned or {}).get("swaps", {}).items()
                   if k.endswith("-E23.0")}
    if not swaps:
        return ""
    extra = ""
    if 0.008 in dense_swaps:
        extra = f"; on seed 0, dense two-generator swaps grew to {dense_swaps[0.008]:+.4f} at 0.008"
        if 0.016 in dense_swaps:
            extra += f" and {dense_swaps[0.016]:+.4f} at 0.016"
    sw = (audit or {}).get("v2_dense_swaps") or {}
    one = [sw[k]["delta"] for k in ("158-E23", "dense_L1_s1-E23", "dense_L1_s2-E23") if k in sw]
    two = [sw[k]["delta"] for k in ("157-E23", "dense_L2_s1-E23", "dense_L2_s2-E23") if k in sw]
    seeds = (f" At 0.008 across seeds 0–2, dense one-generator swaps raised loss by {min(one):+.4f} to "
             f"{max(one):+.4f}, and dense two-generator swaps by " + ", ".join(f"{d:+.4f}" for d in two) +
             " on seeds 0, 1 and 2 [(audit V2)](results/audit/summary.json).") if one and len(two) == 3 else ""
    return (f" Prompt use grew with the learning rate: at the chunked two-generator model’s tuned rate "
            f"({pick['lr']:g}) the swap raised loss by {min(v['delta'] for v in swaps):+.4f} to "
            f"{max(v['delta'] for v in swaps):+.4f}{extra}.{seeds} "
            "[By rate](#does-the-ranking-survive-equal-learning-rate-tuning)")


def _share(swap):
    """How many swap pairs got worse in each fit, without repeating identical counts."""
    low, high, units = min(swap["raised"]), max(swap["raised"]), swap["units"]
    if low == high == units:
        return f"all {units:,}"
    return f"{low:,}–{high:,} of {units:,}" if low != high else f"{low:,} of {units:,}"


def _dense_caveat(rows, interventions, tuned=None, audit=None):
    """Keep parameter count separate from decoder size, distinguishing 0.001 from tuned dense swaps."""
    swap = swap_range(interventions, "E23")
    # The direct model optimizes exactly the decoder, so its count is the decoder size.
    decoder = rows["02"]["train"]["params"]
    ratio = rows["68"]["train"]["params"] / decoder
    text = (f"The dense generators trained {ratio:.0f} times as many parameters as the direct model, "
            f"but they still emitted a {decoder:,}-weight decoder of the same shape. ")
    if swap:
        text += (f"At the registered 0.001 learning rate, swapping their prompts changed loss by at most "
                 f"{swap['high']:+.4f} nats per token, so the extra parameters were nearly static at 0.001. ")
    v2 = (audit or {}).get("v2_dense_multiseed") or {}
    v2_s = (audit or {}).get("v2_dense_swaps") or {}
    if v2 and v2.get("seed0_const_prompt_control"):
        c_const = v2["seed0_const_prompt_control"]
        l1_swaps = [v2_s[k]["delta"] for k in ("158-E23", "dense_L1_s1-E23", "dense_L1_s2-E23") if k in v2_s]
        l2_swaps = [v2_s[k]["delta"] for k in ("157-E23", "dense_L2_s1-E23", "dense_L2_s2-E23") if k in v2_s]
        gain = c_const["direct16_nll"] - c_const["prompt_nll"]
        text += (f"At tuned LR 0.008, however, the dense one-generator decoders became prompt-dependent on every "
                 f"seed: prompt swaps raised loss by {min(l1_swaps):+.4f} to {max(l1_swaps):+.4f} nats across "
                 f"seeds 0–2. Dense two-generator swaps varied by seed ({', '.join(f'{d:+.4f}' for d in l2_swaps)}). "
                 f"Freezing the one-generator prompt on seed 0 worsened loss from {c_const['prompt_nll']:.4f} to "
                 f"{c_const['const_nll']:.4f}, {(c_const['const_nll'] - c_const['prompt_nll']) / gain:.0%} of its "
                 f"{gain:.4f}-nat advantage over the direct model at 0.016 ({c_const['direct16_nll']:.4f}). ")
    else:
        text += "Larger capacity therefore does not explain the 0.001 gain by itself. "
    text += _dense_tuning(tuned)
    return text + ("[Dense comparison](reports/reviews/09-dense-and-scaling.md) · "
                   "[Independent audit](reports/reviews/16-independent-audit.md)")


def _dense_tuning(tuned):
    """Before tuning: the untested optimization explanation. After: what equal tuning showed."""
    h3 = (tuned or {}).get("hypotheses", {}).get("H3")
    dense = (tuned or {}).get("arms", {}).get("dense", {})
    if not h3 or "one" not in dense:
        return ("One untested explanation is optimization: with Adam, the output projection alone can move a "
                "weight emitted by the one-generator dense model up to eight times further per step than a "
                "directly trained weight at the same learning rate, before counting updates to the prompt "
                "encoder. The [learning-rate amendment](reports/amendment-tuning.md) tests this by tuning "
                "the primary, static and dense arms. ")
    # Seed-0 comparison at each arm's best rate: the extension's selections once it has decided them.
    source = tuned["extension"] if (tuned.get("extension") or {}).get("hypotheses") else tuned
    pick = source["selection"]["primary"]["direct"]["lr"]
    direct0 = next(c["test"] for c in source["cells"]
                   if (c["family"], c["arm"], c["seed"], c["lr"]) == ("primary", "direct", 0, pick))
    one = source["arms"]["dense"]["one"]
    edge = source["selection"]["dense"]["one"]["edge"] and source["selection"]["primary"]["direct"]["edge"]
    return (f"[Equal learning-rate tuning](#does-the-ranking-survive-equal-learning-rate-tuning) showed that most "
            f"of the gap came from the shared learning rate. The tuned direct model averaged "
            f"{h3['direct_tuned']:.4f}, below the dense one-generator model’s {h3['dense_one']:.4f} at the "
            f"registered rate (prediction H3 {'held' if h3['holds'] else 'failed'}). The dense generators also "
            f"preferred a higher rate. Tuned on the first seed, the one-generator dense model reached "
            f"{one['test']:.4f} at {one['lr']:g}, against {direct0:.4f} for the direct model on that seed at its "
            f"development-selected {pick:g}"
            + (", both at the edge of their grids" if edge else "") + ". ")


def scorecard(rows):
    """Show controls on the identical test panel and avoid aggregating unlike interventions."""
    entries = [
        ("01","E09.0","Two generators · prompt"),
        ("04","E09.0","One generator · prompt"),
        ("02","E02.0","Direct Transformer"),
        ("03","E02.0","Direct · matched initial weights"),
        ("52","E03.0","Two generators · static"),
        ("53","E03.0","One generator · static"),
        ("60","E16.0","Two generators · per token"),
        ("61","E14.0","One generator · per token"),
        ("L01","scale","Larger decoder · prompt, two generators"),
        ("L02","scale","Larger decoder · static, two generators"),
        ("L03","scale","Larger decoder · per token, two generators"),
        ("68","E21.0","Two generators · dense prompt"),
        ("69","E22.0","One generator · dense prompt"),
        ("02","E01.0","Bigram · uses the previous token"),
        ("01","E10.0","Untrained two-generator control"),
        ("01","E11.0","Two generators · swapped prompt"),
        ("15","E05.0","Reconstruct A once"),
        ("18","E06.0","Reconstruct A twice"),
        ("19","E05.0","Reconstruct A once · plain squared error"),
    ]
    table = ["|Model or control|Run|NLL ↓|PPL ↓|Accuracy ↑|","|---|---|---:|---:|---:|"]
    for rid,label,desc in entries:
        metric = rows.get(rid,{}).get("eval",{}).get("endpoints",{}).get(label)
        if metric:
            table.append(f"|{desc}|[{rid} · {label}](results/{rid}/eval.json)|{metric['nll']:.3f}|"
                         f"{metric['ppl']:.3f}|{metric['accuracy']:.2%}|")
    return "\n".join(table) if len(table)>2 else "Held-out scores pending."


def prose(value):
    """Escape story text in an HTML paragraph that wraps on narrow displays."""
    return html.escape(value).replace("\n","<br>")


def examples(rows):
    """Always use the first stored development prompt, including failures and abrupt endings."""
    panels = []
    more = []
    for rid in ("01","04","02","03","15","18","52","53","60","61","L01","L02","L03","68","69",
                "19","74","75","79","80","81"):
        row = rows.get(rid,{})
        items = row.get("eval",{}).get("examples",[])
        if not items:
            continue
        item = items[0]
        if not panels:
            panels.append("These are complete greedy samples on the first development story. The model picks its "
                          "most likely next token each time. The recorded ending is one possible continuation. "
                          "For multi-target reconstructions the example uses the first target.\n\n"
                          f"<p><strong>TinyStories opening</strong><br>{prose(item['prompt'])}</p>\n\n"
                          f"<p><strong>Reference continuation</strong><br>{prose(item['reference'])}</p>")
        stop = "end marker" if item.get("eos") else "length limit"
        label = f"### {rid} · {row['name']}"
        content = (f"{label}\n\n<p><em>{prose(item['prompt'])}</em> → {prose(item['output'])}</p>\n\n"
                   f"[Full panel](results/{rid}/eval.json) · Stopped at {stop}")
        (more if rid in ("19","74","75","79","80","81") else panels).append(content)
    if more:
        panels.append("<details>\n<summary>Additional ablations and initialization controls</summary>\n\n"
                      +"\n\n".join(more)+"\n\n</details>")
    return "\n\n".join(panels) if panels else "Waiting for evaluated development examples."


def stage_results(rows, preservation):
    """Follow the original targets across the two rounds of weight generation."""
    if not preservation:
        return "Waiting for the three source decoders and the complete generated hierarchy."
    table = ["The test asked whether each model’s perplexity would rise by at most 5%. "
             "Each row follows one trained decoder through both rounds. Intervals use the same test stories "
             "for the original and its reconstruction. [Preservation rule](reports/preregistration.md)", "",
             "|Target|Original PPL|After one generator|After two|Final change [95% interval]|","|---|---:|---:|---:|---:|"]
    for j,key in enumerate(("02","06","10")):
        first = str(15+j)
        if "eval" not in rows.get(first,{}):
            continue
        src = rows[key]["eval"]["ppl"]
        hn = rows[first]["eval"]["ppl"]
        hhn = rows["18"]["eval"]["endpoints"][f"E06.{j}"]["ppl"]
        e = preservation[key]
        table.append(f"|{chr(65+j)}|[{src:.3f}](results/{key}/eval.json)|[{hn:.3f}](results/{first}/eval.json)|"
                     f"[{hhn:.3f}](results/18/eval.json)|{e['delta']:+.2%} [{e['low']:+.2%}, {e['high']:+.2%}]|")
    table.extend(["",f"The original preservation prediction was **{preservation['verdict']}**. "
                  "These generators were trained on the known checkpoints. Results do not establish "
                  "reconstruction of an unseen model. [Reconstruction review](reports/reviews/04-reconstruction.md)"])
    return "\n".join(table)


def render(rows,comparisons,assignments,preservation,plots,progress,contrast,resources,interventions=None,tuned=None,audit=None):
    """One template owns the layout. Replace named slots once so model text stays literal."""
    interventions = interventions or {}
    template=(ROOT/"templates/README.md.in").read_text(encoding="utf-8")
    media = ""
    if assignments.get("outer") and (ROOT/"docs/evidence.gif").exists():
        media=(f"[![Animated results showing prediction loss, initialization effects and the preservation threshold]"
               f"(docs/evidence.gif)]({SITE})\n\n[Watch the video]({SITE}evidence.mp4) · "
               "[Download the MP4](docs/evidence.mp4) · [Animation](docs/evidence.gif) · "
               "[Static charts](#visual-evidence)\n\n"
               "The animation covers the first training seed and the initialization follow-up. "
               "Use the interactive explorer to switch metrics or inspect a particular story.")
    detail = crossover.markdown(assignments).replace("../results/","results/")
    if assignments.get("inner"):
        detail+=("\n**Why repeat the fits?** The [initialization audit](results/initialization.json) found "
                 "shared random draws between A and both generators. We changed the starting values while "
                 "keeping the targets and initial projections fixed. This is a post hoc test of these particular "
                 "draws. [Independent review](reports/reviews/05-initialization.md) · "
                 "[Audit script](scripts/audit_assignment.py)\n")
    figures="\n\n".join(f"![{p['title']}](docs/{p['url']})" for p in plots)
    result = baseline_summary(rows, comparisons, tuned)
    diag = (latency_and_generation_summary(rows, audit) + "\n" + staged_ablation_summary(rows, audit, preservation)).strip()
    slots=dict(opening=opening(result, rows, preservation, interventions, tuned, audit),
               overview=overview(rows,comparisons,assignments,preservation,interventions,show_primary=not result,tuned=tuned,audit=audit), motion=media,
               progress=progress.strip(), seeds=seed_table(rows, comparisons, include_main=not result).strip(), scorecard=scorecard(rows),
               diagnostics=diag,
               audit=audit_verification_summary(audit).strip(),
               contrast=(headline(comparisons)+contrast).strip(),
               examples=examples(rows), preservation=stage_results(rows,preservation),
               assignment=detail.strip(),plots=figures or "Charts pending.",resources=resources,
               plain=plain_tuning(tuned), tuning=tuning_section(tuned or {}).strip())
    return re.sub(r"\{\{([a-z]+)\}\}",lambda m:slots[m[1]],template).rstrip()+"\n"
