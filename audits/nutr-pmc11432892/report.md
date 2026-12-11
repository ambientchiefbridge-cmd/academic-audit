# Audit Report: Decreases in purchases of energy, sodium, sugar, and saturated fat 3 years after implementation of the Chilean food labeling and marketing law: An interrupted time series analysis.

- Work ID: `nutr-pmc11432892`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pmed.1004463`
- PMCID: `PMC11432892`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11432892` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11432892&retmode=xml` (SHA-256: `a800867db091cd07c74135eec3eaef9b0b05347c2a6ad70838ab61b969ed8939`)

Taillie et al. (2024, *PLoS Medicine*, DOI `10.1371/journal.pmed.1004463`, PMCID `PMC11432892`) report an interrupted time series analysis evaluating changes in household food and beverage nutrient purchases across Phases 1 and 2 of the Chilean Law of Food Labeling and Advertising (July 2013 to June 2019). The study analyzes longitudinal Kantar WorldPanel Chile purchase records from 2,844 households (138,391 household-month observations in descriptive Table 1) linked to annual nutrition facts panel photographs, fitting correlated random-effects exponential mean (quasi-likelihood Poisson) regressions on 138,367 household-month observations across 2,842 households. The JATS XML editorial timeline records manuscript receipt on November 16, 2023, acceptance on August 19, 2024 (277 days), and publication on September 27, 2024. No ClinicalTrials.gov NCT identifiers are associated with this observational panel evaluation. All audit checks anchor directly to the SHA-256-verified canonical JATS XML record `pmc_pmc11432892`.

## Audited Claims & Verbatim Quotes

In Table 3 (`pmed.1004463.t003`), the Phase 1 total relative change in energy purchases for products with two or more excess nutrients of concern (`≥2 excess NOCs`) is printed as `-16.9%` with a 95% confidence interval of `(19.0, -14.8%)`:

> `-15.1) (-27.2, -18.1) (-29.6, -21.7) ≥2 excess NOCs -23.4 -16.9% -29.5 -21.6% (-26.9, -19.9) (19.0, -14.8%) (-36.0, -23.1) (-25.4, -17.9) All -40.0 -8.8% -36.2 -8.3% (-48.5, -31.5) (-10.5, -7.1) (-51.8,`

In the Adjusted Results prose (`sec017`), the Phase 2 absolute energy change for foods with two or more excess nutrients of concern is reported as `-27.1 calories/capita/day` with `95% CI -33.4, 20.8`:

> `only for foods with 2 or more nutrients of concern (-20.3%, -27.1 calories/capita/day, 95% CI -33.4, 20.8), whereas we observed relative and absolute increases in calories purchases for foods with`

In Table 3 (`pmed.1004463.t003`), the corresponding Foods Phase 2 `≥2 excess NOCs` row prints the negative upper bound `-20.8`:

> `3.2 8.7% 4.2 11.8% (1.9, 4.6) (4.8, 12.7) (1.9, 6.4) (4.7, 18.8) ≥2 excess NOCs -20.8 -15.3% -27.1 -20.3% (-24.2, -17.4) (-17.4, -13.2) (-33.4, -20.8) (-24.0, -16.5) All -19.6 -5.5% -12.8 -3.8% (-26.5,`

Cross-table sample-size conservation and headline Table 2 estimates anchor to Methods (`sec008`), Table 2 (`pmed.1004463.t002`), and Supporting Information (`sec026`, S1 Table Note 6):

> `The final analytical sample included 2,844 unique households (median follow-up, 64 months; 138,391 household-month observations) from cities (population >20,000) across 13 of Chile’s 16 regions. The Kantar sample is weighted`

> `beverage tax changes (pre-post dummy), and unobserved time-invariant household characteristics. N = 138,367 household-month obs. (2,842 households).`

> `begin contributing data at the end of their first calendar month rather than at the start. 6. Another 24 household-month observations were excluded from the estimation sample because of missing administrative region, which meant`

## Deterministic Forensic Verification

Five deterministic kernel checks were executed against `pmc_pmc11432892`:

1. `chk_table3_ci_inversion` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`): Evaluating `beta = -16.9`, `ci_low = 19.0`, `ci_high = -14.8` with `df_resid = 2841` flags `point_estimate_outside_ci`. The printed lower bound (`19.0`) exceeds the printed upper bound (`-14.8`), and `-16.9` falls outside the printed interval `[19.0, -14.8]` (as well as the sorted range `[-14.8, 19.0]`). In addition, the Results prose (`95% CI -33.4, 20.8` for `-27.1`) contradicts Table 3 (`(-33.4, -20.8)`).
2. `chk_table2_headline_clean` (`regression_consistency` -> `REPRODUCED_CLEAN`): Evaluating the headline Table 2 Phase 2 High-in energy reduction (`beta = -51.6`, `ci_low = -60.7`, `ci_high = -42.6`, `df_resid = 2841`) confirms exact CI containment and midpoint symmetry (midpoint `-51.65`, implied SE `4.62`). An exhaustive check of all 408 estimate-CI pairs across Tables 2 through 6 confirmed that 407 of 408 pairs satisfy containment and midpoint symmetry within `0.1` rounding tolerance, and all 18 `Low vs. high` SES difference rows in Table 4 equal `Low SES - High SES` within `0.1` rounding.
3. `chk_sample_conservation_clean` (`economics_forensics`, `cross_table_sample_conservation` -> `REPRODUCED_CLEAN`): Comparing Table 1 (`138,391` household-months, `2,844` households) against Tables 2–6 (`138,367` household-months, `2,842` households) yields a `0.017%` difference (`24` observations) explicitly disclosed in S1 Table Note 6.
4. `chk_editorial_timeline_clean` (`editorial_and_cartel_forensics`, `review_timeline_impossibility` -> `REPRODUCED_CLEAN`): Verifies a normal 277-day review turnaround (`2023-11-16` to `2024-08-19`, published `2024-09-27`).
5. `chk_llm_residue_clean` (`llm_and_reference_forensics`, `llm_prompt_residue` -> `REPRODUCED_CLEAN`): Confirms zero LLM prompt or refusal artifacts in the full XML text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both interval anomalies are fully explained by single-character minus-sign omissions during manuscript preparation or typesetting. In Table 3 (`Total`, `Phase 1`, `≥2 excess NOCs`), the reported upper bound is `-14.8%` and the point estimate is `-16.9%`, implying a half-width of `2.1` percentage points (`SE ≈ 1.07%`). Restoring the missing negative sign on the lower bound (`-19.0%` instead of `19.0%`) produces the symmetric interval `(-19.0, -14.8%)`, whose arithmetic midpoint is `(-19.0 + -14.8) / 2 = -16.9%` (exact match, discrepancy `0.0` percentage points vs `19.0` percentage points as printed). Similarly, in the Results text (`Foods`, `Phase 2`, `≥2 excess NOCs`), restoring the omitted minus sign on `20.8` recovers Table 3's printed interval `(-33.4, -20.8)` (`SE ≈ 3.21 kcal/capita/day`), whose midpoint is `(-33.4 + -20.8) / 2 = -27.1` kcal/capita/day (exact match vs midpoint `-6.3` under `(-33.4, 20.8)`).

## Falsification Checks & Alternative Explanations

We evaluated four benign alternative explanations for the Table 3 and prose interval discrepancies. First, rounding tolerance is ruled out: 1-decimal rounding cannot shift a lower bound from `-19.0` to `+19.0` (a `38.0`-point sign inversion) or an upper bound from `-20.8` to `+20.8` (a `41.6`-unit shift). Second, asymmetric bootstrap or log-scale confidence intervals are ruled out by checking the Table 3 footnote and all 408 estimate-CI pairs across Tables 2–6: all intervals use symmetric normal-approximation bounds (`est ± 1.96 * SE`), and 407 of 408 printed intervals match their midpoint within `<= 0.1`. Third, an intentional positive upper bound in the Results prose is ruled out because Table 3 itself prints `(-33.4, -20.8)` for the exact same `-27.1` estimate. Fourth, cross-table sample attrition (`138,391` in Table 1 vs `138,367` in Tables 2–6) was tested as a separate conservation hypothesis and confirmed to be a benign, disclosed 24-observation exclusion for missing region and unemployment covariates in S1 Table Note 6.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML article (`pmc_pmc11432892`), including all six main tables, text sections, editorial metadata, and Supporting Information captions and notes. Individual `.docx` supplementary tables (`S1`–`S12 Tables`) and the proprietary Kantar WorldPanel Chile microdata (restricted under commercial license, with Stata analysis code hosted externally on OSF) were not locally cached or re-executed, and bibliography DOIs were not queried against external bibliographic registries in this offline audit pass. The confirmed verdict reflects two localized sign-omission errors in published 95% confidence bounds (an inverted interval in Table 3 and a sign drop in Results prose), while the remaining 407 tabular intervals, Table 4 subgroup differences, sample-size disclosures, and editorial chronology are internally consistent and give no indication of broader statistical error.
