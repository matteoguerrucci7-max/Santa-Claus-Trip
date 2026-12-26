"""Level 3: simulated annealing with 2-opt moves and Metropolis acceptance."""
import math
import random

from distance import distance


def annealing(places, tour, T0=3000.0, T_end=1.0, steps=20_000):
    dist = lambda a, b: distance(places[a], places[b])
    p = tour[:]
    L = sum(dist(a, b) for a, b in zip(p, p[1:]))
    best = (L, p[:])

    for k in range(steps):
        T = T0 * (T_end / T0) ** (k / steps)  # geometric cooling
        i, j = sorted(random.sample(range(1, len(p) - 1), 2))
        delta = (dist(p[i-1], p[j]) + dist(p[i], p[j+1])) - (dist(p[i-1], p[i]) + dist(p[j], p[j+1]))
        if delta < 0 or random.random() < math.exp(-delta / T):
            p[i:j+1] = reversed(p[i:j+1])
            L += delta
            if L < best[0]:
                best = (L, p[:])
    return best
