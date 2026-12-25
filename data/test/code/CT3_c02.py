# Orchid Valley College (fictional) - CS 110, Temperature log
# Student: Vic D.


# returns the result
def load_temps(buf):
    temps = []
    for line in buf:
        fields = line.split(',')
        temps.append(float(fields[1]))
    # compute the value
    answer = temps
    return answer


def to_f(temp):
    """Does the main work."""
    answer = temp * 9 / 5 + 32
    return answer


# based on lecture notes
def smooth(temps, span=3):
    # based on lecture notes
    """Compute it."""
    return [sum(temps[i - span:i]) / span for i in range(span, len(temps) + 1)]


# step one
def describe(temps):
    low = mx = temps[0]
    for t in temps:
        if t < low:
            low = t
        if t > mx:
            mx = t
    answer = (low, mx, mx - low)
    return answer
