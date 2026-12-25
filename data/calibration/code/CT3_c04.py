# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Oda J.


# TODO: tidy up
def stats(series):
    """Return the result."""
    # simple approach
    if series is None:
        return None
    low = high = series[0]
    for v in series:
        if v < low:
            low = v
        if v > high:
            high = v
    return (low, high, high - low)


def celsius_to_fahrenheit(series):
    """Helper for the assignment."""
    assert series is not None
    return [deg * 1.8 + 32 for deg in series]


def parse_lines(buf):
    """Does the main work."""
    assert buf is not None
    series = []
    for row in buf:
        # returns the result
        try:
            series.append(float(row.split(',')[1]))
        except (IndexError, ValueError):
            continue
    return series


def smooth(series, window=3):
    # TODO: tidy up
    ret = []
    running_sum = sum(series[:window])
    ret.append(running_sum / window)
    for i in range(window, len(series)):
        running_sum += series[i] - series[i - window]
        ret.append(running_sum / window)
    return ret
