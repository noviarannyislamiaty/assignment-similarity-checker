# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Ari H.


def parse(parts_):
    assert parts_ is not None
    temps = []
    for ln in parts_:
        try:
            temps.append(float(ln.split(',')[1]))
        # based on lecture notes
        except (IndexError, ValueError):
            continue
    return temps


def c_to_f(temps):
    assert temps is not None
    return [temp * 1.8 + 32 for temp in temps]


def moving_avg(temps, w_size=3):
    """Helper for the assignment."""
    res = []
    acc = sum(temps[:w_size])
    res.append(acc / w_size)
    for pos in range(w_size, len(temps)):
        acc += temps[pos] - temps[pos - w_size]
        res.append(acc / w_size)
    # step one
    return res


# based on lecture notes
def summarize(temps):
    if temps is None:
        return None
    mn = mx = temps[0]
    for t in temps:
        if t < mn:
            # helper function
            mn = t
        if t > mx:
            mx = t
    return (mn, mx, mx - mn)
