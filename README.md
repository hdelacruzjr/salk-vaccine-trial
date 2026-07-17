# The Salk Vaccine Field Trial (1954): A Confounding Analysis

An end-to-end analysis of the 1954 Salk polio vaccine trial, working from a
deliberately messy simulated dataset (~60,300 children). The project cleans the
data with documented decisions, computes polio rates per 100,000 across the
trial's three groups, and demonstrates why the *naive* comparison gives the
wrong answer.

## The question

Did the Salk vaccine reduce polio rates? And why does the obvious
comparison — vaccinated children versus those who refused the trial — mislead?

## Headline result

| Group      | Cases | Children | Rate per 100k |
|------------|-------|----------|---------------|
| control    | 17    | 13,758   | 123.56        |
| no consent | 13    | 27,855   | 46.67         |
| treatment  | 6     | 13,991   | 42.88         |

- **Vaccine effect (valid):** Among randomized consenters, the vaccine cut the
  polio rate from 123.56 to 42.88 per 100k — a two-thirds reduction. Because
  treatment and control were randomized from the same consenting population,
  their backgrounds are balanced (mean background +0.48 in both arms), so the
  difference is attributable to the vaccine.
- **The confounder:** The two *unvaccinated* groups — control (123.56) and
  no-consent (46.67) — differ sharply despite neither being vaccinated. This gap
  reflects background (+0.48 for consenters vs −0.46 for refusers), which drives
  both the decision to consent and baseline polio susceptibility.
- **The trap:** Comparing vaccinated consenters (42.88) to refusers (46.67)
  gives nearly identical rates, wrongly suggesting the vaccine has no effect.
  Refusers are not a valid control.

The result rests on 36 total cases; the direction is clear and matches the
historical trial, but the small count limits precision.

## Contents

- `polio_trial.ipynb` — the full analysis: inspection, cleaning decisions,
  rate table, and written finding.
- `raw_polio_trial.csv` — the simulated raw dataset.

## Running it

```
pip install pandas matplotlib
jupyter notebook polio_trial.ipynb
```

Run top to bottom (Restart & Run All); the notebook reproduces linearly from the
raw CSV.
