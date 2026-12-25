import numpy as np
import pandas as pd
import pytest

from simcheck.code import CodeFingerprinter
from simcheck.fingerprint import EssayFingerprinter
from simcheck.report import (DISCLAIMER, build_html, code_pair_html, essay_pair_html, highlight, highlight_lines,
                             pair_matrix, plot_distributions, plot_heatmap, plot_roc)


def test_highlight_escapes_html():
    out = highlight("<b>x</b> & y", [(9, 12, 0)])
    assert "&lt;b&gt;" in out and "<mark" in out and "&amp;" in out


def test_highlight_order_independent():
    t = "abcdefghij"
    assert highlight(t, [(5, 7, 1), (0, 2, 0)]) == highlight(t, [(0, 2, 0), (5, 7, 1)])


def test_highlight_overlap_raises():
    with pytest.raises(ValueError):
        highlight("abcdef", [(0, 3, 0), (2, 4, 1)])


def test_highlight_no_spans_is_escape():
    assert highlight("a<b", []) == "a&lt;b"


def test_highlight_lines_marks_hits():
    out = highlight_lines("a = 1\nb = 2\n", {2})
    assert out.count('class="hit"') == 1


def test_build_html_contains_disclaimer():
    html = build_html("T", ["<p>x</p>"], {"m": pd.DataFrame({"a": [1.0]})})
    assert "not an accusation" in html and DISCLAIMER in html and "<table" in html


def test_essay_pair_html_highlights_shared_passage():
    fp = EssayFingerprinter()
    shared = "public libraries give older residents free internet and quiet study rooms every day"
    a = fp.build("A", "Intro text here. " + shared + ". The end.")
    b = fp.build("B", "Another opening line. " + shared + ". Bye now.")
    row = pd.Series({"winnow_containment": 1.0, "tfidf_cosine": 0.5, "minhash_jaccard": 0.4})
    html = essay_pair_html(a, b, 5, row)
    assert html.count("<mark") == 2 and "Offsets" in html


def test_code_pair_html():
    cf = CodeFingerprinter(k=8)
    src = "def f(xs):\n    t = 0\n    for x in xs:\n        t += x\n    return t\n"
    a, b = cf.build("a", src), cf.build("b", src.replace("xs", "ys"))
    row = pd.Series({"code_token_winnow": 1.0, "code_ast_functions": 1.0, "code_combined": 1.0,
                     "code_raw_baseline": 0.2})
    html = code_pair_html(cf, a, b, row)
    assert html.count('class="hit"') == 10


def test_pair_matrix_symmetric():
    df = pd.DataFrame({"doc_a": ["x", "x"], "doc_b": ["y", "z"], "s": [0.5, 0.2]})
    m = pair_matrix(df, ["x", "y", "z"], "s")
    assert np.allclose(m, m.T) and m[0, 1] == 0.5 and np.allclose(np.diag(m), 1)


def test_plots_write_png(tmp_path):
    m = np.eye(4)
    plot_heatmap(m, list("abcd"), ["P1", "P1", "P2", "P2"], str(tmp_path / "h.png"), "t", "c")
    df = pd.DataFrame({"label": [True, False, False, True], "s": [0.9, 0.1, 0.2, 0.8]})
    plot_distributions([("x", df, "s", 0.5)], str(tmp_path / "d.png"))
    plot_roc([("x", df.label.values, df.s.values, 1.0)], str(tmp_path / "r.png"), "roc")
    for f in ("h.png", "d.png", "r.png"):
        data = (tmp_path / f).read_bytes()
        assert data[:8] == b"\x89PNG\r\n\x1a\n" and len(data) > 5000
