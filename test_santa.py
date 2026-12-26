"""Run with: python test_santa.py (or pytest)"""
import random
from itertools import permutations

from annealing import annealing
from certificate import certificate, strong_certificate
from data import POLE, cities, generate_houses
from distance import distance, tour_length
from elf import elf, stubborn_elf
from held_karp import held_karp
from lazy_sleigh import lazy_sleigh
from night import held_karp_night, minimum_speed
from serpentine import serpentine


def valid_tour(world, tour):
    return tour[0] == tour[-1] == POLE and sorted(tour[:-1]) == sorted(world)


def test_distance():
    assert abs(distance(cities[POLE], cities["Rome"]) - 5348) < 1
    assert abs(distance(cities["Rome"], cities["New York"]) - 6891) < 1
    assert distance(cities["Rome"], cities["Rome"]) < 0.001


def test_held_karp_matches_brute_force():
    names = list(cities)[:8]  # the Pole and 7 cities
    world = {c: cities[c] for c in names}
    brute = min(tour_length(world, [POLE, *p, POLE]) for p in permutations(names[1:]))
    assert abs(held_karp(world)[0] - brute) < 0.001


def test_known_values():
    assert round(held_karp(cities)[0]) == 65326
    assert round(lazy_sleigh(cities)[0]) == 72273
    assert round(elf(cities, lazy_sleigh(cities)[1])[0]) == 69740


def test_tours_are_valid_and_lengths_match():
    random.seed(0)
    world = generate_houses(40)
    lazy = lazy_sleigh(world)
    serp = serpentine(world)
    results = [lazy, serp, elf(world, serp[1], window=10), elf(world, lazy[1]),
               stubborn_elf(world, 3), annealing(world, lazy[1])]
    for km, tour in results:
        assert valid_tour(world, tour)
        assert abs(km - tour_length(world, tour)) < 0.01


def test_serpentine_and_window():
    world = generate_houses(200)
    km, tour = serpentine(world)
    assert round(km) == 311879
    assert elf(world, tour)[0] <= elf(world, tour, window=10)[0] <= km


def test_certificates_are_below_the_optimum():
    optimum = held_karp(cities)[0]
    assert round(certificate(cities)) == 48967
    assert round(strong_certificate(cities)) == 59397
    assert certificate(cities) <= strong_certificate(cities) <= optimum


def test_night():
    assert held_karp_night(cities, 2000) == (float("inf"), None)
    v = minimum_speed(cities)
    assert 2349 < v < 2352

    # the tour, simulated step by step, respects every window
    back, tour = held_karp_night(cities, v)
    assert valid_tour(cities, tour)
    time = 23 - cities[tour[1]][1] / 15
    for a, b in zip(tour[1:], tour[2:-1]):
        opens = 23 - cities[b][1] / 15
        time = max(time + distance(cities[a], cities[b]) / v, opens)
        assert time <= opens + 7 + 1e-9
    time += distance(cities[tour[-2]], cities[POLE]) / v
    assert abs(time - back) < 1e-9


def test_houses_are_uniform_on_the_sphere():
    world = generate_houses(100_000)
    beyond_60 = sum(abs(lat) > 60 for lat, _ in world.values()) / len(world)
    assert abs(beyond_60 - 0.134) < 0.005


if __name__ == "__main__":
    for name, test in list(globals().items()):
        if name.startswith("test_"):
            test()
            print("ok", name)
