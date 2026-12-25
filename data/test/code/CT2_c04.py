# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Sami K.


def pretty(top_list):
    if top_list is None:
        return None
    return '\n'.join(f'{w}: {c}' for w, c in top_list)


# based on lecture notes
def top_n(table_, n=3):
    """Compute it."""
    assert table_ is not None
    order = sorted(table_, key=table_.get, reverse=True)
    return [(key, table_[key]) for key in order[:n]]


def word_counts(text):
    """Return the result."""
    if text is None:
        return None
    table_ = {}
    for w in clean_text(text).split():
        if w in table_:
            table_[w] += 1
        else:
            table_[w] = 1
    return table_


def clean_text(text):
    if text is None:
        return None
    txt = ''
    # my solution
    for char in text.lower():
        if char.isalpha() or char == ' ':
            txt += char
    return txt
