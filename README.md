# 🎅 Santa Claus Trip

<p align="center"><img src="assets/Santa.Gift" width="480" alt="Santa flying around the globe"></p>

What is the shortest tour that takes Santa to every house in the world and back to the North Pole?

This is the Travelling Salesman Problem (TSP) on a sphere. It is NP-hard: with many houses the exact optimum is out of reach, so the project starts from the exact solution for a few cities and works its way up to good approximate tours for a million houses.

> **Status:** levels 1-6 complete. Final goal: an interactive Christmas-themed game.

## How to run

Python 3 is all you need, no external libraries.

```
python compare.py       # compare the algorithms
python test_santa.py    # run the tests
```

## The levels

| Level | Idea | File | Status |
|---|---|---|---|
| 1 | Distance on the sphere and exact shortest tour | `distance.py`, `held_karp.py` | ✅ |
| 2 | The lazy sleigh: always the nearest house | `lazy_sleigh.py` | ✅ |
| 3 | The optimizing elf: 2-opt, restarts, annealing | `elf.py`, `annealing.py` | ✅ |
| 4 | The certificate: how far are we from the optimum? | `certificate.py` | ✅ |
| 5 | Millions of houses: the serpentine | `serpentine.py` | ✅ |
| 6 | Arriving at night: time zones | `night.py` | ✅ |
| 🎮 | The game | | to do |

The reasoning behind each algorithm is in [theory.md](theory.md).

## Results

**10 cities**, where the optimum is known:

| Method | Km | Above optimum |
|---|---|---|
| Lazy sleigh | 72,273 | 10.6% |
| Elf (2-opt) | 69,740 | 6.8% |
| Stubborn elf, 1,000 attempts | 65,326 | 0% |
| Annealing | 65,326 | 0% |
| Held-Karp | 65,326 | optimal |

Optimal tour: North Pole → Tokyo → Sydney → Los Angeles → New York → Rio → Cape Town → Nairobi → Delhi → Rome → Reykjavik → North Pole

**10 cities, arriving between 11 pm and 6 am local time** (solar time, instantaneous stops):

| Speed | Km | Outcome |
|---|---|---|
| 2,000 km/h | | impossible |
| 2,351 km/h | 77,046 | minimum speed |
| 3,000 km/h | 69,890 | back at 34.8 UTC |

UTC hours are counted from the start of December 24 without resetting at midnight, so 34.8 is about 10:50 am on December 25.

**200 random houses**, where the optimum is unknown (a single run per method):

| Method | Km |
|---|---|
| Lazy sleigh | 275,477 |
| Elf (2-opt) | 246,288 |
| Annealing, T0 = 3000 | 255,005 |
| Annealing, T0 = 300 | 244,832 |
| Annealing, T0 = 30 | 242,236 |
| *Certificate: no tour can be shorter than* | *205,263* |

The best tour is therefore at most 18.0% above the optimum, whatever the optimum is.

**Large worlds:**

| Houses | Method | Km | Time |
|---|---|---|---|
| 10,000 | Lazy sleigh | 1,944,189 | 24 s |
| 10,000 | Serpentine | 2,105,762 | 0.01 s |
| 10,000 | Serpentine + elf, window 10 | 1,968,256 | 0.9 s |
| 1,000,000 | Serpentine | 20,819,878 | 3 s |

Times depend on the computer. The random methods give different results with different seeds: a serious comparison needs several runs.

## Note

This project was developed by reasoning step by step with an AI assistant (Claude), which contributed to the code, tests and documentation.
