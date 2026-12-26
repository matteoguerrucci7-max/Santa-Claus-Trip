"""Level 3: 2-opt local search, also with random restarts."""
import random

from distance import distance


def elf(places, tour, window=None):
    """Reverse pieces of the tour until no reversal makes it shorter.

    With window=w only short pieces are tried: one pass costs O(n w) instead of O(n^2).
    """
    dist = lambda a, b: distance(places[a], places[b])
    p = tour[:]
    improved = True
    if window is None:
        window = len(p)

    while improved:
        improved = False
        for i in range(1, len(p) - 2):
            for j in range(i + 1, min(i + 1 + window, len(p) - 1)):
                delta = (dist(p[i-1], p[j]) + dist(p[i], p[j+1])) - (dist(p[i-1], p[i]) + dist(p[j], p[j+1]))
                if delta < -1e-6:  # not "< 0": rounding errors could cause an endless loop
                    p[i:j+1] = reversed(p[i:j+1])
                    improved = True

    return sum(dist(a, b) for a, b in zip(p, p[1:])), p


def stubborn_elf(places, attempts, pole="North Pole"):
    """Run the elf from many random tours and keep the shortest result."""
    houses = [h for h in places if h != pole]
    best = (float("inf"), None)

    for _ in range(attempts):
        random.shuffle(houses)
        start = [pole] + houses + [pole]
        best = min(best, elf(places, start))
    return best
