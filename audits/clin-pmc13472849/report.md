# Audit Report: Oral small molecule GLP-1 receptor agonist aleniglipron in people with overweight or obesity: a randomized, double-blind, placebo-controlled phase 2b trial.

- Work ID: `clin-pmc13472849`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04476-6`
- PMCID: `PMC13472849`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

This audit examines the ACCESS phase 2b trial (ClinicalTrials.gov NCT06693843), a 36-week randomized, double-blind, placebo-controlled study of once-daily oral aleniglipron at 45, 90 or 120 mg, with an open-label extension. The canonical sources are the PMC JATS full text and the ClinicalTrials.gov v2 study record, retrieved 2026-12-17T17:15:07Z and recorded in `source_snapshot.json` with the following SHA-256 hashes.

- `pmc_pmc13472849` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13472849&retmode=xml` (SHA-256: `c414f406ba39b2483a4bd6e3ad304c819b8dbe76251ee0eaf544cb090ee5ce01`)
- `ctgov_nct06693843` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT06693843` (SHA-256: `eb9da1e44359c0c9d44266853803645023316e5bb08a13ea05d8803a453d1d8a`)

The randomized population is 230 adults, with arm sizes 45 (aleniglipron 45 mg), 65 (90 mg), 64 (120 mg) and 56 (pooled placebo), as printed in Table 1. The paper reports a received date of 2026-04-22, an accepted date of 2026-05-19 and a published date of 2026-06-05. Crossref lists a Publisher Correction for this article (DOI 10.1038/s41591-026-04532-1, dated 2026-06-24, PMC13472946). That correction notice was not opened in this audit, so this report makes no statement about what it changes. The registry record lists an actual enrolment of 230 and a primary outcome of percent change in body weight from baseline to week 36, which matches the paper's stated primary endpoint.

## Audited Claims & Verbatim Quotes

The primary claim in the Abstract reads: "placebo-adjusted LS mean (95% confidence interval) body-weight change from baseline of −8.2% (−11.1 to −5.3%), −9.8% (−12.5 to −7.2%) and −11.3% (−13.9 to −8.6%) for the aleniglipron 45-, 90- and 120-mg arms". The Results restate the efficacy-estimand LS means as −9.0%, −10.7% and −12.1% against −0.8% for placebo.

The table-level claims examined are the Table 1 baseline demographics and means, the Table 2 and Extended Data Table 1 treatment-emergent adverse event counts and percentages, and the Extended Data Table 7 open-label extension (OLE) tolerability counts. A further cell examined is the Extended Data Table 7 nausea row in the 2.5 mg column, printed as "15 (39.9)" with the column header "Aleniglipron 2.5 mg (N=38)". The Results text repeats the same value: "39.9% of participants reported nausea with no AE-related study drug discontinuations".

The methods sentence used as the methods anchor for the Table 1 checks is: "For analyses, participants assigned to the placebo in each cohort were pooled for comparison with each aleniglipron treatment group."

## Deterministic Forensic Verification

Rows run: 21 kernel rows. Rows sealed: 20 of 21; the 21st (the Extended Data Table 7 nausea cell) is described below as a discrepancy and is not part of the sealed set.

Substantive checks (20, all `REPRODUCED_CLEAN`):

- 15 `table_ratio_and_subgroup` rows in `subgroup_weighted_mean_conservation` mode, one per printed Table 1 continuous row (age, body weight, BMI, waist circumference, HbA1c, fasting glucose, systolic and diastolic blood pressure, heart rate, eGFR, total cholesterol, HDL, LDL, VLDL, triglycerides). Each row recomputes the arm-weighted mean from the four arm means and the arm sizes 45, 65, 64 and 56, and recomputes the feasible pooled SD range from the arm SDs. All 15 rows reproduce within the kernel tolerance. Because Table 1 reports unadjusted baseline values, these are raw-mean conservation checks, not covariate-adjusted ones.
- 5 `claim_consistency` flow checks on Table 1 counts: arm sizes (45 + 65 + 64 + 56 = 230), female participants (25 + 35 + 35 + 30 = 125), HbA1c at or above 5.7% (23 + 39 + 32 + 19 = 113), Hispanic or Latino (7 + 9 + 9 + 11 = 36) and White (37 + 53 + 56 + 46 = 192). All five reconcile exactly to the printed overall column.

Sibling-variable rule: the same subgroup conservation check was run on every continuous row of Table 1 (all 15), so no row was counted on its own. No row failed. Rows that sit near the kernel tolerance (half the 2 x half-unit band, for one-decimal means) are HbA1c (weighted mean 5.651 against printed 5.6), total cholesterol (187.356 against 187.3), LDL (112.67 against 112.6) and VLDL (25.343 against 25.4). All four lie inside the band.

Percentage recomputation outside the kernel: all printed `n (%)` cells were recomputed against their column denominators. Table 1 (40 cells), Table 2 (80 cells), Extended Data Table 1 (81 cells) and Extended Data Table 7 (20 cells) give 221 cells. Of these, 220 reproduce within the printed half-unit of 0.05 points (largest gap 0.049). One cell does not, and it is described below. These percentage checks are not counted as substantive, because one-decimal percentage checks on samples of this size are weak tests on their own.

Discrepancy examined and left unsealed: Extended Data Table 7, 2.5 mg column (N = 38), nausea count 15 printed as 39.9%. No integer count over 38 rounds to 39.9%; the nearest feasible values are 15/38 = 39.47% and 16/38 = 42.11%, so the printed value is 0.43 point from the value its own count gives. The same 39.9% is repeated in one Results sentence. Because the printed count and column N agree with each other and with every other cell in the table, and 220 of 221 percentages reproduce, the most economical reading is a one-digit slip in the percentage (39.5 printed as 39.9) that was then quoted in the prose. The publication standard for this audit series does not seal a single cell that the row's own count contradicts, so the cell is disclosed here and in the examination inventory rather than sealed. The overall verdict is a clean reproduction on the 20 substantive checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the one non-reproducing cell. The printed count (15) and printed percentage (39.9) are taken from the table. The denominator (38) is read from the column header. The derived value 39.47% is computed as 100 x 15 / 38.

Rounding bounds, computed rather than asserted: a printed 39.9 means the exact percentage lies in [39.85, 39.95). With a count of 15 and denominator 38, the exact value is 39.474, which sits 0.376 points below the lower bound of that interval. For the printed value to be reproduced by a count over 38, the count would have to be 15.16, which is not an integer. For the count of 15 to produce 39.9 exactly, the denominator would have to be about 37.6, which is also not an integer. No single-cell change in the count within the column's own denominator reproduces the printed value.

A count of 15 over 38 reproduces 39.5. The printed 39.9 would be reproduced only by a denominator of about 37.6, which the paper does not state. The sensitivity of the other 220 recomputed cells is bounded by the printed half-unit: the largest gap is 0.049 points, so no other cell lies inside the 0.10-point flag band in either direction.

Values in this section are derived from printed values (count, denominator, printed percentage). None were read from a figure image.

## Falsification Checks & Alternative Explanations

For the 20 sealed checks, the alternatives were a different arm size and an adjusted rather than raw baseline mean. The arm sizes 45, 65, 64 and 56 are printed in the Table 1 header and sum to 230; Table 1 reports unadjusted baseline values, so raw-mean conservation applies. All 15 continuous rows were run, so no passing row is counted while a sibling fails.

For the nausea cell, a different denominator was tested (N = 37 gives 40.5%, N = 39 gives 38.5%) and a different count (16/38 = 42.1%); none gives 39.9. A model-based estimate is not indicated, since the table reports observed counts. A one-digit transcription slip in the percentage is the explanation that fits every other printed number, and it changes no count, no denominator and no double-blind result. The paper also has a correction notice listed by Crossref that was not examined, and it may address this cell.

Other observations recorded without a sealed check (no kernel check applies, or the difference is within rounding or depends on an undisclosed exclusion):

- Race rows in Table 1 sum to 224 of 230 (White 192, Black or African American 24, Asian 4, Multiple 4). The 6 unaccounted participants have no printed category. The categories are not stated as exhaustive, so this is not treated as a partition failure.
- The 120 mg arm is printed as n = 64 in Table 1 and in the Results completion percentage (50 (78.1%), which equals 50/64), but as n = 63 in Table 2, Extended Data Tables 2 to 5 and the safety percentages. The one-participant difference is not explained in the text. The 10.4% discontinuation figure (18 of 173) uses 63.
- The Abstract describes "treatment-related discontinuations" at 10.4%. The corresponding Table 2 row is "Any TEAE leading to discontinuation of treatment" (6, 5 and 7 participants in the three active arms). The table counts TEAEs leading to discontinuation, which the Abstract phrase does not match exactly.
- The Results sentence on Extended Data Table 6 refers to "n = 8" ALT or AST values at or above 3 x ULN in "all aleniglipron treatment arms". The printed total of 8 includes 2 placebo participants; the three active arms sum to 6.
- The Discussion describes the 120 mg arm as having "a high number of males". Table 1 prints 29 males of 64 (45.3%) in that arm, against 30 of 65 (46.2%) in the 90 mg arm and 26 of 56 (46.4%) in placebo.
- The 86%, 70% and 38% figures for the 120 mg arm match the model-estimated proportions (85.9%, 70.4%, 37.9%) rather than the observed proportions (86.0%, 72.0%, 40.0%). The text does not state which is used.
- Extended Data Table 5 reports heart-rate values with parentheses but does not label them as standard error or standard deviation. The Results text describes the same values with a plus-minus sign.
- Table 1 prints the count rows for HbA1c at or above 5.7% with a plus-minus sign ("23 (± 51.1)"), which is a formatting slip, not a value difference.
- The Results overall baseline HbA1c of 5.63% sits inside the range implied by the printed arm values, and the printed overall 5.6 is within rounding of it. Not counted.
- The Results placebo-adjusted estimate for 90 mg (−9.8%) equals the difference of the printed efficacy LS means (−10.7 minus −0.8 = −9.9) at the edge of the rounding band. Not counted.
- Extended Data Table 2 gives a 120 mg placebo-adjusted LS difference of −10.5 against a derived −10.4 at the edge of rounding. Extended Data Table 4 gives the 90 mg BMI placebo-adjusted change as −3.8 against a derived −3.7 (printed LS means −4.1 and −0.4), at the edge of rounding. Not counted.
- The registry record was last updated 290 days after the primary completion date. This is a timing fact about the registry, not a discrepancy in the paper's numbers, and it is not sealed as a registry_diff check.
- The cohort allocation ratio of 3:4:4 cannot be checked, because the cohort totals are not printed.

## Limitations & Scope of Verdict

This audit covers the PMC JATS full text, Table 1, Table 2 and Extended Data Tables 1 to 7, and the Abstract, Results and Discussion text, together with the registry record for NCT06693843. It does not cover the supplementary files (Supplementary Tables 1 to 4, the protocol, and the statistical analysis plan), the figure image values, the correction notice cited by Crossref, or any individual-participant data. Because the supplementary statistical analysis plan was not available, the estimand definitions are taken from the paper text only.

The verdict is a clean reproduction on 20 substantive checks: Table 1 means and SDs for 15 rows and five Table 1 count sums. They do not test the primary efficacy analysis directly, because the MMRM model outputs are not printed in enough detail to recompute them. The placebo-adjusted primary estimates were compared with the printed arm values for internal consistency only.

The Extended Data Table 7 nausea cell (39.9% printed, 39.47% from 15 of 38) and the other observations listed above are disclosed so that readers can see every mismatch found. None of them changes a primary or double-blind result; the nausea cell bears only on how the open-label extension nausea rate should be cited.
