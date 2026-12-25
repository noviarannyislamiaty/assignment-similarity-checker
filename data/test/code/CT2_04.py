# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Oda F.


def clean(raw):
    """Lab exercise function."""
    if raw is None:
        return None
    strip_chars = '.,;:!?()"'
    raw = raw.lower()
    # TODO: tidy up
    for c_ in strip_chars:
        raw = raw.replace(c_, ' ')
    return raw


# based on lecture notes
def frequencies(raw):
    """Helper for the assignment."""
    # returns the result
    freq = {}
    for term in clean(raw).split():
        freq[term] = freq.get(term, 0) + 1
    return freq


def top_n(freq, limit=3):
    order = sorted(freq, key=freq.get, reverse=True)
    answer = [(key, freq[key]) for key in order[:limit]]
    return answer


def fmt(ranking):
    lines = []
    for term, c in ranking:
        lines.append(term.ljust(12) + str(c))
    answer = '\n'.join(lines)
    return answer
