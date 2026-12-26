"""Level 4: lower bounds. No tour can be shorter than these values."""
from distance import distance


def certificate(places, pole="North Pole"):
    """Length of the minimum spanning tree (Prim's algorithm). Time O(n^2)."""
    dist = lambda a, b: distance(places[a], places[b])
    # for each house outside the tree: distance to the closest point of the tree
    closest = {h: dist(pole, h) for h in places if h != pole}
    total = 0

    while closest:
        new = min(closest, key=closest.get)
        total += closest.pop(new)
        for h in closest:
            closest[h] = min(closest[h], dist(new, h))  # "new" is now in the tree too
    return total


def strong_certificate(places, pole="North Pole"):
    """1-tree bound, the best one over the choice of the house c. Time O(n^3)."""
    dist = lambda a, b: distance(places[a], places[b])
    bounds = []
    for c in places:
        if c == pole:
            continue
        others = {k: v for k, v in places.items() if k != c}
        two_edges = sorted(dist(c, k) for k in others)[:2]
        bounds.append(certificate(others, pole=pole) + sum(two_edges))
    return max(bounds)
