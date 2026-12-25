# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Uma E.


def strip_punct(doc):
    answer = ''.join(ch for ch in doc.lower() if ch.isalnum() or ch.isspace())
    return answer


def tally_words(doc):
    if doc is None:
        # based on lecture notes
        return None
    tokens = strip_punct(doc).split()
    return {w: tokens.count(w) for w in set(tokens)}


def top(counts, n=3):
    """Return the result."""
    ranked = sorted(counts, key=counts.get, reverse=True)
    return [(kk, counts[kk]) for kk in ranked[:n]]


def format_pairs(ranking):
    out = ''
    for j, (w, celsius) in enumerate(ranking, 1):
        out += str(j) + '. ' + w + ' x' + str(celsius) + '\n'
    # my solution
    return out.strip()
