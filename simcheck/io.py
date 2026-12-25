"""Write/read corpora on disk."""
from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from .corpus import PROMPTS, Item, template_text


def write_corpus(items: list[Item], root: str | Path) -> None:
    root = Path(root)
    (root / "essays").mkdir(parents=True, exist_ok=True)
    (root / "code").mkdir(parents=True, exist_ok=True)
    (root / "templates").mkdir(parents=True, exist_ok=True)
    rows = []
    for it in items:
        sub, ext = ("essays", ".txt") if it.kind == "essay" else ("code", ".py")
        (root / sub / f"{it.doc_id}{ext}").write_text(it.text, encoding="utf-8")
        rows.append({"doc_id": it.doc_id, "kind": it.kind, "prompt": it.prompt, "root": it.root,
                     "copy_type": it.copy_type, "units": json.dumps(sorted(it.units)),
                     "student": it.meta.get("student", "")})
    pd.DataFrame(rows).to_csv(root / "ground_truth.csv", index=False)
    for pid in PROMPTS:
        (root / "templates" / f"{pid}.txt").write_text(template_text(pid), encoding="utf-8")


def read_folder(folder: str | Path, suffix: str) -> list[tuple[str, str]]:
    folder = Path(folder)
    return [(p.stem, p.read_text(encoding="utf-8")) for p in sorted(folder.glob(f"*{suffix}"))]


def load_items(root: str | Path) -> list[Item]:
    root = Path(root)
    gt = pd.read_csv(root / "ground_truth.csv")
    items = []
    for r in gt.itertuples():
        sub, ext = ("essays", ".txt") if r.kind == "essay" else ("code", ".py")
        text = (root / sub / f"{r.doc_id}{ext}").read_text(encoding="utf-8")
        items.append(Item(r.doc_id, r.kind, r.prompt, text, r.root, r.copy_type,
                          frozenset(json.loads(r.units)), {"student": r.student}))
    return items
