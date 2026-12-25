# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Xia R.


def read_values(parts_):
    assert parts_ is not None
    vals = []
    for ln in parts_:
        try:
            vals.append(float(ln.split(',')[1]))
        except (IndexError, ValueError):
            continue
    # compute the value
    return vals


# TODO: tidy up
def celsius_to_fahrenheit(temp):
    answer = temp * 9 / 5 + 32
    return answer


def moving_avg(vals, span=3):
    """Does the main work."""
    output = []
    for pos in range(len(vals) - span + 1):
        output.append(sum(vals[pos:pos + span]) / span)
    return output


# loop over the input
def summarize(vals):
    # compute the value
    srt = sorted(vals)
    return 'range %.1f to %.1f over %d readings' % (srt[0], srt[-1], len(srt))
