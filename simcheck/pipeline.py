"""Pairwise scoring of a class's essays and code, plus evaluation helpers."""
from __future__ import annotations

from itertools import combinations
from typing import Sequence

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import roc_auc_score
from sklearn.metrics.pairwise import cosine_similarity

from .code import CodeFingerprinter
from .fingerprint import EssayFingerprinter, containment
from .minhash import LSHIndex, MinHasher

ESSAY_METHODS = ["winnow_containment", "winnow_jaccard", "minhash_jaccard", "tfidf_cosine",
                 "winnow_no_filters"]
CODE_METHODS = ["code_token_winnow", "code_ast_functions", "code_combined", "code_raw_baseline"]


def score_essays(docs: Sequence[tuple[str, str]], templates: Sequence[str] = (), k: int = 5,
                 w: int = 4, num_perm: int = 128, bands: int = 64, rows: int = 2,
                 seed: int = 1) -> tuple[pd.DataFrame, dict]:
    """Score every pair of essays. ``docs`` = [(doc_id, text), ...].

    Returns a DataFrame (one row per pair) and a dict with the built documents,
    the TF-IDF matrix and LSH candidate pairs.
    """
    fp = EssayFingerprinter(k=k, w=w, ignore_quotes=True)
    for t in templates:
        fp.add_template(t)
    raw_fp = EssayFingerprinter(k=k, w=w, ignore_quotes=False)  # ablation: no filters
    built = {d: fp.build(d, t) for d, t in docs}
    raw = {d: raw_fp.build(d, t) for d, t in docs}
    ids = [d for d, _ in docs]

    mh = MinHasher(num_perm=num_perm, seed=seed)
    sigs = {d: mh.signature(built[d].shingle_set) for d in ids}
    lsh = LSHIndex(bands=bands, rows=rows)
    for d in ids:
        lsh.add(d, sigs[d])
    cands = lsh.candidate_pairs()

    # TF-IDF over the filtered token stream (quotes removed, template words kept
    # but down-weighted by IDF since every essay contains them)
    corpus = [" ".join(built[d].words) for d in ids]
    vec = TfidfVectorizer(ngram_range=(1, 2), sublinear_tf=True, min_df=1)
    X = vec.fit_transform(corpus)
    cos = cosine_similarity(X)
    index = {d: i for i, d in enumerate(ids)}

    rows_out = []
    for a, b in combinations(ids, 2):
        A, B = built[a], built[b]
        rows_out.append({
            "doc_a": a, "doc_b": b,
            "winnow_containment": EssayFingerprinter.winnow_containment(A, B),
            "winnow_jaccard": EssayFingerprinter.winnow_jaccard(A, B),
            "minhash_jaccard": MinHasher.estimate(sigs[a], sigs[b]),
            "tfidf_cosine": float(cos[index[a], index[b]]),
            "winnow_no_filters": containment(raw[a].fp_set, raw[b].fp_set),
            "lsh_candidate": (a, b) in cands or (b, a) in cands,
        })
    df = pd.DataFrame(rows_out)
    return df, {"docs": built, "candidates": cands, "lsh_threshold": lsh.threshold,
                "fingerprinter": fp}


def score_code(docs: Sequence[tuple[str, str]], k: int = 15, w: int = 4) -> tuple[pd.DataFrame, dict]:
    cf = CodeFingerprinter(k=k, w=w)
    built = {d: cf.build(d, s) for d, s in docs}
    ids = [d for d, _ in docs]
    rows_out = []
    for a, b in combinations(ids, 2):
        A, B = built[a], built[b]
        tw = CodeFingerprinter.token_containment(A, B)
        af = CodeFingerprinter.ast_function_dice(A, B)
        rows_out.append({"doc_a": a, "doc_b": b, "code_token_winnow": tw, "code_ast_functions": af,
                         "code_combined": (tw + af) / 2.0, "code_raw_baseline": CodeFingerprinter.raw_jaccard(A, B)})
    return pd.DataFrame(rows_out), {"docs": built, "fingerprinter": cf}


def prf(y_true: np.ndarray, y_pred: np.ndarray) -> tuple[float, float, float]:
    y_true = np.asarray(y_true, bool)
    y_pred = np.asarray(y_pred, bool)
    tp = int((y_true & y_pred).sum())
    fp = int((~y_true & y_pred).sum())
    fn = int((y_true & ~y_pred).sum())
    p = tp / (tp + fp) if tp + fp else 0.0
    r = tp / (tp + fn) if tp + fn else 0.0
    f = 2 * p * r / (p + r) if p + r else 0.0
    return p, r, f


def best_threshold(y_true: np.ndarray, scores: np.ndarray) -> float:
    """Threshold maximising F1 (ties -> higher threshold, i.e. more conservative)."""
    cands = np.unique(np.round(scores, 6))
    best_t, best_f = 1.0, -1.0
    for t in cands:
        f = prf(y_true, scores >= t)[2]
        if f > best_f or (f == best_f and t > best_t):
            best_t, best_f = float(t), f
    return best_t


def evaluate(df: pd.DataFrame, methods: Sequence[str], thresholds: dict[str, float],
             label_col: str = "label") -> pd.DataFrame:
    y = df[label_col].to_numpy(bool)
    out = []
    for m in methods:
        s = df[m].to_numpy(float)
        p, r, f = prf(y, s >= thresholds[m])
        auc = roc_auc_score(y, s) if 0 < y.sum() < len(y) else float("nan")
        out.append({"method": m, "threshold": round(thresholds[m], 4), "precision": round(p, 4),
                    "recall": round(r, 4), "f1": round(f, 4), "roc_auc": round(float(auc), 4)})
    return pd.DataFrame(out)


def recall_by_kind(df: pd.DataFrame, method: str, threshold: float) -> pd.DataFrame:
    g = df.assign(flag=df[method] >= threshold).groupby("kind")
    return g.agg(pairs=("flag", "size"), flagged=("flag", "sum")).assign(
        flag_rate=lambda x: (x.flagged / x.pairs).round(4)).reset_index()
