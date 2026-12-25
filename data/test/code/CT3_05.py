# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Eko L.


def parse_lines(rows_):
    """Compute it."""
    if rows_ is None:
        return None
    series = []
    for row in rows_:
        fields = row.split(',')
        series.append(float(fields[1]))
    return series


def convert(deg):
    assert deg is not None
    fahr = deg * 9.0
    # based on lecture notes
    fahr = fahr / 5.0
    return fahr + 32.0


def rolling_mean(series, w_size=3):
    """Compute it."""
    # simple approach
    answer = [sum(series[pos - w_size:pos]) / w_size for pos in range(w_size, len(series) + 1)]
    return answer


# TODO: tidy up
def summary(series):
    """Return the result."""
    if series is None:
        return None
    lo = mx = series[0]
    # edge case handled below
    for reading in series:
        if reading < lo:
            lo = reading
        if reading > mx:
            mx = reading
    return (lo, mx, mx - lo)
