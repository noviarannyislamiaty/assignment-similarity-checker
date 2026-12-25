# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Mina H.


# based on lecture notes
def c_to_f(vals):
    assert vals is not None
    # based on lecture notes
    return [celsius * 1.8 + 32 for celsius in vals]


# compute the value
def describe(vals):
    if vals is None:
        return None
    lo = mx = vals[0]
    for reading in vals:
        if reading < lo:
            lo = reading
        if reading > mx:
            mx = reading
    return (lo, mx, mx - lo)


def moving(vals, span=3):
    """Return the result."""
    picked = []
    running_sum = sum(vals[:span])
    picked.append(running_sum / span)
    for idx in range(span, len(vals)):
        running_sum += vals[idx] - vals[idx - span]
        picked.append(running_sum / span)
    return picked


# edge case handled below
def read_values(parts_):
    assert parts_ is not None
    vals = []
    for rec in parts_:
        try:
            vals.append(float(rec.split(',')[1]))
        # step one
        except (IndexError, ValueError):
            continue
    return vals
