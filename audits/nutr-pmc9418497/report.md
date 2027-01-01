# Audit Report: The burden of non-alcoholic steatohepatitis: A systematic review of health-related quality of life and patient-reported outcomes.

- Work ID: `nutr-pmc9418497`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jhepr.2022.100525`
- PMCID: `PMC9418497`
- Journal: JHEP reports : innovation in hepatology

## Target Work & Canonical Source Anchors

This is a systematic review of health-related quality of life (HRQoL) and patient-reported outcomes in non-alcoholic steatohepatitis (NASH). Its results are presented as narrative summaries and descriptive tables (Tables 1 to 5) that pool 23 publications. The canonical source is the JATS XML of PMC9418497, retrieved from the NCBI E-utilities endpoint listed in the source snapshot (SHA-256 recorded there). Seven ClinicalTrials.gov records (NCT00063622, NCT01237119, NCT01672866, NCT01672879, NCT02466516, NCT03053050, NCT03053063) are cached alongside the article. They were not used as sources for any number in this audit, because every check below draws on printed values in the article tables and text.

The audit covers the counts and percentages printed in Table 5 (comorbidities by study, including the Geier et al. 2021 biopsy-confirmed cohort and the Younossi et al. 2020 pruritus and fatigue split), Table 3 (symptom incidence in the Geier et al. 2021 pooled and biopsy-confirmed cohorts), Table 2 (the symptomatic count in the pooled cohort), and one odds ratio printed in both the Results text and Table 5.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 5, Younossi et al. 2020): the printed total population is 1,699, with pruritus 447, no pruritus 1,222, fatigue 549 and no fatigue 1,121. The printed text states "Total: 1,699 Pruritus: 447 e No pruritus: 1,222 e Fatigue: 549 e No fatigue: 1,121 e". The same article states that "Clinically significant pruritus and fatigue e were present in 27 and 33% of patients, respectively".

Claim 2 (Table 5, Geier et al. 2021): the biopsy-confirmed cohort is 786, with no fibrosis 55 (7.0%), F1 175 (22.5%), F2 278 (35.4%), F3 211 (26.8%), F4 47 (6.0%) and unknown 20 (2.5%). The printed text reads "BC: 786 (64.6%) BC cohort: No fibrosis: 55 (7.0%) F1: 175 (22.5%) F2: 278 (35.4%) F3: 211 (26.8%) F4: 47 (6.0%) Unknown: 20 (2.5%)".

Claim 3 (Table 3, Geier et al. 2021): the pooled PRO cohort is 299 and the biopsy-confirmed cohort is 160. The printed text reads "Abdominal pain: 15.0/13.1". Table 3 footnote c states "Data are presented in publication as a proportion of symptomatic patients. We have recalculated as a proportion of the full PRO cohort."

Claim 4 (Text, Geier et al. 2021): "Of those in the pooled PRO cohort, 206 (68.9%) overall and 112 (70.0%) of biopsy-confirmed patients reported experiencing various symptoms at time of study."

Claim 5 (Younossi et al. 2019): Table 5 prints "BMI (OR 1.058, 95% CI 1.036–1.081; p <0.0001)". The Results text prints "higher BMI (odds ratio [OR] 1.058, 95% CI 1.036–0.081; p <0.0001)".

Claim 6 (Table 5, Geier et al. 2021): under "Subgroup with recorded available data (n = 502)" the printed percentages are 47.6, 59.2, 48.2, 40.4 and 9.3, the last one marked as coronary artery disease.

## Deterministic Forensic Verification

Six checks are sealed. Three failed a kernel check and three passed.

Failing checks.

- chk-f1-geier-bc-f1-pct (contingency): 175 of 786 is 22.265%, which rounds to 22.3 at one decimal. The printed value is 22.5, a difference of 0.235 points.
- chk-f2-bmi-or-upper-limit-text-vs-table5 (claim_consistency, matched mode): the Results text gives the upper confidence limit of the BMI odds ratio as 0.081, and Table 5 gives 1.081 for the same odds ratio, lower limit and p value. The text's interval runs from 1.036 down to 0.081. The lead script flagged this row.
- chk-f3-geier-cad-502-grim (grim, percentage over the constant 100): 9.3% of 502 patients. 46 of 502 is 9.16% and 47 of 502 is 9.36%, so no whole count rounds to 9.3.

Passing checks.

- chk-p1-geier-bc-stage-pct: the other five biopsy-confirmed stage percentages reproduce on 786 (7.0, 35.4, 26.8, 6.0, 2.5).
- chk-p2-geier-pooled-symptomatic-pct: 206 of 299 is 68.9%.
- chk-p3-bmi-or-ci-midpoint: with the Table 5 limits, the geometric midpoint of 1.036 and 1.081 is 1.0583, which rounds to 1.058, and the implied z of about 5.2 fits p < 0.0001.

Hand checks, not sealed. Geier Table 3 pooled values (n = 299) and biopsy values (n = 160) were recomputed. Pooled fatigue 38.5 (115/299), malaise 24.4 (73/299), abdominal bloating 26.1 (78/299), weight gain 14.4 (43/299), sleep apnoea 10.7 (32/299), pruritus 6.7 (20/299) and jaundice 5.0 (15/299) each reproduce. Biopsy-confirmed fatigue 37.5 (60/160), malaise 25.0 (40/160), bloating 25.6 (41/160), weight gain 19.4 (31/160) and abdominal pain 13.1 (21/160) reproduce. Sleep apnoea 11.3 (18/160 = 11.25) and pruritus 6.3 (10/160 = 6.25) sit on the half-unit boundary and reproduce under round-half-up.

Table 5 block totals were also added: 797 + 870 = 1,667 (Younossi et al. 2019), 1,021 + 1,133 = 2,154 (Younossi et al. 2021), and 25 + 47 = 72 (Younossi et al. 2018). Each matches its printed total, and 786 of 1,216 is the printed 64.6%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the F1 cell, the count of 175 on 786 would need a printed 22.3. The printed 22.5 would be reproduced by a count of 177 (177/786 = 22.52%). The stage counts sum exactly to 786, and the printed percentages sum to 100.2, which fits one cell being 0.2 points high. Denominators from 776 to 779 would give 22.5% for 175, but they would not reproduce the other stage percentages (2.5% for 20 needs a denominator between 785 and 816).

For the BMI interval, changing the text's 0.081 to 1.081 closes the difference and reproduces the odds ratio. No other printed value changes.

For the coronary artery disease cell, a count of 47 would print as 9.4 and a count of 46 as 9.2. The miss is about 0.01 points beyond rounding. The other four percentages in that row fit 502 (239, 297, 242 and 203 patients, derived).

## Falsification Checks & Alternative Explanations

F1 cell: the block includes the 20 unknowns and sums to 786, so missing patients do not explain the difference. Rounding would need a count of at least 177 or a denominator of at most 779, and neither is printed.

BMI interval: an upper limit below the lower limit cannot come from any interval method. Both passages carry the same odds ratio, lower limit and p value, so they describe the same result.

Coronary artery disease cell: the row heading states the denominator as patients with recorded data, n = 502. If the 9.3 had its own smaller denominator, the paper does not say so.

Discrepancies examined and not sealed, with the reason:

1. Younossi et al. 2020, Tables 3 and 5: pruritus 447 and no pruritus 1,222 sum to 1,669, and fatigue 549 and no fatigue 1,121 sum to 1,670, against a printed total of 1,699. Pruritus and fatigue are defined in the table footnote by single items of the CLDQ-NASH questionnaire, and the review gives 1,667 patients who completed that questionnaire in the same two trials. Unanswered items therefore explain the 30 and 29 patients. The printed 27% and 33% reproduce on the patients with an answer (26.8% and 32.9%).
2. Geier et al. 2021, Table 3, pooled abdominal pain 15.0% of 299: 45 of 299 is 15.05%, which rounds to 15.1. Footnote c says the review recalculated these values from published percentages of symptomatic patients. 45 of 206 is 21.8%, and 21.8% of 206 over 299 is 15.02%, which rounds to 15.0. Rounding twice explains the cell.
3. Younossi et al. 2019, Table 5, F3 group (n = 797): five of ten comorbidity percentages (15.5, 26.8, 59.4, 39.7, 44.1) match no whole count of 797. The whole block fits nearby sizes such as 785, 799 or 800, and the size of the comorbidity analysis set is not printed. The F4 percentages all fit 870.

## Limitations & Scope of Verdict

This audit verifies only the values it names. The review is narrative, and its conclusions were not recomputed. The source studies were not retrieved, so a discrepancy may have been copied from a source paper or introduced in the review; the audit cannot tell which. Stage-specific comorbidity percentages were not tested, and the p values in Tables 2 and 4 were not recomputed. Supplementary material was not retrieved.

The verdict is FINDING_CONFIRMED for the three sealed discrepancies. They are one percentage that misses by 0.235 points, one that misses by about 0.01 points, and one misprinted confidence limit in the text. None of them is used in the review's conclusions about quality of life.
