"""Releases should preserve media, evidence, and full examples as the study grows."""
from pathlib import Path

from hyperhyperllm.readme import overview, examples, scorecard, render


def test_incomplete_assignment_is_never_an_outcome():
    assert "pending" in overview({}, [], {"inner":{}, "outer":{}}, {}).lower()
    assert "beat" not in overview({}, [], {"inner":{}, "outer":{}}, {}).lower()


def test_full_reference_and_outputs_are_escaped():
    rows={key:{"id":key,"name":"arm","eval":{"examples":[
        {"prompt":"Let's start", "reference":"<x>", "output":"abc & end"+key}]}}
          for key in ["01","02","03","04","15","18","19","74","75","79","80","81"]}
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


def test_unresolved_template_keys_and_missing_content():
    doc=render({},[],{"inner":{},"outer":{}},{},[], "costs", "pairs", "resource table")
    assert "{{" not in doc and "## Live study record" in doc
    assert "uv run hyperhyperllm prepare" in doc
    assert doc.index("## Live study record") < doc.index("## Getting started")
    assert doc.count("- [ ]")==5
    assert "architecture.svg" in doc and "study-pipeline.svg" in doc
