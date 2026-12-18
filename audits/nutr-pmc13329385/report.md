# Audit Report: Impact of air pollution exposure on chronic kidney disease and type 2 diabetes: A FIDELITY analysis.

- Work ID: `nutr-pmc13329385`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajpc.2026.101670`
- PMCID: `PMC13329385`
- Journal: American journal of preventive cardiology

## Target Work & Canonical Source Anchors

This post hoc analysis of the FIDELITY pooled trial dataset (FIDELIO-DKD, NCT02540993; FIGARO-DKD, NCT02545049) reports 12,990 randomized patients with chronic kidney disease and type 2 diabetes, split into PM2.5 exposure quartiles (median 15.5 ug/m3). The audit was limited to the JATS full text and the two ClinicalTrials.gov records. The sources were retrieved and hashed as follows.

- `pmc_pmc13329385` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13329385&retmode=xml` (SHA-256: `d4d02fabb5c7a9a5db7364c3d2b521f87b36cbc13a8917c79ee228c48e1d8682`)
- `ctgov_nct02540993` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02540993` (SHA-256: `50ebe669b6d99b1e3b7c6e649ef3e31d6c1d1194773910b3b4f081684ea88e7c`)
- `ctgov_nct02545049` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02545049` (SHA-256: `1418cbb039294b6c3c12eb9d0a4686ead836637b028d0a58e6ae247add5603a4`)

The paper has two tables (Table 1, baseline characteristics by PM2.5 quartile and arm; Table 2, treatment-emergent adverse events by quartile and arm). The supplementary material (Figs. S1 to S10 and the Supplementary Methods) was not retrieved, so every check below uses main-text values only.

## Audited Claims & Verbatim Quotes

The Table 1 footnote states the denominator rule used for baseline counts: "Patient demographics were conducted on the FAS, which included all 12,990 randomized patients." The Methods state: "Baseline characteristics and finerenone efficacy included all randomized patients (full analysis set)".

The Results state that the baseline denominators are the full analysis set and that quartile cutoffs are Q1 9.80, Q2 15.50 and Q3 21.00 ug/m3. The text also reports the composite outcomes as 823/6498 (12.7 %) versus 938/6492 (14.4 %) for cardiovascular events, 356/6498 (5.5 %) versus 465/6492 (7.2 %) for kidney events, and 1086/6498 (16.7 %) versus 1290/6492 (19.9 %) for the combined composite. The arm denominators 6498 and 6492 sum to 12,990, matching the full analysis set.

## Deterministic Forensic Verification

Scope. The kernel was applied to the count arithmetic of the printed tables. The hazard ratios, confidence intervals and interaction P values were not recomputed, because the paper does not print the event counts, person-time or covariates needed.

Percentage reproduction. Table 1 has 37 count rows across eight columns; all 294 printed numeric percentages reproduce within the half-unit bound (0.05 point) on the printed column denominator, with 0 misses. Table 2's 123 numeric percentages also reproduce (0 misses), as do the outcome percentages in the text (12.7, 14.4, 5.5, 7.2, 16.7 and 19.9). Thirty-four cells sit within 0.005 point of the rounding edge without missing (for example Latin America Q1 placebo, 77 of 1,656 = 4.650, printed 4.6).

Sealed checks (3, all REPRODUCED_CLEAN). Each sums the six printed region categories (Western Europe, Eastern Europe, North America, Asia, Latin America, Other) and compares with the printed column N:
- chk-6, Q2 finerenone: 713 + 271 + 102 + 349 + 150 + 10 = 1,595 (printed n = 1595); percentages 44.70, 16.99, 6.39, 21.88, 9.40, 0.63 against printed 44.7, 17.0, 6.4, 21.9, 9.4, 0.6.
- chk-7, Q2 placebo: 761 + 248 + 91 + 364 + 138 + 13 = 1,615 (printed n = 1615); percentages reproduce.
- chk-8, Q4 placebo: 102 + 548 + 0 + 786 + 120 + 32 = 1,588 (printed n = 1588); percentages reproduce.
The region partition reconciles in all eight columns (the other five were run and not sealed). Table 2's eight arm-by-quartile safety denominators sum to 12,963, the total in the Table 2 footnote, and the Table 1 quartile sizes sum to 12,990, the full analysis set in the text.

Sibling partitions and uncounted discrepancies. The same sum was run on the race, eGFR-category and UACR-category blocks in every column. Race reconciles in all eight columns but is not sealed because the paper does not state the categories are mutually exclusive. The eGFR and UACR blocks reconcile in 9 of 16 cells and fall short in seven: eGFR Q3 placebo (sum 1,632 of 1,633), eGFR Q4 placebo (1,587 of 1,588), eGFR Q4 finerenone, UACR Q1 placebo (1,654 of 1,656), UACR Q2 finerenone (1,594 of 1,595), UACR Q4 finerenone (1,648 of 1,649) and UACR Q4 placebo, each short by 1 or 2. The printed percentages in those columns reproduce on the printed N, which fits a small number of patients with a missing baseline eGFR or UACR value that the paper does not report. A mismatch that an undisclosed exclusion would explain is not a finding under the audit rules; these were originally sealed as findings and were removed on review.

Other discrepancies not counted. The Q1 finerenone header prints "n = 630", while every count and percentage in that column and the 12,990 total imply 1,630 (a single-cell typo contradicted by the other cells). The text values for mean age, eGFR and hs-CRP reproduce within the rounding bounds of the pooled arm means.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed check is a count-sum reconciliation: the printed region counts must add to the printed column N, and each printed percentage must reproduce from its count over that N. A one-patient change in any region count would break the sum, so these checks bind the printed counts exactly. For the uncounted eGFR and UACR shortfalls, the printed percentages pin most single cells to one integer; for example, the eGFR 45 to under 60 cell in Q3 placebo (422, printed 25.8 percent) admits only 421 or 422 on 1,633. These shortfalls are one or two patients in descriptive rows and do not enter any hazard-ratio calculation.

## Falsification Checks & Alternative Explanations

For the sealed region checks, the region categories include an "Other" row and North America is printed as 0 (0) where applicable, so the six rows form an exhaustive partition, and the sums match the printed N exactly with no alternative denominator needed. The Methods state that baseline characteristics use the full analysis set.

For the eGFR and UACR shortfalls, undisclosed missing baseline lab values are a plausible benign explanation the paper does not rule out; using the category sum as the denominator reproduces all percentages in two of the seven columns. The Supplementary Methods, which could state missing-value counts, were not available.

## Limitations & Scope of Verdict

The verdict covers the main-text tables and the outcome counts in the Results. It does not cover the hazard ratios, confidence intervals, interaction P values, the predicted-probability curves in Figures 1 to 4, the number-needed-to-treat values, or the supplementary figures and methods, none of which could be recomputed from the printed values. The overall verdict is REPRODUCED_CLEAN on three sealed count-sum reconciliations; the eGFR and UACR shortfalls, the header typo and the pooled text values are listed above and were not counted. The audit makes no statement about the authors' intentions.
