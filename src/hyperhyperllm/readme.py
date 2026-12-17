"""Assemble the public guide from a stable template and the measured study records."""
import html
import math
import re

from . import crossover
from .reporting import baseline_summary, headline, main_table, seed_table, swap_range, tuning_section
from .study import ROOT

SITE = "https://burnycoder.github.io/HyperHyperLLM-hyperhypernetwork-for-language-generation/"


def opening(result, rows, preservation, interventions=None, tuned=None):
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
        lines.append("**Starting values alone moved loss by a similar amount.** The two direct models differ "
                     "only in their starting weights, which have the same per-tensor scale. Starting from "
                     f"HyperHyperLLM’s initial decoder lowered loss on all three seeds, by {min(start):.4f} to "
                     f"{max(start):.4f} nats per token. Effects of the main comparison’s size can therefore "
                     "arise from initialization alone. [Independent audit](reports/reviews/13-independent-audit.md)")
    if result.get("reversal"):
        tuned_rows = (tuned or {}).get("contrasts", [])
        after = (" When every model received the same learning-rate search on development stories, all three "
                 "baselines again beat HyperHyperLLM ([equal tuning](#does-the-ranking-survive-equal-learning-rate-tuning))."
                 if len(tuned_rows) == 3 and all(c["verdict"] == "contradicts lower NLL" for c in tuned_rows) else "")
        lines.append("**Did tuning change the ranking?** " + result["reversal"] + after +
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
            "**Did the generated weights use context?** Only weakly, unless the generators rebuilt weights at "
            f"every token. There, [swapping their input between stories](results/analysis.json) raised loss by "
            f"{token['low']:+.2f} to {token['high']:+.2f} nats per token, on {_share(token)} story pairs. "
            "Swapping the opening given to the "
            f"prompt-conditioned two-generator models changed loss by only {prompt['low']:+.4f} to "
            f"{prompt['high']:+.4f} nats per token, raising it on {min(prompt['raised'])/prompt['units']:.0%}–"
            f"{max(prompt['raised'])/prompt['units']:.0%} of pairs"
            + (f" (dense generators: at most {dense['high']:+.4f})" if dense else "") +
            ". So at the registered learning rate the prompt-conditioned decoders were nearly the same for "
            "every story, and the main comparison is between differently parameterized, almost static "
            "decoders. The decoder still saw the original text in every swap." + _swap_growth(tuned))
    if preservation.get("verdict") == "contradicted":
        lines.append("**Could we rebuild trained models instead?** After two rounds of [weight reconstruction]"
                     "(#what-survives-reconstruction), the models failed the prespecified test for preserving "
                     "prediction quality. In a post hoc follow-up, shared starting values explained most of the "
                     "unusually close first-round fits.")
    return "\n\n".join(lines)


def overview(rows, comparisons, assignments, preservation, interventions=None, *, show_primary=True, tuned=None):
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
                     + _dense_caveat(rows, interventions, tuned))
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


def _swap_growth(tuned):
    """How the two-generator prompt swap changes at the rate the tuning selected."""
    pick = ((tuned or {}).get("selection", {}).get("primary") or {}).get("two")
    swaps = [v for k, v in (tuned or {}).get("swaps", {}).items()
             if k.endswith("-E11.0") and pick and v["lr"] == pick["lr"]]
    if not swaps:
        return ""
    return (f" Prompt use grew with the learning rate: at the two-generator model’s tuned rate ({pick['lr']:g}) "
            f"the swap raised loss by {min(v['delta'] for v in swaps):+.4f} to {max(v['delta'] for v in swaps):+.4f}. "
            "[By rate](#does-the-ranking-survive-equal-learning-rate-tuning)")


def _share(swap):
    """How many swap pairs got worse in each fit, without repeating identical counts."""
    low, high, units = min(swap["raised"]), max(swap["raised"]), swap["units"]
    if low == high == units:
        return f"all {units:,}"
    return f"{low:,}–{high:,} of {units:,}" if low != high else f"{low:,} of {units:,}"


def _dense_caveat(rows, interventions, tuned=None):
    """Keep the parameter count separate from the size of the decoder that makes predictions."""
    swap = swap_range(interventions, "E23")
    # The direct model optimizes exactly the decoder, so its count is the decoder size.
    decoder = rows["02"]["train"]["params"]
    ratio = rows["68"]["train"]["params"] / decoder
    text = (f"The dense generators trained {ratio:.0f} times as many parameters as the direct model, "
            f"but they still emitted a {decoder:,}-weight decoder of the same shape. ")
    if swap:
        text += (f"Swapping their prompts changed loss by at most {swap['high']:+.4f} nats per token, "
                 "so the extra parameters did not produce a prompt-dependent decoder. ")
    text += "Larger capacity therefore does not explain the gain by itself. " + _dense_tuning(tuned)
    return text + ("[Dense comparison](reports/reviews/09-dense-and-scaling.md) · "
                   "[Independent audit](reports/reviews/13-independent-audit.md)")


def _dense_tuning(tuned):
    """Before tuning: the untested optimization explanation. After: what equal tuning showed."""
    h3 = (tuned or {}).get("hypotheses", {}).get("H3")
    dense = (tuned or {}).get("arms", {}).get("dense", {})
    if not h3 or "one" not in dense:
        return ("One untested explanation is optimization: with Adam, the output projection alone can move a "
                "weight emitted by the one-generator dense model up to eight times further per step than a "
                "directly trained weight at the same learning rate, before counting updates to the prompt "
                "encoder. The [learning-rate amendment](reports/amendment-tuning.md) tests this by tuning "
                "every arm. ")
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
            f"{one['test']:.4f} at {one['lr']:g}, against {direct0:.4f} for the direct model on that seed"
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


def render(rows,comparisons,assignments,preservation,plots,progress,contrast,resources,interventions=None,tuned=None):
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
    result = baseline_summary(rows, comparisons)
    slots=dict(opening=opening(result, rows, preservation, interventions, tuned),
               overview=overview(rows,comparisons,assignments,preservation,interventions,show_primary=not result,tuned=tuned), motion=media,
               progress=progress.strip(), seeds=seed_table(rows, comparisons, include_main=not result).strip(), scorecard=scorecard(rows),
               contrast=(headline(comparisons)+contrast).strip(),
               examples=examples(rows), preservation=stage_results(rows,preservation),
               assignment=detail.strip(),plots=figures or "Charts pending.",resources=resources,
               plain=plain_tuning(tuned), tuning=tuning_section(tuned or {}).strip())
    return re.sub(r"\{\{([a-z]+)\}\}",lambda m:slots[m[1]],template).rstrip()+"\n"
