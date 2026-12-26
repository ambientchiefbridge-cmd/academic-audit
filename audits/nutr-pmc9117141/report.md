# Audit Report: mRNA-1273 vaccine effectiveness against Omicron and Delta (test-negative case-control study)

- Work ID: `nutr-pmc9117141`
- Track: `clinical-epidemiology`
- PMCID: `PMC9117141`
- Title: Effectiveness of mRNA-1273 against SARS-CoV-2 Omicron and Delta variants

## Target Work & Canonical Source Anchors

The audited article is a test-negative case-control study of mRNA-1273 vaccine effectiveness (VE) against SARS-CoV-2 infection and hospitalization with the Delta and Omicron variants, using electronic health records from a large California health system. The canonical source is the full-text JATS XML from PubMed Central, anchored as `pmc_pmc9117141`. Three tables are embedded in the XML: Table 1 (characteristics of test-positive cases and test-negative controls by variant and dose group), Table 2 (VE by variant, dose and time since vaccination, for infection and hospitalization) and Table 3 (three-dose VE by subgroup). The three figures and the supplementary material were not downloaded, so no value that appears only in a figure or supplement was checked.

## Audited Claims & Verbatim Quotes

The Abstract and Results quote the adjusted VE estimates with 95% confidence intervals. The audit bound the following quotations to their printed table tokens: the two-dose Omicron VE at 14–90 days (44.0%, 35.1–51.6%); the three-dose Omicron VE at 14–60 days (71.6%, 69.7–73.4%); the one-dose Delta VE (56.7%, 40.7–68.4%); the three-dose Omicron VE in immunocompromised people (29.4%, 0.3–50.0%, Abstract) and the three-dose Delta VE in immunocompromised people (70.6%, 31.0–87.5%, Results). Each quotation matches the printed table value exactly.

The race/ethnicity rows of Table 1 were bound to their group totals. For two-dose Delta test-positive cases, the five categories (1,575; 235; 1,812; 180; 315) sum to 4,117, the printed group total. For two-dose Omicron test-positive cases, the five categories (4,962; 1,750; 9,482; 1,540; 1,661) sum to 19,395. The Omicron three-dose vaccinated test-positive subgroups in Table 3 split by age (1,943 and 674) and by sex (1,529 and 1,088) each sum to 2,617, the vaccinated test-positive total printed in Table 2.

## Deterministic Forensic Verification

Nine checks were sealed and all reproduce. Two are contingency checks on the race partitions of Table 1: each of the five categories was recomputed as a percentage of its group total at the printed one-decimal precision, and all reproduce. Two are flow checks on the Table 3 subgroup splits, which reproduce the Table 2 total of 2,617. Five are matched claim-consistency checks comparing a quoted Abstract or Results figure with its table counterpart, and all five agree at one decimal.

Beyond the sealed set, the review recomputed every printed count-with-percentage pair in the tables. Table 1 has 472 such cells, each tested against its group total (n = 4,117, 8,234, 19,395, 38,790, 3,021, 6,042, 11,217 or 22,434); none fails at one decimal under half-up rounding. Tables 2 and 3 have 46 rows containing 184 count-and-percentage cells, each tested against the sum of its vaccinated and unvaccinated counts; none fails. These passes are recorded as inconclusive in the examination inventory rather than sealed, because the sealed checks already cover each table block.

## Counterfactual Mechanism & Sensitivity Analysis

![Checked tables and text claims](diagrams/mechanism.svg)

The printed adjusted VE values are consistent with a symmetric confidence interval on the log scale. For example, the two-dose Delta VE at 14–90 days has a 95% CI of 68.2% to 87.7%, and the geometric midpoint of the rate-ratio bounds, computed as sqrt((1 − 0.682) × (1 − 0.877)), gives a VE of 80.2%, which is the printed point estimate. The same calculation reproduces the one-dose Delta adjusted estimate of 56.7% from its interval of 40.7% to 68.4%. This indicates that the printed point estimates are the log-scale midpoints of their intervals.

The unadjusted VE point estimates were not reproduced. For the one-dose Delta comparison, the crude odds ratio from the printed counts (59 and 2,883 positive; 218 and 5,666 negative) is 0.532, which corresponds to a VE of 46.8%. The printed unadjusted value is 47.0%, with interval 29.0% to 60.4%. The Methods do not describe the unadjusted estimator, so the difference is recorded here and not sealed as a discrepancy.

The Abstract states that the study population included 26,683 test-positive cases, with 16% Delta and 84% Omicron. The Table 1 case counts are reported separately for the two-dose and three-dose groups (4,117 and 19,395 in the two-dose group; 3,021 and 11,217 in the three-dose group). These groups overlap, and no rule for combining them is printed, so the 26,683 total and the 16% and 84% shares were not checked.

## Falsification Checks & Alternative Explanations

Each sealed check was tested against the alternative that the printed value comes from a different denominator. For the race partitions, the printed percentages reproduce only with the printed group totals; no alternative total in the same table gives the printed percentages. For the Table 3 splits, the sum equals the Table 2 total, so the subgroups and the overall vaccinated group are consistent with one another. For the matched text claims, the quoted figure and the table figure share the same endpoint, dose, time window and population, so no difference in scope explains a mismatch.

A correction notice dated 2022-04-21 is recorded in the prior-scrutiny field. Its content was not examined, so the audit cannot say whether any correction touches the figures checked here. Every figure checked in this report reproduces on the printed values as they appear in the article text and tables retrieved for this audit.

## Limitations & Scope of Verdict

The verdict covers the text, Abstract and the three embedded tables. The three figures were not downloaded, so no VE-by-time curve or waning plot was examined. The supplementary material was not examined. The correction notice of 2022-04-21 was recorded but its content was not read. The unadjusted VE estimates and the 26,683-case total were not verified. The verdict concerns internal arithmetic and reporting consistency only; it does not evaluate the study design, the test-negative method, confounding control or the vaccine's real-world performance.
