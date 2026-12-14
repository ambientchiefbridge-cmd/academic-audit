# Audit Report: Discovery and Broad Relevance May Be Insignificant Components of Course-Based Undergraduate Research Experiences (CUREs) for Non-Biology Majors

- Work ID: `educ-pmc5976029`
- Track: `education-policy`
- DOI: `10.1128/jmbe.v19i2.1515`
- PMCID: `PMC5976029`
- Journal: Journal of microbiology & biology education

## Target Work & Canonical Source Anchors

The target article reports a backward elimination experiment with three laboratory treatments in an introductory biology course for non-biology majors at the University of Minnesota in fall 2016. The three treatments are a course-based undergraduate research experience (CURE), a discovery-based inquiry lab, and an inquiry lab. The text reports 412 enrolled students (printed) and 302 post-course surveys (printed). Table 1 lists the three treatment groups as N = 115 (CURE), N = 115 (discovery-based inquiry) and N = 182 (inquiry), which sum to 412 (derived). Table 3 reports science self-efficacy group sizes of 84, 71 and 140 (printed), while the text reports N = 289 completed the survey (printed). Table 4 lists 24, 26 and 48 statements and 21, 19 and 38 survey responses by treatment (printed).

The canonical source is the PMC JATS XML record for PMC5976029, retrieved from the NCBI eutils efetch endpoint. The SHA-256 digest recorded in the source snapshot is 14500bcdafcc7fe1f8191d3ff72b64fe5679b9ebd9c8961921ee8a0370bd71c3. The article contains four tables and three figures. Figure content was not used for any recomputation, and no value in this report was read off a figure image. The precheck listed two supplemental files; they were not retrieved or examined.

Each value in this report is labelled as printed (stated in the article), derived (computed by this audit from printed values), or not used. The audit computed derived values with scipy and Python decimal arithmetic.

## Audited Claims & Verbatim Quotes

The Results section reports four mixed-model F tests on the three treatment groups. The first is the test of laboratory grade, with F(2, 14.7) = 2.155 and printed p = 0.151. The second is the gender effect on laboratory grade, with F(1, 402.9) = 4.950 and printed p = 0.027. The third is the test of science self-efficacy, with F(2, 13.2) = 0.008 and printed p = 0.992. The fourth is the test of project ownership, with F(2, 15.2) = 0.023 and printed p = 0.977. The verbatim source locators for these four statements are recorded in the proof bundle and were produced with `desk.py quote`.

The fifth audited claim is the statement count in Table 4. The text states that 98 statements were coded from 78 responses, and Table 4 gives per-treatment statement totals of 24, 26 and 48. The methods section describes the mixed models as fitting the laboratory section as a random effect, and it describes the dependent variables as continuous for Likert items. The methods do not describe the denominator-changing item omission rule in enough detail to reconstruct item-level sample sizes.

## Deterministic Forensic Verification

Four F-test checks were recomputed with the F survival function, using the printed numerator and denominator degrees of freedom. The derived p-values are 0.15110 for laboratory grade, 0.02664 for gender, 0.99204 for science self-efficacy and 0.97730 for project ownership. Each derived value matches its printed p at three decimals. The largest absolute difference is 0.00030, for project ownership, which is inside the half-unit of 0.0005 at three decimals. All four checks reproduce with the printed F, degrees of freedom and p taken together.

The Table 4 check used the printed per-treatment statement totals as the subgroup denominators. Those totals are 24, 26 and 48, and they sum to 98, which equals the statement total in the text (printed). The printed percentages in Table 4 reproduce as integer counts over those totals at one decimal place. For the CURE group, the derived counts are 6, 4, 7 and 7 for the four non-zero themes, summing to 24. For the discovery-based inquiry group, the derived counts are 8, 6, 5 and 7, summing to 26. For the inquiry group, the derived counts are 17, 5, 5, 7, 11 and 3, summing to 48. The value 6.3 percent for the inquiry group's guidance theme corresponds to 3 of 48, which is exactly 6.25 percent, and it rounds to 6.3 under round-half-up. This tie was noted and does not change the denominator reconciliation.

As an additional computation not counted as a substantive check, all 33 item means in Table 3 (11 items by 3 groups, two decimals) were tested for arithmetic achievability on a 1 to 4 integer scale using the group sizes 84, 71 and 140 as denominators. All 33 means are achievable at those sizes (derived). Because a two-decimal GRIM pass carries limited information at these sample sizes, this result is reported for completeness only.

Table 1 percentages were also tested against the printed column sizes. The CURE column (N = 115) reproduces exactly. The discovery-based inquiry column (N = 115) and the inquiry column (N = 182) each contain cells that do not reproduce exactly, as described in the falsification section. No denominator within 40 of the printed N reproduces all 15 printed percentages in either of those two columns (derived). Table 1 was therefore not used as a substantive clean check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the two derivation paths used for the substantive checks. The first path takes the printed F statistic and its two degrees of freedom, recomputes p, and compares the result with the printed p at three decimals. The second path takes the printed Table 4 subgroup totals, derives integer counts from the printed percentages, and compares the sums with the printed totals.

For the gender test, the printed p of 0.027 corresponds to a rounding interval from 0.0265 to 0.0275 (derived). Holding the degrees of freedom at 1 and 402.9, the F values that produce p inside that interval run from 4.8947 to 4.9595 (derived). The printed F of 4.950 lies inside that range. Under the kernel tolerance for three-decimal p-values, a row would be flagged only when the derived and printed values differ by more than 2 times the half-unit, that is, by more than 0.001. The derived gender p differs from the printed value by 0.00036, so it would not be flagged under that tolerance.

For the Table 4 denominator check, the counterfactual that would reduce the subgroup totals by one statement in any treatment would make the sum differ from 98 by one. The printed totals sum exactly to 98, so no adjustment is needed for the printed values to reconcile. No alternative denominator was required to reproduce the Table 4 percentages.

## Falsification Checks & Alternative Explanations

The self-efficacy sample sizes in Table 3 sum to 295 (84 + 71 + 140), while the text reports N = 289 completed the survey. The difference is 6. The text also states that seven outliers were excluded in a re-run and that the results were the same, so the outliers were included in the reported analysis. Seven is the difference between 302 surveys and 295 table entries. Item-level omission is permitted by the survey design (printed in the methods), so the item-level denominators may differ from the group sizes. This discrepancy was noted but not counted as a finding, because the paper's stated item-omission rule and the outlier handling offer benign alternative denominators.

Several Table 1 cells do not reproduce exactly as whole-number counts over the printed column sizes. In the discovery-based inquiry column, the cells 14.0 (international), 6.9 (other STEM) and 93.1 (non-STEM) are not reproduced at N = 115. The nearest achievable values are 13.91, 6.96 and 93.04, which miss their rounding intervals by 0.04, 0.01 and 0.01 percentage points respectively (derived). In the inquiry column, the cells 18.2 (fourth year) and 2.3 (African American) are not reproduced at N = 182. The nearest achievable values are 18.13 and 2.20, which miss their rounding intervals by 0.02 and 0.05 percentage points (derived). Each miss is smaller than 0.2 percentage points, so none is counted as a finding under the rounding rule.

The Results section states that the qualitative analysis covered 78 student responses, and the same section states that six responses were excluded. The text does not say whether the 78 figure is before or after the six exclusions. Table 4 uses 78 as the response total (21 + 19 + 38 = 78, derived). The ambiguity was noted and not counted.

Several reported statements have no printed test statistic and could not be recomputed. These include the Table 3 caption that all p values exceed 0.15, the Figure 2 caption that post hoc p values exceed 0.15, and the text's ANOVA p = 0.155 for prior academic preparation. They are outside the substantive checks.

Alternative explanations were considered for the four F-test checks. The fractional denominator degrees of freedom are consistent with a Satterthwaite or Kenward-Roger style approximation, which the article does not name. The recomputation used the printed degrees of freedom without modification. A different degrees-of-freedom method would change the printed p, and the printed triple reproduces, so the printed values are mutually consistent. The recomputation does not establish which method the authors used.

## Limitations & Scope of Verdict

The verdict covers five checks: four F-test p-value recomputations and one denominator reconciliation for Table 4. It does not cover the mixed-model estimation itself, which was not re-run because the raw student data are not published. The verdict also does not cover the qualitative coding, the figures, or the two supplemental files listed in the precheck, which were not retrieved. The verdict is a statement that the printed statistics in the examined text and tables are internally consistent under the checks listed, and it is not a statement about the correctness of the analysis or the conclusions.

The verdict reports the absence of arithmetic inconsistency in the checked values. It does not assess the adequacy of the experimental design, the choice of covariates, or the interpretation of nonsignificant results as evidence of equivalence. The discrepancies listed under falsification are reported as observed, with derived values, and none is counted as a finding under the rounding and alternative-denominator rules in the audit contract.
