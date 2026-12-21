"""Search for a generator behind the 35 cells whose drawn value is 16 (README, "Not explained").

In Teaching_risk, the 31 rows whose Teaching draw is 16 are printed as 14 or 15. Read in row
order, 14 -> 0 and 15 -> 1 give a 31-step binary pattern. This script asks whether that pattern
equals, at any stream position below 6,000 doubles or 12,000 32-bit words:
  * a two-way split of consecutive uniforms (choice([14, 15], p=...) or any threshold rule), or
  * the low bit of consecutive 32-bit words (randint(14, 16) or choice([14, 15]) without p),
for NumPy legacy seeds 0-2999 and a few date-like seeds and 12345 (the seed the paper names).
It does the same for the 20 Personal_risk cells (13 -> 0, 14 -> 1) for seed 42 only, where a
20-step pattern is short enough that chance hits are expected over many seeds.
Prints every hit; an empty list means none.
"""

import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view as windows

HERE = Path(__file__).resolve().parent
N = 330
rows = list(csv.DictReader(open(HERE / "outdoor_sports_survey.csv", encoding="utf-8")))
teaching = np.array([int(r["Teaching_risk"]) for r in rows])
personal = np.array([int(r["Personal_risk"]) for r in rows])

np.random.seed(42)                                   # the replay.py stream, to locate the cells
np.random.random_sample(3 * N)
teaching_draw = np.random.randint(7, 17, N)
personal_draw = teaching_draw + np.random.choice([-3, -2, -1, 1, 2, 3], N)
y_t = (teaching[teaching_draw == 16] == 15).astype(int)
y_p = (personal[personal_draw == 16] == 14).astype(int)
print(f"Teaching_risk cells with draw 16: {len(y_t)}, pattern {''.join(map(str, y_t))}")
print(f"Personal_risk cells with draw 16: {len(y_p)}, pattern {''.join(map(str, y_p))}")


def hits(seed, y, n_doubles=6000, n_words=12000):
    L = len(y)
    u = windows(np.random.RandomState(seed).random_sample(n_doubles), L)
    lo1 = np.where(y == 1, u, np.inf).min(1)
    hi0 = np.where(y == 0, u, -np.inf).max(1)
    lo0 = np.where(y == 0, u, np.inf).min(1)
    hi1 = np.where(y == 1, u, -np.inf).max(1)
    split = np.where((lo1 > hi0) | (lo0 > hi1))[0]
    w = windows(np.random.RandomState(seed).randint(0, 2**32, n_words, dtype=np.uint32) & 1, L)
    bit = np.where((w == y).all(1) | (w == 1 - y).all(1))[0]
    return split.tolist(), bit.tolist()


seeds = list(range(3000)) + [12345, 123456, 20230425, 2020, 2021, 2022, 2023, 2024, 2025]
found = []
for s in seeds:
    a, b = hits(s, y_t)
    if a or b:
        found.append((s, a[:5], b[:5]))
print(f"Teaching_risk pattern, {len(seeds)} seeds: hits {found}")
a, b = hits(42, y_p)
print(f"Personal_risk pattern, seed 42: uniform-split hits {a}, low-bit hits {b}")
