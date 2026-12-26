# Audit Report: Effects of a polyphenol-rich extract blend, probiotics, and hydrolyzed fiber on quality of life and gut health markers in patients with irritable bowel syndrome-A randomized, double-blind, placebo-controlled trial.

- Work ID: `clin-pmc12277158`
- Track: `clinical-trials`
- DOI: `10.3389/fnut.2025.1603011`
- PMCID: `PMC12277158`
- Journal: Frontiers in nutrition

## Target Work & Canonical Source Anchors

- Design: randomized, double-blind, placebo-controlled trial at one centre in Poland, 2-month intervention (Methods 2.1). Three arms: Group I (n = 14, placebo capsules and maltodextrin sachet), Group II (n = 14, one placebo capsule plus a probiotic formulation and partially hydrolyzed guar gum), Group III (n = 19, probiotic formulation, partially hydrolyzed guar gum and a polyphenol-rich extract blend). Group sizes and the total of 47 are printed in Methods 2.1, Results 3.1 and Table 1.
- Canonical sources: the PMC JATS XML (`pmc_pmc12277158`) and the ClinicalTrials.gov record NCT05990764 (`ctgov_nct05990764`), with the SHA-256 anchors listed above. Only the JATS XML was used for the checks in this bundle.
- Not retrieved: Supplementary Tables S1 to S4 and the source data behind Figures 2 to 5. The IBS-QoL medians, serum cytokine and stool SCFA results, and their p-values are reported in the text and figures only, so none of them was tested here.
- Printed in the source: the group sizes, the Table 1 counts and percentages, the Table 1 mean (SD) and min-max for age, and the four p-values in the p-value column. Derived by the audit: row totals, percentages recomputed from counts, GRIM and GRIMMER feasibility, and every exact or alternative p-value. Values read from a figure image: none.

## Audited Claims & Verbatim Quotes

The only numeric table in the main text is Table 1 (baseline characteristics). Three printed rows are quoted as they appear in the source:

- "Patients, n 14 14 19 0.5875"
- "Mixed (IBS-M) 6 (42.9) 1 (7.1) 1 (5.3) 0.0740"
- "Age, mean (SD, min-max) 35.29 (10.96, 22–55) 37.29 (10.29, 22–56) 40.26 (9.54, 25–56) 0.2752"

The text states that the groups "did not differ significantly in age, gender distribution or subtype of IBS" (Results 3.1). The Results 3.2 and Abstract claims about dysphoria (median differences of −5, −3 and −1 with p = 0.0021, 0.0155 and 0.0338) are stated in the text and Figure 2B; the Supplementary Table S1 values behind them were not retrieved, so those claims are listed as untested in the examination inventory. The Methods 2.3 statement that 45 participants completed the IBS-QoL questionnaire (14, 14 and 17) is consistent with the 47 randomized participants, with two fewer in Group III; no attrition table is printed to test it further.

## Deterministic Forensic Verification

Four checks were sealed. Each is listed with the values it tested.

- chk-1, contingency (IBS subtype block, 9 cells). Counts are rows = subtype (Mixed, Diarrhea, Constipation) and columns = Group I, II, III. Printed column totals 14, 14 and 19 are the printed "Patients, n" values. Derived: the subtype counts in each group sum to the group size (Group I 6+3+5 = 14, Group II 1+7+6 = 14, Group III 1+8+10 = 19), and the three column totals sum to 47. All nine printed column percentages equal count divided by group size, rounded to one decimal: 42.9, 7.1, 5.3, 21.4, 50.0, 42.1, 35.7, 42.9 and 52.6. Nine of nine reproduce. No p-value was passed to this check, because the kernel computes Fisher exact p only for 2x2 tables (see below).
- chk-2, chk-3 and chk-4, GRIMMER on the Age row. Inputs: n = 14, mean 35.29, SD 10.96, range 22 to 55 (Group I); n = 14, mean 37.29, SD 10.29, range 22 to 56 (Group II); n = 19, mean 40.26, SD 9.54, range 25 to 56 (Group III). The check assumes whole-year ages, a sample SD (divisor n − 1) and the printed minimum and maximum as the bounds of the data. Under those assumptions each printed mean and SD is attainable for its n. Derived: 35.29 × 14 = 494.06, and 494/14 = 35.286, which rounds to 35.29; the same calculation gives 522/14 = 37.286 for Group II and 765/19 = 40.263 for Group III.

Rows run and not sealed:

- Sex counts (Women 12, 10, 18; Men 2, 4, 1). The column sums reproduce the group sizes (12 + 2 = 14, 10 + 4 = 14, 18 + 1 = 19). No percentages are printed for this block, so the rows are count-only sums and are not counted as substantive checks.
- Sex p = 0.2204 (footnote: Fisher exact test). Exact enumeration of all tables with the same margins gives a two-sided Fisher p of 0.2257 (derived; difference 0.0053 from the printed value, well outside the half-unit rounding of 0.00005). A mid-p gives 0.1982, Pearson chi-squared without correction gives 0.1772, and the likelihood-ratio form gives 0.1746. None of these reproduces 0.2204. The kernel's contingency check computes Fisher p only for 2x2 tables, so it cannot test this row, and the row is listed as unsealed with both values.
- IBS subtype p = 0.0740 (footnote: Fisher exact test). Exact enumeration of the 3x3 table gives 0.0750 (derived, 0.074998; difference 0.0010 from the printed value). A mid-p gives 0.0735, Pearson gives 0.0408 and the likelihood-ratio form gives 0.0541. None reproduces 0.0740, and the kernel cannot compute the r x c Fisher p, so the row is listed as unsealed. At alpha 0.05 the decision (not significant) is the same for every form.
- Age p = 0.2752 (footnote: chi-squared test). The Methods state that the Kruskal-Wallis test was used for non-normal variables and that non-normal variables are reported as median and range, while the Age row prints mean (SD). A one-way ANOVA recomputed from the printed means, SDs and group sizes gives F(2, 44) = 0.992 and p = 0.379 (derived). Neither matches 0.2752. Because the test is not stated consistently, the printed p is not deterministic and is listed as unsealed.
- Patients p = 0.5875. No test is named for the group sizes row, and no p can be derived from the printed sizes, so this value is listed as untested.
- Percentages with the sign printed (Constipation, Group I, "5 (35.7%)"). The trailing percent sign is a formatting difference only; the value 35.7 reproduces.
- Sibling-variable check for the conservation rule: no weighted, adjusted or overall mean for any Table 1 variable is printed, so no subgroup weighted-mean conservation check applies.

Counts for this bundle: 4 checks were sealed (1 contingency, 3 GRIMMER); 9 contingency cells, 3 GRIMMER rows, and 4 printed p-values were examined; 2 Fisher p-values were recomputed and found not to reproduce but could not be sealed, 1 chi-squared-footnoted p and 1 unnamed p were listed as unsealed, and 1 sex count block was not counted as substantive.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks do not depend on any value that was not printed, so no counterfactual value is needed for them. For the two Fisher p-values, the rounding bounds of the printed numbers were computed. A printed p of 0.0740 means the true value lies in [0.07395, 0.07405); the recomputed exact value of 0.07500 lies 0.00095 above that interval. A printed p of 0.2204 means the true value lies in [0.22035, 0.22045); the recomputed exact value of 0.22574 lies 0.00529 above that interval. Neither interval contains the recomputed value, so no rounding explanation is available.

For the nine percentages in chk-1, the exact values are 42.857, 7.143, 5.263, 21.429, 50.000, 42.105, 35.714, 42.857 and 52.632. Each lies inside the rounding interval of its printed value (for example 42.9 covers [42.85, 42.95), which contains 42.857), so the percentages are not sensitive to rounding. The GRIMMER rows have the same property: the nearest attainable means, 35.286, 37.286 and 40.263, round to the printed values.

## Falsification Checks & Alternative Explanations

- Denominator for the subtype percentages. The percentages were recomputed against the printed group sizes, which is the denominator the table's own header and totals use. The percentages also reproduce on that denominator with no adjustment, so no alternative denominator is needed.
- Sample versus population SD in the GRIMMER rows. The sealed checks use the sample SD (divisor n − 1), which the paper does not state. The GRIMMER results are reported under that assumption only.
- Fisher variants for the two unsealed p-values. The printed values match neither the exact Fisher p, the mid-p, the uncorrected Pearson p nor the likelihood-ratio p. A simulated Fisher p would differ from the exact value by sampling error, which is one reason these rows are not treated as deterministic findings.
- Age p. The footnote names a chi-squared test and the Methods name a Kruskal-Wallis test. Neither the chi-squared nor the ANOVA value recomputed here matches 0.2752, so no alternative test in the paper explains the printed value.
- Text against table. The statement that the groups did not differ significantly in age, sex or subtype is consistent with both the printed p-values (0.2752, 0.2204, 0.0740) and the recomputed values (0.379, 0.2257, 0.0750), since all are above 0.05. The conclusion is unchanged under either set.
- Registry comparison. The ClinicalTrials.gov record was cached, but no registry check was sealed for this bundle, so no statement about registered outcomes is made here.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the four sealed checks only: one contingency check on the IBS subtype block and three GRIMMER checks on the Age row. It does not cover the IBS-QoL, serum cytokine, stool SCFA and zonulin results, which are reported in the text and figures and whose supplementary tables were not retrieved. It does not endorse the study's conclusions about efficacy, which depend on outcomes not tested here.

Two printed Fisher exact p-values (sex 0.2204, IBS subtype 0.0740) and the age p-value (0.2752, footnote chi-squared) were recomputed and do not reproduce, but they are not sealed because the kernel cannot compute an r x c Fisher exact p and the age test is not stated consistently. They are listed as unsealed, with the values, in the examination inventory. The unnamed Patients p-value (0.5875) is listed as untested.

Precheck found no retraction, expression of concern, or prior public scrutiny flag for the cited references (retracted_refs = 0; no PRIOR_SCRUTINY_NOTICE was raised). The bundle makes no claim about the authors' intent or any other matter outside the numbers quoted above.
