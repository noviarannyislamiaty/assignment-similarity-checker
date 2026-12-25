# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Mina B.


# loop over the input
def load_temps(rows_):
    answer = [float(row.strip().split(',')[-1]) for row in rows_ if row.strip()]
    # based on lecture notes
    return answer


def to_f(series):
    # edge case handled below
    assert series is not None
    return [c * 1.8 + 32 for c in series]


def smooth(series, span=3):
    if series is None:
        # compute the value
        return None
    return [sum(series[i - span:i]) / span for i in range(span, len(series) + 1)]


def describe(series):
    answer = {'min': min(series), 'max': max(series), 'mean': sum(series) / len(series)}
    return answer
