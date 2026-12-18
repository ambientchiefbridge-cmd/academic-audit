# Audit Report: Thymic health consequences in adults.

- Work ID: `nutr-pmc13102717`
- Track: `nutrition-epi`
- DOI: `10.1038/s41586-026-10242-y`
- PMCID: `PMC13102717`
- Journal: Nature

## Target Work & Canonical Source Anchors

The target is a Nature paper (published 2026-03-18 per the JATS review timeline) that reports a deep-learning score of thymic health, measured on CT scans, against all-cause mortality, lung cancer, and cardiovascular outcomes. Two cohorts are analysed: the National Lung Screening Trial (NLST, n = 25,031) and the Framingham Heart Study (FHS, n = 2,581). The printed total of 27,612 equals the two printed cohort sizes summed (derived arithmetic; not counted as a check).

Canonical source for this audit: `pmc_pmc13102717` (`jats_xml`), SHA-256 `b40dc34103b89b59d20d6d2edf1aea30d6366fad94ca5a98970f4fcd735319f1`. Precheck found one table (Extended Data Table 1), 13 figures, 11 supplement files, no registered trial identifiers, no retraction notices in references, and one linked code repository. Precheck flagged no fabrication, terminal-digit, GRIM, or spin leads, and no PubPeer or Crossref update.

## Audited Claims & Verbatim Quotes

The audited claims are the hazard ratios (HR) and 95% confidence intervals (CI) printed in the Results text. The quoted sentences below were extracted with `desk.py quote` and are verbatim against the cached JATS text.

- NLST all-cause mortality: "hazard ratio (HR) 0.49; 95% confidence interval (CI) 0.45-0.53" (Results, Thymic health and risk of death).
- FHS all-cause mortality: "HR 0.24; 95% CI 0.16-0.38" and "HR 0.63; 95% CI 0.48-0.83".
- NLST lung cancer incidence and mortality: "HR 0.64; 95% CI 0.53-0.76", "HR 0.78; 95% CI 0.67-0.90", "HR 0.52; 95% CI 0.44-0.63", "HR 0.70; 95% CI 0.61-0.80".
- NLST cardiovascular-specific mortality: "HR 0.37; 95% CI 0.31-0.44" and "HR 0.57; 95% CI 0.50-0.65".
- FHS cardiovascular-specific mortality: "HR 0.08; 95% CI 0.02-0.34" and "HR 0.38; 95% CI 0.20-0.70".
- FHS cardiovascular disease incidence: "HR 0.26; 95% CI 0.16-0.40" and "HR 0.65; 95% CI 0.49-0.87".

The methods statement used for each check is the figure-legend sentence "Cox proportional hazards regression was used to estimate HRs". The legend also states that "the whiskers denote the corresponding 95% CI", which supports treating each printed interval as a symmetric interval on the log scale.

## Deterministic Forensic Verification

Rows run: 13 log-ratio CI midpoint checks (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, ratio kind HR, decimals 2, ci_level 0.95). Rows sealed: 13. Each check compares the printed HR with the geometric midpoint of its printed CI, sqrt(lower x upper), which is the point estimate implied by a symmetric Wald interval on the log scale. Printed values are the HR and both CI bounds. Derived values are the geometric midpoint and the feasible range. The feasible range is the set of midpoints reachable when each printed bound is allowed its own rounding half-unit of 0.005. All 13 rows reproduce within that range.

| Row | Printed HR | Printed 95% CI | Geometric midpoint of CI | Feasible range under CI rounding | Absolute difference from printed HR |
|---|---|---|---|---|---|
| NLST all-cause, high vs low (chk-1) | 0.49 | 0.45-0.53 | 0.4884 | 0.4833-0.4934 | 0.0016 |
| FHS all-cause, high vs low (chk-2) | 0.24 | 0.16-0.38 | 0.2466 | 0.2411-0.2520 | 0.0066 |
| FHS all-cause, average vs low (chk-3) | 0.63 | 0.48-0.83 | 0.6312 | 0.6260-0.6364 | 0.0012 |
| NLST lung cancer incidence, high vs low (chk-4) | 0.64 | 0.53-0.76 | 0.6347 | 0.6296-0.6397 | 0.0053 |
| NLST lung cancer incidence, average vs low (chk-5) | 0.78 | 0.67-0.90 | 0.7765 | 0.7715-0.7816 | 0.0035 |
| NLST lung cancer mortality, high vs low (chk-6) | 0.52 | 0.44-0.63 | 0.5265 | 0.5214-0.5316 | 0.0065 |
| NLST lung cancer mortality, average vs low (chk-7) | 0.70 | 0.61-0.80 | 0.6986 | 0.6935-0.7036 | 0.0014 |
| NLST CVD-specific mortality, high vs low (chk-8) | 0.37 | 0.31-0.44 | 0.3693 | 0.3642-0.3744 | 0.0007 |
| NLST CVD-specific mortality, average vs low (chk-9) | 0.57 | 0.50-0.65 | 0.5701 | 0.5650-0.5751 | 0.0001 |
| FHS CVD-specific mortality, high vs low (chk-10) | 0.08 | 0.02-0.34 | 0.0825 | 0.0709-0.0929 | 0.0025 |
| FHS CVD-specific mortality, average vs low (chk-11) | 0.38 | 0.20-0.70 | 0.3742 | 0.3681-0.3802 | 0.0058 |
| FHS CVD incidence, high vs low (chk-12) | 0.26 | 0.16-0.40 | 0.2530 | 0.2474-0.2585 | 0.0070 |
| FHS CVD incidence, average vs low (chk-13) | 0.65 | 0.49-0.87 | 0.6529 | 0.6477-0.6581 | 0.0029 |

Rows that miss the simple half-unit (0.005) tolerance when only the printed HR is compared with the midpoint of the printed CI: chk-2 (FHS all-cause, 0.0066), chk-4 (0.0053), chk-6 (0.0065), chk-11 (0.0058), and chk-12 (0.0070). These five rows sit near the threshold. They pass only because the CI bounds carry their own rounding, which widens the feasible range. None exceeds twice the half-unit (0.01), so none would be flagged under the kernel tolerance. Under that rule, a row would be flagged only if the printed HR and the derived midpoint differ by more than 0.01. The largest difference is 0.0070.

Not counted as checks: GRIM and GRIMMER (no integer-count means printed), the supplement conservation and Table 1 count reconciliation (the table cells are an image not present in the cached text), and the p values and Kaplan-Meier percentages (individual-level data are not published, so these cannot be recomputed from printed values).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The check is a symmetry test. If a printed HR were not the geometric midpoint of its printed CI at the printed precision, the HR and interval could not both come from one symmetric Wald interval. For each row, the value that would reproduce the printed HR is any value inside the feasible range above. For chk-2, the printed HR 0.24 covers 0.235 to 0.245. The feasible midpoints from the CI bounds cover 0.2411 to 0.2520, so the overlap is 0.2411 to 0.2450. A counterfactual CI that is wider or narrower at the lower bound by more than about 0.005 would move the midpoint out of the printed HR window. No counterfactual was run beyond the rounding boxes.

## Falsification Checks & Alternative Explanations

An alternative explanation for a midpoint mismatch would be an asymmetric interval (for example a profile-likelihood or bootstrap interval) or a different reference category. The paper states that the intervals come from Cox proportional hazards models and that whiskers denote the printed 95% CI, so the symmetric log-scale assumption was used. No row required an asymmetric method. Every row was run with the same method, so no subset was selected for a pass.

The printed total of 27,612 matches 25,031 + 2,581, which is derived arithmetic and is not counted. The NLST and FHS Kaplan-Meier percentages (for example 13.4% versus 25.5% at 12 years) are not recomputed here.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the 13 printed HR and CI triples in the Results text. It makes no claim about the p values, the survival percentages, the deep-learning measurement, or the Extended Data Table 1 counts. The Extended Data Table 1 cells are in an image file that is not in the cached JATS, so they were not read and no count or percentage was recomputed. The 11 supplement files were not read. Individual-level data are not published, so no survival model was refitted.

The figures and quoted values were read from the JATS text (printed values). The geometric midpoints and feasible ranges are derived by the audit. No value was read off a figure image for the checks reported here.
