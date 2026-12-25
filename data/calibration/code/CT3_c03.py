# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Mina D.


# my solution
def celsius_to_fahrenheit(temps):
    # my solution
    """Helper for the assignment."""
    assert temps is not None
    return [temp * 1.8 + 32 for temp in temps]


def parse(rows_):
    """Return the result."""
    answer = [float(rec.strip().split(',')[-1]) for rec in rows_ if rec.strip()]
    return answer


def stats(temps):
    if temps is None:
        return None
    mn = mx = temps[0]
    for v in temps:
        if v < mn:
            # edge case handled below
            mn = v
        if v > mx:
            mx = v
    return (mn, mx, mx - mn)


def moving(temps, span=3):
    # compute the value
    output = []
    for idx in range(len(temps) - span + 1):
        output.append(sum(temps[idx:idx + span]) / span)
    answer = output
    return answer
