"""Level 1: exact shortest tour (Held-Karp). Time O(2^n n^2), memory O(2^n n)."""
from itertools import combinations

from distance import distance


def held_karp(places, pole="North Pole"):
    houses = [h for h in places if h != pole]
    dist = lambda a, b: distance(places[a], places[b])

    # C[S, j]: shortest path from the Pole that visits every house in S and ends at j
    # prev[S, j]: the second-to-last stop that achieves that minimum
    C, prev = {}, {}
    for j in houses:
        C[frozenset([j]), j] = dist(pole, j)

    for k in range(2, len(houses) + 1):
        for group in combinations(houses, k):
            S = frozenset(group)
            for j in S:
                T = S - {j}
                C[S, j], prev[S, j] = min((C[T, i] + dist(i, j), i) for i in T)

    # close the tour: back to the Pole
    S = frozenset(houses)
    total, j = min((C[S, j] + dist(j, pole), j) for j in houses)

    # rebuild the tour, backwards
    tour = []
    while len(S) > 1:
        tour.append(j)
        S, j = S - {j}, prev[S, j]
    tour.append(j)
    tour.reverse()
    return total, [pole] + tour + [pole]
