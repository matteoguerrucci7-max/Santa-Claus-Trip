"""Compare the algorithms. Run with: python compare.py"""
import random
import time

from annealing import annealing
from certificate import strong_certificate
from data import cities, generate_houses
from distance import tour_length
from elf import elf, stubborn_elf
from held_karp import held_karp
from lazy_sleigh import lazy_sleigh
from night import held_karp_night, minimum_speed
from serpentine import serpentine


def run(name, function):
    random.seed(0)
    start = time.perf_counter()
    km, tour = function()
    seconds = time.perf_counter() - start
    print(f"{name:<32}{km:>12,.0f} km{seconds:>9.2f} s")
    return tour


print("== 10 cities ==")
lazy = run("Lazy sleigh", lambda: lazy_sleigh(cities))
run("Elf (2-opt)", lambda: elf(cities, lazy))
run("Stubborn elf, 1000 attempts", lambda: stubborn_elf(cities, 1000))
run("Annealing, T0=3000", lambda: annealing(cities, lazy))
optimal = run("Held-Karp (optimal)", lambda: held_karp(cities))
print(f"No tour can be shorter than {strong_certificate(cities):,.0f} km")
print("Optimal tour:", " -> ".join(optimal))

print("\n== 10 cities, arriving at night ==")
v = minimum_speed(cities)
back, night_tour = held_karp_night(cities, v)
print(f"Minimum speed: {v:,.0f} km/h, tour of {tour_length(cities, night_tour):,.0f} km")
print("Tour:", " -> ".join(night_tour))

print("\n== 200 random houses ==")
world = generate_houses(200)
lazy = run("Lazy sleigh", lambda: lazy_sleigh(world))
run("Elf (2-opt)", lambda: elf(world, lazy))
for T0 in (3000, 300, 30):
    run(f"Annealing, T0={T0}, 300k steps",
        lambda: annealing(world, lazy, T0=T0, steps=300_000))
print(f"No tour can be shorter than {strong_certificate(world):,.0f} km")

print("\n== 10,000 random houses ==")
world = generate_houses(10_000)
serp = run("Serpentine", lambda: serpentine(world))
run("Serpentine + elf, window 10", lambda: elf(world, serp, window=10))

print("\n== 1,000,000 random houses ==")
world = generate_houses(1_000_000)
run("Serpentine", lambda: serpentine(world))
