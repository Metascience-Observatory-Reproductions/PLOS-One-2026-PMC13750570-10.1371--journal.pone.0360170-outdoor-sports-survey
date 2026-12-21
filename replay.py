"""Regenerate the S1 Data survey sheet of PMC13750570 from np.random.seed(42) and compare it cell by cell.

Paper: Chen S. "Ecological insights and societal impacts: Unveiling the relationship between outdoor
sports and mental well-being among college students", PLOS One 2026; 21(11): e0360170.
https://doi.org/10.1371/journal.pone.0360170

S1 Data (pone.0360170.s002.xlsx, sheet "（）S1_Data", transcribed in outdoor_sports_survey.csv) has
330 rows and 11 columns. ID is 1-330. The other 10 columns (3,300 cells) come from one seeded
NumPy stream, drawn in this order:
  Sex, Major, Grade             np.random.choice(codes, 330, p=...)
  Teaching_risk                 randint(7, 17), printed values above 15 shown as 15
  Personal_risk                 Teaching draw + choice([-3,-2,-1,1,2,3]), kept within 6-15
  Competition_risk              Teaching draw - randint(3, 6), kept within 4-11
  Equipment_risk                Teaching draw - randint(4, 7), kept within 3-10
  Mental_well-being             int(57 - 1.2 * Teaching draw + randint(0, 7)), at least 40
  Outdoor_sports_frequency      np.random.choice(1..5, 330, p=...)
  Outdoor_sports_duration       30 * frequency + randint(-10, 11), kept within 20-120

35 cells differ: Teaching_risk and Personal_risk cells whose drawn value is exactly 16 (README,
"Not explained"). They are listed, not claimed. Every other cell must equal the program's output.

Run:  python replay.py      (NumPy only; writes compare.csv; exits non-zero on any other mismatch)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 330

# ============================ the generating recipe ============================
np.random.seed(42)                                                            # one seed, one stream

sex = np.random.choice([1, 2], N, p=[0.45, 0.55])                            # uniforms 0-329
major = np.random.choice([1, 2, 3], N, p=[0.30, 0.35, 0.35])                 # uniforms 330-659
grade = np.random.choice([1, 2, 3, 4], N, p=[0.25, 0.25, 0.25, 0.25])       # uniforms 660-989

teaching_draw = np.random.randint(7, 17, N)                                  # 7-16
personal_step = np.random.choice([-3, -2, -1, 1, 2, 3], N)
competition_step = np.random.randint(3, 6, N)
equipment_step = np.random.randint(4, 7, N)
wellbeing_step = np.random.randint(0, 7, N)

teaching = np.clip(teaching_draw, 7, 15)
personal = np.clip(teaching_draw + personal_step, 6, 15)
competition = np.clip(teaching_draw - competition_step, 4, 11)
equipment = np.clip(teaching_draw - equipment_step, 3, 10)
wellbeing = np.maximum((57 - 1.2 * teaching_draw + wellbeing_step).astype(int), 40)

frequency = np.random.choice([1, 2, 3, 4, 5], N, p=[0.20, 0.30, 0.25, 0.15, 0.10])   # uniforms 2129-2458
duration = np.clip(30 * frequency + np.random.randint(-10, 11, N), 20, 120)

GEN = {
    "Sex": sex, "Major": major, "Grade": grade,
    "Teaching_risk": teaching, "Personal_risk": personal,
    "Competition_risk": competition, "Equipment_risk": equipment,
    "Mental_well-being": wellbeing,
    "Outdoor_sports_frequency": frequency, "Outdoor_sports_duration": duration,
}
# Cells whose drawn value is exactly 16 (Teaching_risk: the Teaching draw; Personal_risk: Teaching
# draw + step). Their printed values follow another rule (README, "Not explained").
SET_ASIDE = {
    "Teaching_risk": teaching_draw == 16,
    "Personal_risk": (teaching_draw + personal_step) == 16,
}

# ============================ compare with the sheet ============================
rows = list(csv.DictReader(open(HERE / "outdoor_sports_survey.csv", encoding="utf-8")))
assert len(rows) == N
pub = {c: np.array([int(r[c]) for r in rows]) for c in GEN}
ids = np.array([int(r["ID"]) for r in rows])

out = []
for i, r in enumerate(rows):
    rec = {"Sheet_row": r["Sheet_row"], "ID": r["ID"]}
    for c, g in GEN.items():
        p, v = int(pub[c][i]), float(g[i])
        d = p - v
        rec[f"{c}_published"] = p
        rec[f"{c}_generated"] = repr(v)
        rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
    out.append(rec)
with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

ok_all = bool((ids == np.arange(1, N + 1)).all())
print(f"ID: 1-{N} in order (not generated): {ok_all}")
total_claimed = total_ok = total_other = 0
for c, g in GEN.items():
    same = pub[c] == g
    aside = SET_ASIDE.get(c, np.zeros(N, bool))
    claimed = ~aside | same                    # a set-aside cell that still equals the program counts
    n_ok = int((same & claimed).sum())
    bad = np.where(~same & ~aside)[0]          # a mismatch outside the documented cells
    total_claimed += int(claimed.sum())
    total_ok += n_ok
    total_other += int((~same & aside).sum())
    note = ""
    if aside.any():
        note = f"; {int((~same & aside).sum())} cells with a drawn value of 16 differ"
    print(f"{c:26s} {n_ok:3d} of {int(claimed.sum()):3d} cells reproduced{note}")
    if len(bad):
        ok_all = False
        print(f"  MISMATCH at sheet rows {[int(rows[i]['Sheet_row']) for i in bad]}")

print(f"\n{total_ok} of {total_claimed} claimed cells reproduced "
      f"({total_other} more cells, all with a drawn value of 16, differ; 3,300 data cells in all).")
sys.exit(0 if ok_all and total_ok == total_claimed else 1)
