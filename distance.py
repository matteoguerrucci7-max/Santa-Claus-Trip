"""Level 1: distance along the surface of the Earth."""
import math


def distance(a, b, R=6371.0):
    """Distance in km between two points (latitude, longitude) in degrees."""
    lat1, lon1 = a
    lat2, lon2 = b

    # 1. degrees -> radians
    phi1, lam1 = math.radians(lat1), math.radians(lon1)
    phi2, lam2 = math.radians(lat2), math.radians(lon2)

    # 2. cosine of the angle, clamped to [-1, 1] against rounding errors
    cos_theta = (
        math.sin(phi1) * math.sin(phi2)
        + math.cos(phi1) * math.cos(phi2) * math.cos(lam1 - lam2)
    )
    cos_theta = max(-1.0, min(1.0, cos_theta))

    # 3. angle -> km
    return R * math.acos(cos_theta)


def tour_length(places, tour):
    """Total length of a tour, given as a list of names."""
    return sum(distance(places[a], places[b]) for a, b in zip(tour, tour[1:]))
