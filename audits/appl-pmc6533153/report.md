# Audit Report: Adipose Tissue Distribution and Survival Among Women with Nonmetastatic Breast Cancer.

- Work ID: `appl-pmc6533153`
- Track: `applied-econ`
- DOI: `10.1002/oby.22458`
- PMCID: `PMC6533153`
- Journal: Obesity (Silver Spring)

## Target Work & Canonical Source Anchors

The target is an observational cohort report by Bradshaw and colleagues in Obesity (Silver Spring), published 2019-04-25 and deposited as an author manuscript (PMC6533153). The canonical source is the JATS XML `pmc_pmc6533153`, recorded with its hash in `source_snapshot.json`. The analytic sample is 3,235 women with stage II or III invasive breast cancer from two sites, Kaiser Permanente Northern California (KPNC) and Dana Farber Cancer Institute (DFCI), with computed tomography at L3 used to measure subcutaneous adipose tissue (SAT) and visceral adipose tissue (VAT). The Results text reports 708 deaths, while Table 2 reports 710 deaths. Precheck found four tables and one figure (Figure 1, Kaplan-Meier curves). The figure was not used in any check. No supplement, data deposit, trial registration, or code repository was found. All four tables are present as XML text, so every table value used below was read from that text and not from an image.

## Audited Claims & Verbatim Quotes

Claim 1 concerns the all-cause hazard ratio for a 1-SD (126.99 cm2) increase in SAT, printed in Table 2 as "Overall 710 22,302.41 1.13 (1.02, 1.26)". Claim 2 concerns the VAT hazard ratio per 78.18 cm2, printed in the same row as "1.02 (0.91, 1.14)". Claim 3 concerns the joint SAT and VAT increase, printed in Table 4 as "Both SAT (126.99 cm 2 ) and VAT (78.18 cm 2 ) increase 1.19 (1.05, 1.34)". Claim 4 concerns the Table 1 quartile counts, the stage and race rows, and the overall mean age, printed as "54.1 (11.8)". Claim 5 concerns the Methods description of Table 1, which states that the quartile groups are "defined by quartiles of subcutaneous and visceral fat among those who died." The verbatim source locators for each claim are recorded in `proof.json`.

## Deterministic Forensic Verification

Five checks were run. All five returned REPRODUCED_CLEAN.

- chk-1 (contingency, stage by SAT quartile): a 2 by 4 table with row totals 1,944 and 1,291 and column totals 854, 897, 790 and 694. The printed margins are consistent with the cells.
- chk-2 (contingency, race by SAT quartile): a 5 by 4 table including the "Other" row, with row totals 2,277, 230, 280, 412 and 36 and column totals matching chk-1. The printed race percentages are consistent with denominators that exclude the "Other" category. For example, 627 divided by 845 gives 74.2 percent (derived), which matches the printed value.
- chk-3 (log-scale CI midpoint, SAT HR): the printed values 1.13 (1.02, 1.26) give a derived log-scale midpoint of 1.1337 (derived). Across the rounding bounds of the three printed values, the midpoint ranges from 1.1286 to 1.1387 (derived), which contains the printed 1.13.
- chk-4 (log-scale CI midpoint, joint HR): the printed values 1.19 (1.05, 1.34) give a derived midpoint of 1.1862 (derived), with a rounding range of 1.1812 to 1.1912 (derived). This contains the printed 1.19.
- chk-5 (subgroup mean and pooled SD, age by SAT quartile): the four subgroup means, SDs and Ns are 52.20 (12.95, n 854), 54.42 (11.98, n 897), 54.72 (10.82, n 790) and 55.29 (10.86, n 694). The derived N is 3,235, matching the printed total. The derived weighted mean is 54.0938 (derived), with bounds 54.0888 to 54.0988 (derived), which contains the printed 54.1. The feasible pooled SD range is 11.7448 to 11.8527 (kernel output), which contains the printed 11.8.

Discrepancies observed but not counted toward the verdict. Each is a derived sum of printed Table 2 values. The person-year strata for ER/PR status sum to 5,560.63 plus 16,641.78, which is 22,202.41 (derived), while the overall row prints 22,302.41. The gap is 100.00 person-years (derived), and two-decimal rounding cannot account for it. The age strata sum to 12,054.07 plus 10,247.34, which is 22,301.41 (derived), a gap of 1.00 (derived). The muscle strata sum to 22,302.40 (derived), a gap of 0.01 (derived). The stage and HER2 strata sum exactly to 22,302.41 (derived). Death counts in every Table 2 split sum to 710 (derived), while the four Table 1 quartiles each print 177 deaths, which sum to 708 (derived), matching the Results text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three routes by which the printed numbers are tested. Checks chk-1 and chk-2 test the Table 1 margins. Checks chk-3 to chk-5 test the printed hazard ratios and the mean. The Table 2 person-year sums are shown separately because they were observed but not counted. No Cox model was refit.

For the ER/PR person-year gap, the positive-stratum value that would make the sum equal the overall total is 16,741.78 (derived: 22,302.41 minus 5,560.63). Alternatively, the negative stratum would need to be 5,660.63 (derived: 22,302.41 minus 16,641.78). These values size the gap only. The audit does not assert that either value was printed or intended. The gap is about 0.45 percent of the overall person-years (derived: 100.00 divided by 22,302.41). For the age split, the gap is 1.00 person-year (derived), about 0.004 percent of the total (derived).

For the hazard ratios, the printed rounding range is a sensitivity bound. The SAT midpoint can range from 1.1286 to 1.1387 (derived), which spans the printed 1.13 (rounded to two decimals). The joint midpoint can range from 1.1812 to 1.1912 (derived), which spans the printed 1.19. Both printed values are arithmetically compatible with their intervals under the stated rounding. The weighted-mean bound of plus or minus 0.005 (derived from the two-decimal subgroup means) sits inside the one-decimal rounding of the printed 54.1.

## Falsification Checks & Alternative Explanations

Alternative explanation one: missing ER or PR status was excluded from the ER/PR split only. Methods state that seven patients were excluded for missing ER or PR status before the 3,235 sample was formed, and Table 1 reports 856 "Both negative" plus 2,379 "Either positive" (derived sum 3,235). If exclusions were applied before the sample was defined, the ER/PR split of person-years would be expected to sum to the overall total. The published material does not describe a separate missing-ER category in Table 2, so this explanation is not consistent with the printed description, although it cannot be tested with published data alone.

Alternative explanation two: the person-year gaps reflect model-specific truncation under left truncation. The Methods describe left truncation in the Cox model. The stage and HER2 splits, which draw on the same follow-up definition, sum exactly, so truncation alone does not account for the ER/PR and age gaps from the printed material.

Alternative explanation three: the death counts of 708 and 710 reflect different analytic populations. Table 2 may include model-level cases with complete covariate data, while the Table 1 quartile deaths may reflect the decedent subset. The paper does not state this. A related observation is that the Methods describe Table 1 groups as formed "among those who died," yet the Total N row sums to 3,235, the full analytic sample. Both descriptions cannot be checked against each other from the printed material.

Falsification of the clean verdict is limited. The five checks test arithmetic compatibility of printed summaries. They do not test the Cox specification, the directed acyclic graph used for covariate selection, the proportional-hazards assumption, or the nonlinearity tests reported in Methods (p-nonlinearity 0.59 for SAT and 0.36 for VAT). These are quoted but not recomputed. The stage heterogeneity p-value for VAT (below 0.01, printed) is also quoted but not recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is scoped to five deterministic checks on the printed tables and the Methods text. It does not state that the study's associations are causal, that confounding was adequately controlled, or that the findings would replicate in other cohorts. The person-year and death-count discrepancies above are reported in full but were not coded as defect checks, because no kernel mode in the current check catalogue reconciles additive person-year subtotals or death counts across tables. A reader should weigh them alongside the clean checks. Raw data are not available: the paper states that data are available on request, and no supplement was found. Individual HR p-values are not printed in Table 2, so no p-value decision check was run. Figure 1 was not digitized and was not used in any check. No model was refit, and no value outside the printed text was introduced into any computation.
