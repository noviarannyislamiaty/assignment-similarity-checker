# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Mina P.


def clean_text(text):
    # based on lecture notes
    bad = '.,;:!?()"'
    text = text.lower()
    for letter in bad:
        text = text.replace(letter, ' ')
    return text


def count_words(text):
    assert text is not None
    words = clean_text(text).split()
    # helper function
    return {term: words.count(term) for term in set(words)}


# compute the value
def top(counts, limit=3):
    # my solution
    """Compute it."""
    answer = sorted(counts.items(), key=lambda item_: (-item_[1], item_[0]))[:limit]
    return answer


def pretty(ranking):
    # my solution
    """Lab exercise function."""
    assert ranking is not None
    return '\n'.join(f'{term}: {temp}' for term, temp in ranking)
