"""Level 6: Held-Karp with a clock. The sleigh must arrive at night (11 pm - 6 am local time)."""
from itertools import combinations

from distance import distance


def held_karp_night(places, v, pole="North Pole"):
    """Earliest possible return (UTC hours) and tour, at v km/h; (inf, None) if impossible."""
    houses = [h for h in places if h != pole]
    hours = lambda a, b: distance(places[a], places[b]) / v
    opens  = {h: 23 - places[h][1] / 15 for h in houses}   # the window: a_j
    closes = {h: 30 - places[h][1] / 15 for h in houses}   # the window: b_j

    # C[S, j]: earliest time we can be at j after visiting S
    C, prev = {}, {}
    for j in houses:
        C[frozenset([j]), j] = opens[j]                    # leaves the Pole in time for the opening

    for k in range(2, len(houses) + 1):
        for group in combinations(houses, k):
            S = frozenset(group)
            for j in S:
                T = S - {j}
                arrival, prev[S, j] = min((C[T, i] + hours(i, j), i) for i in T)
                time = max(arrival, opens[j])              # wait, if it is too early
                C[S, j] = time if time <= closes[j] else float("inf")

    S = frozenset(houses)
    back, j = min((C[S, j] + hours(j, pole), j) for j in houses)
    if back == float("inf"):
        return back, None                                  # not feasible at this speed

    tour = []
    while len(S) > 1:
        tour.append(j)
        S, j = S - {j}, prev[S, j]
    tour.append(j)
    tour.reverse()
    return back, [pole] + tour + [pole]


def minimum_speed(places, low=2000, high=3000, tolerance=1):
    """Bisection on the speed: the lowest one (within the tolerance) that is enough."""
    # invariant: "low" is not feasible, "high" is
    while high - low > tolerance:
        v = (low + high) / 2
        _, tour = held_karp_night(places, v)
        if tour is None:
            low = v
        else:
            high = v
    return high
