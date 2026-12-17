"""Rebuild publication assets from archived public scores, with no training."""
import json
from pathlib import Path

import pymupdf
from PIL import Image

from hyperhyperllm import paper
from hyperhyperllm.reporting import baseline_summary


def test_paper_reports_all_three_seeds(tmp_path, monkeypatch):
    study = json.loads(Path("docs/study.json").read_text(encoding="utf-8"))
    arms = baseline_summary({r["id"]: r for r in study["runs"]}, study["comparisons"])
    study["baseline"] = arms
    monkeypatch.chdir(tmp_path)
    paper.render(study)
    with pymupdf.open("reports/paper.pdf") as doc:
        intro = " ".join(doc[0].get_text().split())
        assert "both direct" in intro and "three seeds" in intro
        assert f'{arms["primary"]["low"]:+.5f}' in intro
        for arm in arms["arms"]:
            assert f'{arm["nll"]:.4f}' in doc[3].get_text()
            assert f'{arm["accuracy"]:.2%}' in doc[3].get_text()
        assert paper.SITE in {link["uri"] for link in doc[3].get_links()}
        assert "AI statement" in doc[-1].get_text()
        assert "Schmidhuber" in doc[-1].get_text()
    for name in ("poster", "social"):
        with Image.open(f"docs/{name}.png") as image:
            assert image.width >= 1200
            image.verify()
