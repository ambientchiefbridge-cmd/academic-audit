# Audit Report: Subtyping metabolic dysfunction-associated steatotic liver disease using electronic health record-linked genomic cohorts reveals diverse etiologies and progression.

- Work ID: `ml-pmc13631271`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-026-77410-6`
- PMCID: `PMC13631271`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited source is the JATS XML of the article (`pmc_pmc13631271`, `jats_xml`, SHA-256 recorded in `source_snapshot.json`). Supplementary Data 1 to 17, the supplementary tables and supplementary figures were not retrieved, so every check below uses only the main text, the main figure legends and Table 1 of the article. Table 1 is qualitative and prints no counts or statistics.

The study uses two cohorts. The Mayo Clinic Biobank (MCB) cohort is reported to include 5544 MASLD cases and 11,080 controls before filtering, and 2042 MASLD cases remain after excluding cases with missing values. The MCB cases were split 75:25 into a development cohort (MCB 1A, n = 1532) and a validation cohort (MCB 1B, n = 510). The Tapestry Study is reported to include 4079 MASLD cases and 8158 controls before filtering, with 2560 cases and 1421 controls retained. The control count in the MCB figure legend (n = 1245) matches the text. The development cohort is used for latent class analysis, and the five resulting subgroups are then followed over time with Cox regression.

## Audited Claims & Verbatim Quotes

The audited claims are of three kinds.

First, the five subgroup sizes in the development cohort. The text gives C1 as 30.5% (n = 468), C2 as 26.8% (n = 410), C3 as 24.1% (n = 369), C4 as 9.1% (n = 140) and C5 as 9.5% (n = 145). The denominator is given in the Figure 2 legend as the development cohort, n = 1532. Each count is paired with a printed percentage, so the five counts and five percentages form one one-way table with a printed denominator.

Second, the seven hazard ratios with 95% confidence intervals and two-sided p values reported in the Results. Each is a verbatim triplet of the form "HR x, 95% CI [lower-upper], P = value". The triplets for C5 concern MASH (HR 2.22, 95% CI [1.30-3.81], P = 0.0037), acute renal failure (HR 2.10, 95% CI [1.14-3.85], P = 0.0165) and fibrosis (HR 2.13, 95% CI [1.43-3.17], P = 0.0002). The C2 sleep apnea triplet is HR 2.58, 95% CI [1.71-3.89], P < 0.0001. The C3 triplets concern HCC (HR 0.35, 95% CI [0.16-0.76], P = 0.0078), depression (HR 1.88, 95% CI [1.23-2.89], P = 0.0038) and sleep apnea (HR 2.49, 95% CI [1.64-3.75], P < 0.0001). The methods state that these are Cox model estimates reported as HRs with 95% CIs.

Third, the cohort sizes that define the denominators, which are quoted in the Results and the Figure 2 and Figure 3 legends. The validation cohort n = 510 and the development cohort n = 1532 appear consistently in the text and legends, and the Tapestry case and control counts (2560 and 1421) match the Figure 3 legend.

## Deterministic Forensic Verification

Eight checks were run and sealed, and every one was assessed as REPRODUCED_CLEAN. The eight checks are one contingency check on the five subgroup cells and seven ratio checks on the hazard-ratio triplets. No check failed.

For the subgroup table, the five counts sum to 1532, which equals the printed development-cohort n. Dividing each count by 1532 gives 30.548, 26.762, 24.086, 9.138 and 9.465 percent (computed). Each rounds to its printed value at one decimal, and the printed percentages sum to 100.0. The count sum by itself is only a count reconciliation, and the percentages are what make the check substantive.

For each hazard-ratio triplet, the log-scale midpoint of the printed interval was computed, and a Wald p value was derived from the interval as p = 2 x (1 - Phi(|ln HR| / SE)), with SE = (ln upper - ln lower) / 3.92 (computed). The derived p values were 0.000006 (C2 sleep apnea), 0.008262 (C3 HCC), 0.003770 (C3 depression), 0.000015 (C3 sleep apnea), 0.003644 (C5 MASH), 0.016861 (C5 ARF) and 0.000197 (C5 fibrosis). All of them agree with the printed p values at the printed precision, or with the printed inequality for the two entries reported as P < 0.0001.

The validation percentages in the text (56.7% and 71.6% for T2D and obesity in MCB, 39.3% and 68.2% in Tapestry) were not sealed, because the sub-population denominator is not printed. Their values are consistent with n = 510 (289/510 = 56.7%; 365/510 = 71.6%, computed), but that is not a deterministic test.

Rows run: 5 subgroup cells (one contingency check) and 7 hazard-ratio triplets, for 12 rows in total. Rows sealed: 8 checks. Rows with a finding: 0. Rows near a threshold are listed in the next section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The rounding bounds were computed rather than asserted. A printed percentage of 30.5 means a true value between 30.45 and 30.55. The exact value for C1, 30.548, is only 0.002 below the upper bound, so C1 is the row closest to a threshold among the subgroup cells. C5 at 9.465 sits 0.015 above its lower bound of 9.45. C2 at 26.762, C3 at 24.086 and C4 at 9.138 each sit at least 0.012 from a boundary.

For the hazard ratios, the computed midpoint and the printed HR were compared across the full rounding box of the three printed values. Three triplets lie near a threshold. For C3 sleep apnea (HR 2.49), the midpoint range over the rounding box is 2.4745 to 2.4854 and the printed HR range is 2.485 to 2.495, so they overlap only in a narrow band of 0.0004 at the corner where both interval limits sit at the top of their rounding ranges. For C3 depression (HR 1.88), the midpoint range is 1.8799 to 1.8909 against a printed range of 1.875 to 1.885, so the overlap is 1.8799 to 1.885. For C5 ARF (HR 2.10), the midpoint range is 2.0890 to 2.1009 against a printed range of 2.095 to 2.105. All three are consistent with the printed values, and each was sealed.

The p values derived from the intervals have their own rounding ranges. The C3 HCC p value ranges from 0.0061 to 0.0110 across the rounding box, which includes the printed 0.0078. The C5 ARF range is 0.0160 to 0.0177, which includes the printed 0.0165. No sensitivity threshold was asserted; these ranges are the full output of the bounds calculation.

## Falsification Checks & Alternative Explanations

Several printed values were not sealed, and the reasons are stated here.

The liver transplant figures do not share a stated denominator or time basis. The text gives C4 a transplant rate of 16.1% in MCB and 9.7% in Tapestry over a 10-year follow-up, and gives 20.7% for C4 in the MCB development cohort, citing Supplementary Data 2. The C1 rate of 16.8% (MCB) and the C3 rates of 5.1% (MCB) and 3.3% (Tapestry) have no printed n. The difference between 20.7% and 16.1% is consistent with a different cohort or a different estimator, and the paper does not say which. These values are unsealed.

Percentages printed without counts or denominators were not sealed, including the 99.1% and 97.8% cardiometabolic risk-factor carriage figures, the 89 to 99% metabolic syndrome range, the 28.3% and 8.8% PRS-15 decile figures, and the medication percentages in the Results. Each of these needs its own denominator, which the text does not print.

The 1:2 matching statement for Tapestry is consistent with its printed counts (8158 = 2 x 4079). The MCB control count of 11,080 is 2 x 5540, not 2 x 5544. The paper describes cases and controls as age- and sex-matched, and it does not state how the 5544 cases map to the 11,080 controls, so this is not sealed.

Count-only sums, such as 1532 + 510 = 2042 for the MCB cases after filtering, were not treated as substantive on their own.

Table 1 is qualitative and was not tested.

## Limitations & Scope of Verdict

The verdict covers eight checks drawn from the main text and legends of the article: one contingency check on the five subgroup cells with a printed denominator, and seven Cox hazard-ratio triplets. It does not cover the supplementary data, the cumulative-incidence and medication analyses beyond the printed text, or any reanalysis of the cohorts. The verdict does not state whether the underlying clinical analysis is correct. It only states that the printed subgroup percentages, cohort denominators and hazard-ratio interval and p-value triplets reproduce at their printed precision.

Three of the seven hazard-ratio triplets (C3 sleep apnea, C3 depression and C5 acute renal failure) reproduce only near the corners of their rounding boxes, as listed above. Their verdict depends on the printed precision of the source, and it was not stretched beyond that precision.
