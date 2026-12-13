# Audit Report: Mechanisms of interactive specialization and emergence of functional brain circuits supporting cognitive development in children

- Work ID: `educ-pmc6220196`
- Track: `education-policy`
- DOI: `10.1038/s41539-017-0017-2`
- PMCID: `PMC6220196`
- Journal: NPJ science of learning (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6220196` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6220196&retmode=xml` (SHA-256: `4cc795a0d82dfb29a97ed49815e98a98cfba600cad353ccbbf3e599197f8f871`)

Battista et al. (2018) investigate longitudinal developmental changes in task-related functional brain connectivity and arithmetic performance in children aged 7 to 14 years. From 49 recruited right-handed children scanned across multiple time points, 14 were excluded for excessive head motion and 5 for MRI scanning artifacts, yielding a final sample of `N = 30` children (`49 - 14 - 5 = 30`) contributing `69` longitudinal scan visits (`23` children with 2 visits, `5` with 3 visits, and `2` with 4 visits; `23*2 + 5*3 + 2*4 = 69`). The article was received on 2017-05-23, accepted on 2017-11-27 (188-day review turnaround), and published on 2018-01-10. Longitudinal trajectories were modeled with hierarchical linear models (HLMs) in R using `lme4` and `lmerTest` (which computes Satterthwaite denominator degrees of freedom).

## Audited Claims & Verbatim Quotes

We extracted Gate-A verified verbatim quotes from `PMC6220196_fullText.xml` covering sample accounting, modeling software, and Tables 1 through 5:

1. **Sample and HLM specification (`.//sec[@id='Sec17']` and `.//sec[@id='Sec16']`)**:
   > "five children had three visits, and two children had four visits, resulting in a total of 69 time points in the sample."
   > "fixed effect, while individual participants were modeled as random effects. The R package lmerTest 71 was used for additional significance testing of models. A linear growth model with age"

2. **Table 2 — Longitudinal IPS Connectivity Models (`.//table-wrap[@id='Tab2']`)**:
   > "L vlPFC R IPS R SPL R FG Fixed effects Intercept Est. (SE) 2.34 (0.961) 3.55(0.797) 3.58 (0.0.971) -3.06 (0.710) -2.79 (0.610) -2.77 (0.662)"
   > "Age slope Est. (SE) -0.230 (0.0951) -0.349 (0.0777) -0.380 (0.0961) 0.252 (0.0705) 0.208 (0.0602) 0.232 (0.0656)"
   > "Age slope t (p) -2.41 (0.0189) -4.42 (5.29e-05) -0.380 (0.000211) 2.72 (0.00065) 3.46 (0.00104) 3.54 (0.000779)"

3. **Table 3 — Regional Activation Models (`.//table-wrap[@id='Tab3']`)**:
   > "Intercept Est. (SE) 0.1 (0.06) 0.021 (0.0617) 0.119 (0.00673) -0.208 (0.0531) -0.254 (0.0512) -0.371 (0.0685) Intercept t (p) 1.63 (0.116) 0.34 (0.74) 1.77 (0.0814) -3.92 (0.000209) -4.97 (2.44e-05) -5.42 (9.66e-06)"

4. **Table 1 & Table 4 — Behavioral and NumOps Models (`.//table-wrap[@id='Tab1']`, `.//table-wrap[@id='Tab4']`)**:
   > "slope estimate (SE) 2.46 (1.06) -179.8 (27.0) Age slope t ( p value) 2.31 (0.027) - 6.66 (2.02e-08)"
   > "NumOps estimate (SE) 0.07 (0.03) NumOps t (p) 2.61 (0.015 )"

## Deterministic Forensic Verification

Eight deterministic checks were executed in `proof.json` against the canonical JATS XML:

- **`chk_table2_lvlpfc_age_slope` (`nhst`, `DECISION_P_MISMATCH`)**: For `L vlPFC` age slope, Table 2 prints `t = -0.380` alongside `p = 0.000211` (bolded as significant). Evaluating `t = -0.380` at `df = 67` (`69` longitudinal observations minus `2` fixed-effect parameters) yields two-tailed `p = 0.705147` (`abs_p_delta = 0.704936`), reversing the statistical significance decision at `alpha = 0.05`.
- **`chk_table2_rips_age_slope` (`nhst`, `MINOR_NHST_DRIFT`)**: For `R IPS` age slope, Table 2 prints `t = 2.72` with `p = 0.00065`. At `df = 67`, `t = 2.72` yields two-tailed `p = 0.008307` (`abs_p_delta = 0.007657`, a 12.8-fold discrepancy relative to the printed `p`-value).
- **`chk_table1_rt_age_slope` (`nhst`, `REPRODUCED_CLEAN`)**: Scanner arithmetic RT age slope reports `Est. (SE) = -179.8 (27.0)` (ratio `-6.6593`), `t = -6.66`, `p = 2.02e-08`, reproducing cleanly at `df = 50` (`p = 2.04e-08`).
- **`chk_table3_rips_intercept` (`nhst`, `REPRODUCED_CLEAN`)**: Regional activity in `R IPS` reports `Est. (SE) = -0.208 (0.0531)` (ratio `-3.9171`), `t = -3.92`, `p = 0.000209`, reproducing cleanly at `df = 68` (`p = 0.0002083`).
- **`chk_table4_numops_effect` (`nhst`, `REPRODUCED_CLEAN`)**: The `NumOps` predictor in Table 4 reports `t = 2.61`, `p = 0.015`, reproducing cleanly at `df = 25` (`p = 0.01507`).
- **`chk_table2_pcurve_fragility` (`evidential_fragility`, `REPRODUCED_CLEAN`)**: Across the six focal Table 2 age-slope `t`-statistics, the five significant reported values show strong right-skew (`chi2 = 35.295`, `p = 0.000111`), no left-skew (`p = 0.9992`), and adequate 33%-power (`p = 0.9729`).
- **`chk_tables_terminal_digits` (`synthetic_data_forensics`, `REPRODUCED_CLEAN`)**: Across 92 qualifying multi-decimal table values (`>= 2` decimal places) from Tables 1 to 5, terminal digits 0–9 conform to a uniform distribution (`chi2 = 5.8261`, `p = 0.7572`; `G = 6.5440`, `p = 0.6845`).
- **`chk_llm_prompt_residue` (`llm_and_reference_forensics`, `REPRODUCED_CLEAN`)**: Zero conversational LLM boilerplate patterns appear in the 2018 JATS XML manuscript.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In both Table 2 anomalies, comparing `Est. / SE` to the printed `t` and `p` columns identifies the exact numerical mechanism:

1. **Table 2 `L vlPFC` Age slope**: The printed `t`-value (`-0.380`) is identical to the printed regression slope (`-0.380`). Computing `Est. / SE = -0.380 / 0.0961 = -3.9542` yields two-tailed `p = 0.000210` at `df = 59` (matching `0.000211` at Satterthwaite `df = 58.6`). This is corroborated by the open-access Supplementary Table 2 (`L vlPFC ~ age + (1 | PID)`), which lists `age = -0.38 (0.1)`, `t = -3.95 (df = 58.34)`, `p = 0.0002114`. Thus, the underlying regression result is statistically significant, and the published Table 2 cell reflects a copy-paste substitution of the slope estimate into the `t`-statistic field.
2. **Table 2 `R IPS` Age slope**: Computing `Est. / SE = 0.252 / 0.0705 = 3.5745` yields `p = 0.000652` at `df = 68` (matching `0.00065`), whereas the printed `t = 2.72` yields `p = 0.00831` at `df = 67` and `0.00653` even at `df = inf`. Inspection of Supplementary Table 2 (`R IPS ~ age + (1 | PID)`, sharing `AIC = 198.48` and variances `0.34`, `0.66`) shows `Intercept = -2.37 (0.62), t = -3.83, p = 0.00032` and `age = 0.18 (0.06), t = 3.04, p = 0.00365`, indicating that Main Table 2 `R IPS` retains values inconsistent with both `t = 2.72` and the supplementary model table.
3. **Additional formatting typos observed**: Table 2 prints `L vlPFC` Intercept SE as `"0.0.971"` (a double decimal point for `0.971`), and Table 3 prints `L vlPFC` Intercept `0.119 (0.00673)` with `t = 1.77 (p = 0.0814)`, where `0.119 / 0.00673 = 17.68` vs `0.119 / 0.0673 = 1.768` (a 10-fold decimal-shift typo in the SE, consistent with Supplementary Table 3's `0.12 (0.07)`). In the Results text, RMS rotation exclusion is stated as `0.1 degrees` while retained RMS rotation is reported up to `3.61 degrees` (consistent with `0.1` radians = `5.73` degrees rather than degrees), and `L dlPFC` from Table 2 is once referred to as `right dlPFC`.

## Falsification Checks & Alternative Explanations

We tested all benign explanations before classifying the two Table 2 discrepancies:

- **Degrees of freedom variation (`lmerTest` Satterthwaite df)**: Varying `df` across the entire plausible range—from subject-level `df = 28` (`N - 2`) through Satterthwaite `df = 50..68` up to the asymptotic normal limit (`df = inf`)—yields `p` in `[0.7039, 0.7068]` for `t = -0.380` (`L vlPFC`) and `p` in `[0.00653, 0.01108]` for `t = 2.72` (`R IPS`). Neither range can reproduce `0.000211` or `0.00065`.
- **One-tailed vs. two-tailed testing**: Even under one-tailed testing, `t = -0.380` yields `p >= 0.3520` and `t = 2.72` yields `p >= 0.00326`, leaving both discrepancies unresolved (`> 1,600x` and `> 5x` larger than reported).
- **Rounding tolerance and covariate adjustment**: Rounding `t = -0.380` within `[-0.3805, -0.3795]` or `t = 2.72` within `[2.715, 2.725]` shifts `p` by less than `0.0002`. Both Table 2 models are single-factor age HLMs without extra covariates.

## Limitations & Scope of Verdict

This audit evaluates the published JATS XML (`PMC6220196`) using deterministic statistical consistency checks, supplemented by cross-checking the open-access supplementary PDF tables (`41539_2017_17_MOESM1_ESM.pdf`) to diagnose table-cell transcription mechanisms. Raw fMRI time series, individual behavioral logs, and R analysis scripts are not publicly deposited (`Data availability`: available upon reasonable request), so voxelwise gPPI extraction and `lmerTest` model re-estimation from participant-level data were outside the audit scope. All findings concern observable arithmetic and transcription discrepancies in published summary tables rather than any inference beyond the printed numbers, and the overall study direction (significant age-related decline in `L vlPFC` connectivity and increase in `R IPS` connectivity) remains intact when `Est./SE` (`t = -3.954` and `t = 3.574`) is used.
