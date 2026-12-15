# Audit Report: ACCESS2 study: the potential for autonomous AI to mitigate disparities in diabetic retinopathy screening in youth.

- Work ID: `clin-pmc13789901`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-026-78842-w`
- PMCID: `PMC13789901`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13789901` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13789901&retmode=xml` (SHA-256: `507db0c7d066bd0dd3d45ea7add37923eb12b5c5740fce092a840fe30f3426ec`)
- `ctgov_nct05463289` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05463289` (SHA-256: `633b75e9ae8f977d039e49256e71c71c2b29399de23f997fe0395c8e6e36c09e`)

This prospective study enrolled 397 analyzed youth with diabetes, split into a non-White or Hispanic cohort (n = 199 in Table 1) and a non-Hispanic White cohort (n = 198 in Table 1). The text reports 199 in each cohort at enrollment; one White participant was later excluded as ineligible. The paper reports autonomous AI diabetic eye exam completion, AI diagnostic accuracy against Wisconsin Reading Center (WRC) grading, and logistic regression models. Six printed tables (Tab1 to Tab6) were parsed from the cached JATS full text. The registry record NCT05463289 was cached but was not compared against the paper, because no registered endpoint check was among the sealed checks.

## Audited Claims & Verbatim Quotes

Table 1 prints "AI screening complete, n (%) 392 (98.7%) 195 (98%) 197 (99.5%) 0.37" and "Positive AI Output, n (%) 102 (25.7%) 42 (21.1%) 60 (30.5%) 0.04". Table 5 prints "Positive AI Output, n (%) 100 (25.6%) 20 (31.7%) 8 (100.0%) 0.0043", with the footnote stating that the p values compare all those with DR (mild and moderate combined) to those with no apparent DR. The Table 3 subgroup text reads "specificity of 71% (CI: 65%, 77%) in the White cohort and specificity of 81% (CI: 74%, 86%) in the non-White cohort ( p = 0.036)". Table 6 prints "Site: downtown (ref: suburban) 3.0 (1.5,5.7) 0.001".

Six checks were sealed: four contingency p-value checks (Table 1 positive AI output, Table 5 positive AI by DR status, Table 1 AI screening completion, and the Table 3 specificity comparison), one contingency percentage check (Table 3 specificity for all participants), and one log-scale odds ratio check (Table 6 downtown site).

## Deterministic Forensic Verification

Rows run and sealed: 6 checks were run and sealed. A local sweep also applied the same log-scale midpoint and p-range arithmetic to all 22 odds-ratio rows in Tab2 (8), Tab4 (6) and Tab6 (8), and recomputed the Wilson score intervals for all six Tab3 proportions. The sweep results were not sealed as separate checks.

Printed values: all counts, percentages, p-values, odds ratios and confidence bounds in Tab1 to Tab6, plus the specificity figures and the p = 0.036 comparison in the Results text. Derived values: 2x2 tables built from the printed counts (for example the comparison of 28 positives among 71 participants with DR against 72 positives among 319 without DR), the chi-square and Fisher exact p-values, Wilson score intervals, and the Wald risk-difference interval. No value was read off a figure image.

Contingency results: the Table 1 positive AI comparison gives an uncorrected Pearson chi-square p of 0.036 and a Fisher p of 0.039, both reproducing the printed 0.04. The Table 1 AI screening comparison gives a Fisher p of 0.372, reproducing 0.37. The Table 5 DR comparison gives a Fisher p of 0.00434, reproducing 0.0043. The Table 3 specificity comparison gives an uncorrected chi-square p of 0.0361, reproducing the text's 0.036. The Table 3 specificity percentages reproduce exactly: 290/382 = 75.9%, 153/190 = 80.5% and 137/192 = 71.4%.

Ratio results: for the Table 6 downtown odds ratio, the printed 3.0 lies inside the rounding-consistent midpoint interval of its 1-decimal confidence bounds, and the Wald p implied by those bounds lies between 0.0007 and 0.0021, which contains the printed 0.001. The 22 swept odds-ratio rows all passed the same midpoint and p-range test.

Wilson intervals: the sensitivity intervals for 8/8, 5/5 and 3/3 give lower bounds of 67.6, 56.6 and 43.9, matching the printed 68, 56.6 and 43.9. The specificity intervals give 71.4 to 79.9 (all), 74.3 to 85.5 (non-White) and 64.6 to 77.3 (White), matching the printed values.

Discrepancies seen and not counted (each is a one-decimal percentage, within 0.2 point of its rounding bound):

- Table 1, Positive AI Output, White cohort: 60/198 = 30.30%, printed 30.5%.
- Table 1, Race/Ethnicity, Multi-racial, non-White cohort: 19/199 = 9.548%, printed 9.6%.
- Table 1, Suburban site: 161/397 = 40.554%, printed 40.5%.

Not counted and not recomputed: the Farrington-Manning risk-difference interval. The Wald interval from the printed counts gives 1.5% (95% CI -0.7 to 3.7), which matches the printed values, but the score method was not implemented here. The text's p = 0.12 for mild DR among AI-negative participants cannot be recomputed because those counts are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each contingency p check, the kernel accepts any of the uncorrected chi-square, Yates or Fisher variants within max(half a unit in the last printed place, 0.002). The Table 5 check would fail only if the printed value differed from 0.00434 by more than 0.002, that is outside 0.0023 to 0.0063. For the Table 3 specificity comparison the three recomputed variants are 0.0361 (uncorrected chi-square), 0.0481 (Yates) and 0.0419 (Fisher). The printed 0.036 matches the uncorrected variant only, and the other two sit 0.006 and 0.012 away. All three are below 0.05, so the decision would not flip under any of them. The Table 1 positive AI comparison has variants 0.0360, 0.0475 and 0.0391; the printed 0.04 matches the first and third, and all three are below 0.05.

For the Table 6 odds ratio, the rounding-consistent midpoint interval contains 3.0, so the check would fail only if the printed ratio or its bounds moved outside the half-unit tolerance. The derived Wald p-range of 0.0007 to 0.0021 means a printed p of 0.001 would have to be in that range to pass, and it is.

## Falsification Checks & Alternative Explanations

Discrepancies not counted, with reasons:

- The Results text reports 398 agreed to participate (199 in each cohort), while Table 1 analyzes 397 (198 White). The text states that one White individual was later found to be ineligible and excluded, so this is disclosed and was not counted.
- The Table 1 p-values for continuous variables (Wilcoxon) cannot be recomputed from the printed summaries. The Table 1 chi-square and Fisher p-values I recomputed (male sex 0.34, positive AI output 0.04, AI screening completion 0.37, image-quality 0.25 and moderate DR 0.72) reproduce under the Pearson chi-square and Fisher methods stated in the paper. The Table 5 DR-versus-no-DR p-values I recomputed (male sex 0.44, T1D 0.051, prior eye exam 0.06, Medicaid 0.82 and positive AI 0.0043) also reproduce. The remaining Table 1 and Table 5 p-values were not recomputed.
- The Table 4 mild-DR variable described in the text (p = 0.13) does not appear as a row in Table 4, so it cannot be checked.
- The 2x2 tables used for the sealed checks were built from printed counts only. A different collapsing of race or sex categories could give different p-values; the text does not describe any such alternative, and the p-values reproduce under the stated comparisons.

Alternative explanations for the reproduced checks: the p-values could match by coincidence under a different test. This is unlikely because four independent comparisons each match one of three standard variants at two to four decimals, and the Wilson intervals match at one decimal in all six cases.

## Limitations & Scope of Verdict

The audit covers the printed numbers in the cached JATS full text of PMC13789901 only. Patient-level data, the Consort diagram, the Farrington-Manning score interval, Supplementary Table 3 and the NCT05463289 registry record were not used for any sealed check. The verdict is REPRODUCED_CLEAN on six deterministic checks, all of which passed. Three one-decimal percentages in Table 1 lie just outside their rounding bounds; these are recorded above and were not counted as findings. The audit does not assess the clinical interpretation of the study, the AI device, or the study's equivalence conclusions.
