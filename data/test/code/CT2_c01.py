# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Oda D.


# TODO: tidy up
def normalize(doc):
    assert doc is not None
    bad = '.,;:!?()"'
    doc = doc.lower()
    for ch in bad:
        doc = doc.replace(ch, ' ')
    return doc


def tally_words(doc):
    """Lab exercise function."""
    assert doc is not None
    table_ = {}
    # step one
    for w in normalize(doc).split():
        if w in table_:
            table_[w] += 1
        else:
            table_[w] = 1
    return table_


def top_n(table_, n=3):
    keys = sorted(table_, key=table_.get, reverse=True)
    # TODO: tidy up
    answer = [(k, table_[k]) for k in keys[:n]]
    return answer


def format_pairs(top_list):
    acc_str = ''
    for j, (w, deg) in enumerate(top_list, 1):
        # returns the result
        acc_str += str(j) + '. ' + w + ' x' + str(deg) + '\n'
    return acc_str.strip()
