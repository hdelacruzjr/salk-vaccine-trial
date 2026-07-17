"""
Generate a REALISTICALLY MESSY polio-trial dataset.
====================================================

This writes raw_polio_trial.csv — one row per child — with real-world dirt
baked in ON PURPOSE. Your job is to clean it, engineer features, analyze it,
and recover the vaccine's true effect while seeing through the confounding.

The clean generative truth (what you're trying to recover):
    - family_background drives BOTH consent AND polio risk  (confounder)
    - richer children are MORE vulnerable to polio
    - the vaccine truly cuts polio risk by ~60%

What has been deliberately dirtied (documented so I can grade myself, but
try to FIND these before re-reading this list):
    - missing values (blank cells) in several columns
    - 'age' has impossible outliers (data-entry errors: 0, negative, 999)
    - 'consent' recorded inconsistently: yes/no, Y/N, TRUE/FALSE, 1/0, mixed case
    - 'income_bracket' has inconsistent labels and some typos
    - a few fully duplicated rows
    - 'polio' occasionally coded as text instead of 0/1
    - some background values are wild outliers (sensor/entry noise)
    - column has trailing/leading whitespace in some string cells
"""

import numpy as np
import pandas as pd

rng = np.random.default_rng(1954)
N = 60_000

# ---- clean generative process -------------------------------------------
background = rng.normal(0, 1, N)

p_consent = 1 / (1 + np.exp(-(1.2 * background)))
consent   = rng.random(N) < p_consent

# randomized assignment WITHIN consenters (the good design)
coin       = rng.random(N) < 0.5
vaccinated = consent & coin

BASELINE = 70 / 100_000
risk = BASELINE * np.exp(0.55 * background) * np.where(vaccinated, 0.40, 1.0)
polio = (rng.random(N) < risk).astype(int)

# an age variable, loosely tied to nothing (grades 1-3 -> ages ~6-9)
age = rng.integers(6, 10, N).astype(float)

# an income bracket derived from background (clean version)
bracket = np.where(background < -0.5, "low",
           np.where(background < 0.5, "middle", "high"))

df = pd.DataFrame({
    "child_id":   np.arange(1, N + 1),
    "age":        age,
    "background": background,
    "income_bracket": bracket,
    "consent":    consent,
    "vaccinated": vaccinated,
    "polio":      polio,
})

# =========================================================================
# NOW WE MAKE IT DIRTY
# =========================================================================

# 1. inconsistent consent encodings
consent_str = np.where(df["consent"], "yes", "no").astype(object)
flip_style = rng.random(N)
consent_str[flip_style < 0.15] = np.where(df["consent"][flip_style < 0.15], "Y", "N")
consent_str[(flip_style >= 0.15) & (flip_style < 0.30)] = \
    np.where(df["consent"][(flip_style >= 0.15) & (flip_style < 0.30)], "TRUE", "FALSE")
consent_str[(flip_style >= 0.30) & (flip_style < 0.40)] = \
    np.where(df["consent"][(flip_style >= 0.30) & (flip_style < 0.40)], "1", "0")
# random case + whitespace mess
mess = rng.random(N) < 0.1
consent_str[mess] = [f"  {v.upper()} " for v in consent_str[mess]]
df["consent"] = consent_str

# 2. income_bracket typos + whitespace + inconsistent case
typo = rng.random(N) < 0.08
df.loc[typo, "income_bracket"] = df.loc[typo, "income_bracket"].map(
    {"low": "lo", "middle": "Middle ", "high": " HIGH"}).fillna(df["income_bracket"])

# 3. age outliers / impossible values
bad_age = rng.choice(N, 400, replace=False)
df.loc[bad_age[:150], "age"] = 999
df.loc[bad_age[150:250], "age"] = 0
df.loc[bad_age[250:320], "age"] = -5
df.loc[bad_age[320:], "age"] = rng.integers(40, 80, 80)  # adults in a kids' trial

# 4. background outliers (noise)
bad_bg = rng.choice(N, 200, replace=False)
df.loc[bad_bg, "background"] = rng.choice([-15, 20, 50, -30], 200)

# 5. polio coded as text sometimes
txt = rng.random(N) < 0.05
df["polio"] = df["polio"].astype(object)
df.loc[txt & (df["polio"] == 1), "polio"] = "yes"
df.loc[txt & (df["polio"] == 0), "polio"] = "no"

# 6. missing values scattered around
for col, frac in [("age", 0.03), ("income_bracket", 0.04),
                  ("background", 0.02), ("consent", 0.02)]:
    miss = rng.random(N) < frac
    df.loc[miss, col] = np.nan

# 7. duplicate rows
dups = df.sample(300, random_state=1).copy()
df = pd.concat([df, dups], ignore_index=True)

# shuffle so dups aren't all at the end
df = df.sample(frac=1, random_state=7).reset_index(drop=True)

df.to_csv("raw_polio_trial.csv", index=False)
print(f"Wrote raw_polio_trial.csv  ({len(df):,} rows, {df.shape[1]} columns)")
print("\nFirst few rows of the mess:")
print(df.head(10).to_string(index=False))
print("\nColumn dtypes (note how many are 'object' because of the dirt):")
print(df.dtypes)
