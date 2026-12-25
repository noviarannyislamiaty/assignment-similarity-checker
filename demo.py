"""End-to-end demo on the synthetic Orchid Valley College (fictional) corpus.

1. Generate calibration (seed 7) and test (seed 42) corpora into data/.
2. Score every pair of essays and every pair of Python files.
3. Pick each method's F1-optimal threshold on the CALIBRATION split only.
4. Report precision / recall / F1 / ROC-AUC on the held-out TEST split.
5. Write CSVs, JSON, an HTML side-by-side report and PNG charts to outputs/.
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import pandas as pd  # noqa: E402

from scripts.generate_data import main as generate_data  # noqa: E402
from simcheck.corpus import is_positive, pair_kind  # noqa: E402
from simcheck.io import load_items  # noqa: E402
from simcheck.pipeline import (CODE_METHODS, ESSAY_METHODS, best_threshold, evaluate,  # noqa: E402
                               recall_by_kind, score_code, score_essays)
from simcheck.report import (build_html, code_pair_html, essay_pair_html, pair_matrix,  # noqa: E402
                             plot_distributions, plot_heatmap, plot_roc)

DATA = ROOT / "data"
OUT = ROOT / "outputs"


def score_split(split: str):
    items = load_items(DATA / split)
    byid = {i.doc_id: i for i in items}
    essays = [(i.doc_id, i.text) for i in items if i.kind == "essay"]
    code = [(i.doc_id, i.text) for i in items if i.kind == "code"]
    templates = [p.read_text(encoding="utf-8") for p in sorted((DATA / split / "templates").glob("*.txt"))]
    edf, einfo = score_essays(essays, templates)
    cdf, cinfo = score_code(code)
    for df in (edf, cdf):
        df["label"] = [is_positive(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
        df["kind"] = [pair_kind(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
    return items, edf, einfo, cdf, cinfo


def main() -> None:
    t0 = time.time()
    OUT.mkdir(exist_ok=True)
    generate_data()
    _, cal_e, _, cal_c, _ = score_split("calibration")
    items, edf, einfo, cdf, cinfo = score_split("test")

    thr = {m: best_threshold(cal_e.label.values, cal_e[m].values) for m in ESSAY_METHODS}
    thr.update({m: best_threshold(cal_c.label.values, cal_c[m].values) for m in CODE_METHODS})
    (OUT / "calibrated_thresholds.json").write_text(json.dumps({k: round(v, 4) for k, v in thr.items()}, indent=2))

    em = evaluate(edf, ESSAY_METHODS, thr)
    cm = evaluate(cdf, CODE_METHODS, thr)
    # harder view: same-prompt pairs only (different prompts are trivially dissimilar)
    em_same = evaluate(edf[edf.kind != "different_prompt"], ESSAY_METHODS, thr)
    cm_same = evaluate(cdf[cdf.kind != "different_prompt"], CODE_METHODS, thr)
    rk_e = recall_by_kind(edf, "winnow_containment", thr["winnow_containment"])
    rk_c = recall_by_kind(cdf, "code_combined", thr["code_combined"])

    n_pos = int(edf.label.sum())
    lsh = {"bands": 64, "rows": 2, "approx_jaccard_threshold": round(einfo["lsh_threshold"], 4),
           "total_pairs": int(len(edf)), "candidate_pairs": int(edf.lsh_candidate.sum()),
           "candidate_fraction": round(float(edf.lsh_candidate.mean()), 4),
           "positive_pairs": n_pos,
           "positives_in_candidates": int(edf[edf.label].lsh_candidate.sum()),
           "candidate_recall": round(float(edf[edf.label].lsh_candidate.mean()), 4)}

    edf.sort_values("winnow_containment", ascending=False).to_csv(OUT / "essay_pair_scores.csv", index=False)
    cdf.sort_values("code_combined", ascending=False).to_csv(OUT / "code_pair_scores.csv", index=False)
    em.to_csv(OUT / "metrics_essays.csv", index=False)
    cm.to_csv(OUT / "metrics_code.csv", index=False)
    pd.concat([rk_e.assign(domain="essay", method="winnow_containment"),
               rk_c.assign(domain="code", method="code_combined")]).to_csv(OUT / "flag_rate_by_pair_kind.csv", index=False)
    summary = {
        "test_corpus": {"essays": int(sum(i.kind == "essay" for i in items)),
                        "code_files": int(sum(i.kind == "code" for i in items)),
                        "essay_pairs": int(len(edf)), "essay_positive_pairs": n_pos,
                        "code_pairs": int(len(cdf)), "code_positive_pairs": int(cdf.label.sum())},
        "thresholds_from_calibration": {k: round(v, 4) for k, v in thr.items()},
        "essay_metrics_all_pairs": em.to_dict("records"),
        "essay_metrics_same_prompt": em_same.to_dict("records"),
        "code_metrics_all_pairs": cm.to_dict("records"),
        "code_metrics_same_prompt": cm_same.to_dict("records"),
        "lsh": lsh,
    }
    (OUT / "metrics.json").write_text(json.dumps(summary, indent=2))

    # ---- charts
    e_ids = sorted(einfo["docs"], key=lambda d: (d[1:3], d))
    plot_heatmap(pair_matrix(edf, e_ids, "winnow_containment"), e_ids, [d[1:3] for d in e_ids],
                 str(OUT / "heatmap_essays.png"),
                 f"Essay similarity (winnowing containment), {len(e_ids)} test essays",
                 "winnowing containment")
    c_ids = sorted(cinfo["docs"], key=lambda d: (d[1:3], d))
    plot_heatmap(pair_matrix(cdf, c_ids, "code_combined"), c_ids, [d[1:3] for d in c_ids],
                 str(OUT / "heatmap_code.png"),
                 f"Python code similarity (combined score), {len(c_ids)} test files", "combined score")
    se, sc = edf[edf.kind != "different_prompt"], cdf[cdf.kind != "different_prompt"]
    plot_distributions([
        ("Essay: winnowing containment", se, "winnow_containment", thr["winnow_containment"]),
        ("Essay: TF-IDF cosine", se, "tfidf_cosine", thr["tfidf_cosine"]),
        ("Essay: no quote/template filter", se, "winnow_no_filters", thr["winnow_no_filters"]),
        ("Code: combined (tokens + AST)", sc, "code_combined", thr["code_combined"]),
        ("Code: AST function match", sc, "code_ast_functions", thr["code_ast_functions"]),
        ("Code: raw tokens (no renaming)", sc, "code_raw_baseline", thr["code_raw_baseline"]),
    ], str(OUT / "score_distributions.png"))
    roc_rows = [(m, edf.label.values, edf[m].values, float(em.set_index("method").loc[m, "roc_auc"]))
                for m in ["winnow_containment", "tfidf_cosine", "minhash_jaccard", "winnow_no_filters"]]
    plot_roc(roc_rows, str(OUT / "roc_essays.png"), "ROC, essays (held-out test split)")
    plot_roc([(m, cdf.label.values, cdf[m].values, float(cm.set_index("method").loc[m, "roc_auc"]))
              for m in CODE_METHODS], str(OUT / "roc_code.png"), "ROC, Python code (held-out test split)")

    # ---- HTML report: top flagged pairs plus one hard negative for context
    sections = ["<h2>Essays: highest-scoring pairs</h2>"]
    k = einfo["fingerprinter"].k
    top_e = edf.sort_values("winnow_containment", ascending=False)
    picks = pd.concat([top_e[top_e.kind == kd].head(1) for kd in ["verbatim", "paraphrase", "partial"]]
                      + [top_e[top_e.kind == "independent_same_prompt"].head(1)])
    for _, r in picks.iterrows():
        sections.append(f"<p class='meta'>Ground truth (synthetic): <b>{r.kind}</b></p>")
        sections.append(essay_pair_html(einfo["docs"][r.doc_a], einfo["docs"][r.doc_b], k, r))
    sections.append("<h2>Python code: highest-scoring pairs</h2>")
    top_c = cdf.sort_values("code_combined", ascending=False)
    picks = pd.concat([top_c[top_c.kind == kd].head(1) for kd in ["renamed", "reordered", "partial"]]
                      + [top_c[top_c.kind == "independent_same_prompt"].head(1)])
    for _, r in picks.iterrows():
        sections.append(f"<p class='meta'>Ground truth (synthetic): <b>{r.kind}</b></p>")
        sections.append(code_pair_html(cinfo["fingerprinter"], cinfo["docs"][r.doc_a], cinfo["docs"][r.doc_b], r))
    html = build_html("Orchid Valley College (fictional) - similarity evidence report (synthetic demo)",
                      sections, {"Essay metrics (test split, all pairs)": em,
                                 "Code metrics (test split, all pairs)": cm,
                                 "Essay flag rate by pair kind": rk_e, "Code flag rate by pair kind": rk_c})
    (OUT / "report.html").write_text(html, encoding="utf-8")

    pd.set_option("display.width", 200)
    print("\n== Essay metrics (test split, all pairs) ==")
    print(em.to_string(index=False))
    print("\n== Essay metrics (test split, same-prompt pairs only) ==")
    print(em_same.to_string(index=False))
    print("\n== Code metrics (test split, all pairs) ==")
    print(cm.to_string(index=False))
    print("\n== Code metrics (test split, same-prompt pairs only) ==")
    print(cm_same.to_string(index=False))
    print("\n== Flag rate by pair kind: essays (winnow_containment) ==")
    print(rk_e.to_string(index=False))
    print("\n== Flag rate by pair kind: code (code_combined) ==")
    print(rk_c.to_string(index=False))
    print("\n== MinHash LSH candidate generation (essays) ==")
    print(json.dumps(lsh, indent=2))
    print(f"\nOutputs written to {OUT}  ({time.time() - t0:.1f}s)")


if __name__ == "__main__":
    main()
