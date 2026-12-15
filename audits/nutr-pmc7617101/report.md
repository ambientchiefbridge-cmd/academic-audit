# Audit Report: Body-mass index and obesity in urban and rural China: findings from consecutive nationally representative surveys during 2004–18

- Work ID: `nutr-pmc7617101`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00798-4`
- PMCID: `PMC7617101`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work analyses six consecutive nationally representative China Chronic Disease and Risk Factors Surveillance (CCDRFS) surveys from 2004 to 2018 covering 645 223 adults aged 18–69 years (The Lancet, 2021, DOI `10.1016/s0140-6736(21)00798-4`, PMCID `PMC7617101`). The canonical source anchor is the Europe PMC JATS XML full text (`pmc_pmc7617101`), recorded with its SHA-256 hash in `source_snapshot.json`.

All evaluated figures come directly from Table 1, Table 2, and the Results text of the JATS XML. No figure images or external appendix files were digitized. Table 1 lists survey sample sizes of 32 793 (2004), 47 839 (2007), 90 196 (2010), 156 927 (2013), 162 055 (2015), and 155 413 (2018).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact verbatim quotes in Table 2 and the Results section:

1. Table 2 overall annual change in mean BMI (2004–2010): `"0.17 (0.12, 0.22)"` kg/m2 per year.
2. Table 2 overall annual percentage change in obesity prevalence (2004–2010): `"8.7 (4.9, 12.8)"` percent per year.
3. Table 2 overall annual percentage change in overweight prevalence (2004–2010): `"6.4 (4.6, 8.4)"` percent per year.
4. Results national obese adult estimate for 2018: `"85 (70-100) million adults (48 [39-57] million men and 37 [31-43] million women)"`.

## Deterministic Forensic Verification

1. `chk-t2-bmi-slope-04-10` (`regression_consistency`): The printed annual mean BMI slope of 0.17 kg/m2 is symmetrically centered inside its 95% CI (0.12, 0.22). Verdict: clean.
2. `chk-t2-obesity-pct-04-10` (`table_ratio_and_subgroup`): Treating the log-linear annual relative change (`8.7%`, 95% CI `4.9%–12.8%`) as a multiplicative factor `1.087 (1.049 to 1.128)` yields a log-scale geometric midpoint of 1.0878, consistent with 1.087 within rounding bounds. Verdict: clean.
3. `chk-t2-overweight-pct-04-10` (`table_ratio_and_subgroup`): Treating the log-linear annual relative change (`6.4%`, 95% CI `4.6%–8.4%`) as `1.064 (1.046 to 1.084)` yields a log-scale geometric midpoint of 1.0648, consistent with 1.064 within rounding bounds. Across all 18 log-linear percentage-change cells in Table 2, zero midpoint violations were observed. Verdict: clean.
4. `chk-results-obese-millions-2018` (`supplement_conservation`): Sex-stratified estimates of obese adults in 2018 (`48 million men + 37 million women`) sum exactly to 85 million, and the 2004 comparator (`12 million men + 16 million women`) sums exactly to 28 million. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, categorical percentage distributions for age group, region, education, and occupation across all six survey years (24 column distributions) were summed and found to lie between 99.9% and 100.1%, consistent with one-decimal rounding. In Table 2, piecewise linear and log-linear trend p-values comparing 2004–2010 against 2010–2018 share a 2010 knot, so period slope estimates are correlated rather than independent; accordingly, independent two-sample z-tests were not used to second-guess knot-coupled p-values.

## Falsification Checks & Alternative Explanations

Exclusions from the total CCDRFS sample (74 741 participants aged <18 or >69 years and 26 056 [3.9%] with incomplete demographic or anthropometric data) are explicitly stated in the Statistical analysis subsection. No unattributed exclusions or table conservation failures were found.

## Limitations & Scope of Verdict

This clean verdict applies strictly to the audited Table 1 category percentage sums, Table 2 trend intervals, and national obese adult totals printed in the JATS XML. Microdata survey weights, complex sampling variances, and supplementary appendix tables were not re-estimated.
