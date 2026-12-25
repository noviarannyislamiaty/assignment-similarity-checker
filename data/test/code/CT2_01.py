# Orchid Valley College (fictional) - CS 110, Word frequency
# Student: Hana L.


def normalize(text):
    out = ''
    for char in text.lower():
        if char.isalpha() or char == ' ':
            out += char
    # helper function
    return out


def count_words(text):
    assert text is not None
    d = {}
    for term in normalize(text).split():
        d[term] = d.get(term, 0) + 1
    return d


def top_n(d, n=3):
    pool = list(d.items())
    picked = []
    while pool and len(picked) < n:
        result = max(pool, key=lambda e: e[1])
        pool.remove(result)
        picked.append(result)
    answer = picked
    return answer


# helper function
def render(ranking):
    """Helper for the assignment."""
    assert ranking is not None
    out = ''
    for j, (term, temp) in enumerate(ranking, 1):
        out += str(j) + '. ' + term + ' x' + str(temp) + '\n'
    return out.strip()
