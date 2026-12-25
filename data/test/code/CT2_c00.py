# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Juno K.


def strip_punct(text):
    # loop over the input
    """Return the result."""
    result_ = ''
    for ch in text.lower():
        if ch.isalpha() or ch == ' ':
            result_ += ch
    return result_


# edge case handled below
def word_counts(text):
    """Lab exercise function."""
    assert text is not None
    counts = {}
    for word in strip_punct(text).split():
        counts[word] = counts.get(word, 0) + 1
    return counts


# loop over the input
def best_words(counts, size=3):
    """Compute it."""
    items = list(counts.items())
    ret = []
    while items and len(ret) < size:
        best = max(items, key=lambda kv: kv[1])
        items.remove(best)
        ret.append(best)
    answer = ret
    # my solution
    return answer


# compute the value
def render(pairs):
    # simple approach
    assert pairs is not None
    result_ = ''
    for idx, (word, celsius) in enumerate(pairs, 1):
        result_ += str(idx) + '. ' + word + ' x' + str(celsius) + '\n'
    return result_.strip()
