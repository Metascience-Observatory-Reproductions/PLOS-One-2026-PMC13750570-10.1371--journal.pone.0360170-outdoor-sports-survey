"""Consistency checks on S1 Data of PMC13750570 that need no random-number generator.

Compares the sheet (outdoor_sports_survey.csv) with the numbers the paper reports, and lists the
structure of the risk columns. Paper quotations are in README.md. Run after make_overlays.py for
observation 8 (it reads figure_comparison.csv).
"""

import csv
from collections import Counter
from pathlib import Path

import numpy as np
from scipy import stats

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "outdoor_sports_survey.csv", encoding="utf-8")))
col = {k: np.array([int(r[k]) for r in rows]) for k in rows[0]}
N = len(rows)
sex, major, grade = col["Sex"], col["Major"], col["Grade"]
T, P, C, E = col["Teaching_risk"], col["Personal_risk"], col["Competition_risk"], col["Equipment_risk"]
M, F, D = col["Mental_well-being"], col["Outdoor_sports_frequency"], col["Outdoor_sports_duration"]


def pct(n):
    return f"{n} ({100 * n / N:.1f}%)"


print("1. Sample composition: paper (Sample section) vs S1 Data")
paper = {"Sex": ({1: 158, 2: 172}, {1: "male", 2: "female"}),
         "Grade": ({1: 85, 2: 92, 3: 88, 4: 65}, {1: "freshmen", 2: "sophomores", 3: "juniors", 4: "seniors"}),
         "Major": ({1: 126, 2: 114, 3: 90}, {1: "liberal arts", 2: "science", 3: "engineering"})}
for k, (counts, names) in paper.items():
    have = Counter(col[k].tolist())
    for code, n_paper in counts.items():
        print(f"   {k:5s} {code} {names[code]:12s} paper {pct(n_paper):13s} sheet {pct(have[code])}")

print("\n2. Freshmen vs upper-grade students (item mean = score / 3)")
fr, up = grade == 1, grade > 1
print(f"   group sizes: sheet {fr.sum()} freshmen, {up.sum()} upper-grade; paper n = 85 and n = 245")
for name, v in [("Teaching_risk", T), ("Personal_risk", P), ("Competition_risk", C), ("Equipment_risk", E)]:
    a, b = v[fr] / 3, v[up] / 3
    t = stats.ttest_ind(a, b)
    eta2 = t.statistic**2 / (t.statistic**2 + N - 2)
    print(f"   {name:16s} freshmen M = {a.mean():.2f}, SD = {a.std(ddof=1):.2f}; upper M = {b.mean():.2f}, "
          f"SD = {b.std(ddof=1):.2f}; difference {a.mean() - b.mean():+.2f}; t = {t.statistic:.2f}, "
          f"p = {t.pvalue:.2f}, eta2 = {eta2:.3f}")
print("   paper: freshmen personal risk M = 3.82, SD = 0.65, difference 0.87 (95% CI 0.62 to 1.12), "
      "partial eta2 = 0.062;\n          upper-grade teaching risk M = 3.56, SD = 0.68, difference 0.44 "
      "(0.25 to 0.63), partial eta2 = 0.055")

print("\n3. One-way ANOVA across the four grades (paper: F = 6.28, p < 0.01, partial eta2 = 0.058)")
for name, v in [("Teaching_risk", T), ("Personal_risk", P), ("Competition_risk", C), ("Equipment_risk", E)]:
    f = stats.f_oneway(*[v[grade == g] for g in (1, 2, 3, 4)])
    print(f"   {name:16s} F = {f.statistic:.2f}, p = {f.pvalue:.2f}")

print("\n4. Well-being and participation (paper: indirect effect 0.23, 95% CI 0.15 to 0.31)")
volume = F * D
for a_name, a in [("Mental_well-being", M), ("Teaching_risk", T), ("Personal_risk", P)]:
    for b_name, b in [("frequency", F), ("duration", D), ("frequency x duration", volume)]:
        r, p = stats.pearsonr(a, b)
        print(f"   r({a_name}, {b_name}) = {r:+.3f}, p = {p:.2f}")
r, p = stats.pearsonr(T, M)
print(f"   for comparison, r(Teaching_risk, Mental_well-being) = {r:+.3f}")

print("\n5. Structure of the risk and well-being columns")
print(f"   Teaching - Competition: {dict(sorted(Counter((T - C).tolist()).items()))}")
print(f"   Teaching - Equipment:   {dict(sorted(Counter((T - E).tolist()).items()))}")
print(f"   Personal - Teaching:    {dict(sorted(Counter((P - T).tolist()).items()))}")
print(f"   Well-being + Teaching:  {dict(sorted(Counter((M + T).tolist()).items()))}")
print(f"   Duration - 30 x frequency, rows with duration strictly between 20 and 120: "
      f"{dict(sorted(Counter((D - 30 * F)[(D > 20) & (D < 120)].tolist()).items()))}")
for name, v in [("Teaching_risk", T), ("Personal_risk", P), ("Competition_risk", C),
                ("Equipment_risk", E), ("Mental_well-being", M), ("Outdoor_sports_duration", D)]:
    print(f"   {name:24s} range {v.min()}-{v.max()}; cells at the minimum {int((v == v.min()).sum())}, "
          f"at the maximum {int((v == v.max()).sum())}")
print("   S1 File (Data_Dictionary.pdf) gives Mental_well-being 'observed range 40-61'; "
      f"the sheet's maximum is {M.max()}")

print("\n6. The 35 cells that differ from replay.py (drawn value 16)")
cmp_rows = list(csv.DictReader(open(HERE / "compare.csv", encoding="utf-8")))
for c in ("Teaching_risk", "Personal_risk"):
    diff = [(r["Sheet_row"], r[f"{c}_published"]) for r in cmp_rows if r[f"{c}_diff"] != "0"]
    print(f"   {c}: {len(diff)} cells; printed values {dict(sorted(Counter(v for _, v in diff).items()))}; "
          f"sheet rows {[int(s) for s, _ in diff]}")

print("\n7. The 31 rows whose Teaching draw is 16: printed Teaching value by the row's Personal_risk step")
# the first draws of replay.py's stream, repeated here only to find the rows (no comparison is made)
np.random.seed(42)
np.random.random_sample(3 * N)
draw = np.random.randint(7, 17, N)
step = np.random.choice([-3, -2, -1, 1, 2, 3], N)
m = draw == 16
tab = Counter(zip(step[m].tolist(), T[m].tolist()))
for s in (-3, -2, -1, 1, 2, 3):
    print(f"   Personal step {s:+d}: printed Teaching 14 in {tab[(s, 14)]} rows, 15 in {tab[(s, 15)]} rows")

print("\n8. Figs 3 and 4 against the S1 Data scores (figure_comparison.csv, from make_overlays.py)")
fc = HERE / "figure_comparison.csv"
if fc.exists():
    for r in csv.DictReader(open(fc, encoding="utf-8")):
        print(f"   {r['figure']} {r['dimension']:16s} S1 Data n = {r['n_file']}, scores {r['file_min']}-{r['file_max']}, "
              f"KDE peak at {r['file_peak_score']} ({r['file_peak_density']}); "
              f"published curve peak at {r['published_peak_score']} ({r['published_peak_density']})")
else:
    print("   run make_overlays.py first")

print("\n9. Stream positions of each step (32-bit words of the seed-42 Mersenne Twister; one uniform = 2 words)")
WORDS = np.random.RandomState(42).randint(0, 2**32, 6000, dtype=np.uint32)


def word_position(rs):
    state = rs.get_state()
    nxt = rs.randint(0, 2**32, dtype=np.uint32)
    rs.set_state(state)
    return int(np.where(WORDS == nxt)[0][0])


rs = np.random.RandomState(42)
steps = [("Sex = choice([1, 2], p)", lambda: rs.choice([1, 2], N, p=[0.45, 0.55])),
         ("Major = choice([1, 2, 3], p)", lambda: rs.choice([1, 2, 3], N, p=[0.30, 0.35, 0.35])),
         ("Grade = choice([1, 2, 3, 4], p)", lambda: rs.choice([1, 2, 3, 4], N, p=[0.25] * 4)),
         ("Teaching draw = randint(7, 17)", lambda: rs.randint(7, 17, N)),
         ("Personal step = choice([-3, -2, -1, 1, 2, 3])", lambda: rs.choice([-3, -2, -1, 1, 2, 3], N)),
         ("Competition step = randint(3, 6)", lambda: rs.randint(3, 6, N)),
         ("Equipment step = randint(4, 7)", lambda: rs.randint(4, 7, N)),
         ("Well-being step = randint(0, 7)", lambda: rs.randint(0, 7, N)),
         ("Frequency = choice([1..5], p)", lambda: rs.choice([1, 2, 3, 4, 5], N, p=[0.2, 0.3, 0.25, 0.15, 0.1])),
         ("Duration step = randint(-10, 11)", lambda: rs.randint(-10, 11, N))]
for name, step_fn in steps:
    start = word_position(rs)
    step_fn()
    end = word_position(rs) - 1
    extra = f" (uniforms {start // 2}-{(end + 1) // 2 - 1})" if "p)" in name else ""
    print(f"   {name:46s} words {start}-{end}{extra}")
