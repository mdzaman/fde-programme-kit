import json
import pathlib
import importlib.util

ROOT = pathlib.Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("score", ROOT / "01_prerequisites/score.py")
score = importlib.util.module_from_spec(spec)
spec.loader.exec_module(score)


def test_diagnostic_bank_is_valid():
    bank = json.loads((ROOT / "01_prerequisites/diagnostic.json").read_text(encoding="utf-8"))
    assert len(bank["questions"]) == 15
    for q in bank["questions"]:
        assert 0 <= q["answer"] < len(q["options"]) and q["area"] in bank["routing"]


def test_scoring_and_routing():
    bank = json.loads((ROOT / "01_prerequisites/diagnostic.json").read_text(encoding="utf-8"))
    perfect = {q["id"]: q["answer"] for q in bank["questions"]}
    assert score.score(perfect)["ready"] is True
    weak = dict(perfect, py1=3, dk1=2)
    r = score.score(weak)
    assert r["ready"] is False and any("Python" in b for b in r["bootcamp"])


def test_every_folder_has_content():
    for d in ["00_programme", "01_prerequisites", "02_discovery", "03_assessment", "04_governance", "05_business", "06_operations", "07_logistics"]:
        assert any((ROOT / d).glob("*.md")), d
