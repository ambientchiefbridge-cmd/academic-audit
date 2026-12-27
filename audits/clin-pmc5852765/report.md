# Audit Report: A Plant-Based Dietary Intervention Improves Beta-Cell Function and Insulin Resistance in Overweight Adults: A 16-Week Randomized Clinical Trial.

- Work ID: `clin-pmc5852765`
- Track: `clinical-trials`
- DOI: `10.3390/nu10020189`
- PMCID: `PMC5852765`
- Journal: Nutrients (2018)

## Target Work & Canonical Source Anchors

The target is a single-centre, open, parallel randomised trial published in Nutrients in 2018. Seventy-five adults aged 25 to 75 with a body-mass index of 28 to 40 kg/m2 were randomised 1:1 to a plant-based dietary intervention (38 participants) or a control diet (37 participants) for 16 weeks. The article reports 72 completers, which matches the printed 96% completion rate.

Two canonical sources were pinned for this audit. The first is the JATS full text of the article (`pmc_pmc5852765`, SHA-256 `be0f7fff365ff28cacb2853c55e1180be249438419a98ac58720e3829d519ef1`). The second is the ClinicalTrials.gov record for NCT02939638 (`ctgov_nct02939638`, SHA-256 `99b5ea6412d3d8cf26b48917a55ba6f7240a0342fa87e469b1deca8474906bbb`). The registry record shows a study start of October 2016, completion in January 2019, and an actual enrolment of 220. The article reports 75 randomised participants. The registry field is recorded as a lead in the inventory and is not part of any sealed finding. No pre-completion registry snapshot was pinned, so the registration history could not be compared.

## Audited Claims & Verbatim Quotes

The primary-outcome claim is quoted from the Methods: "The primary outcome was beta-cell function assessed by a mathematical model". The registration statement reads "Trial Registration: ClinicalTrials.gov number, NCT02939638". The registry's primary outcome list contains body weight, fat mass, visceral fat, intramyocellular or hepatic lipid, insulin resistance (HOMA), resting energy expenditure and postprandial metabolism. Beta-cell function appears only in the secondary outcome list, as glucose, insulin and C-peptide measures.

The table claims were checked against Table 1 and Table 2 of the article. Table 1 prints the education row for the intervention group as "NA | 1 (2%)" against a group of 38. Table 1 also prints "N/A, did not disclose | 1 (3%)" for the same group in the race block. Four further Table 1 cells were checked, for sex, marital status and occupation: "Male 2 (5%)", "Married 17 (46%)" and "Retired 6 (16%)". The results paragraph states that 96% of participants completed the study, and the text states two control dropouts and one intervention dropout.

The Table 2 treatment-effect column was checked against the printed group means. The HOMA-IR effect of -1.0 (95% CI -1.2 to -0.8) matches both the text and the table.

## Deterministic Forensic Verification

Five checks were sealed in `proof.json`. The first is a contingency check on Table 1 education, intervention group, "1 (2%)", with n = 38. The printed count gives 1/38 = 2.63%, which rounds to 3%. The verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY. The same count is printed as 3% in the race block, which agrees with 1/38.

Three contingency checks passed as REPRODUCED_CLEAN. Male intervention "2 (5%)" with n = 38 gives 5.26%. Married control "17 (46%)" with n = 37 gives 45.95%. Retired control "6 (16%)" with n = 37 gives 16.22%.

The fifth check is a registry_diff comparison, sealed as REGISTERED_ENDPOINT_DIVERGENCE. The paper's stated primary outcome (beta-cell function) was compared with the registered primary outcome list, with a timeframe of 16 weeks and an analysed n of 75. The kernel reports a primary-outcome switch, and the manual check agrees with it.

Each percentage is bound to its printed count and to the group size in the Table 1 column header.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the education cell, the counterfactual is the count that would reproduce the printed figure. With n = 38, 2% requires a proportion between 0.015 and 0.025, and no whole count gives that. The printed 2% would need a denominator near 50 (1/50 = 2.0%), but the group has 38 members, so the printed figure cannot come from this group. Rounding by truncation rather than round-half-up would turn 2.63% into 2%, which fits the pattern of the other Table 1 cells only if truncation were applied to that one cell. Every other categorical cell in Table 1 matches round-half-up, so the discrepancy looks like a single error, not a systematic method.

For the registry check, the counterfactual is a registry in which beta-cell function is a primary outcome. The current record does not list it as one. Without a pre-completion snapshot, it is not possible to tell whether the primary outcome changed after registration or was recorded differently from the start. The sensitivity of the verdict to the analysed n is low, because the registry comparison relies on the outcome list, not the sample size.

Table 2 shows a separate pattern. For most rows, the printed treatment effect equals the difference of the printed change scores within rounding. For seven rows it does not, most notably basal insulin secretion, where the printed effect is -54.2 but the cell means give -29.2. An adjusted model could explain such gaps, but the article does not describe the model well enough to recompute them, so these rows are not sealed.

## Falsification Checks & Alternative Explanations

For the education discrepancy, the first alternative is a different denominator. The Table 1 blocks sum to 38 in the intervention group, so a denominator of 38 is the only consistent one. The second alternative is that the "1" is a typo for another count. Changing the count to 2 would give 5.3%, which does not match 2% either, so a count typo does not explain the printed figure. The third alternative is truncation instead of rounding. This would explain the one cell, but not the agreement of all other cells with round-half-up.

For the registry divergence, the first alternative is that the registry was updated after completion to reflect the paper's endpoint. The cached record was last updated on 2023-07-19, which is after completion, so this cannot be excluded. The second alternative is that beta-cell function is covered by a registry entry under another name. The registry's secondary list includes beta-cell measures, which supports a secondary, not primary, status. The third alternative is that the registry listed several outcomes and the article reports one of them as primary. This would still be a divergence from the registered primary list.

The HOMA-IR row prints an effect of -1.0 (95% CI -1.2 to -0.8) with an interaction p of 0.004. Read as a symmetric interval, those limits imply a standard error near 0.1 and a p far below 0.001. The interval and the p may come from different models, the standard error and test statistic are not printed, and no kernel check can test the pair, so it is unsealed.

For the Table 2 gaps, the alternative explanation is an adjusted or model-based treatment effect, which is common in repeated-measures analyses. That explanation was checked against the rows that match exactly, which suggest that the treatment-effect column is a simple difference in most cases.

## Limitations & Scope of Verdict

The audit covers the JATS full text of the article and the cached current ClinicalTrials.gov record. Supplementary files and case-level data were not retrieved, so no analysis could be recomputed beyond the printed values. No pre-completion registry snapshot was available, so the registration history is unassessed, and the primary-outcome divergence is judged against the current record only.

The correlation coefficients in the results (r = 0.34, 0.42, 0.41 and -0.25) cannot be sealed. The article does not state the sample size used for these correlations, and the printed p-values imply different sample sizes for each. The Table 2 p-values and standard deviations are not reproducible from the published summaries. The sealed findings concern one Table 1 percentage and one registered primary outcome. The headline impact is marked as unclear. The title's first claim is beta-cell function, which the current registry record lists as secondary, but no earlier registry version was examined and the divergence does not change any reported estimate.
