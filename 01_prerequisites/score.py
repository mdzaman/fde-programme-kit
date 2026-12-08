"""Score a diagnostic and route the learner to bootcamp modules.

Usage: python 01_prerequisites/score.py answers.json   where answers.json is {"py1": 0, "git1": 2, ...}
Answer order is shuffled for learners in your form tool; map back to option indexes before scoring.
"""
from __future__ import annotations

import json
import pathlib
import sys

HERE = pathlib.Path(__file__).resolve().parent


def score(answers: dict, bank: dict | None = None) -> dict:
    bank = bank or json.loads((HERE / "diagnostic.json").read_text(encoding="utf-8"))
    qs = bank["questions"]
    right = [q for q in qs if answers.get(q["id"]) == q["answer"]]
    weak = sorted({q["area"] for q in qs if answers.get(q["id"]) != q["answer"]})
    pct = len(right) / len(qs)
    return {"score": round(pct, 3), "ready": pct >= bank["pass_mark"] and "python" not in weak,
            "bootcamp": [bank["routing"][a] for a in weak]}


if __name__ == "__main__":
    print(json.dumps(score(json.loads(pathlib.Path(sys.argv[1]).read_text())), indent=1))
