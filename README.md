# Assignment Similarity & Code Plagiarism Checker

**Client (fictional):** Orchid Valley College (fictional), Writing 101 and CS 110 teaching team.

> **Scores are evidence for a human review, not an accusation.**
> A high score means "a teacher should read these two submissions side by side".
> It does not prove misconduct. Shared course readings, permitted group work,
> common phrasing, starter code and short exercises that have only a few sensible
> solutions all produce similarity. Always read both submissions and talk with the
> student before drawing any conclusion. Every HTML report starts with this notice.

## Client problem

Teachers at Orchid Valley College (fictional) mark around 70 essays and 50 Python
assignments per term per section. They wanted to:

- find essays that copy each other verbatim, with light paraphrasing ("synonym spinning"), or only in part;
- **not** flag students for properly quoting the same course reading, or for pasting the teacher's assignment header;
- find Python homework that was copied and then disguised by renaming variables, reordering functions and rewriting comments;
- see *where* the overlap is (side by side, highlighted, with character offsets), not just a number;
- know how reliable each method is before using it.

## Solution

An offline Python package, `simcheck`, with no network calls and no LLM:

| Domain | Method | What it catches |
|---|---|---|
| Essays | Word 5-gram shingling + **winnowing** fingerprints (MOSS-style, Schleimer et al. 2003), containment score | verbatim and partial copies, robust to case, punctuation and spacing |
| Essays | **MinHash** (128 seeded hashes) + **LSH** banding (64 x 2) | scales to large classes by only comparing candidate pairs |
| Essays | **TF-IDF** (1-2 grams) cosine | light paraphrases that break exact n-grams |
| Essays | Aligned passages | maximal shared passages with character offsets in both originals |
| Essays | Filters | text inside double quotes is skipped (shingles never cross a quote); shingles found in the teacher's template are dropped |
| Code | `tokenize` stream with identifiers -> `ID`, literals -> `STR`/`NUM`, comments and docstrings removed, then winnowing | renamed variables, changed comments |
| Code | `ast` per-function canonical hash (names -> `v0, v1, ...` by first use, strings blanked), multiset Dice | renamed **and** reordered functions |
| Code | Combined = mean of the two above | |
| Code | Raw-token baseline (no renaming) | shown for comparison only |

A synthetic corpus generator creates essays and code with **ground-truth pairs**
(verbatim copy, paraphrase-lite with synonym swaps, partial copy, renamed-variable
code, reordered code, partial code copy, and independent work on the same prompt),
so each method's precision, recall, F1 and ROC-AUC can be measured.

## Architecture

```
                 data/<split>/essays/*.txt      data/<split>/code/*.py
                 data/<split>/templates/*.txt   data/<split>/ground_truth.csv
                          |                                |
          text.py: NFKC + casefold,               code.py: tokenize -> ID/STR/NUM,
          quote spans skipped, offsets kept       comments/docstrings dropped;
                          |                       ast -> canonical function hashes
          fingerprint.py: k-gram shingles                  |
          (template shingles removed) -> winnow   winnow over token k-grams (k=15)
             |              |            |                 |
        minhash.py      align.py     TF-IDF        token containment + AST Dice
        MinHash + LSH   passages     cosine                |
             \______________|____________/                  |
                            v                               v
                 pipeline.py: pairwise scores, thresholds, P/R/F1, ROC-AUC
                            |
                 report.py: report.html (side by side, highlighted), CSV, PNG charts
```

Files: `simcheck/` (package), `scripts/generate_data.py` (synthetic data, fixed seeds),
`demo.py` (end-to-end run), `tests/` (pytest), `outputs/` (demo results).

## How to run

```bash
pip install -r requirements.txt
python demo.py                 # ~3 s on CPU: generates data/, writes outputs/
python -m pytest -q            # 181 tests

# Check your own folders (no ground truth needed):
python -m simcheck check --essays path/to/essays --template path/to/prompt.txt \
                         --code path/to/py_files --out review_out
```

`demo.py` picks every method's F1-optimal threshold on a **calibration** corpus
(seed 7) and reports metrics on a separate **test** corpus (seed 42), so the
numbers below are not tuned on the data they are reported on. The thresholds are
saved to `outputs/calibrated_thresholds.json` and used by the CLI by default.
For real classes, recalibrate on a few pairs your team has already reviewed.

## Measured demo results (real output of `python demo.py`)

Test corpus: 72 essays (4 prompts, 2,556 pairs, 54 copied pairs) and 48 Python
files (3 tasks, 1,128 pairs, 30 copied pairs). Full console output is in
`outputs/demo_output.txt`.

**Essays (test split, all pairs)**

```
            method  threshold  precision  recall     f1  roc_auc
winnow_containment     0.1818     1.0000  0.9815 0.9907   1.0000
    winnow_jaccard     0.0560     1.0000  1.0000 1.0000   1.0000
   minhash_jaccard     0.0938     1.0000  1.0000 1.0000   1.0000
      tfidf_cosine     0.4790     1.0000  0.9815 0.9907   1.0000
 winnow_no_filters     0.4522     0.8154  0.9815 0.8908   0.9995
```

The ablation `winnow_no_filters` (same winnowing, but quotes and the teacher
template are *not* ignored) drops precision from 1.00 to 0.82: about 1 in 5 of its
flags would have pointed a teacher at students who only quoted the same reading.

**Python code (test split, all pairs)**

```
            method  threshold  precision  recall     f1  roc_auc
 code_token_winnow     0.7738     0.9524  0.6667 0.7843   0.9900
code_ast_functions     1.0000     1.0000  0.6667 0.8000   0.9988
     code_combined     0.5100     0.8387  0.8667 0.8525   0.9984
 code_raw_baseline     0.1600     0.4889  0.7333 0.5867   0.9711
```

**Flag rate by pair type at the calibrated threshold**

```
essays (winnow_containment)            code (code_combined)
kind                     pairs flagged kind                     pairs flagged
different_prompt          1944       0 different_prompt          768       0
independent_same_prompt    558       0 independent_same_prompt   330       5
paraphrase                  12      12 partial                     6       3
paraphrase+partial           6       5 partial+renamed             3       2
paraphrase+verbatim          4       4 partial+reordered           1       1
partial                     15      15 renamed                     9       9
partial+verbatim             5       5 renamed+reordered           2       2
verbatim                    12      12 reordered                   9       9
```

**MinHash LSH candidate generation (essays):** 66 of 2,556 pairs (2.6%) became
candidates and they contained 52 of the 54 copied pairs (recall 0.963), so a large
class would need about 39 times fewer detailed comparisons (2,556 / 66).

What this means in plain words: every renamed or reordered code copy was found;
partial code copies (2 of 4 functions copied) are the hard case: 6 of 10 such pairs
were flagged, and the same threshold also flagged 5 of 330 independent pairs (1.5%).
Short exercises often have only a few natural solutions, which is exactly why these
scores must go to a human reviewer.

### Outputs

| File | Content |
|---|---|
| `outputs/report.html` | side-by-side report: highlighted aligned passages with offsets (essays), highlighted matching lines (code), metrics tables, disclaimer |
| `outputs/essay_pair_scores.csv`, `outputs/code_pair_scores.csv` | every pair with every method's score, label and pair kind |
| `outputs/metrics.json`, `metrics_essays.csv`, `metrics_code.csv`, `flag_rate_by_pair_kind.csv` | evaluation |
| `outputs/heatmap_essays.png`, `outputs/heatmap_code.png` | similarity heatmaps grouped by prompt |
| `outputs/score_distributions.png` | copied vs independent score histograms with thresholds |
| `outputs/roc_essays.png`, `outputs/roc_code.png` | ROC curves per method |

## What is tested vs not tested

**Tested (181 pytest tests, all passing):** quote-span detection and offset-preserving
normalisation; shingling and the winnowing guarantee (any shared run of k+w-1 words
shares a fingerprint, checked on 8 random cases plus the published example);
template and quote filtering; MinHash estimation error against true Jaccard (< 0.1)
and LSH banding; passage alignment with exact offsets; code token normalisation,
renaming/comment/docstring invariance and AST function hashing under renaming and
reordering; corpus determinism, ground-truth logic and that every generated code
variant parses; pairwise scoring, P/R/F1, thresholding and ROC-AUC; HTML escaping
and highlighting; PNG creation; CSV/JSON IO and the CLI end to end.

During development the tests caught a real bug: a first MinHash version
(`(a*x + b) mod p` with 32-bit `a`) produced strongly correlated hash functions
(estimation errors up to 0.2). It was replaced by seeded splitmix64 hashing.

**Not tested / limitations:**

- All metrics come from **synthetic** essays and code produced by templates. Real
  student writing is more varied; real precision and recall will be lower. Treat the
  numbers as a sanity check of the method, not a promise.
- Heavy paraphrasing, translation ("copy, translate, translate back") and AI-generated
  text are **not** detected; this is a copy-between-submissions checker only. There is
  no comparison against the internet or published sources.
- Code support is Python only. Logic-preserving rewrites (for-loop to while-loop,
  extracting helpers, inlining) defeat the AST hash and reduce the token score.
- Quote skipping relies on double quotes; block quotes without quote marks and
  single-quoted passages are compared as normal text. Quotes longer than 600
  characters are not skipped.
- The thresholds were chosen on synthetic data. Recalibrate before use.
- No LLM is used anywhere, so there is no LLM adapter to test.
- The HTML report was checked for content and escaping in tests, not for visual
  layout in every browser.
