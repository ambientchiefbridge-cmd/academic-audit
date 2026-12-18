# Audit Report: Nurse resilience, burnout, pandemic stress, and post-traumatic stress: A secondary analysis of a longitudinal cohort

- Work ID: `psyc-pmc12380280`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0328976`
- PMCID: `PMC12380280`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12380280` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12380280&retmode=xml` (SHA-256: `85d3ce217e4db969f673bcb4c120d8d7cc83e69472398259f1fa934d0d9a0fde`)
- `ctgov_nct04370821` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04370821` (SHA-256: `2d1afaa272d81b672ae52f346142989c737ff1d38aebeb3eb35bd7fa272ad22f`)

The target is a secondary analysis of the CHAMPS longitudinal survey of US hospital nurses who cared for COVID-19 patients. The text reports 811 eligible registered nurses at T1, of whom 71 did not answer the study variables, leaving 740 in the analysis. The N values in the Table 2 headers are 220 at T2, 90 at T3 and 32 at T4. The 32 participants who answered all four surveys form the sample for the repeated-measures ANOVA in Table 4. The ClinicalTrials.gov record was not used for any value in this audit.

## Audited Claims & Verbatim Quotes

The Table 4 locator used for the three F tests is `pone.0328976.t004`, quoted through `desk.py quote`: "Burnout Total 2.63 2, 62 .078 .080 Resilience 2.53 2, 62 .075 .088 PTS Total 13.16 2, 62 .298 <.001". The text states that "burnout did not significantly change over time, with F (2, 62) = 2.63, p = .080, though time explained 7.8% of the variance". The Table 6 locator `pone.0328976.t006` gives the PPE row as "-.29 - 2.27 .026". The methods sentence used for the F tests is "a one-way, repeated measures analysis of variance (ANOVA) was conducted using the sample of 32 participants who responded to all four surveys" together with "The sphericity assumption was met for all three variables (S1 Table)." The Table 6 falsification uses "which explained about 23% of the variance in the model and were significant with F (5, 84) = 6.4 (p < .001) (Table 6)."

## Deterministic Forensic Verification

Four checks were sealed. Each recomputes a printed p from a printed statistic and degrees of freedom. Derived values are labelled as such below.

1. `chk-t4-burnout-F`: F(2, 62) = 2.63. The upper-tail probability is 0.0801 (derived), which rounds to the printed .080. Verdict REPRODUCED_CLEAN.
2. `chk-t4-resilience-F`: F(2, 62) = 2.53. The probability is 0.0879 (derived), which rounds to the printed .088. Verdict REPRODUCED_CLEAN.
3. `chk-t4-pts-F`: F(2, 62) = 13.16. The probability is 0.00002 (derived), below the printed bound of .001. Verdict REPRODUCED_CLEAN.
4. `chk-t6-ppe-t`: t = -2.27 with 84 residual degrees of freedom. The magnitude 2.27 is bound, because the JATS text prints the minus sign as a separate spaced token and a two-sided p depends only on the magnitude. The two-sided probability is 0.0258 (derived), which rounds to the printed .026. The 84 df is the residual df of the printed F(5, 84) model. Verdict REPRODUCED_CLEAN.

Partial eta-squared values in Table 4 were also recomputed as F x df1 / (F x df1 + df2), giving 0.0782, 0.0755 and 0.2980 (derived). They match the printed .078, .075 and .298. These were not sealed as separate checks because they restate the same F statistics.

Rows run and not sealed, with the reason for each:

- Table 4 (three rows): run, sealed as checks 1 to 3.
- Table 5, post hoc pairwise p values, Bonferroni-adjusted for three comparisons. Under df 62, the error df of the repeated-measures ANOVA, the derived values are 0.1987 for T1 vs T3 (printed .214), 0.0081 for T3 vs T4 (printed .011) and below 0.0001 for T1 vs T4 (printed .001). Under df 31, the derived values are 0.2130 (rounding range 0.2106 to 0.2153), 0.0115 (range 0.0112 to 0.0118) and below 0.0001. The printed values reproduce under df 31 and not under df 62. The paper does not state the post hoc df. The stated mean differences also add: 4.88 + 6.75 = 11.63, matching the T1 vs T4 difference. Not sealed (see Falsification Checks).
- Table 6, the other four rows (trauma, staffing, ventilation, preparation). At df 84 the derived p values are 0.8811, 0.5501, 0.5501 and 0.3299. The first three are within their rounding ranges of the printed .879, .548 and .552. The preparation row (printed .333) falls outside its rounding range (0.3275 to 0.3324); both values are non-significant, so the significance decision is unchanged. Not counted.
- Table 7, six path tests. Using 75 df, inferred from the printed F(1, 75) of models 2 and 3, the derived p values are 0.0001, 0.0000, 0.0406, 0.3044, 0.0006 and 0.0597 for the paths in printed order, matching the printed values at the printed precision. Because the df is inferred, these were not sealed.
- Table 8 and the Table 7 decomposition. The products of printed path coefficients are 3.50 x 1.69 = 5.915 (printed indirect 5.91) and -0.25 x 2.72 = -0.680 (printed -0.68). The total effect 11.07 equals the direct effect plus the two indirect effects, 5.85 + 5.91 - 0.68 = 11.08, within rounding. Not sealed, because these are not kernel modes and the paper's bootstrap intervals are asymmetric.
- Table 2. The burnout subscales add to the printed totals: 21.0 + 21.4 = 42.4 (T2), 21.1 + 21.4 = 42.5 (T3), and 20.1 + 20.8 = 40.9, against a printed 40.8 at T4, which is within the rounding of the subscale means. The four adequate-work-resources item means average to 4.825, printed as 4.8. Not sealed, because item and subscale n are not printed.
- Table 3. All 14 percentage cells with printed counts reproduce at the N for their survey period (740 at T1, 220 at T2, 90 at T3 and 32 at T4). Not counted as checks, because they restate counts already tested.

Count-sum reconciliations in Table 1 (sibling rule applied to all 11 variables). Seven variables sum to 740: gender, age, race, education, healthcare facility, unit type and previous traumatic event. Four do not: marital status sums to 737, geographic region to 739, years of experience to 737 and employment status to 739. Their printed percentages reproduce at those smaller sums (for example 282 / 737 = 38.3, 414 / 739 = 56.0, 324 / 737 = 44.0, 612 / 739 = 82.8). The same percentages do not reproduce at 740. Within the seven reconciling variables, individual percentages miss at 740 by 0.1 point or less: race "Multi-Racial/Other" (21 printed as 2.9; 21 / 740 = 2.84), and unit type "Procedural" (51 printed as 6.8; 51 / 740 = 6.89) and "Other" (53 printed as 7.1; 53 / 740 = 7.16). The race row Black/African American also has count 21 with printed 2.8. Because the four variables do not reconcile to 740 and no missing-data count is stated, and because the sub-0.2 point misses fall within the stated tolerance, none of the Table 1 count checks were counted.

Other discrepancies seen and not counted: the text gives 41.0% for the T2 burnout cutoff, while Table 3 gives 40.9% (90 / 220 = 40.91), a 0.1 point difference. The text describes the model 1 variance as "about 23%", while the printed F(5, 84) = 6.4 implies an unadjusted R-squared of 0.276 and an adjusted R-squared of 0.233 at n = 90. The adjusted figure matches the text, so this is not counted. The printed F(1, 75) for models 2 and 3 implies n = 77, not the 90 printed for T3 in Table 1; no reason for the smaller n is stated.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The F-test p values are insensitive to rounding of the printed F. Varying F across its half-unit rounding bound of plus or minus 0.005 moves the burnout p between 0.0797 and 0.0805, and the resilience p between 0.0875 and 0.0883 (derived). Both stay within the printed .080 and .088 bounds. The t-test p for PPE moves between 0.0255 and 0.0261 across the rounding of t (derived), which rounds to the printed .026. 

The Table 5 post hoc values depend on the df choice. A df of 62 leaves the printed T1 vs T3 value (.214) about 0.015 away from the derived value (0.199). A df of 31 reproduces it. Within the rounding range of the printed values, the choice of df changes which printed values reproduce, but it does not change any significance decision.

No figure images were read. The three figures in the paper were not used for any value.

## Falsification Checks & Alternative Explanations

Sphericity. The paper states that sphericity was met, so no Greenhouse-Geisser or Huynh-Feldt correction is applied. The printed p values match the uncorrected F distribution with df 2 and 62, which is the reading the paper states.

Post hoc df. The Table 5 pairwise p values reproduce under df 31, the df of a paired comparison of 32 completers, and do not reproduce under df 62. The paper does not state which df was used. Under the stated rules, a p that matches under a different df the paper does not rule out is not a finding. The T3 vs T4 value (derived 0.0115 at df 31, printed .011) lies inside its rounding range. The significance decisions are the same under both df choices.

Residual df for Table 6. The printed F(5, 84) implies 84 residual df for the regression that contains the PPE coefficient. The abstract gives 89 participants for the regression models, which would imply 83 residual df; the derived p is 0.0258 at either df. Using df 88 gives p = 0.0257, which rounds to the printed .026; df 734 gives 0.0235, which rounds to .024. The 89 in the abstract and the 90 implied by F(5, 84) are not reconciled in the text. The sealed check uses 84, the paper's own model df.

Missing data in Table 1. Four categories sum to less than 740, and their printed percentages reproduce at the smaller sum. The paper does not disclose missing responses for these items. A missing-data explanation is the most likely benign reading, but it is not stated, so the discrepancy is recorded and not counted.

Adjusted R-squared. The 23% in the text matches the adjusted rather than the unadjusted R-squared, consistent with the printed F. The paper does not say which is reported, so the wording is recorded as ambiguous and not counted.

Sample size in models 2 and 3. Their printed F(1, 75) implies n = 77, while Table 1 and the text give 90 for T3. An exclusion the paper does not disclose could explain this. It is recorded and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the four sealed checks only: three repeated-measures F tests in Table 4 and one regression t test in Table 6. It does not certify the paper as a whole. The audit used only the JATS full text and the tables and figure captions it contains. The supplementary S1 Table, which the paper cites for the sphericity result, was not accessible, and precheck counted four supplement references that were not opened. The three figures were not read. No raw data or analysis code were available, so the mediation bootstrap in Tables 7 and 8 could not be recomputed from data. The Table 7 degrees of freedom and the Table 6 residual degrees of freedom are inferred from printed model statistics and are labelled as derived wherever used. Rounding bounds are derived from the printed precision; no value was asserted beyond what the printed digits support.
