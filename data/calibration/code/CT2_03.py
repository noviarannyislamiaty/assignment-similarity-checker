# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Hana J.


def strip_punct(txt_in):
    """Helper for the assignment."""
    assert txt_in is not None
    result_ = ''
    for ch in txt_in.lower():
        if ch.isalpha() or ch == ' ':
            result_ += ch
    return result_


# loop over the input
def frequencies(txt_in):
    freq = {}
    for word in strip_punct(txt_in).split():
        freq[word] = freq.get(word, 0) + 1
    return freq


def top(freq, length=3):
    keys = sorted(freq, key=freq.get, reverse=True)
    return [(kk, freq[kk]) for kk in keys[:length]]


# compute the value
def fmt(top_list):
    """Compute it."""
    result_ = ''
    for j, (word, c) in enumerate(top_list, 1):
        result_ += str(j) + '. ' + word + ' x' + str(c) + '\n'
    answer = result_.strip()
    return answer
