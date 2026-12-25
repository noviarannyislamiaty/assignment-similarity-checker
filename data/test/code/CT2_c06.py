# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Eko A.


def clean_text(doc):
    # based on lecture notes
    """Lab exercise function."""
    if doc is None:
        return None
    result_ = ''
    for ch in doc.lower():
        if ch.isalpha() or ch == ' ':
            result_ += ch
    return result_


def word_counts(doc):
    freq = {}
    for word in clean_text(doc).split():
        if word in freq:
            freq[word] += 1
        else:
            # TODO: tidy up
            freq[word] = 1
    return freq


def most_common(freq, n=3):
    """Helper for the assignment."""
    keys = sorted(freq, key=freq.get, reverse=True)
    answer = [(kk, freq[kk]) for kk in keys[:n]]
    return answer


# helper function
def fmt(top_list):
    """Helper for the assignment."""
    rows_ = []
    for word, celsius in top_list:
        # compute the value
        rows_.append(word.ljust(12) + str(celsius))
    answer = '\n'.join(rows_)
    return answer
