"""HTML side-by-side report and matplotlib charts."""
from __future__ import annotations

import html
from typing import Sequence

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.colors import LinearSegmentedColormap  # noqa: E402
from sklearn.metrics import roc_curve  # noqa: E402

from .align import Match, align_passages, coverage  # noqa: E402

TEXT = "#191919"
MUTED = "#666666"
POS_COLOR = "#f47230"   # copied pairs (orange)
NEG_COLOR = "#257de0"   # independent pairs (blue)
SERIES = ["#257de0", "#f47230", "#00b894", "#f2a600", "#ee7fac"]
SEQ = LinearSegmentedColormap.from_list("seq_blue", ["#ffffff", "#cce3fd", "#84b9f3", "#257de0", "#0e3d7e"])

DISCLAIMER = ("These scores are <b>evidence for a human review, not an accusation</b>. "
              "High similarity can have innocent causes (shared sources, group work that was allowed, "
              "common phrasing, starter code). Always read both submissions and talk to the student "
              "before drawing any conclusion.")


def highlight(text: str, spans: Sequence[tuple[int, int, int]]) -> str:
    """Escape ``text`` and wrap each (start, end, match_id) span in a <mark>.

    Spans must not overlap; they are sorted here.
    """
    out, pos = [], 0
    for s, e, mid in sorted(spans):
        if s < pos:
            raise ValueError("overlapping spans")
        out.append(html.escape(text[pos:s]))
        out.append(f'<mark class="m{mid % 6}" title="match {mid + 1}">{html.escape(text[s:e])}</mark>')
        pos = e
    out.append(html.escape(text[pos:]))
    return "".join(out)


def highlight_lines(source: str, lines: set[int]) -> str:
    rows = []
    for i, line in enumerate(source.splitlines(), 1):
        cls = ' class="hit"' if i in lines else ""
        rows.append(f'<span{cls}><span class="ln">{i:3d}</span> {html.escape(line)}</span>')
    return "\n".join(rows)


CSS = """
body{font-family:system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#191919;margin:24px;max-width:1300px}
h1{font-size:22px;margin-bottom:4px} h2{font-size:18px;margin-top:36px;border-bottom:1px solid #ddd;padding-bottom:4px}
h3{font-size:15px;margin:24px 0 6px}
.note{background:#fff7e6;border:1px solid #f2a600;padding:10px 14px;border-radius:6px;margin:12px 0}
.meta{color:#666;font-size:13px}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.doc{border:1px solid #ddd;border-radius:6px;padding:10px;font-size:13px;line-height:1.5;white-space:pre-wrap;max-height:420px;overflow:auto}
pre.doc{font-family:ui-monospace,Menlo,Consolas,monospace;font-size:12px}
.hit{background:#ffe3cf;display:inline-block;width:100%}
.ln{color:#999;user-select:none}
mark{border-radius:3px;padding:0 1px} .m0{background:#ffd8bf}.m1{background:#cce3fd}.m2{background:#c7f0e4}
.m3{background:#fde9b5}.m4{background:#fbd5e5}.m5{background:#ded6fa}
table{border-collapse:collapse;font-size:13px} td,th{border:1px solid #ddd;padding:4px 8px;text-align:right}
th{background:#f5f5f5} td:first-child,th:first-child{text-align:left}
"""


def _table(df: pd.DataFrame) -> str:
    return df.to_html(index=False, border=0, float_format=lambda x: f"{x:.3f}")


def essay_pair_html(a, b, k: int, score_row: pd.Series) -> str:
    matches: list[Match] = align_passages(a, b, k=k)
    sa = [(m.a_start, m.a_end, i) for i, m in enumerate(matches)]
    sb = [(m.b_start, m.b_end, i) for i, m in enumerate(matches)]
    cov_a = coverage(len(a.text), [(s, e) for s, e, _ in sa])
    cov_b = coverage(len(b.text), [(s, e) for s, e, _ in sb])
    offs = ", ".join(f"#{i + 1}: A[{m.a_start}:{m.a_end}] ~ B[{m.b_start}:{m.b_end}] ({m.n_tokens} words)"
                     for i, m in enumerate(matches[:8]))
    more = f" ... +{len(matches) - 8} more" if len(matches) > 8 else ""
    return f"""
<h3>{html.escape(a.doc_id)} vs {html.escape(b.doc_id)}</h3>
<div class="meta">winnow containment {score_row['winnow_containment']:.3f} | TF-IDF cosine
{score_row['tfidf_cosine']:.3f} | MinHash Jaccard {score_row['minhash_jaccard']:.3f} |
{len(matches)} aligned passages | highlighted share A {cov_a:.0%}, B {cov_b:.0%}</div>
<div class="meta">Offsets: {html.escape(offs)}{more}</div>
<div class="pair"><div class="doc">{highlight(a.text, sa)}</div><div class="doc">{highlight(b.text, sb)}</div></div>
"""


def code_pair_html(cf, a, b, score_row: pd.Series) -> str:
    la, lb = cf.matched_lines(a, b)
    return f"""
<h3>{html.escape(a.doc_id)} vs {html.escape(b.doc_id)}</h3>
<div class="meta">normalised-token winnow {score_row['code_token_winnow']:.3f} | AST function match
{score_row['code_ast_functions']:.3f} | combined {score_row['code_combined']:.3f} | raw-token baseline
{score_row['code_raw_baseline']:.3f}</div>
<div class="pair"><pre class="doc">{highlight_lines(a.source, la)}</pre><pre class="doc">{highlight_lines(b.source, lb)}</pre></div>
"""


def build_html(title: str, sections: list[str], summary_tables: dict[str, pd.DataFrame]) -> str:
    tables = "".join(f"<h3>{html.escape(n)}</h3>{_table(t)}" for n, t in summary_tables.items())
    return f"""<!doctype html><html><head><meta charset="utf-8"><title>{html.escape(title)}</title>
<style>{CSS}</style></head><body>
<h1>{html.escape(title)}</h1>
<div class="note">{DISCLAIMER}</div>
{tables}
{''.join(sections)}
</body></html>"""


# ------------------------------------------------------------------ charts
def _style(ax):
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    for sp in ("left", "bottom"):
        ax.spines[sp].set_color("#bbbbbb")
    ax.tick_params(colors=MUTED, labelsize=9)
    ax.yaxis.label.set_color(TEXT)
    ax.xaxis.label.set_color(TEXT)


def plot_heatmap(matrix: np.ndarray, labels: list[str], groups: list[str], path: str, title: str,
                 cbar_label: str) -> None:
    n = len(labels)
    fig, ax = plt.subplots(figsize=(10, 8.6), dpi=130)
    im = ax.imshow(matrix, cmap=SEQ, vmin=0, vmax=1, interpolation="nearest")
    # group separators
    bounds = [i for i in range(1, n) if groups[i] != groups[i - 1]]
    for bnd in bounds:
        ax.axhline(bnd - 0.5, color="#191919", lw=0.8)
        ax.axvline(bnd - 0.5, color="#191919", lw=0.8)
    starts = [0] + bounds
    ends = bounds + [n]
    ax.set_xticks([(s + e - 1) / 2 for s, e in zip(starts, ends)])
    ax.set_xticklabels([groups[s] for s in starts], fontsize=10, color=TEXT)
    ax.set_yticks([(s + e - 1) / 2 for s, e in zip(starts, ends)])
    ax.set_yticklabels([groups[s] for s in starts], fontsize=10, color=TEXT)
    ax.tick_params(length=0)
    ax.set_title(title, fontsize=13, color=TEXT, loc="left", pad=10)
    cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.02)
    cb.set_label(cbar_label, color=TEXT)
    cb.outline.set_visible(False)
    fig.text(0.01, 0.01, "Each cell = one pair of submissions. Blocks = assignment prompt. "
             "Dark off-diagonal cells are pairs to review by hand.", fontsize=8.5, color=MUTED)
    fig.tight_layout(rect=(0, 0.02, 1, 1))
    fig.savefig(path)
    plt.close(fig)


def plot_distributions(panels: list[tuple[str, pd.DataFrame, str, float]], path: str) -> None:
    """Small multiples: score histogram for copied vs independent pairs (same prompt only)."""
    n = len(panels)
    cols = 3
    rows = int(np.ceil(n / cols))
    fig, axes = plt.subplots(rows, cols, figsize=(13, 3.6 * rows), dpi=130, squeeze=False)
    bins = np.linspace(0, 1, 41)
    for ax, (name, df, col, thr) in zip(axes.flat, panels):
        neg = df.loc[~df.label, col]
        pos = df.loc[df.label, col]
        ax.hist(neg, bins=bins, color=NEG_COLOR, alpha=0.85, label="independent work (same prompt)",
                edgecolor="white", linewidth=0.5)
        ax.hist(pos, bins=bins, color=POS_COLOR, alpha=0.85, label="copied (ground truth)",
                edgecolor="white", linewidth=0.5)
        ax.axvline(thr, color=TEXT, lw=1.2, ls="--", label="calibrated threshold")
        ax.set_yscale("log")
        ax.set_title(f"{name}\nthreshold {thr:.2f} | {len(neg)} independent, {len(pos)} copied pairs",
                     fontsize=10,
                     color=TEXT, loc="left")
        ax.set_xlabel("similarity score", fontsize=9)
        ax.set_ylabel("pairs (log scale)", fontsize=9)
        _style(ax)
    for ax in list(axes.flat)[n:]:
        ax.axis("off")
    fig.suptitle("Score distributions on held-out test corpus (same-prompt pairs only)",
                 fontsize=13, color=TEXT, x=0.01, ha="left")
    handles, labels = axes.flat[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", ncol=3, frameon=False, fontsize=9.5,
               bbox_to_anchor=(0.99, 0.995))
    fig.tight_layout(rect=(0, 0, 1, 0.94))
    fig.savefig(path)
    plt.close(fig)


def plot_roc(curves: list[tuple[str, np.ndarray, np.ndarray, float]], path: str, title: str) -> None:
    fig, ax = plt.subplots(figsize=(6.4, 5.6), dpi=130)
    for i, (name, y, s, auc) in enumerate(curves):
        fpr, tpr, _ = roc_curve(y, s)
        ax.plot(fpr, tpr, lw=2, color=SERIES[i % len(SERIES)], label=f"{name} (AUC {auc:.3f})")
    ax.plot([0, 1], [0, 1], color="#bbbbbb", lw=1, ls=":")
    ax.set_xlabel("false positive rate")
    ax.set_ylabel("true positive rate")
    ax.set_xlim(-0.01, 1)
    ax.set_ylim(0, 1.01)
    ax.set_title(title, fontsize=12, color=TEXT, loc="left")
    ax.legend(fontsize=8.5, frameon=False, loc="lower right")
    _style(ax)
    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def pair_matrix(df: pd.DataFrame, ids: list[str], col: str) -> np.ndarray:
    idx = {d: i for i, d in enumerate(ids)}
    m = np.eye(len(ids))
    for a, b, v in zip(df.doc_a, df.doc_b, df[col]):
        if a in idx and b in idx:
            m[idx[a], idx[b]] = m[idx[b], idx[a]] = v
    return m
