# Audit Report: Integrative proteogenomic analysis identifies COL6A3-derived endotrophin as a mediator of the effect of obesity on coronary artery disease.

- Work ID: `nutr-pmc11821532`
- Track: `nutrition-epi`
- DOI: `10.1038/s41588-024-02052-7`
- PMCID: `PMC11821532`
- Journal: Nature genetics (2025)

## Target Work & Canonical Source Anchors

The target is a proteogenomic Mendelian randomization (MR) article that proposes COL6A3-derived endotrophin as a mediator of the association between body mass index (BMI) and coronary artery disease (CAD). The canonical source is the PMC JATS XML record `pmc_pmc11821532` (`jats_xml`, SHA-256 `44761cf37f1b88696ecc8aba971935c713ca0c1c3ed001f7f8e7fa1587b92639`, retrieved 2026-12-11), cached locally as the full text from which every quote in this bundle was extracted with `desk.py quote`.

The article's numeric content is reported in the text as odds ratios (OR) or hazard ratios with 95% confidence intervals and two-sided P values. The main inputs named in the text are a BMI genome-wide association study (n = 681,275, UK Biobank and GIANT), a deCODE plasma protein quantitative trait locus (pQTL) study (n = 35,559), and CAD outcome data. The article also refers to Supplementary Tables 12, 13, 17 and 20, a Source Data file, and multiple extended data figures. None of these supplementary or source files were present in the cache, and no figure image was read for any value in this report.

Because the summary statistics needed for a full re-analysis of MR are not in the cached text, this audit does not re-run any MR analysis. It checks whether the printed estimates, intervals and P values are mutually consistent.

## Audited Claims & Verbatim Quotes

Three printed CAD estimates were checked. The first is the BMI-to-CAD association: "Given that BMI increased the risk of cardiometabolic diseases ( β BMI-to-cardiometabolic > 0; OR for CAD = 1.47, 95% CI: 1.38-1.57, P = 4.2 × 10 -31 ; OR for ischemic stroke = 1.21, 95% CI: 1.14-1.28, P = 7.6 × 10 -11". The second is the C-terminal COL6A3 pQTL-to-CAD estimate in the UK Biobank: "that a standard deviation increase in C-terminal COL6A3 levels strongly increased the odds of CAD (OR = 1.30, 95% CI: 1.17-1.45, P = 2.4 × 10 -6 )". The third is the sex-stratified estimate in males: "MR, a standard deviation increase in plasma C-terminal COL6A3 levels increased CAD risk in males (OR = 1.63, 95% CI: 1.34-1.98, P = 1.26 × 10 -6 )".

The method sentence used for every P value is: "The P values were obtained using the random-effects IVW method (two-sided test)." This sentence is taken from a figure legend and is the only statement of the P value procedure that was matched to the estimates above.

A fourth passage gives a different P value for an OR and CI that appear to be the same estimate. The first passage reads "COL6A3 was associated with the highest odds of the outcome per one standard deviation increase in protein levels (odds ratio (OR) = 1.47, 95% confidence interval (CI): 1.26-1.70, P = 4.46 × 10 -7 )". The later domain-aware passage reads "(OR = 1.47 per standard deviation increase in the protein level, 95% CI: 1.26-1.70, P = 4.5 × 10 -8 )". The two passages share the OR and CI but give P values that differ by about a factor of ten. This is treated in the falsification section.

## Deterministic Forensic Verification

For each printed OR with its 95% CI, the standard error on the log scale was taken as (ln upper minus ln lower) divided by (2 times 1.96). The z statistic is ln(OR) divided by that standard error, and the two-sided P value is 2 times the upper tail of the standard normal at |z|. Rounding bounds were computed by perturbing each printed OR and CI endpoint by half a unit in its last printed decimal, over all combinations, and taking the minimum and maximum recomputed P values.

Three checks were recorded in `proof.json` using the `nhst` kernel with test_type `z`, two-sided, with the derived z as the stat. The first check (chk-1, BMI to CAD) gives z = 11.707914 (derived). The point-estimate Wald P value is 1.16e-31 (derived). Across the rounding bounds the Wald P ranges from 1.10e-35 to 2.98e-28, and the printed P of 4.2e-31 lies inside that range. The second check (chk-2, UK Biobank) gives z = 4.793386 and a point-estimate P of 1.64e-6 (derived). The rounding range is 4.54e-7 to 5.14e-6, and the printed P of 2.4e-6 lies inside. The third check (chk-3, males) gives z = 4.905482 and a point-estimate P of 9.32e-7 (derived). The rounding range is 5.26e-7 to 1.61e-6, and the printed P of 1.26e-6 lies inside. All three checks are recorded as REPRODUCED_CLEAN.

The point-estimate P values differ from the printed values by factors between about 1.35 and 3.6. The printed values are therefore consistent with the printed CIs only within the rounding bounds of the CI endpoints, and the agreement is not exact. The `nhst` kernel also adds an absolute tolerance of 1e-9 to its P comparison and flags drift only above 0.005, so the kernel verdict is a weaker test than the rounding-range comparison described here, and the rounding-range result is the basis for the statement above.

Several other printed OR, CI and P triples were also checked by hand using the same procedure, and each printed P falls inside its rounding range: BMI to ischemic stroke, BMI to cardioembolic stroke, BMI to type 2 diabetes, the Fenland, ARIC and EPIC CAD estimates, and the female and N-terminal aptamer estimates. These were not recorded as separate checks.

The printed P value of 4.46 × 10 -7 for the C-terminal COL6A3 estimate (OR 1.47, CI 1.26 to 1.70) is consistent with its CI, with a point-estimate Wald P of 4.60e-7 and a rounding range of 1.92e-7 to 1.04e-6 (derived). The printed P of 4.5 × 10 -8 in the later passage lies outside that range.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual relevant to the verdict is the P value that the printed OR and CI would imply if the later passage's P of 4.5 × 10 -8 were the correct value for that estimate. Under the Wald procedure above, that P would correspond to a z statistic of about 5.47 and a standard error of about 0.0704 on the log scale, which is narrower than the 0.0764 implied by the printed CI. Holding the printed CI fixed, the printed P of 4.5 × 10 -8 is therefore not reachable within the rounding bounds. This is the basis for not counting the discrepancy as consistent with the printed interval.

A second sensitivity check concerns how much the rounding of the CI endpoints affects the BMI-to-CAD result. Because the CI is narrow (1.38 to 1.57), a half-unit rounding change in the printed endpoints moves the implied P value across roughly seven orders of magnitude in the bound range. The printed P of 4.2 × 10 -31 is inside that range, but the range itself is wide, so this check does not pin the P value tightly.

The sensitivity to choice of estimate is also limited. The three checked CAD estimates have z values of 11.71, 4.79 and 4.91. Each is consistent with its printed P value within rounding, so no estimate in the checked set changes the sign or significance decision. The article's analysis was not re-run, so the sensitivity of the causal conclusion to instrument choice, pleiotropy adjustment or cohort selection could not be assessed.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed CIs come from a different estimator than the printed P values, for example a fixed-effect CI paired with a random-effects P value. The article states that random-effects IVW was used for P values. If the CIs and P values came from different estimators, the Wald agreement would not be expected to hold, and the three checked estimates do agree within rounding. This alternative is therefore not supported for the checked estimates, though the estimator for the printed CIs is not stated separately in the cached text.

The second alternative is a typographical exponent error in the later passage, where 4.5 × 10 -8 would be a transcription of 4.5 × 10 -7. This would be a single-digit transcription difference and does not change any sign or significance decision. It is the most likely benign explanation for the mismatch described above, and it is not counted as a finding.

The third alternative is that the later passage reflects a domain-aware MR analysis with a different standard error. The same OR and CI are printed for that passage, so the standard error implied by the printed CI does not change, and this alternative would require the printed CI to be misreported. Under that reading the P value would still have to be consistent with the printed CI. The mismatch therefore remains a discrepancy rather than a confirmed defect.

The fourth alternative is that the rounding bounds are too wide to detect a real discrepancy. The bounds are reported above, and the discrepancy at the later passage lies outside them, so the rounding explanation does not account for it. The estimates that are consistent with the printed P values within bounds remain consistent under this alternative.

Items that could not be recomputed from the cached text were not checked. These include the MR-Egger and weighted-median analyses, colocalization posterior probabilities, the Kaplan-Meier and Cox analyses (HR 1.40 and related values), the EPIC-Norfolk observational analysis, the sex-stratified step 1 and step 2 estimates beyond the one male estimate used, the phenome-wide association results and the Supplementary Table contents.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is limited to the internal consistency of three printed OR, CI and P triples in the article text, with each printed P value falling inside its printed-rounding range. It does not test the causal claim, the instrument selection, the pQTL and GWAS data, the colocalization results, the sex-specific or mediation analyses, or the clinical implications.

The three recorded checks use the `nhst` kernel with a derived z statistic, so the kernel's own comparison is weaker than the rounding-range comparison in this report. The point-estimate P values differ from printed values by factors up to about 3.6, which is why the agreement is described as within rounding and not exact.

The later-passage P value of 4.5 × 10 -8 for the C-terminal COL6A3 estimate (OR 1.47, CI 1.26 to 1.70) differs from the earlier passage value of 4.46 × 10 -7 for the same estimate by about tenfold and lies outside the rounding range implied by the printed CI. It is recorded as an unresolved discrepancy for reviewer attention and is not counted as a finding, because a single-exponent transcription error is a plausible benign explanation. The Supplementary Tables, Source Data and figure images were not used, so the discrepancy could not be checked against the primary output.
