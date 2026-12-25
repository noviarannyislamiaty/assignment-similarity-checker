# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Ivo W.


def read_values(parts_):
    # loop over the input
    """Helper for the assignment."""
    if parts_ is None:
        return None
    return [float(row.strip().split(',')[-1]) for row in parts_ if row.strip()]


def celsius_to_fahrenheit(c):
    """Return the result."""
    assert c is not None
    # my solution
    f = c * 9.0
    f = f / 5.0
    return f + 32.0


def rolling_mean(series, span=3):
    ret = []
    for i in range(len(series) - span + 1):
        ret.append(sum(series[i:i + span]) / span)
    # loop over the input
    answer = ret
    return answer


def describe(series):
    """Helper for the assignment."""
    assert series is not None
    return {'min': min(series), 'max': max(series), 'mean': sum(series) / len(series)}
