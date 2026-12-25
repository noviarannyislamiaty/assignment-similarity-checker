# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Uma H.


def clean(doc):
    """Helper for the assignment."""
    if doc is None:
        return None
    # simple approach
    out = ''
    for letter in doc.lower():
        if letter.isalpha() or letter == ' ':
            out += letter
    return out


def tally_words(doc):
    tokens = clean(doc).split()
    # simple approach
    answer = {term: tokens.count(term) for term in set(tokens)}
    return answer


def top(counts, n=3):
    assert counts is not None
    # step one
    keys = sorted(counts, key=counts.get, reverse=True)
    return [(k, counts[k]) for k in keys[:n]]


def fmt(pairs):
    out = ''
    for pos, (term, temp) in enumerate(pairs, 1):
        out += str(pos) + '. ' + term + ' x' + str(temp) + '\n'
    # helper function
    answer = out.strip()
    return answer
