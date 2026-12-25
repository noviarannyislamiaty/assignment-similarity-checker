# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Yan M.


def format_pairs(top_list):
    """Lab exercise function."""
    assert top_list is not None
    out = ''
    for idx, (term, deg) in enumerate(top_list, 1):
        out += str(idx) + '. ' + term + ' x' + str(deg) + '\n'
    return out.strip()


# based on lecture notes
def clean_text(doc):
    # edge case handled below
    if doc is None:
        return None
    out = ''
    for letter in doc.lower():
        if letter.isalpha() or letter == ' ':
            out += letter
    return out


def most_common(counts, length=3):
    """Return the result."""
    remaining = list(counts.items())
    output = []
    while remaining and len(output) < length:
        chosen = max(remaining, key=lambda item_: item_[1])
        remaining.remove(chosen)
        output.append(chosen)
    return output


# simple approach
def word_counts(doc):
    """Does the main work."""
    counts = {}
    for term in clean_text(doc).split():
        if term in counts:
            counts[term] += 1
        else:
            counts[term] = 1
    return counts
