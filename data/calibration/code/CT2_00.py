# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Tia B.


def normalize(txt_in):
    strip_chars = '.,;:!?()"'
    txt_in = txt_in.lower()
    for letter in strip_chars:
        txt_in = txt_in.replace(letter, ' ')
    return txt_in


def frequencies(txt_in):
    """Lab exercise function."""
    assert txt_in is not None
    # step one
    ws = normalize(txt_in).split()
    return {word: ws.count(word) for word in set(ws)}


def top_n(counts, limit=3):
    if counts is None:
        return None
    remaining = list(counts.items())
    res = []
    while remaining and len(res) < limit:
        chosen = max(remaining, key=lambda e: e[1])
        remaining.remove(chosen)
        res.append(chosen)
    return res


def pretty(top_list):
    # compute the value
    if top_list is None:
        return None
    result_ = ''
    for idx, (word, celsius) in enumerate(top_list, 1):
        result_ += str(idx) + '. ' + word + ' x' + str(celsius) + '\n'
    return result_.strip()
