"""Releases should preserve media, evidence, and full examples as the study grows."""
from pathlib import Path
import re

from hyperhyperllm.readme import overview, examples, scorecard, render


def test_published_relative_links_resolve_from_their_own_directory():
    for source in (Path("README.md"), *Path("reports").rglob("*.md"), *Path("docs").rglob("*.md")):
        for target in re.findall(r"\]\(([^)]+)\)", source.read_text(encoding="utf-8")):
            if not target.startswith(("http", "#", "mailto:")):
                assert (source.parent / target.split("#")[0]).exists(), (source, target)


def test_incomplete_assignment_is_never_an_outcome():
    assert "pending" in overview({}, [], {"inner":{}, "outer":{}}, {}).lower()
    assert "beat" not in overview({}, [], {"inner":{}, "outer":{}}, {}).lower()


def test_full_primary_finding_precedes_first_seed_example():
    import math
    rows = {rid: {"eval": {"nll": 3, "ppl": 20, "accuracy": .35}} for rid in ("01","02","03","04")}
    pair = {"name": "Prompt", "seeds": [0, 1, 2], "delta": math.log(1.05),
            "values": [.04, .05, .05637]}
    intro = overview(rows, [pair], {}, {})
    assert intro.index("5.00% higher") < intro.index("first training seed")
    assert "3 of the three" not in intro


def test_full_reference_and_outputs_are_escaped():
    rows={key:{"id":key,"name":"arm","eval":{"examples":[
        {"prompt":"Let's start", "reference":"<x>", "output":"abc & end"+key}]}}
          for key in ["01","02","03","04","15","18","19","74","75","79","80","81","L01","L02","L03"]}
    text=examples(rows)
    assert "&lt;x&gt;" in text and "Let&#x27;s start" in text
    for key in rows:
        assert "abc &amp; end"+key in text
    assert "<x>" not in text


def test_control_table_uses_the_archive():
    row={"eval":{"endpoints":{"E10.0":{"nll":4.05,"ppl":57.397,"accuracy":0.001}}}}
    table=scorecard({"01":row})
    assert "4.050" in table and "0.10%" in table and "E10.0" in table
    assert "nan" not in table.lower()


def test_scorecard_reports_measured_alternatives_and_only_selected_scale():
    labels = {"52":"E03.0","53":"E03.0","60":"E16.0","61":"E14.0",
              "68":"E21.0","69":"E22.0","L01":"scale"}
    metric = {"nll": 2.5, "ppl": 12.182, "accuracy": 0.4}
    rows = {rid:{"eval":{"endpoints":{label:metric}}} for rid,label in labels.items()}
    table = scorecard(rows)
    for rid,label in labels.items():
        assert f"[{rid} · {label}](results/{rid}/eval.json)" in table
    assert "L02" not in table and "L03" not in table


def test_unresolved_template_keys_and_missing_content():
    doc=render({},[],{"inner":{},"outer":{}},{},[], "costs", "pairs", "resource table")
    assert "{{" not in doc and "## Live study record" in doc
    assert "uv run hyperhyperllm prepare" in doc
    assert doc.index("## Live study record") < doc.index("## Getting started")
    assert doc.count("- [ ]")==5
    assert "architecture.svg" in doc and "study-pipeline.svg" in doc


def test_paper_links_stay_in_the_introduction_after_regeneration():
    doc = render({}, [], {"inner": {}, "outer": {}}, {}, [], "costs", "pairs", "resource table")
    intro = doc.split("[Interactive explorer]", 1)[0]
    for paper in ("1609.09106", "2312.03051", "2106.06295", "1906.00695",
                  "2209.14733", "2612.25075", "2305.07759"):
        assert f"(https://arxiv.org/abs/{paper})" in intro
    assert "(https://proceedings.mlr.press/v139/lutati21a.html)" in intro
    assert "Jürgen Schmidhuber" in intro
    assert "(https://doi.org/10.1162/neco.1992.4.1.131)" in intro  # Crossref DOI of Neural Computation 4(1):131-139
    assert "[Theta: A Foundation Model of Neural Networks](https://arxiv.org/abs/2612.25075)" in intro
    assert "(https://weightspacelabs.ai/theta/)" in intro
