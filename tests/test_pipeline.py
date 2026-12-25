import numpy as np
import pandas as pd
import pytest

from simcheck.corpus import PROMPTS, is_positive, pair_kind, template_text
from simcheck.pipeline import (CODE_METHODS, ESSAY_METHODS, best_threshold, evaluate, prf, recall_by_kind,
                               score_code, score_essays)


@pytest.fixture(scope="module")
def essay_scores(essays):
    byid = {e.doc_id: e for e in essays}
    df, info = score_essays([(e.doc_id, e.text) for e in essays], [template_text(p) for p in PROMPTS])
    df["label"] = [is_positive(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
    df["kind"] = [pair_kind(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
    return df, info


@pytest.fixture(scope="module")
def code_scores(code_items):
    byid = {c.doc_id: c for c in code_items}
    df, info = score_code([(c.doc_id, c.text) for c in code_items])
    df["label"] = [is_positive(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
    df["kind"] = [pair_kind(byid[a], byid[b]) for a, b in zip(df.doc_a, df.doc_b)]
    return df, info


def test_essay_pair_count(essay_scores, essays):
    n = len(essays)
    assert len(essay_scores[0]) == n * (n - 1) // 2


@pytest.mark.parametrize("m", ESSAY_METHODS)
def test_essay_scores_in_unit_interval(essay_scores, m):
    s = essay_scores[0][m]
    assert s.between(0, 1 + 1e-9).all()


@pytest.mark.parametrize("m", CODE_METHODS)
def test_code_scores_in_unit_interval(code_scores, m):
    s = code_scores[0][m]
    assert s.between(0, 1 + 1e-9).all()


@pytest.mark.parametrize("m", ["winnow_containment", "tfidf_cosine", "winnow_jaccard"])
def test_essay_positives_score_higher_on_average(essay_scores, m):
    df = essay_scores[0]
    same = df[df.kind != "different_prompt"]
    assert same[same.label][m].mean() > 2 * same[~same.label][m].mean() or \
        same[same.label][m].mean() - same[~same.label][m].mean() > 0.2


def test_verbatim_essays_near_one(essay_scores):
    df = essay_scores[0]
    assert df[df.kind == "verbatim"].winnow_containment.min() > 0.9


def test_quote_template_filter_lowers_independent_scores(essay_scores):
    df = essay_scores[0]
    ind = df[df.kind == "independent_same_prompt"]
    assert ind.winnow_containment.mean() < ind.winnow_no_filters.mean()


def test_renamed_code_scores_one(code_scores):
    df = code_scores[0]
    assert (df[df.kind == "renamed"].code_ast_functions == 1.0).all()


def test_reordered_code_ast_one(code_scores):
    df = code_scores[0]
    assert (df[df.kind == "reordered"].code_ast_functions == 1.0).all()


def test_normalisation_beats_raw_baseline(code_scores):
    from sklearn.metrics import roc_auc_score
    df = code_scores[0]
    df = df[df.kind != "different_prompt"]
    assert roc_auc_score(df.label, df.code_combined) > roc_auc_score(df.label, df.code_raw_baseline)


def test_combined_is_mean(code_scores):
    df = code_scores[0]
    assert np.allclose(df.code_combined, (df.code_token_winnow + df.code_ast_functions) / 2)


def test_lsh_candidates_subset_of_pairs(essay_scores):
    df, info = essay_scores
    assert df.lsh_candidate.sum() == len({tuple(sorted(p)) for p in info["candidates"]})
    assert df.lsh_candidate.mean() < 0.2


def test_lsh_catches_verbatim(essay_scores):
    df = essay_scores[0]
    assert df[df.kind == "verbatim"].lsh_candidate.all()


@pytest.mark.parametrize("y,p,expected", [
    ([1, 1, 0, 0], [1, 0, 1, 0], (0.5, 0.5, 0.5)),
    ([1, 1, 0, 0], [1, 1, 0, 0], (1.0, 1.0, 1.0)),
    ([1, 1, 0, 0], [0, 0, 0, 0], (0.0, 0.0, 0.0)),
    ([0, 0], [1, 1], (0.0, 0.0, 0.0)),
    ([1, 0, 0, 0], [1, 1, 1, 1], (0.25, 1.0, 0.4)),
])
def test_prf(y, p, expected):
    assert prf(np.array(y), np.array(p)) == pytest.approx(expected)


def test_best_threshold_separable():
    y = np.array([0, 0, 0, 1, 1])
    s = np.array([0.1, 0.2, 0.3, 0.8, 0.9])
    t = best_threshold(y, s)
    assert t == pytest.approx(0.8)
    assert prf(y, s >= t)[2] == 1.0


def test_best_threshold_prefers_conservative_on_tie():
    y = np.array([1, 0])
    s = np.array([0.9, 0.1])
    assert best_threshold(y, s) == pytest.approx(0.9)


def test_evaluate_columns():
    df = pd.DataFrame({"label": [True, False, True, False], "m": [0.9, 0.1, 0.7, 0.4]})
    out = evaluate(df, ["m"], {"m": 0.5})
    assert list(out.columns) == ["method", "threshold", "precision", "recall", "f1", "roc_auc"]
    assert out.loc[0, "f1"] == 1.0 and out.loc[0, "roc_auc"] == 1.0


def test_evaluate_single_class_auc_nan():
    df = pd.DataFrame({"label": [False, False], "m": [0.9, 0.1]})
    assert np.isnan(evaluate(df, ["m"], {"m": 0.5}).loc[0, "roc_auc"])


def test_recall_by_kind():
    df = pd.DataFrame({"kind": ["a", "a", "b"], "m": [0.9, 0.1, 0.8]})
    out = recall_by_kind(df, "m", 0.5).set_index("kind")
    assert out.loc["a", "flag_rate"] == 0.5 and out.loc["b", "flagged"] == 1
