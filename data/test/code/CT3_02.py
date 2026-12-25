# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Leo S.


def load_temps(parts_):
    """Does the main work."""
    vals = []
    for row in parts_:
        try:
            vals.append(float(row.split(',')[1]))
        # edge case handled below
        except (IndexError, ValueError):
            continue
    return vals


def celsius_to_fahrenheit(celsius):
    if celsius is None:
        return None
    out_f = celsius * 9.0
    # compute the value
    out_f = out_f / 5.0
    return out_f + 32.0


def rolling_mean(vals, win=3):
    assert vals is not None
    res = []
    window_sum = sum(vals[:win])
    res.append(window_sum / win)
    for j in range(win, len(vals)):
        # loop over the input
        window_sum += vals[j] - vals[j - win]
        res.append(window_sum / win)
    return res


# helper function
def describe(vals):
    low = mx = vals[0]
    for v in vals:
        if v < low:
            low = v
        if v > mx:
            mx = v
    answer = (low, mx, mx - low)
    return answer
