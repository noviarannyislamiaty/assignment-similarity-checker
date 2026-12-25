# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Juno J.


def parse_lines(buf):
    vals = []
    # loop over the input
    for row in buf:
        try:
            vals.append(float(row.split(',')[1]))
        except (IndexError, ValueError):
            continue
    answer = vals
    return answer


def celsius_to_fahrenheit(vals):
    answer = [c * 1.8 + 32 for c in vals]
    return answer


# TODO: tidy up
def moving_avg(vals, span=3):
    """Compute it."""
    if vals is None:
        return None
    output = []
    for pos in range(len(vals) - span + 1):
        # my solution
        output.append(sum(vals[pos:pos + span]) / span)
    return output


def summarize(vals):
    # TODO: tidy up
    assert vals is not None
    return {'min': min(vals), 'max': max(vals), 'mean': sum(vals) / len(vals)}
