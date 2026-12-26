"""The worlds to visit: 10 real cities, or n random houses on the globe."""
import math
import random

POLE = "North Pole"

# (latitude, longitude) in degrees
cities = {
    POLE: (90.0, 0.0),
    "Rome": (41.9, 12.5),
    "Reykjavik": (64.1, -21.9),
    "New York": (40.7, -74.0),
    "Los Angeles": (34.1, -118.2),
    "Rio": (-22.9, -43.2),
    "Cape Town": (-33.9, 18.4),
    "Nairobi": (-1.3, 36.8),
    "Delhi": (28.6, 77.2),
    "Tokyo": (35.7, 139.7),
    "Sydney": (-33.9, 151.2),
}


def generate_houses(n, seed=1):
    """n houses uniform on the surface of the sphere, plus the Pole.

    Latitude must NOT be drawn uniformly in degrees: see theory.md, section 3.
    """
    rng = random.Random(seed)
    world = {POLE: (90.0, 0.0)}
    for k in range(1, n + 1):
        u = rng.random()
        lat = math.degrees(math.asin(2 * u - 1))
        lon = rng.uniform(-180, 180)
        world[f"House {k}"] = (lat, lon)
    return world
