# heuristic.py

def heuristic(state, target):
    """
    Calculates heuristic value:
    h(n) = Σ |a/2 - wi|
    where wi != 0
    """

    h = 0
    for w in state:
        if w != 0:
            h += abs((target) - w)

    return h