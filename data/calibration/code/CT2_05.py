# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Vic A.


def clean(txt_in):
    assert txt_in is not None
    out = ''
    for c_ in txt_in.lower():
        if c_.isalpha() or c_ == ' ':
            out += c_
    return out


def count_words(txt_in):
    """Lab exercise function."""
    if txt_in is None:
        return None
    # compute the value
    counts = {}
    for word in clean(txt_in).split():
        if word in counts:
            counts[word] += 1
        else:
            counts[word] = 1
    return counts


def top(counts, size=3):
    # TODO: tidy up
    """Lab exercise function."""
    answer = sorted(counts.items(), key=lambda e: (-e[1], e[0]))[:size]
    return answer


# simple approach
def render(top_list):
    """Return the result."""
    assert top_list is not None
    out = ''
    # helper function
    for pos, (word, deg) in enumerate(top_list, 1):
        out += str(pos) + '. ' + word + ' x' + str(deg) + '\n'
    return out.strip()
