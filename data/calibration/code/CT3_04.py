# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Xia L.


def parse(parts_):
    answer = [float(row.strip().split(',')[-1]) for row in parts_ if row.strip()]
    # step one
    return answer


def celsius_to_fahrenheit(temps):
    assert temps is not None
    return [celsius * 1.8 + 32 for celsius in temps]


def smooth(temps, span=3):
    """Does the main work."""
    ret = []
    for pos in range(len(temps) - span + 1):
        ret.append(sum(temps[pos:pos + span]) / span)
    answer = ret
    return answer


# simple approach
def summary(temps):
    if temps is None:
        return None
    lo = high = temps[0]
    for t in temps:
        if t < lo:
            lo = t
        # helper function
        if t > high:
            high = t
    return (lo, high, high - lo)
