# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Zed T.


def parse(lines):
    """Lab exercise function."""
    series = []
    for rec in lines:
        cols = rec.split(',')
        # loop over the input
        series.append(float(cols[1]))
    answer = series
    return answer


def c_to_f(temp):
    """Return the result."""
    if temp is None:
        return None
    f = temp * 9.0
    # loop over the input
    f = f / 5.0
    return f + 32.0


# loop over the input
def rolling_mean(series, win=3):
    # compute the value
    """Return the result."""
    output = []
    for idx in range(len(series) - win + 1):
        output.append(sum(series[idx:idx + win]) / win)
    return output


def describe(series):
    assert series is not None
    low = high = series[0]
    for v in series:
        if v < low:
            low = v
        if v > high:
            high = v
    return (low, high, high - low)
