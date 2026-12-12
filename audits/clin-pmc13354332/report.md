# Audit Report: Efficacy and safety of optical coherence tomography-guided versus angiography-guided percutaneous coronary intervention: a systematic review and meta-analysis.

- Work ID: `clin-pmc13354332`
- Track: `clinical-trials`
- DOI: `10.1097/ms9.0000000000005232`
- PMCID: `PMC13354332`
- Journal: Annals of medicine and surgery (2012)

## Target Work & Canonical Source Anchors

- `pmc_pmc13354332` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13354332&retmode=xml` (SHA-256: `23b2776e52a332749378f75f551339b44bf87e184feb4db1f699f5cd25568d1e`)

The paper is a systematic review and meta-analysis of 11 randomized trials comparing optical coherence tomography (OCT) guidance with angiography guidance for percutaneous coronary intervention. The paper reports 6432 patients in total, with 3217 in the OCT-guided arm and 3215 in the angiography-guided arm. The primary outcome is all-cause mortality, pooled over six studies with 5713 patients. The analysis uses RevMan 5.4.1 with the Mantel-Haenszel method and a random-effects model.

The source is the JATS XML full text in the PMC open-access record. Its Table 1 lists per-study arm sizes. Figure 2, the forest plot for all-cause mortality, is an image and was not read. The supplemental digital content, which holds the other forest plots, was not accessed. Per-study event counts are therefore not available, and the pooled risk ratios cannot be re-pooled from raw counts.

## Audited Claims & Verbatim Quotes

Three pooled risk ratios from the abstract were checked against their printed 95% confidence intervals. The primary outcome is quoted as "RR 0.72, 95% CI 0.51-1.01, P = 0.06". The cardiac death estimate is quoted as "RR 0.52, 95% CI 0.30-0.90, P = 0.02", and the major adverse cardiovascular events estimate as "RR 0.70, 95% CI 0.55-0.89, P = 0.003". These strings were verified with the desk quote tool against the JATS source.

The arm sizes were checked against Table 1 of the paper, which lists the per-study sample as, for example, "304 (158 vs. 146)" for the first study. The text states "There were a total of 6432 patients receiving PCI: 3217 patients within the OCT-guided group and 3215 patients within the angiography-guided group." The risk of bias summary states "Seven studies were found to be at low risk, and two studies were found to be at high risk," with two further studies at some concern.

## Deterministic Forensic Verification

Four checks were run. Checks 1 to 3 use the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode on the printed ratio and CI for the primary outcome, cardiac death, and MACE. Each returned REPRODUCED_CLEAN. The implied log-scale midpoints were 0.718, 0.520, and 0.700, which round to the printed 0.72, 0.52, and 0.70. The kernel's implied Wald p values were 0.0595, 0.0196, and 0.0037. Check 4 uses the `contingency` kernel on the 11 per-study arm sizes from Table 1. The column sums are 3217 and 3215, the grand total is 6432, and the result matches the printed totals, so it returned REPRODUCED_CLEAN.

These checks confirm that the printed ratios, intervals, and totals agree with each other. They do not re-derive the pooled estimates, because the per-study event counts are not printed in the paper.

Some values were derived by me outside the kernels, and they are labelled here. The standard error on the log scale is (ln U minus ln L) divided by 3.92. The z statistic is ln(RR) divided by that standard error. Rounding bounds were computed by moving each printed RR and CI bound by plus or minus half of its last printed digit, in all 27 combinations for each ratio. For the primary outcome the derived p value is 0.0595 and the rounding range is 0.049 to 0.071. For cardiac death it is 0.0196, with a range of 0.016 to 0.024. For MACE it is 0.0037, with a range of 0.0022 to 0.0057. The printed MACE value of 0.003 lies inside that range but not at the point estimate, so the MACE check is clean only under the rounding tolerance.

Subgroup interaction P values were recomputed as a Wald-type test on the log scale from the printed subgroup estimates. Only the all-cause mortality follow-up interaction, printed as 0.73, is reproduced (derived 0.731). The other printed values are not reproduced: cardiac death follow-up is derived as 0.930 (range 0.919 to 0.941) against a printed 0.73, MACE follow-up 0.657 against 0.73, myocardial infarction follow-up 0.577 against 0.73, major edge dissection follow-up 0.183 (range 0.151 to 0.219) against 0.73, and stent malposition follow-up 0.854 against 0.73. These are reported as discrepancies and not counted as defects, because the method used for the subgroup test is not stated beyond the phrase "P interaction."

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from a printed ratio and interval to a recomputed p value. The primary outcome is the most sensitive case. Under rounding of the printed bounds, the derived two-sided p value ranges from 0.049 to 0.071, so the printed decision at the 0.05 level is not stable across the rounding range. The point estimate gives 0.0595 and therefore a non-significant result, but a lower-bound rounding combination gives a p value just under 0.05. The paper's own wording, "did not lead to a statistically significant reduction," matches the point estimate.

For cardiac death and MACE, the rounding ranges sit entirely below 0.05, so the significance decisions are not sensitive to rounding. The reported numbers in these cases do not depend on which rounding combination is used.

The subgroup discrepancies are sensitive to the method. A test that pools subgroup estimates from the study-level weights, which RevMan can do, would not necessarily give the same value as the Wald approximation used here. For this reason the subgroup results are reported as unreproduced and not as a defect.

One internal discrepancy does not depend on method. The paper reports the same two cardiac death estimates in two subgroup analyses: a follow-up split and an ACS-only versus stable split. The follow-up paragraph gives P interaction = 0.73, and the patient-type paragraph gives P interaction = 0.93 for the identical ratios 0.61 (0.03 to 14.43) and 0.53 (0.30 to 0.92). The Wald recomputation from those printed values gives 0.930, which matches the 0.93 value. The 0.73 in the follow-up paragraph is therefore inconsistent with the printed estimates, but the discrepancy is noted and not counted in the verdict.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the printed ratios is that the published values were rounded or computed from a different interval method. The log-scale midpoint check addresses this: the midpoint reproduces the printed ratio within rounding for all three outcomes. A second alternative is that the paper used a different subgroup test. The subgroup discrepancies remain after considering this, because the same printed estimates give 0.93 in one paragraph and 0.73 in another.

The arm sizes reconcile exactly with the printed totals, so there is no evidence that studies were omitted from the totals. The count of 11 studies is consistent with the risk of bias split, since 7 low, 2 high, and 2 with some concern sum to 11.

Two further alternative explanations were considered and ruled out for the checks reported here. The ratios were not taken from the supplementary forest plots, and the checks do not depend on which figure version is cited. The publication-bias P values from Egger's test (0.498) and Begg's test (0.272) are printed and were not re-derived, because the study-level inputs are not available.

## Limitations & Scope of Verdict

The verdict is limited to the arithmetic consistency of the printed abstract ratios, their intervals, and the Table 1 arm sizes. It does not establish that the pooled estimates are correct, because the per-study event counts and the Figure 2 forest plot were not read. Figure 2 is in the image set but was not rendered, and the supplemental content was not accessed.

The subgroup interaction P values are not counted in the verdict. Their non-reproduction and the internal inconsistency for cardiac death are disclosed above and should be read as open questions for the authors, not as established defects.

The primary outcome's p value sits at the 0.05 threshold within rounding, so its significance decision is sensitive to the precision of the printed bounds. The verdict therefore rests on the point estimates and not on a stable significance decision.
