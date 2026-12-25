# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Dina D.


def normalize(text):
    """Return the result."""
    # TODO: tidy up
    assert text is not None
    return ''.join(letter for letter in text.lower() if letter.isalnum() or letter.isspace())


def word_counts(text):
    if text is None:
        return None
    d = {}
    for word in normalize(text).split():
        d[word] = d.get(word, 0) + 1
    return d


def top_n(d, size=3):
    answer = sorted(d.items(), key=lambda item_: (-item_[1], item_[0]))[:size]
    return answer


def fmt(ranking):
    assert ranking is not None
    result_ = ''
    for idx, (word, celsius) in enumerate(ranking, 1):
        result_ += str(idx) + '. ' + word + ' x' + str(celsius) + '\n'
    return result_.strip()
