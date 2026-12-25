import ast

import pytest

from simcheck.corpus import (CODE_TASKS, N_MUTATIONS, PROMPTS, Item, generate_code, generate_essays, is_positive,
                             light_noise, mutate, pair_kind, paraphrase_lite, template_text)
import random


def test_essay_generation_deterministic():
    a = generate_essays(seed=5)
    b = generate_essays(seed=5)
    assert [x.text for x in a] == [x.text for x in b]


def test_essay_seed_changes_output():
    assert generate_essays(seed=5)[0].text != generate_essays(seed=6)[0].text


def test_essay_counts(essays):
    assert len(essays) == len(PROMPTS) * (9 + 3 + 3 + 3)
    kinds = {e.copy_type for e in essays}
    assert kinds == {"original", "verbatim", "paraphrase", "partial"}


def test_every_essay_contains_template(essays):
    from simcheck.text import tokenize_text
    for e in essays:
        if e.copy_type != "verbatim":  # verbatim copies get cosmetic case/space noise
            assert template_text(e.prompt) in e.text
        tw = " ".join(t.norm for t in tokenize_text(template_text(e.prompt)))
        assert tw in " ".join(t.norm for t in tokenize_text(e.text))


def test_fictional_college_name(essays):
    assert all("(fictional)" in e.text for e in essays)


def test_unique_ids(essays, code_items):
    ids = [x.doc_id for x in essays + code_items]
    assert len(ids) == len(set(ids))


def test_copies_reference_existing_originals(essays):
    origs = {e.doc_id for e in essays if e.copy_type == "original"}
    for e in essays:
        assert e.root in origs


def test_partial_copy_contains_source_paragraph(essays):
    byid = {e.doc_id: e for e in essays}
    for e in essays:
        if e.copy_type == "partial":
            src = byid[e.root].text.split("\n\n")[1:]
            assert any(p.strip() and p.strip() in e.text for p in src)


def test_paraphrase_changes_words():
    rng = random.Random(1)
    pars = ["However, it is important to improve support for families."]
    out = paraphrase_lite(rng, pars, p_swap=1.0)
    assert out[0] != pars[0]
    assert "significant" in out[0]


def test_light_noise_keeps_most_text():
    rng = random.Random(2)
    t = "One two three, four five. Six seven eight nine ten."
    out = light_noise(rng, t)
    assert out.lower().split()[0] == "one"


def test_code_generation_deterministic():
    assert [c.text for c in generate_code(3)] == [c.text for c in generate_code(3)]


def test_all_code_parses(code_items):
    for c in code_items:
        ast.parse(c.text)


@pytest.mark.parametrize("task", list(CODE_TASKS))
def test_every_variant_renders_and_parses(task):
    from simcheck.corpus import _names
    rng = random.Random(0)
    for fname, variants in CODE_TASKS[task]["funcs"].items():
        for v in variants:
            for m in range(N_MUTATIONS):
                ast.parse(mutate(v.format(**_names(rng)), m))


@pytest.mark.parametrize("m", range(N_MUTATIONS))
def test_mutation_changes_structure_except_zero(m):
    src = "def f(xs):\n    return len(xs)\n"
    out = mutate(src, m)
    assert (out == src) == (m == 0)


def test_code_counts(code_items):
    assert len(code_items) == len(CODE_TASKS) * (8 + 3 + 3 + 2)


def test_reordered_copy_has_different_order(code_items):
    import re
    byid = {c.doc_id: c for c in code_items}
    for c in code_items:
        if c.copy_type == "reordered":
            src = byid[c.root]
            assert re.findall(r"^def ", c.text, re.M) and c.text != src.text


def _item(i, prompt="P1", root=None, units=(0, 1), ctype="original"):
    return Item(i, "essay", prompt, "", root or i, ctype, frozenset(units))


@pytest.mark.parametrize("a,b,pos,kind", [
    (_item("a"), _item("b", root="a", ctype="verbatim"), True, "verbatim"),
    (_item("a"), _item("b"), False, "independent_same_prompt"),
    (_item("a"), _item("b", prompt="P2", root="a"), False, "different_prompt"),
    (_item("x", root="a", units=(0,), ctype="partial"), _item("y", root="a", units=(1,), ctype="partial"),
     False, "independent_same_prompt"),
    (_item("x", root="a", units=(0, 1), ctype="partial"), _item("y", root="a", units=(1,), ctype="paraphrase"),
     True, "paraphrase+partial"),
])
def test_ground_truth(a, b, pos, kind):
    assert is_positive(a, b) is pos
    assert pair_kind(a, b) == kind
