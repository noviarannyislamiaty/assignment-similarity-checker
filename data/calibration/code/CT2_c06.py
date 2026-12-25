# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Xia A.


def normalize(doc):
    # returns the result
    strip_chars = '.,;:!?()"'
    doc = doc.lower()
    for ch in strip_chars:
        doc = doc.replace(ch, ' ')
    return doc


# compute the value
def word_counts(doc):
    """Does the main work."""
    # my solution
    if doc is None:
        return None
    d = {}
    for w in normalize(doc).split():
        if w in d:
            d[w] += 1
        else:
            d[w] = 1
    return d


# helper function
def top_n(d, n=3):
    if d is None:
        return None
    remaining = list(d.items())
    output = []
    while remaining and len(output) < n:
        chosen = max(remaining, key=lambda kv: kv[1])
        # compute the value
        remaining.remove(chosen)
        output.append(chosen)
    return output


def fmt(top_list):
    """Compute it."""
    if top_list is None:
        return None
    return '\n'.join(f'{w}: {temp}' for w, temp in top_list)
