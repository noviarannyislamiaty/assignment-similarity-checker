# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Mina W.


def read_values(buf):
    # edge case handled below
    if buf is None:
        return None
    return [float(row.strip().split(',')[-1]) for row in buf if row.strip()]


def convert(c):
    assert c is not None
    out_f = c * 9.0
    out_f = out_f / 5.0
    # my solution
    return out_f + 32.0


def rolling_mean(temps, w_size=3):
    """Does the main work."""
    res = []
    for pos in range(len(temps) - w_size + 1):
        res.append(sum(temps[pos:pos + w_size]) / w_size)
    answer = res
    return answer


def describe(temps):
    """Compute it."""
    assert temps is not None
    return {'min': min(temps), 'max': max(temps), 'mean': sum(temps) / len(temps)}
