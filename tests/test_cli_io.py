import json

import pandas as pd

from simcheck.cli import FALLBACK, load_thresholds, main, run_check
from simcheck.corpus import generate_code, generate_essays
from simcheck.io import load_items, read_folder, write_corpus


def test_write_and_load_roundtrip(tmp_path):
    items = generate_essays(seed=9)[:5] + generate_code(seed=9)[:3]
    write_corpus(items, tmp_path)
    back = load_items(tmp_path)
    assert [(i.doc_id, i.text, i.units, i.copy_type) for i in back] == \
        [(i.doc_id, i.text, i.units, i.copy_type) for i in items]
    assert (tmp_path / "templates" / "P1.txt").exists()
    assert len(pd.read_csv(tmp_path / "ground_truth.csv")) == 8


def test_read_folder_sorted(tmp_path):
    (tmp_path / "b.txt").write_text("B")
    (tmp_path / "a.txt").write_text("A")
    (tmp_path / "c.py").write_text("C")
    assert read_folder(tmp_path, ".txt") == [("a", "A"), ("b", "B")]


def test_load_thresholds_fallback(tmp_path):
    assert load_thresholds(tmp_path / "missing.json") == FALLBACK


def test_load_thresholds_file(tmp_path):
    p = tmp_path / "t.json"
    p.write_text(json.dumps({"winnow_containment": 0.3}))
    assert load_thresholds(p)["winnow_containment"] == 0.3


def test_run_check_end_to_end(tmp_path):
    items = generate_essays(seed=11) + generate_code(seed=11)
    write_corpus(items, tmp_path / "data")
    out = tmp_path / "out"
    res = run_check(str(tmp_path / "data" / "essays"), str(tmp_path / "data" / "code"),
                    [str(p) for p in sorted((tmp_path / "data" / "templates").glob("*.txt"))],
                    str(out), {"winnow_containment": 0.2, "code_combined": 0.75})
    assert res["essay_pairs"] == 72 * 71 // 2
    assert res["essay_flagged"] > 0 and res["code_flagged"] > 0
    assert (out / "report.html").read_text().count("not an accusation") == 1
    df = pd.read_csv(out / "essay_pair_scores.csv")
    assert df.winnow_containment.is_monotonic_decreasing


def test_cli_main(tmp_path, capsys):
    d = tmp_path / "e"
    d.mkdir()
    (d / "a.txt").write_text("the same long sentence about solar panels on the school roof today")
    (d / "b.txt").write_text("the same long sentence about solar panels on the school roof today")
    assert main(["check", "--essays", str(d), "--out", str(tmp_path / "o")]) == 0
    out = json.loads(capsys.readouterr().out)
    assert out == {"essay_pairs": 1, "essay_flagged": 1}
