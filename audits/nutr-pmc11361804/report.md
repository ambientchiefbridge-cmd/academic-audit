# Audit Report: How do SGLT2 inhibitors protect the kidney? A mediation analysis of the EMPA-REG OUTCOME trial.

- Work ID: `nutr-pmc11361804`
- Track: `nutrition-epi`
- DOI: `10.1093/ndt/gfae032`
- PMCID: `PMC11361804`
- Journal: Nephrology, dialysis, transplantation : official publication of the European Dialysis and Transplant Association - European Renal Association

## Target Work & Canonical Source Anchors

- `pmc_pmc11361804` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11361804&retmode=xml` (SHA-256: `c78f888dda2333dda94b8020341eb8932ffffc69591b9e7ae19a188de8324eff`)
- `ctgov_nct01131676` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01131676` (SHA-256: `84ba6099450bd86f9e83898be18ad9d09222c9173e7bb85c780547915fb3b449`)

The target is a post hoc mediation analysis of the EMPA-REG OUTCOME trial, published in Nephrology, Dialysis, Transplantation on 2024-02-06 (received 2023-08-23). The paper tests which measured variables (glycemia, blood pressure, lipids, kidney function, body size, hematopoiesis and uric acid) lie on the path from empagliflozin to the composite kidney outcome. The trial itself is listed as NCT01131676. The methods section gives 7020 randomized patients with type 2 diabetes. The results section gives 6968 eligible patients, with 100 events among 4645 pooled empagliflozin patients (2.2%) and 86 events among 2323 placebo patients (3.7%). In the landmark analysis, 6832 of the 6968 patients (98%) were at risk at Week 12.

The precheck output listed one prior-scrutiny notice, a JATS related-article link of type correction-forward to PMC12123306. The linked notice was not retrieved and is recorded in `proof.json` as unread. The paper has one table (Table 1) and three figures. The figures were not parsed, so no value was read off a figure image.

## Audited Claims & Verbatim Quotes

The population sentence reads: "Of 7020 EMPA-REG OUTCOME participants, 6968 were eligible for inclusion in this analysis; 100/4645 (2.2%) participants in the pooled empagliflozin group and 86/2323 (3.7%) in the placebo group experienced an event of the composite kidney outcome." The landmark denominator is stated as "6832/6968 patients (98% of the study population)".

The headline mediation claim in the abstract and results is that hematocrit mediated 99.5% of the treatment effect, with the unadjusted HR 0.56 (0.42, 0.74) and the adjusted HR 1.00 (0.74, 1.35). Table 1 prints a hazard ratio with a 95% CI for 17 potential mediators under two analyses, a time-dependent updated mean and a landmark Week 12 current change, giving 34 rows. The table footnote reads: "Based on a Cox regression analysis of pooled treatment groups including the baseline value of the potential mediator as a covariate and a factor for treatment."

## Deterministic Forensic Verification

Twenty-eight checks were sealed. Twenty-four are log-ratio midpoint checks on Table 1 rows whose CI width is above 0.05 on the printed hazard-ratio scale. Each check tests whether the printed ratio equals the geometric mean of the printed bounds, within a half unit of the third decimal. All 24 pass. Three contingency checks reproduce the printed percentages 2.2% (100 of 4645), 3.7% (86 of 2323) and 98% (6832 of 6968). One denominator check finds that the two arm denominators, 4645 and 2323, sum exactly to the analysed population of 6968. All 28 checks pass, so the verdict is REPRODUCED_CLEAN with 28 substantive checks.

Of the 34 Table 1 rows, 24 were sealed. The other 10 rows have CI width of 0.05 or less: FPG (both analyses), SBP (both), LDL (both), triglycerides (both), heart rate in the time-dependent analysis (width 0.050), and DBP in the landmark analysis (width 0.044). Their midpoint tests are containment-only, so they were not counted. I also checked the midpoint feasibility of all 34 rows in a separate calculation using the printed rounding bounds. Every row is feasible, including the 10 not counted.

Printed values are the hazard ratios, CI bounds, counts, denominators and percentages. Derived values are the non-event counts 4545, 2237 and 136, obtained as denominator minus events, and the log-scale midpoints. No value was read off a figure image.

Several discrepancies were seen and not counted. Each is listed in the inventory with its reason. First, the p-values printed for FPG (p = .0314) and triglycerides (p = .0181) in the landmark column cannot be recomputed because the table prints no standard error. Under the rounding bounds of the printed HR and CI, the implied p-value range is 0.027 to 0.169 for FPG and 0.0001 to 0.141 for triglycerides, so both printed values fall inside. Second, the analysed population is 6968 out of 7020 randomized, a difference of 52. The text gives no reason for the 52, so no exclusion rule can be tested from the text. Third, the printed significance statements in the results text agree with the printed CIs: the time-dependent significant rows are SBP, logUACR, uric acid, HDL, FFA, hematocrit, hemoglobin and albumin, and the landmark-only rows include HbA1c, FPG, DBP and triglycerides. Bold typeface was not tested because the bold formatting was not checked in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mediated share in the univariable analysis can be written as one minus the log of the adjusted HR divided by the log of the unadjusted HR. Using the printed HRs 1.00 (adjusted) and 0.56 (unadjusted), and the rounding bounds of the two-decimal printed values, the derived share lies between 99.1% and 100.9%. The printed 99.5% is inside that range. So the printed share is consistent with the printed HRs under rounding. This is a derived range, not a recomputation of the figure's adjusted HR, which was not available in the text.

The other printed shares (hemoglobin 79.4%, uric acid 33.2%, urine albumin-to-creatinine ratio 31.0%) require adjusted HRs shown only in the figures. They were not recomputed and are marked inconclusive in the inventory.

For the midpoint checks, the sensitivity to rounding is small. Each printed ratio is compared with a range of geometric midpoints obtained from the lowest and highest admissible bounds. The narrowest sealed intervals are 0.052 wide (DBP and HDL in the time-dependent analysis) and 0.054 wide (HDL in the landmark analysis). Each of these rows is feasible under the rounding bounds, and no sealed row was found outside its admissible range.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a midpoint mismatch would be an asymmetric interval, for example a profile-likelihood interval, which is not log-symmetric. The paper does not state the interval method beyond a Cox regression analysis, so the midpoint checks assume the usual log-symmetric Wald interval. If the intervals were asymmetric, some rows would be expected to miss the midpoint. None do, which supports the Wald reading.

The second alternative is a different denominator for the percentages. The printed percentages reproduce from the printed denominators under the stated counts, so an alternative denominator would have to match both percentages at once. The 2.2% and 3.7% printed values both reproduce from the arm denominators in the text, so no alternative denominator is needed.

The third alternative is that the 52 patients outside the analysed population were excluded for a reason the paper does not state. This is not tested, and it is recorded as inconclusive. It does not change any sealed check, since the denominator check uses only the printed analysed population.

Whole-row duplication was checked across Table 1. I compared the 17 mediator rows of Table 1 by eye for whole-row repetition and found none, so no table copy-paste pattern was seen. No subgroup or weighted-mean conservation applies, because the table reports hazard ratios rather than means.

## Limitations & Scope of Verdict

The verdict covers the Table 1 hazard ratios with their printed CIs, the three printed percentages, and the arm denominators. It is limited to what the JATS text and table contain. The three figures were not parsed, so the adjusted HRs behind the figure-based mediation percentages were not checked. The EMPA-REG appendix PDF was not retrieved. The linked correction notice (PMC12123306) was not read, so its content is not part of this audit.

Ten of the 34 Table 1 rows could not be tested by midpoint, because their CI widths are 0.05 or less. Those rows were tested for feasibility only. The p-values for two landmark rows could not be recomputed from the text. The 52-patient difference between randomization and analysis could not be explained from the text. These limits are stated in the inventory with reasons.

The verdict does not assess the causal claim of the paper. It describes only whether the printed numbers agree with each other under their printed rounding.
