"""Level 5: latitude strips swept in a zigzag. Time O(n log n)."""
import math

from distance import tour_length


def serpentine(places, pole="North Pole"):
    n = len(places) - 1
    # optimal strip height h = sqrt(3A/n), so k = pi R / h = sqrt(pi n / 12)
    k = max(1, round(math.sqrt(math.pi * n / 12)))
    strips = [[] for _ in range(k)]

    for h, (lat, lon) in places.items():
        if h != pole:
            i = min(k - 1, int((90 - lat) / 180 * k))  # 0 in the north, k-1 in the south
            strips[i].append(h)

    tour = [pole]
    for i, strip in enumerate(strips):
        tour += sorted(strip, key=lambda h: places[h][1], reverse=(i % 2 == 1))
    tour.append(pole)
    return tour_length(places, tour), tour
