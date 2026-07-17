---

editor_options: 
  markdown: 
    wrap: 72
---

# Data Dictionary — raw_polio_trial.csv

One row = one child in a simulated Salk-style polio field trial. The file is deliberately dirty. This dictionary describes what each column SHOULD contain once cleaned.

| column | clean type | valid values / range | notes |
|--------------|--------------|-------------------------------|--------------|
| `child_id` | integer | unique, positive | duplicates exist in raw file — a repeated child_id means a duplicated row |
| `age` | integer | 6–9 (grades 1–3) | raw file has 0, negative, 999, and adult ages as errors |
| `background` | float | roughly −4 to +4 (standardized) | raw file has wild outliers (±15 to ±50) from noise |
| `income_bracket` | category | `low`, `middle`, `high` | raw file has typos (`lo`), whitespace, mixed case |
| `consent` | boolean | True / False | raw file mixes yes/no, Y/N, TRUE/FALSE, 1/0, case + whitespace |
| `vaccinated` | boolean | True / False | should be True only where consent is True (randomized within consenters) |
| `polio` | integer | 0 or 1 | raw file sometimes codes these as `yes`/`no` text |

## Ground truth baked into the generator (what your analysis should recover)

- The vaccine truly cuts polio risk by \~60% (a vaccinated child's risk is 0.40×).
- `background` is a CONFOUNDER: higher background raises BOTH the chance of consent AND the baseline polio risk (richer kids more vulnerable).
- The correct estimate comes from comparing vaccinated vs. placebo controls WITHIN consenters. Comparing consenters-vaccinated vs. no consents understates the vaccine (that's the confounding).

## Known dirt to find and fix

1.  Missing values (NaN) in age, income_bracket, background, consent.
2.  Impossible ages (0, negative, 999, adult).
3.  Inconsistent consent encodings.
4.  income_bracket typos / whitespace / case.
5.  background outliers.
6.  polio coded as text.
7.  \~300 fully duplicated rows.

## Suggested end goal

Recover a polio-rate table (cases per 100,000) for: - vaccinated consenters - placebo (unvaccinated) consenters - no consents (no consent) ...and show the confounding gap between the two unvaccinated groups.
