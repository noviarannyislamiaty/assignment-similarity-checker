"""Synthetic corpus generator with ground-truth plagiarism pairs.

Everything here is invented for Orchid Valley College (fictional). Essays are
template-generated sentences; code files are assembled from several
implementation variants per function, so independent students on the same
prompt genuinely differ while copies keep the structure of their source.
"""
from __future__ import annotations

import random
import re
from dataclasses import dataclass, field

COLLEGE = "Orchid Valley College (fictional)"

# --------------------------------------------------------------------- essays
PROMPTS = {
    "P1": {
        "title": "How can renewable energy change life in small towns?",
        "nouns": ["solar panels", "wind turbines", "the local grid", "energy bills", "battery storage",
                  "rooftop systems", "the town council", "farmers", "small businesses", "power cuts",
                  "clean electricity", "heat pumps", "the school roof", "community funds"],
        "quotes": ["A town that makes its own power writes its own future, because every panel on a roof is a small vote for independence",
                   "Energy that is produced close to home keeps money, jobs and decisions inside the community that pays for it"],
        "author": "Mara Ellison (fictional)",
    },
    "P2": {
        "title": "What is the role of public libraries in the digital age?",
        "nouns": ["public libraries", "e-books", "study rooms", "librarians", "free internet",
                  "reading clubs", "local archives", "digital skills", "older residents", "students",
                  "quiet spaces", "the catalogue", "printed books", "after-school programs"],
        "quotes": ["A library is the one room in the city where every visitor is welcome to stay as long as they like without buying anything",
                   "When information moves online the library becomes the bridge between people who are connected and people who are not"],
        "author": "Tomas Reyvald (fictional)",
    },
    "P3": {
        "title": "Do urban gardens improve community health?",
        "nouns": ["urban gardens", "fresh vegetables", "neighbours", "empty lots", "compost bins",
                  "school children", "rainwater barrels", "physical activity", "local volunteers",
                  "food prices", "green space", "the harvest", "raised beds", "mental rest"],
        "quotes": ["Soil shared between neighbours grows more than food, it grows the habit of looking after one another every single week",
                   "A garden on an empty lot turns a place people avoid into a place people visit with their children after school"],
        "author": "Ines Valcourt (fictional)",
    },
    "P4": {
        "title": "How does public transport shape city life?",
        "nouns": ["public buses", "the tram line", "commuters", "traffic jams", "bike lanes",
                  "night routes", "ticket prices", "air quality", "the city centre", "train stations",
                  "older passengers", "car ownership", "travel times", "bus drivers"],
        "quotes": ["A city is only as open as its cheapest ticket, and a bus that never comes is a door that stays closed to the poor",
                   "Every reliable route adds hours to the week of a commuter that would otherwise be spent waiting in traffic alone"],
        "author": "Dev Okonkwo-Hart (fictional)",
    },
}

ADJ = ["important", "useful", "difficult", "expensive", "common", "simple", "serious", "clear",
       "strong", "small", "large", "careful", "modern", "practical", "rare", "helpful"]
VERB = ["improve", "support", "change", "reduce", "increase", "protect", "shape", "affect",
        "help", "limit", "encourage", "create", "strengthen", "replace"]
GEN = ["people", "families", "the community", "young people", "local leaders", "many residents",
       "the government", "visitors", "workers", "researchers"]
CONN = ["However", "In addition", "For example", "As a result", "On the other hand",
        "Moreover", "In my view", "Therefore", "At the same time", "Finally"]
TIME = ["every year", "in the long run", "over time", "during winter", "in recent years",
        "after a few months", "today", "in the future"]
SYNONYMS = {
    "important": "significant", "useful": "valuable", "difficult": "hard", "expensive": "costly",
    "common": "frequent", "simple": "basic", "serious": "major", "clear": "obvious",
    "strong": "powerful", "small": "little", "large": "big", "careful": "cautious",
    "modern": "contemporary", "practical": "realistic", "rare": "unusual", "helpful": "beneficial",
    "improve": "enhance", "support": "back", "change": "alter", "reduce": "lower",
    "increase": "raise", "protect": "defend", "shape": "form", "affect": "influence",
    "help": "assist", "limit": "restrict", "encourage": "motivate", "create": "build",
    "strengthen": "reinforce", "replace": "substitute", "people": "individuals",
    "families": "households", "however": "nevertheless", "moreover": "furthermore",
    "therefore": "thus", "finally": "lastly", "many": "numerous", "shows": "demonstrates",
    "believe": "think", "because": "since", "often": "frequently", "also": "additionally",
}

SENT_TEMPLATES = [
    "{C}, {n1} can {v} {g} {t}.",
    "I believe that {n1} are {a} because they {v} {n2}.",
    "Many writers argue that {n1} will {v} {g}, but the evidence is {a}.",
    "When {g} talk about {n1}, they often mention {n2} and {n3}.",
    "{C}, it is {a} to see how {n1} {v} {n2} {t}.",
    "One {a} reason is that {n1} {v} the daily routine of {g}.",
    "The link between {n1} and {n2} is {a} for {g}.",
    "Without {n1}, {g} would find it {a} to {v} {n2}.",
    "{C}, a {a} plan for {n1} could {v} {n2} {t}.",
    "Some critics say {n1} are too {a}, yet they still {v} {g}.",
    "My own experience shows that {n1} {v} {n2} more than {n3}.",
    "If {g} invest in {n1}, they may {v} {n2} {t}.",
    "It is also {a} that {n1} {v} the way {g} think about {n2}.",
    "A survey of {g} suggested that {n1} {v} {n2} {t}.",
]


def _sentence(rng: random.Random, nouns: list[str]) -> str:
    tpl = rng.choice(SENT_TEMPLATES)
    n1, n2, n3 = rng.sample(nouns, 3)
    s = tpl.format(C=rng.choice(CONN), n1=n1, n2=n2, n3=n3, v=rng.choice(VERB),
                   a=rng.choice(ADJ), g=rng.choice(GEN), t=rng.choice(TIME))
    return s[0].upper() + s[1:]


def template_text(prompt_id: str) -> str:
    """Teacher-provided assignment header that every student pastes in."""
    p = PROMPTS[prompt_id]
    return (f"{COLLEGE} - Writing 101. Assignment {prompt_id[1:]}: {p['title']} "
            "Write between three and five paragraphs. In your essay, describe the current situation "
            "in a town or city you know, explain at least two benefits and one drawback, and suggest "
            "one realistic step that local leaders could take next year. Support every claim with "
            "evidence and cite your sources at the end of the essay.")


def write_paragraphs(rng: random.Random, prompt_id: str, n_par: int | None = None) -> list[str]:
    """Independent student writing. Many students quote the same course reading."""
    p = PROMPTS[prompt_id]
    n_par = n_par or rng.randint(3, 5)
    pars = []
    for _ in range(n_par):
        pars.append(" ".join(_sentence(rng, p["nouns"]) for _ in range(rng.randint(3, 5))))
    for q in p["quotes"]:
        if rng.random() < 0.6:  # properly quoted source
            k = rng.randrange(n_par)
            pars[k] += f' As {p["author"]} wrote, "{q}."'
    return pars


def assemble_essay(student: str, prompt_id: str, paragraphs: list[str]) -> str:
    return f"Student: {student}\n{template_text(prompt_id)}\n\n" + "\n\n".join(paragraphs) + "\n"


def light_noise(rng: random.Random, text: str) -> str:
    """Verbatim copy with cosmetic edits: case, spacing, punctuation."""
    words = text.split(" ")
    for i in range(len(words)):
        r = rng.random()
        if r < 0.03:
            words[i] = words[i].upper()
        elif r < 0.06:
            words[i] = words[i] + " "
    out = " ".join(words)
    return out.replace(", ", " , ", 3).replace(".", " .", 2)


def paraphrase_lite(rng: random.Random, paragraphs: list[str], p_swap: float = 0.6) -> list[str]:
    """Synonym swaps + occasional adjacent sentence swap (a 'spinner' style edit)."""
    out = []
    for par in paragraphs:
        sents = re.split(r"(?<=[.!?])\s+", par)
        for i in range(len(sents) - 1):
            if rng.random() < 0.25:
                sents[i], sents[i + 1] = sents[i + 1], sents[i]
        new = []
        for s in sents:
            def rep(m):
                w = m.group(0)
                syn = SYNONYMS.get(w.lower())
                if syn and rng.random() < p_swap:
                    return syn.capitalize() if w[0].isupper() else syn
                return w
            new.append(re.sub(r"[A-Za-z]+", rep, s))
        out.append(" ".join(new))
    return out


@dataclass
class Item:
    doc_id: str
    kind: str            # essay | code
    prompt: str
    text: str
    root: str            # id of the original author whose work this is based on
    copy_type: str       # original | verbatim | paraphrase | partial | renamed | reordered
    units: frozenset     # which paragraph/function indices come from ``root``
    meta: dict = field(default_factory=dict)


FIRST = ["Ari", "Bela", "Cato", "Dina", "Eko", "Fara", "Gus", "Hana", "Ivo", "Juno", "Kira",
         "Leo", "Mina", "Nico", "Oda", "Pia", "Quin", "Rui", "Sami", "Tia", "Uma", "Vic",
         "Wren", "Xia", "Yan", "Zed"]


def _student(rng: random.Random, used: set) -> str:
    while True:
        name = f"{rng.choice(FIRST)} {rng.choice('ABCDEFGHJKLMNPRSTVW')}."
        if name not in used:
            used.add(name)
            return name


def generate_essays(seed: int = 42, n_orig: int = 9, n_verbatim: int = 3,
                    n_para: int = 3, n_partial: int = 3) -> list[Item]:
    rng = random.Random(seed)
    items: list[Item] = []
    used: set = set()
    for pid in PROMPTS:
        originals = []
        for i in range(n_orig):
            st = _student(rng, used)
            pars = write_paragraphs(rng, pid)
            did = f"E{pid}_{i:02d}"
            originals.append((did, pars))
            items.append(Item(did, "essay", pid, assemble_essay(st, pid, pars), did, "original",
                              frozenset(range(len(pars))), {"student": st}))
        c = 0
        for ctype, n in (("verbatim", n_verbatim), ("paraphrase", n_para), ("partial", n_partial)):
            for _ in range(n):
                src_id, src_pars = rng.choice(originals)
                st = _student(rng, used)
                did = f"E{pid}_c{c:02d}"
                c += 1
                if ctype == "verbatim":
                    text = light_noise(rng, assemble_essay(st, pid, src_pars))
                    units = frozenset(range(len(src_pars)))
                elif ctype == "paraphrase":
                    text = assemble_essay(st, pid, paraphrase_lite(rng, src_pars))
                    units = frozenset(range(len(src_pars)))
                else:
                    own = write_paragraphs(rng, pid, n_par=len(src_pars))
                    k = rng.choice([1, 2])
                    idx = sorted(rng.sample(range(len(src_pars)), k))
                    mixed = list(own)
                    for j in idx:
                        mixed[j] = src_pars[j]
                    text = assemble_essay(st, pid, mixed)
                    units = frozenset(idx)
                items.append(Item(did, "essay", pid, text, src_id, ctype, units,
                                  {"student": st, "source": src_id}))
    return items


# ----------------------------------------------------------------------- code
# Each function has several implementation variants. Placeholders in {braces}
# are filled with the student's identifier choices.
CODE_TASKS = {
    "T1": {
        "title": "Grade statistics",
        "funcs": {
            "mean": [
                "def {f_mean}({xs}):\n    {tot} = 0\n    for {x} in {xs}:\n        {tot} += {x}\n    return {tot} / len({xs})\n",
                "def {f_mean}({xs}):\n    return sum({xs}) / len({xs}) if {xs} else 0.0\n",
                "def {f_mean}({xs}):\n    {cnt} = 0\n    {tot} = 0.0\n    {i} = 0\n    while {i} < len({xs}):\n        {tot} = {tot} + {xs}[{i}]\n        {cnt} += 1\n        {i} += 1\n    return {tot} / max({cnt}, 1)\n",
            ],
            "median": [
                "def {f_median}({xs}):\n    {s} = sorted({xs})\n    {m} = len({s}) // 2\n    if len({s}) % 2 == 0:\n        return ({s}[{m} - 1] + {s}[{m}]) / 2\n    return {s}[{m}]\n",
                "def {f_median}({xs}):\n    {s} = sorted({xs})\n    {n} = len({s})\n    return {s}[{n} // 2] if {n} % 2 else sum({s}[{n} // 2 - 1:{n} // 2 + 1]) / 2\n",
                "def {f_median}({xs}):\n    {s} = list({xs})\n    {s}.sort()\n    while len({s}) > 2:\n        {s} = {s}[1:-1]\n    return sum({s}) / len({s})\n",
            ],
            "letter": [
                "def {f_letter}({score}):\n    if {score} >= 85:\n        return 'A'\n    elif {score} >= 70:\n        return 'B'\n    elif {score} >= 55:\n        return 'C'\n    return 'D'\n",
                "def {f_letter}({score}):\n    for {cut}, {g} in [(85, 'A'), (70, 'B'), (55, 'C')]:\n        if {score} >= {cut}:\n            return {g}\n    return 'D'\n",
                "def {f_letter}({score}):\n    {table} = {{'A': 85, 'B': 70, 'C': 55}}\n    {best} = 'D'\n    for {g} in sorted({table}, key={table}.get):\n        if {score} >= {table}[{g}]:\n            {best} = {g}\n    return {best}\n",
            ],
            "report": [
                "def {f_report}({names}, {xs}):\n    {lines} = []\n    for {nm}, {x} in zip({names}, {xs}):\n        {lines}.append(f'{{{nm}}}: {{{x}}} ({{{f_letter}({x})}})')\n    {lines}.append(f'mean={{{f_mean}({xs}):.1f}} median={{{f_median}({xs})}}')\n    return '\\n'.join({lines})\n",
                "def {f_report}({names}, {xs}):\n    {out} = ''\n    for {i} in range(len({names})):\n        {out} += {names}[{i}] + ': ' + str({xs}[{i}]) + ' ' + {f_letter}({xs}[{i}]) + '\\n'\n    return {out} + 'mean ' + str(round({f_mean}({xs}), 1))\n",
                "def {f_report}({names}, {xs}):\n    {rows} = [(n, s, {f_letter}(s)) for n, s in zip({names}, {xs})]\n    {rows}.sort(key=lambda r: -r[1])\n    return '\\n'.join('%s %d %s' % r for r in {rows})\n",
            ],
        },
    },
    "T2": {
        "title": "Word frequency",
        "funcs": {
            "clean": [
                "def {f_clean}({text}):\n    {out} = ''\n    for {ch} in {text}.lower():\n        if {ch}.isalpha() or {ch} == ' ':\n            {out} += {ch}\n    return {out}\n",
                "def {f_clean}({text}):\n    return ''.join({ch} for {ch} in {text}.lower() if {ch}.isalnum() or {ch}.isspace())\n",
                "def {f_clean}({text}):\n    {bad} = '.,;:!?()\"'\n    {text} = {text}.lower()\n    for {ch} in {bad}:\n        {text} = {text}.replace({ch}, ' ')\n    return {text}\n",
            ],
            "count": [
                "def {f_count}({text}):\n    {freq} = {{}}\n    for {w} in {f_clean}({text}).split():\n        if {w} in {freq}:\n            {freq}[{w}] += 1\n        else:\n            {freq}[{w}] = 1\n    return {freq}\n",
                "def {f_count}({text}):\n    {freq} = {{}}\n    for {w} in {f_clean}({text}).split():\n        {freq}[{w}] = {freq}.get({w}, 0) + 1\n    return {freq}\n",
                "def {f_count}({text}):\n    {ws} = {f_clean}({text}).split()\n    return {{{w}: {ws}.count({w}) for {w} in set({ws})}}\n",
            ],
            "top": [
                "def {f_top}({freq}, {n}=3):\n    return sorted({freq}.items(), key=lambda {kv}: (-{kv}[1], {kv}[0]))[:{n}]\n",
                "def {f_top}({freq}, {n}=3):\n    {items} = list({freq}.items())\n    {res} = []\n    while {items} and len({res}) < {n}:\n        {best} = max({items}, key=lambda {kv}: {kv}[1])\n        {items}.remove({best})\n        {res}.append({best})\n    return {res}\n",
                "def {f_top}({freq}, {n}=3):\n    {keys} = sorted({freq}, key={freq}.get, reverse=True)\n    return [({k}, {freq}[{k}]) for {k} in {keys}[:{n}]]\n",
            ],
            "fmt": [
                "def {f_fmt}({pairs}):\n    {lines} = []\n    for {w}, {c} in {pairs}:\n        {lines}.append({w}.ljust(12) + str({c}))\n    return '\\n'.join({lines})\n",
                "def {f_fmt}({pairs}):\n    return '\\n'.join(f'{{{w}}}: {{{c}}}' for {w}, {c} in {pairs})\n",
                "def {f_fmt}({pairs}):\n    {out} = ''\n    for {i}, ({w}, {c}) in enumerate({pairs}, 1):\n        {out} += str({i}) + '. ' + {w} + ' x' + str({c}) + '\\n'\n    return {out}.strip()\n",
            ],
        },
    },
    "T3": {
        "title": "Temperature log",
        "funcs": {
            "parse": [
                "def {f_parse}({lines}):\n    {vals} = []\n    for {line} in {lines}:\n        {parts} = {line}.split(',')\n        {vals}.append(float({parts}[1]))\n    return {vals}\n",
                "def {f_parse}({lines}):\n    return [float({line}.strip().split(',')[-1]) for {line} in {lines} if {line}.strip()]\n",
                "def {f_parse}({lines}):\n    {vals} = []\n    for {line} in {lines}:\n        try:\n            {vals}.append(float({line}.split(',')[1]))\n        except (IndexError, ValueError):\n            continue\n    return {vals}\n",
            ],
            "to_f": [
                "def {f_to_f}({c}):\n    return {c} * 9 / 5 + 32\n",
                "def {f_to_f}({vals}):\n    return [{c} * 1.8 + 32 for {c} in {vals}]\n",
                "def {f_to_f}({c}):\n    {f} = {c} * 9.0\n    {f} = {f} / 5.0\n    return {f} + 32.0\n",
            ],
            "moving": [
                "def {f_moving}({vals}, {win}=3):\n    {res} = []\n    for {i} in range(len({vals}) - {win} + 1):\n        {res}.append(sum({vals}[{i}:{i} + {win}]) / {win})\n    return {res}\n",
                "def {f_moving}({vals}, {win}=3):\n    {res} = []\n    {acc} = sum({vals}[:{win}])\n    {res}.append({acc} / {win})\n    for {i} in range({win}, len({vals})):\n        {acc} += {vals}[{i}] - {vals}[{i} - {win}]\n        {res}.append({acc} / {win})\n    return {res}\n",
                "def {f_moving}({vals}, {win}=3):\n    return [sum({vals}[{i} - {win}:{i}]) / {win} for {i} in range({win}, len({vals}) + 1)]\n",
            ],
            "summary": [
                "def {f_summary}({vals}):\n    return {{'min': min({vals}), 'max': max({vals}), 'mean': sum({vals}) / len({vals})}}\n",
                "def {f_summary}({vals}):\n    {lo} = {hi} = {vals}[0]\n    for {v} in {vals}:\n        if {v} < {lo}:\n            {lo} = {v}\n        if {v} > {hi}:\n            {hi} = {v}\n    return ({lo}, {hi}, {hi} - {lo})\n",
                "def {f_summary}({vals}):\n    {s} = sorted({vals})\n    return 'range %.1f to %.1f over %d readings' % ({s}[0], {s}[-1], len({s}))\n",
            ],
        },
    },
}

NAME_POOLS = {
    "xs": ["scores", "marks", "values", "nums", "data", "grades", "lst", "arr"],
    "tot": ["total", "acc", "s", "running", "summ", "tally"],
    "x": ["x", "v", "item", "score", "val", "elem"],
    "cnt": ["count", "n_items", "k", "c"], "i": ["i", "idx", "j", "pos"],
    "s": ["srt", "ordered", "tmp", "sorted_vals", "s"], "m": ["mid", "half", "m"],
    "n": ["n", "length", "size", "limit"], "score": ["score", "pts", "mark", "value"],
    "cut": ["cut", "limit_", "threshold"], "g": ["g", "grade", "letter_"],
    "table": ["table", "cutoffs", "bounds"], "best": ["best", "result", "chosen"],
    "names": ["names", "students", "people", "who"], "lines": ["lines", "rows_", "parts_", "buf"],
    "nm": ["nm", "name", "student", "p"], "out": ["out", "result_", "txt", "acc_str"],
    "rows": ["rows", "table_rows", "recs"], "text": ["text", "txt_in", "raw", "doc"],
    "ch": ["ch", "c_", "char", "letter"], "bad": ["bad", "punct", "strip_chars"],
    "freq": ["freq", "counts", "table_", "d", "hist"], "w": ["w", "word", "tok", "term"],
    "ws": ["ws", "words", "tokens"], "kv": ["kv", "pair", "item_", "e"],
    "items": ["items", "pool", "remaining"], "res": ["res", "output", "picked", "ret"],
    "keys": ["keys", "order", "ranked"], "k": ["k", "key", "kk"], "pairs": ["pairs", "top_list", "ranking"],
    "c": ["c", "celsius", "deg", "temp"], "line": ["line", "ln", "row", "rec"],
    "vals": ["vals", "temps", "readings", "series"], "parts": ["parts", "cols", "fields"],
    "f": ["f", "fahr", "out_f"], "win": ["win", "window", "w_size", "span"],
    "acc": ["acc", "window_sum", "running_sum"], "lo": ["lo", "low", "mn"], "hi": ["hi", "high", "mx"],
    "v": ["v", "t", "reading"],
}
FUNC_NAMES = {
    "mean": ["mean", "average", "avg", "compute_mean", "get_mean"],
    "median": ["median", "middle_value", "get_median", "find_median"],
    "letter": ["letter", "to_letter", "grade_of", "letter_grade"],
    "report": ["report", "make_report", "build_report", "summary_text"],
    "clean": ["clean", "normalize", "clean_text", "strip_punct"],
    "count": ["count_words", "word_counts", "frequencies", "tally_words"],
    "top": ["top", "top_n", "most_common", "best_words"],
    "fmt": ["fmt", "format_pairs", "pretty", "render"],
    "parse": ["parse", "read_values", "load_temps", "parse_lines"],
    "to_f": ["to_f", "c_to_f", "celsius_to_fahrenheit", "convert"],
    "moving": ["moving", "moving_avg", "rolling_mean", "smooth"],
    "summary": ["summary", "summarize", "stats", "describe"],
}
COMMENTS = ["# helper function", "# compute the value", "# loop over the input", "# TODO: tidy up",
            "# returns the result", "# my solution", "# edge case handled below", "# step one",
            "# based on lecture notes", "# simple approach"]
DOCSTRINGS = ["Return the result.", "Compute it.", "Helper for the assignment.",
              "Does the main work.", "Lab exercise function."]


def _names(rng: random.Random) -> dict:
    d = {k: rng.choice(v) for k, v in NAME_POOLS.items()}
    d.update({f"f_{k}": rng.choice(v) for k, v in FUNC_NAMES.items()})
    return d


def _decorate(rng: random.Random, func_src: str) -> str:
    """Add a random comment / docstring to a function (cosmetic, ignored by checker)."""
    lines = func_src.rstrip("\n").split("\n")
    if rng.random() < 0.5:
        lines.insert(1, f'    """{rng.choice(DOCSTRINGS)}"""')
    if rng.random() < 0.6:
        pos = rng.randrange(1, len(lines))
        indent = len(lines[pos]) - len(lines[pos].lstrip())
        lines.insert(pos, " " * indent + rng.choice(COMMENTS))
    if rng.random() < 0.3:
        lines.insert(0, rng.choice(COMMENTS))
    return "\n".join(lines) + "\n"


N_MUTATIONS = 4


def mutate(func_src: str, mutation: int) -> str:
    """Structural style differences between independent students.

    0 = none, 1 = guard clause, 2 = named result before the final return,
    3 = assertion on the first argument. Copies inherit their source's mutation.
    """
    lines = func_src.rstrip("\n").split("\n")
    m = re.match(r"def \w+\((\w+)", lines[0])
    first = m.group(1) if m else None
    if mutation == 1 and first:
        lines[1:1] = [f"    if {first} is None:", "        return None"]
    elif mutation == 2 and lines[-1].startswith("    return "):
        expr = lines[-1][len("    return "):]
        lines[-1:] = [f"    answer = {expr}", "    return answer"]
    elif mutation == 3 and first:
        lines.insert(1, f"    assert {first} is not None")
    return "\n".join(lines) + "\n"


def render_code(task: str, variants: dict, names: dict, order: list[str], rng: random.Random,
                student: str, mutations: dict | None = None) -> str:
    funcs = CODE_TASKS[task]["funcs"]
    mutations = mutations or {}
    parts = [f"# {COLLEGE} - CS 110, {CODE_TASKS[task]['title']}\n# Student: {student}\n"]
    for fname in order:
        src = mutate(funcs[fname][variants[fname]].format(**names), mutations.get(fname, 0))
        parts.append(_decorate(rng, src))
    return "\n\n".join(parts)


def generate_code(seed: int = 42, n_orig: int = 8, n_renamed: int = 3, n_reordered: int = 3,
                  n_partial: int = 2) -> list[Item]:
    rng = random.Random(seed + 1000)
    items: list[Item] = []
    used: set = set()
    for task, spec in CODE_TASKS.items():
        fn_list = list(spec["funcs"])
        originals = []
        for i in range(n_orig):
            st = _student(rng, used)
            variants = {f: rng.randrange(len(spec["funcs"][f])) for f in fn_list}
            muts = {f: rng.randrange(N_MUTATIONS) for f in fn_list}
            names = _names(rng)
            did = f"C{task}_{i:02d}"
            src = render_code(task, variants, names, fn_list, rng, st, muts)
            originals.append((did, variants, muts))
            items.append(Item(did, "code", task, src, did, "original", frozenset(range(len(fn_list))),
                              {"student": st, "variants": variants, "mutations": muts}))
        c = 0
        for ctype, n in (("renamed", n_renamed), ("reordered", n_reordered), ("partial", n_partial)):
            for _ in range(n):
                src_id, src_var, src_mut = rng.choice(originals)
                st = _student(rng, used)
                names = _names(rng)               # fresh identifiers = renaming
                did = f"C{task}_c{c:02d}"
                c += 1
                variants = dict(src_var)
                muts = dict(src_mut)
                order = list(fn_list)
                units = frozenset(range(len(fn_list)))
                if ctype == "reordered":
                    while order == fn_list:
                        rng.shuffle(order)
                elif ctype == "partial":
                    keep = sorted(rng.sample(range(len(fn_list)), 2))
                    for j, f in enumerate(fn_list):
                        if j not in keep:
                            choices = [v for v in range(len(spec["funcs"][f])) if v != src_var[f]]
                            variants[f] = rng.choice(choices)
                            muts[f] = rng.randrange(N_MUTATIONS)
                    units = frozenset(keep)
                src = render_code(task, variants, names, order, rng, st, muts)
                items.append(Item(did, "code", task, src, src_id, ctype, units,
                                  {"student": st, "source": src_id, "variants": variants,
                                   "mutations": muts}))
    return items


def is_positive(a: Item, b: Item) -> bool:
    """Ground truth: same root work AND overlapping copied units."""
    return a.prompt == b.prompt and a.root == b.root and bool(a.units & b.units)


def pair_kind(a: Item, b: Item) -> str:
    if a.prompt != b.prompt:
        return "different_prompt"
    if is_positive(a, b):
        types = {a.copy_type, b.copy_type} - {"original"}
        return "+".join(sorted(types)) if types else "original"
    return "independent_same_prompt"
