"""Command line: ``python -m simcheck check --essays DIR --code DIR --out DIR``.

Scores real submissions (no ground truth). Default thresholds are the values
calibrated on the synthetic calibration corpus by ``demo.py``; recalibrate
on your own marked examples before relying on them.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from .io import read_folder
from .pipeline import score_code, score_essays
from .report import build_html, code_pair_html, essay_pair_html

DEFAULT_THRESHOLDS_FILE = Path(__file__).resolve().parents[1] / "outputs" / "calibrated_thresholds.json"
FALLBACK = {"winnow_containment": 0.15, "code_combined": 0.75}


def load_thresholds(path: Path | None) -> dict:
    p = path or DEFAULT_THRESHOLDS_FILE
    if p.exists():
        return {**FALLBACK, **json.loads(p.read_text())}
    return dict(FALLBACK)


def run_check(essays: str | None, code: str | None, templates: list[str], out: str,
              thresholds: dict, top: int = 15) -> dict:
    outp = Path(out)
    outp.mkdir(parents=True, exist_ok=True)
    sections, summary, result = [], {}, {}
    if essays:
        docs = read_folder(essays, ".txt")
        tmpl = [Path(t).read_text(encoding="utf-8") for t in templates]
        df, info = score_essays(docs, tmpl)
        thr = thresholds["winnow_containment"]
        df["flag_for_review"] = df["winnow_containment"] >= thr
        df.sort_values("winnow_containment", ascending=False).to_csv(outp / "essay_pair_scores.csv", index=False)
        flagged = df[df.flag_for_review].sort_values("winnow_containment", ascending=False).head(top)
        sections.append(f"<h2>Essays: {len(flagged)} pair(s) at or above {thr:.3f}</h2>")
        k = info["fingerprinter"].k
        for _, r in flagged.iterrows():
            sections.append(essay_pair_html(info["docs"][r.doc_a], info["docs"][r.doc_b], k, r))
        result["essay_pairs"] = len(df)
        result["essay_flagged"] = int(df.flag_for_review.sum())
    if code:
        docs = read_folder(code, ".py")
        df, info = score_code(docs)
        thr = thresholds["code_combined"]
        df["flag_for_review"] = df["code_combined"] >= thr
        df.sort_values("code_combined", ascending=False).to_csv(outp / "code_pair_scores.csv", index=False)
        flagged = df[df.flag_for_review].sort_values("code_combined", ascending=False).head(top)
        sections.append(f"<h2>Code: {len(flagged)} pair(s) at or above {thr:.3f}</h2>")
        for _, r in flagged.iterrows():
            sections.append(code_pair_html(info["fingerprinter"], info["docs"][r.doc_a], info["docs"][r.doc_b], r))
        result["code_pairs"] = len(df)
        result["code_flagged"] = int(df.flag_for_review.sum())
    (outp / "report.html").write_text(build_html("Similarity review report", sections, summary), encoding="utf-8")
    return result


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="simcheck", description=__doc__)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check", help="score a folder of essays (.txt) and/or Python files (.py)")
    c.add_argument("--essays")
    c.add_argument("--code")
    c.add_argument("--template", action="append", default=[], help="teacher boilerplate (repeatable)")
    c.add_argument("--out", default="simcheck_out")
    c.add_argument("--thresholds", type=Path, help="JSON file with method thresholds")
    c.add_argument("--top", type=int, default=15)
    args = ap.parse_args(argv)
    if not args.essays and not args.code:
        ap.error("give --essays and/or --code")
    res = run_check(args.essays, args.code, args.template, args.out, load_thresholds(args.thresholds), args.top)
    print(json.dumps(res, indent=2))
    return 0
