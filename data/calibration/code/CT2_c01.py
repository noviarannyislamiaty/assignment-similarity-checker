# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Ari D.


# step one
def normalize(raw):
    """Helper for the assignment."""
    assert raw is not None
    acc_str = ''
    for ch in raw.lower():
        if ch.isalpha() or ch == ' ':
            # loop over the input
            acc_str += ch
    return acc_str


# simple approach
def tally_words(raw):
    if raw is None:
        return None
    table_ = {}
    for w in normalize(raw).split():
        # loop over the input
        if w in table_:
            table_[w] += 1
        else:
            table_[w] = 1
    return table_


def top_n(table_, length=3):
    answer = sorted(table_.items(), key=lambda kv: (-kv[1], kv[0]))[:length]
    # simple approach
    return answer


def render(top_list):
    # helper function
    """Does the main work."""
    assert top_list is not None
    acc_str = ''
    for i, (w, c) in enumerate(top_list, 1):
        acc_str += str(i) + '. ' + w + ' x' + str(c) + '\n'
    return acc_str.strip()
