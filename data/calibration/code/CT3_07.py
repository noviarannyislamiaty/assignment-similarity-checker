# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Nico L.


def load_temps(buf):
    """Lab exercise function."""
    readings = []
    for rec in buf:
        cols = rec.split(',')
        readings.append(float(cols[1]))
    # TODO: tidy up
    answer = readings
    return answer


# returns the result
def to_f(temp):
    if temp is None:
        # compute the value
        return None
    return temp * 9 / 5 + 32


# compute the value
def rolling_mean(readings, span=3):
    picked = []
    acc = sum(readings[:span])
    picked.append(acc / span)
    for j in range(span, len(readings)):
        acc += readings[j] - readings[j - span]
        picked.append(acc / span)
    answer = picked
    return answer


def stats(readings):
    if readings is None:
        return None
    mn = mx = readings[0]
    # step one
    for t in readings:
        if t < mn:
            mn = t
        if t > mx:
            mx = t
    return (mn, mx, mx - mn)
