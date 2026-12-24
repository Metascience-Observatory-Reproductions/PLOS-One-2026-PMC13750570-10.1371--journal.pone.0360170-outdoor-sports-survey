# Reproducing data in "Ecological insights and societal impacts: Unveiling the relationship between outdoor sports and mental well-being among college students" with a random number generator

**Summary**

- The paper's S1 Data spreadsheet holds 330 survey participants and 10 data columns (3,300 cells).
  A short NumPy program seeded with `np.random.seed(42)` reproduces **3,265 of them exactly**: all
  of Sex, Major, Grade, Competition_risk, Equipment_risk, Mental_well-being,
  Outdoor_sports_frequency and Outdoor_sports_duration, 315 of 330 Teaching_risk cells and 310 of
  330 Personal_risk cells.
- The recipe is simple. The demographics and weekly frequency are `np.random.choice` with round
  probabilities. Teaching_risk is `randint(7, 17)`. The other three risk scores and the well-being
  score are that same draw plus or minus a small random integer. Duration is 30 minutes × frequency
  ± 10.
- Each of the 35 cells that differ is a cell where the program's value before capping is exactly
  16; in the sheet these cells hold 13 or 14. The 16 other cells with a value of 16 before capping
  (all in Teaching_risk) hold 15, as capping gives.
- The paper presents the file as "de-identified responses from 330 participants" and does not say
  that any values were simulated.
- The sheet does not match the paper's own sample description or its grade comparisons. For
  example, the paper reports 85 freshmen against 94 in the sheet, and a freshman personal-risk
  difference of 0.87 against −0.03 in the sheet. The kernel densities in Figs 3 and 4 peak at
  scores of 9–36, while the sheet's scores lie in 3–15.

**Paper.** Shaohong Chen. "Ecological insights and societal impacts: Unveiling the relationship
between outdoor sports and mental well-being among college students." *PLOS One* 2026; 21(11):
e0360170. [doi:10.1371/journal.pone.0360170](https://doi.org/10.1371/journal.pone.0360170) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13750570).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1371/journal.pone.0360170](https://doi.org/10.1371/journal.pone.0360170) and download
   the Supporting Information file **S1 Data** (`pone.0360170.s002.xlsx`). It has one sheet,
   `（）S1_Data`, with a header in row 1 and 330 participants in rows 2–331. The columns are
   A `ID`, B `Sex`, C `Major`, D `Grade`, E `Teaching_risk`, F `Personal_risk`,
   G `Competition_risk`, H `Equipment_risk`, I `Mental_well-being`, J `Outdoor_sports_frequency`
   and K `Outdoor_sports_duration`. The values are in cells B2:K331. `outdoor_sports_survey.csv`
   in this repository is a transcription of the whole sheet, with an added `Sheet_row` column, so
   you can check it against the original.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/PLOS-One-2026-PMC13750570-10.1371--journal.pone.0360170-outdoor-sports-survey.git
   cd PLOS-One-2026-PMC13750570-10.1371--journal.pone.0360170-outdoor-sports-survey
   ```
3. **Install.** You need Python 3. The replay uses NumPy's legacy `RandomState` generator
   (`np.random.seed`), whose stream has not changed between NumPy versions.
   ```
   pip install -r requirements.txt
   ```
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   ID: 1-330 in order (not generated): True
   Sex                        330 of 330 cells reproduced
   Major                      330 of 330 cells reproduced
   Grade                      330 of 330 cells reproduced
   Teaching_risk              315 of 315 cells reproduced; 15 cells with a drawn value of 16 differ
   Personal_risk              310 of 310 cells reproduced; 20 cells with a drawn value of 16 differ
   Competition_risk           330 of 330 cells reproduced
   Equipment_risk             330 of 330 cells reproduced
   Mental_well-being          330 of 330 cells reproduced
   Outdoor_sports_frequency   330 of 330 cells reproduced
   Outdoor_sports_duration    330 of 330 cells reproduced

   3265 of 3265 claimed cells reproduced (35 more cells, all with a drawn value of 16, differ; 3,300 data cells in all).
   ```
   Success means the last line reads `3265 of 3265` and the exit status is 0. The script exits
   non-zero if any cell other than the 35 listed under "Not explained" differs. It writes
   `compare.csv`, which gives the published value, the generated value and their difference for
   every cell.
5. **Check it by hand, without this repository's code.** Paste this into a Python session:
   ```python
   import numpy as np
   np.random.seed(42)
   sex = np.random.choice([1, 2], 330, p=[0.45, 0.55])
   major = np.random.choice([1, 2, 3], 330, p=[0.30, 0.35, 0.35])
   grade = np.random.choice([1, 2, 3, 4], 330, p=[0.25, 0.25, 0.25, 0.25])
   teaching = np.random.randint(7, 17, 330)
   print("Sex     ", sex[:5])
   print("Major   ", major[:5])
   print("Grade   ", grade[:5])
   print("Teaching", teaching[:5])
   ```
   It prints:
   ```
   Sex      [1 2 2 2 1]
   Major    [2 3 1 1 1]
   Grade    [2 4 3 1 1]
   Teaching [11  9 12  8  9]
   ```
   These equal the first five participants (IDs 1–5, sheet rows 2–6) in S1 Data: Sex B2:B6 =
   1, 2, 2, 2, 1; Major C2:C6 = 2, 3, 1, 1, 1; Grade D2:D6 = 2, 4, 3, 1, 1; Teaching_risk E2:E6 =
   11, 9, 12, 8, 9.

## Dataset

S1 Data is cited in "3.2.5 Final sample and missing data handling", after the sentence: "After
screening against four predefined exclusion criteria, 100 invalid questionnaires were eliminated,
leaving 330 valid samples (an effective response rate of 76.7%)". The Data Availability statement
says: "The dataset includes de-identified responses from 330 participants, covering all variables
analyzed: demographic information (gender, major, grade), four sports risk dimensions (teaching
risk, students’ personal risk, competition risk, sports equipment risk), mental health (WEMWBS
total score), and outdoor sports participation (frequency per week and typical duration in
minutes)."

The study design is described in "3.1 Study design and ethical approval" as follows: "A
cross-sectional, one-time questionnaire design was adopted to test H1, H2, and H3". The
questionnaire was run "using the Wenjuanxing online questionnaire platform" between April 25 and
October 25, 2023 (3.2.4). The only seed the paper names is a different one: "All randomization
operations (PPS sampling extraction, Ti algorithm weight initialization, and K-means clustering
grouping) were locked with a unified fixed random seed of 12345" (3.1). The data dictionary (S1
File) describes each risk column as a "Sum of Likert items" and the well-being column as the
WEMWBS total, "Sum of 14 items, each scored 1–5".

## Finding

This program generates every reproduced cell, in the order the stream is drawn:

```python
import sys
import numpy as np

N = 330                                          # participants, sheet rows 2-331
np.random.seed(42)                               # one seed for the whole sheet

# Demographics: one uniform draw per participant and column
sex = np.random.choice([1, 2], N, p=[0.45, 0.55])                          # column B, Sex
major = np.random.choice([1, 2, 3], N, p=[0.30, 0.35, 0.35])               # column C, Major
grade = np.random.choice([1, 2, 3, 4], N, p=[0.25, 0.25, 0.25, 0.25])      # column D, Grade

# Risk scores and well-being, all built on one draw per participant
teaching_draw = np.random.randint(7, 17, N)                     # 7 to 16
personal_step = np.random.choice([-3, -2, -1, 1, 2, 3], N)      # never 0
competition_step = np.random.randint(3, 6, N)                   # 3 to 5
equipment_step = np.random.randint(4, 7, N)                     # 4 to 6
wellbeing_step = np.random.randint(0, 7, N)                     # 0 to 6

teaching = np.clip(teaching_draw, 7, 15)                                     # column E, Teaching_risk
personal = np.clip(teaching_draw + personal_step, 6, 15)                     # column F, Personal_risk
competition = np.clip(teaching_draw - competition_step, 4, 11)               # column G, Competition_risk
equipment = np.clip(teaching_draw - equipment_step, 3, 10)                   # column H, Equipment_risk
wellbeing = np.maximum((57 - 1.2 * teaching_draw + wellbeing_step).astype(int), 40)   # column I

# Outdoor sports participation
frequency = np.random.choice([1, 2, 3, 4, 5], N, p=[0.20, 0.30, 0.25, 0.15, 0.10])  # column J
duration = np.clip(30 * frequency + np.random.randint(-10, 11, N), 20, 120)        # column K

ids = np.arange(1, N + 1)                                                    # column A, ID
sheet = np.column_stack([ids, sex, major, grade, teaching, personal, competition,
                         equipment, wellbeing, frequency, duration])
np.savetxt(sys.stdout, sheet, fmt="%d", delimiter=",")
```

- **Demographics (990 of 990 cells).** Sex, Major and Grade are `np.random.choice` with round
  probabilities: 45/55 for sex, 30/35/35 for major and 25 each for grade. They use the first 990
  uniform draws of the stream, one column after the other.
- **Risk scores (1,285 of 1,320 cells).**
  - Teaching_risk is `randint(7, 17)`, with the draw of 16 shown as 15.
  - Personal_risk is the same draw plus a non-zero step of −3 to +3.
  - Competition_risk is the draw minus 3 to 5, and Equipment_risk is the draw minus 4 to 6.
  - Each score is then held within its column's range: 7–15, 6–15, 4–11 and 3–10. These are the
    "observed range" values in the data dictionary.
  - 15 Teaching_risk and 20 Personal_risk cells differ (see "Not explained").
- **Mental_well-being (330 of 330).** The column is `int(57 − 1.2 × Teaching draw + randint(0, 7))`,
  held at a minimum of 40. It therefore falls as teaching risk rises: r = −0.864 between the two
  columns in the sheet.
- **Outdoor sports (660 of 660).** Frequency is `choice(1–5, p = 0.20/0.30/0.25/0.15/0.10)`.
  Duration is 30 × frequency plus `randint(-10, 11)`, held within 20–120. Neither depends on any
  risk or well-being value.
- **Derived columns.** All the derived columns use the unrounded integer draw, before it is held
  within range. Competition and Equipment use the Teaching draw 16, not the 15 printed for it.
- **ID** is 1–330 in order and takes no draws.
- The paper does not say that any of these values were simulated.

Section 4 of "How to reproduce" runs the full comparison. Section 5 checks the first rows by hand.

## Published vs generated values

From `compare.csv`. The first rows, the last rows and one row containing a differing cell:

| Sheet row (ID) | | Sex | Major | Grade | Teaching risk | Personal risk | Competition risk | Equipment risk | Mental well-being | Outdoor sports frequency | Outdoor sports duration |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2 (1) | published | 1 | 2 | 2 | 11 | 10 | 8 | 7 | 48 | 2 | 68 |
| | generated | 1 | 2 | 2 | 11 | 10 | 8 | 7 | 48 | 2 | 68 |
| 3 (2) | published | 2 | 3 | 4 | 9 | 12 | 6 | 3 | 48 | 1 | 36 |
| | generated | 2 | 3 | 4 | 9 | 12 | 6 | 3 | 48 | 1 | 36 |
| 4 (3) | published | 2 | 1 | 3 | 12 | 11 | 9 | 7 | 47 | 1 | 22 |
| | generated | 2 | 1 | 3 | 12 | 11 | 9 | 7 | 47 | 1 | 22 |
| 5 (4) | published | 2 | 1 | 1 | 8 | 6 | 5 | 3 | 51 | 3 | 97 |
| | generated | 2 | 1 | 1 | 8 | 6 | 5 | 3 | 51 | 3 | 97 |
| 329 (328) | published | 2 | 2 | 2 | 12 | 11 | 7 | 6 | 45 | 2 | 51 |
| | generated | 2 | 2 | 2 | 12 | 11 | 7 | 6 | 45 | 2 | 51 |
| 330 (329) | published | 1 | 2 | 1 | 15 | **14** | 10 | 10 | 44 | 3 | 84 |
| | generated | 1 | 2 | 1 | 15 | **15** | 10 | 10 | 44 | 3 | 84 |
| 331 (330) | published | 1 | 2 | 4 | 14 | **13** | 9 | 8 | 41 | 2 | 55 |
| | generated | 1 | 2 | 4 | 14 | **15** | 9 | 8 | 41 | 2 | 55 |
| 30 (29) | published | 2 | 3 | 4 | **14** | 14 | 11 | 10 | 40 | 2 | 63 |
| | generated | 2 | 3 | 4 | **15** | 14 | 11 | 10 | 40 | 2 | 63 |

The bold cells are among the 35 that differ. In each of them the program's value before capping is 16.
`compare.csv` has all 3,300 cells.

## Figures 3 and 4 compared with S1 Data

Fig 3 is captioned "Kernel density distribution of sports risk perception among freshmen", and
Fig 4 shows the same for upper-grade students. Both notes say "X-axis = total item score of each
risk dimension (3–15 points, sum of 3 items per dimension)" and give "bandwidth = 0.8".
`make_overlays.py` recomputes each density from S1 Data for the same group and draws it on the
published figure. The axes are calibrated from the figure's own frame and tick labels. It also
reads the highest point of each published curve.

| Figure | Group (S1 Data n) | Dimension | S1 Data scores | S1 Data density peak (score, density) | Published curve peak (score, density) |
|---|---|---|---|---|---|
| Fig 3 | freshmen (94) | Teaching risk | 7–15 | 14.2, 0.159 | 33.2, 0.067 |
| Fig 3 | freshmen (94) | Personal risk | 6–15 | 14.3, 0.139 | 32.6, 0.156 |
| Fig 3 | freshmen (94) | Competition risk | 4–11 | 10.5, 0.149 | 24.5, 0.089 |
| Fig 3 | freshmen (94) | Equipment risk | 3–10 | 9.7, 0.150 | 9.2, 0.089 |
| Fig 4 | upper-grade (236) | Teaching risk | 7–15 | 14.3, 0.136 | 28.2, 0.067 |
| Fig 4 | upper-grade (236) | Personal risk | 6–15 | 13.6, 0.129 | 35.7, 0.134 |
| Fig 4 | upper-grade (236) | Competition risk | 4–11 | 10.7, 0.134 | 22.3, 0.111 |
| Fig 4 | upper-grade (236) | Equipment risk | 3–10 | 9.6, 0.140 | 13.3, 0.089 |

- **Fig 3 does not plot the S1 Data scores.** Three of its four published curves peak at scores
  of 24.5–33.2, and its equipment curve is still above zero at 45, the axis end. Every S1 Data score is 15 or less. The
  caption gives n = 85 freshmen; the sheet has 94.
- **Fig 4 does not plot the S1 Data scores either.** Its curves peak at 13.3–35.7, against
  S1 Data peaks of 9.6–14.3. The text gives n = 245 upper-grade students; the sheet has 236.

## Figure overlays

Left: the figure as published. Right: the same figure with dashed curves drawn on top. Each
dashed curve is the kernel density (bandwidth 0.8) of one S1 Data risk column for the figure's
group, in that dimension's colour. All values of the group are used, including the 35 cells that
differ from the generator.

![Fig. 3: published, and with the S1 Data values drawn on top](overlays/figure_3_overlay.png)

Fig. 3 of Chen 2026 (CC BY 4.0), with the S1 Data values drawn on top.

![Fig. 4: published, and with the S1 Data values drawn on top](overlays/figure_4_overlay.png)

Fig. 4 of Chen 2026 (CC BY 4.0), with the S1 Data values drawn on top.

## Supporting observations (`python checks.py`)

1. **The sheet does not match the paper's sample description.** Section 3.2.5 reports "158 males
   (47.9%) and 172 females (52.1%); 85 freshmen (25.8%), 92 sophomores (27.9%), 88 juniors
   (26.7%), and 65 seniors (19.7%); 126 liberal arts (38.2%), 114 science (34.5%), and 90
   engineering (27.3%) majors". The sheet has 149/181 by sex, 94/80/84/72 by grade and
   100/120/110 by major. These counts are what `choice` with p = 45/55, 25×4 and 30/35/35 gives
   from seed 42.
2. **The grade comparisons do not follow from the sheet.**
   - The paper reports that freshmen had "a significantly higher average personal risk score
     (M = 3.82, SD = 0.65) than upper-grade students (mean difference = 0.87, 95% CI [0.62, 1.12])"
     (4.1.1). In the sheet, the freshman personal-risk item mean (score / 3) is 3.70 (SD 1.00),
     the difference is −0.03, and p = 0.82.
   - For teaching risk the paper gives "M = 3.56, SD = 0.68" for upper-grade students and a
     difference of 0.44 (4.1.2). The sheet gives 3.79 (SD 0.88), a difference of −0.03, and
     p = 0.82.
   - One-way ANOVAs across the four grades give F = 0.92–1.33 and p = 0.27–0.43 for the four risk
     columns. The paper reports "F = 6.28, p < 0.01" (4.1.3).
   - This is what the recipe implies: Grade and the risk scores are drawn independently.
3. **Participation is unrelated to well-being and risk in the sheet.** The paper reports a
   mediation of risk → well-being → participation with "indirect effect = 0.23, 95% CI [0.15,
   0.31]" (Abstract). In the sheet, r(Mental_well-being, frequency × duration) = −0.049
   (p = 0.38). r(Teaching_risk, frequency × duration) = +0.021 and r(Personal_risk, frequency ×
   duration) = +0.010. In the recipe, frequency and duration are drawn without reference to any
   other column.
4. **The risk columns are a fixed distance apart.** Teaching − Competition is always 3, 4 or 5,
   and Teaching − Equipment is always 4, 5 or 6. Well-being + Teaching always lies in 54–61.
   Duration − 30 × frequency spans −10 to +10 in every row not held at 20 or 120.
5. **Ranges.** The data dictionary (S1 File) gives Mental_well-being an "observed range 40–61",
   but the sheet's maximum is 54. The sheet's minimum of 40 is held by 36 participants, the
   recipe's floor. The other observed ranges in the dictionary equal the recipe's bounds.

Observations 6–9 list the 35 differing cells, the figure numbers above and the stream positions.

## Not explained

- **35 cells whose drawn value is 16.**
  - Teaching_risk: the Teaching draw is 16 in 31 rows. 16 of these rows hold 15, as `np.clip`
    gives. The other 15 hold 14 (sheet rows 30, 34, 37, 51, 75, 87, 108, 125, 128, 131, 167, 186,
    206, 242 and 246).
  - Personal_risk: the Teaching draw plus the Personal step is 16 in 20 rows. These hold 13 (7
    rows) or 14 (13 rows) rather than 15. Draws of 17–19 are printed as 15.
  - In these Teaching rows, the printed value follows the row's Personal step. Steps of −3 and −2
    go with 14 (14 rows) and steps of +1 to +3 with 15 (13 rows). A step of −1 goes with 14 once
    and with 15 three times.
  - `search_edits.py` tested whether the 14/15 pattern equals a uniform threshold or a low-bit
    `randint` at any position below 6,000 uniforms for NumPy legacy seeds 0–2999, 12345 and 8
    other date-like seeds. It also tested the Personal pattern for seed 42. It found nothing
    (`screen/search_edits_output.txt`).
  - Possible explanations include a later edit of out-of-range values, by hand or by a rule we
    have not identified, or an imputation step such as the MICE predictive mean matching that
    section 3.2.5 describes. We have not tested these.
- **The paper's statistics** (observations 1–3, Figs 3–4): we do not know what data they were
  computed from.

## Open checks

- No earlier version (preprint, thesis) was looked for.
- Figs 5–8 plot model outputs, not the sheet's columns; they were not compared.

## Technical notes

- `choice(..., p=...)` takes one uniform (two 32-bit words) per value; `randint` and `choice`
  without p take 32-bit words by masked rejection. In words of the seed-42 stream: Sex 0–659,
  Major 660–1319, Grade 1320–1979, Teaching draw 1980–2546, Personal step 2547–2977, Competition
  step 2978–3422, Equipment step 3423–3877, Well-being step 3878–4257, Frequency 4258–4917
  (uniforms 2129–2458), Duration step 4918–5414. They are contiguous: one program, in this order.
- `choice([-3, -2, -1, 1, 2, 3], N)` takes the same words as `randint(-3, 3, N)` and maps 0–5 to
  the six non-zero steps. Each other `randint` could equally be a `choice` over the same number of
  consecutive values.
- The screen reported two pieces of this stream as an affine map of uniforms: Grade and
  Outdoor_sports_frequency, uniforms 660–988 and 2129–2458. The kit's `floor(1 + 4u)` for Grade
  is equivalent to `choice` with four equal probabilities; its linear map for frequency reproduced
  290 of 311 cells because the real probabilities are unequal.

## Status

- Found with `rngdetect` version 0.6.1 (PMC Open Access supplementary-spreadsheet screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | pone.0360170.s002.xlsx [（）S1_Data | `np.random.seed(42)`, then `1 + 4 * np.random.random_sample(989)` | `rng(42)`, then `1 + 4 * rand(989, 1)` | 660–988 | 328 of 328 |
| F1B2 | pone.0360170.s002.xlsx [（）S1_Data | `np.random.seed(42)`, then `0.6120864645463051 + 3.9503581798445566 * np.random.random_sample(2459)` | `rng(42)`, then `0.6120864645463051 + 3.9503581798445566 * rand(2459, 1)` | 2129–2458 | 290 of 311 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `outdoor_sports_survey.csv` | S1 Data transcribed: all 330 rows and 11 columns, plus `Sheet_row` |
| `replay.py` | the seed-42 program; compares all 3,300 cells and writes `compare.csv` |
| `compare.csv` | sheet row, ID, then published / generated / diff for each of the 10 data columns |
| `checks.py` | sample counts, group comparisons, correlations, column structure, the 35 differing cells, stream positions |
| `make_overlays.py` | recomputes the Fig 3 and Fig 4 kernel densities from S1 Data, draws them on the published figures, writes `figure_comparison.csv` and `overlays/` |
| `figure_comparison.csv` | per figure and dimension: S1 Data range and density peak, published curve peak |
| `overlays/figure_3_overlay.png`, `overlays/figure_4_overlay.png` | the published figures with the S1 Data densities drawn on top |
| `search_edits.py`, `screen/search_edits_output.txt` | the search for a generator behind the 35 differing cells, and its output |
| `requirements.txt` | Python packages |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
python search_edits.py
python make_overlays.py      # needs sources/pone.0360170.g003.webp and g004.webp from the PMC Open Access bucket
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was supported by the 2023 Educational Science Planning Project (Moral Education Special Project) of Guangdong Province (Grant No. 2023JKDY049) and the 2025 Educational Science Planning Project (Moral Education Special Project) of Guangdong Province (Grant No. 2025JKDY075). The funders had no role in study design, data collection and analysis, decision to publish, or preparation of the manuscript."
