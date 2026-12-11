# Audit Report: Treatment success after debridement, antibiotics, and implant retention (DAIR) for periprosthetic joint infection, by pathogen

- Work ID: `nutr-pmc13505891`
- Track: `nutrition-epi`
- PMCID: `PMC13505891`
- Journal: PloS one (published 2026-08-25 per the bundle metadata)

## Target Work & Canonical Source Anchors

The target article is a single-center retrospective chart review of 173 patients treated with DAIR for periprosthetic joint infection (PJI) after total hip or total knee arthroplasty, with index dates from 2016 to 2025. The primary outcome is eradication of infection, defined by a Delphi-consensus composite. The article reports 66.5 percent overall success (115 of 173). Logistic regression is used to relate treatment success to microbiological categories. The article states that the study received no specific funding.

The canonical source is the PMC JATS XML cached for this audit. The article has four tables and no figures, and no supplementary files were listed in the cache, so no figure image was read or used for any value. Individual-level records are not available to this audit, so every check below uses printed values only.

## Audited Claims & Verbatim Quotes

Four odds ratios from the Results and Table 3 were recomputed from the printed odds ratio, 95 percent confidence interval, and P-value:

1. Culture-negative infection: "OR 3.9, 95% CI 1.43, 10.69, P-value = 0.008".
2. Fungal pathogen (failure association, reported as OR 0.06): "OR 0.06, 95% CI 0.011, 0.31, P-value = 0.001".
3. Gram-positive organisms: "OR 0.33, 95% CI 0.15, 0.73, P-value = 0.007".
4. Antibiotic-resistant organisms: "OR 0.31, 95% CI 0.13, 0.70, P-value = 0.005".

The method is stated as: "Logistic regression analyses were performed to evaluate associations between treatment success and microbiological characteristics".

All 36 percentages in Table 2 were recomputed from the printed counts over the stated cohort of 173.

## Deterministic Forensic Verification

Four substantive checks were run, all with the `table_ratio_and_subgroup` log-ratio midpoint mode:

- chk-1: OR 3.9, CI 1.43 to 10.69, printed P 0.008. The log-scale CI midpoint is 1.3637 against ln(3.9) = 1.3610. Derived standard error on the log scale is 0.5135 and the Wald P is 0.0079. Across the rounding bounds of the printed values, P spans 0.0077 to 0.0081, which contains the printed 0.008.
- chk-2: OR 0.06, CI 0.011 to 0.31, printed P 0.001. The derived Wald P is 0.00096 with the text CI and 0.0013 with the rounded table CI; both fall inside the rounding ranges for the printed 0.001.
- chk-3: OR 0.33, CI 0.15 to 0.73, printed P 0.007. Derived Wald P is 0.0060, with rounding range 0.0043 to 0.0083, which contains the printed 0.007.
- chk-4: OR 0.31, CI 0.13 to 0.70, printed P 0.005. Derived Wald P is 0.0064, with rounding range 0.0045 to 0.0089, which contains the printed 0.005.

Table 2 arithmetic: all 36 printed percentages reproduce at one decimal from the printed counts over 173. Each main block sums to 173 (sex 101 plus 72; arthroplasty type 111 plus 62; smoking 81, 73, and 19; treatment outcome 115 and 58; culture category 121, 37, 14, and 1).

Table 3 standard errors are on the odds-ratio scale (delta method from the log-scale CI). For example, the polymicrobial OR 0.62 gives a derived standard error of 0.213 against the printed 0.22, which overlaps within rounding. Every Table 3 P-value falls within its rounding range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the fungal estimate, applying a rounding half-width of 0.005 to each printed value gives a derived Wald P between 0.00011 and 0.0068, which contains the printed 0.001. The fungal estimate rests on 14 fungal cases, and 13 of these 14 (92.9 percent, derived) were polymicrobial, so the CI is wide and the point estimate is sensitive to a few observations. The article reports no sensitivity analysis, and none was added here because individual-level records are not available.

The culture-negative odds ratio of 3.9 corresponds to the Discussion statement of "approximately 4 times", and the 21 percent culture-negative share in the Discussion is 37 of 173 (21.4 percent, derived). The Table 2 "other organisms" block lists 36 culture-negative cases, which would give 20.8 percent; this is reported as a discrepancy below.

## Falsification Checks & Alternative Explanations

The Wald-type recomputation assumes that the printed P-values use the normal approximation on the log-odds scale. The article uses Stata logistic regression but does not name the test. For each of the four odds ratios the Wald P reproduces within rounding, which is consistent with that assumption, but the check cannot exclude a likelihood-ratio test that happens to agree at reported precision.

The other Table 4 P-values reproduce within rounding: peripheral vascular disease (P 0.019 against a derived 0.0187), malignancy (0.44 against 0.443), type 2 diabetes (0.11 against 0.113), substance abuse (0.73 against a range that overlaps the printed rounding), and liver disease (0.55 against 0.544, within rounding). The fungal odds ratio is adjusted for polymicrobial infection in the text, but the adjustment set for the culture-negative, gram-positive, and antibiotic-resistant estimates is not fully specified. The reproduced values therefore describe the printed models, not any particular covariate set.

Note on the Table 4 row "Number of complications" (not counted, resolved on review): the row prints OR 1.14 (95% CI 0.97 to 1.4), standard error 0.1 and P = 0.11, and the cached table text shows these values in a single aligned row. Because the upper limit is printed to one decimal, it may lie anywhere from 1.35 to 1.45. Restricting the printed limits to values whose log-scale midpoint rounds to the printed 1.14 gives a derived Wald P between 0.107 and 0.123, which contains the printed 0.11. The printed P is therefore consistent with its interval under rounding, and no discrepancy is recorded for this row.

Discrepancy (not counted): the culture-negative count is 37 in the main culture block of Table 2 and 36 in the "other organisms" block of the same table.

Organism-level counts in Table 2 sum to more than the 173 patients because polymicrobial infections are counted under more than one organism (51 polymicrobial infections are printed). This is expected and was not counted.

## Limitations & Scope of Verdict

The verdict covers only the four printed odds ratios and their P-values, the 36 Table 2 percentages, and the printed Table 3 P-value and standard-error arithmetic. It does not cover the multivariable adjustment sets, the Charlson index comparison (P = 0.0496), the pseudo R-squared values, or the follow-up and outcome definitions.

The cohort is a single tertiary referral center, and the article states that many patients arrived from outside facilities, which the authors identify as a possible reason for lower success rates. Follow-up was variable (median 227 days, interquartile range 71 to 748 for 159 patients), and the article acknowledges that late recurrences may be missed. None of these limitations is assessed by the arithmetic in this report.

The verdict is a statement about internal arithmetic consistency at reported precision. It makes no claim about the clinical meaning of the odds ratios, the causal interpretation of the fungal finding, or treatment recommendations.
