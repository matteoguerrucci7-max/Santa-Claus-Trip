"""Level 2: always go to the nearest unvisited house. Time O(n^2)."""
from distance import distance


def lazy_sleigh(places, pole="North Pole"):
    dist = lambda a, b: distance(places[a], places[b])
    to_visit = set(places) - {pole}
    here = pole
    tour, total = [pole], 0

    while to_visit:
        nearest = min(to_visit, key=lambda h: dist(here, h))
        total += dist(here, nearest)
        tour.append(nearest)
        to_visit.remove(nearest)
        here = nearest

    total += dist(here, pole)
    return total, tour + [pole]
