# Audit Report: A polygenic growth score and risk for large for gestational age birth weight.

- Work ID: `nutr-pmc12946847`
- Track: `nutrition-epi`
- DOI: `10.1210/jendso/bvag026`
- PMCID: `PMC12946847`
- Journal: Journal of the Endocrine Society

## Target Work & Canonical Source Anchors

- `pmc_pmc12946847` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12946847&retmode=xml` (SHA-256: `a131ed066ac8af4e3e8189bad4dc7b44bf360f4605abb9bb3c35a46aad0d097a`)

The paper is a secondary analysis of a prospective multicenter cohort of nulliparous individuals. The analysed cohort has n = 3286 mother-infant dyads, split into tertiles of a fetal polygenic growth score (n = 1096, 1095 and 1095). The outcome is large for gestational age (LGA) birth weight. Maternal glycaemia and BMI are examined as modifiers. The audit used the cached JATS XML of the article only. Supplementary Tables S1 and S2 and Figures S1 and S3 were not retrieved, and the published figure images were not read.

## Audited Claims & Verbatim Quotes

The audit targeted every printed count and percentage in Tables 1 to 3, the cohort totals in the Abstract and Methods, and the Results sentences that restate Table 1 and Table 2 values. The quotations below are short fragments used to bind each printed value to its source.

- Table 1 header: "Growth score tertile 1 (n = 1096)", "Growth score tertile 2 (n = 1095)", "Growth score tertile 3 (n = 1095)".
- Table 2 LGA row: "LGA 62 (5.7) 87 (8.0) 108 (10.0)".
- Results: "LGA birth weight occurred in 257 (7.8%) of the 3286 individuals".
- Results: "(14.14 vs 19.00 vs 17.44%, P < .001; Table 1)".
- Table 1 tobacco row: "Tobacco use 155 (14.1) 208 (19.0) 191 (17.4) 8.2 × 10 -3".

The Abstract primary result (adjusted odds ratios for LGA by tertile and by maternal BMI) comes from a regularised regression model. Those coefficients were not recomputable from printed counts and are listed as unavailable in the examination inventory.

## Deterministic Forensic Verification

Thirteen contingency checks were sealed. Six reproduce the printed values (verdict REPRODUCED_CLEAN) and seven fail (verdict CONTINGENCY_MARGIN_IMPOSSIBILITY). Each check recomputes count divided by the printed denominator and rounds to the printed precision with half-up or half-even variants accepted by the kernel. Every derived value is labelled as derived in the counterfactual summaries.

Rows run and sealed:

- Table 1, categorical rows: 16 rows, 48 printed percentages. All 48 cells are in sealed checks. 45 reproduce; 3 fail (Race Hispanic tertile 1, BMI overweight tertile 2, BMI underweight tertile 3). The 13 passing rows are in one check (39 cells); each failing row has its own check.
- Table 2, categorical rows: 13 rows, 39 printed percentages. All 39 cells are in sealed checks. The 11 passing rows (33 cells) are in one check and all reproduce. The two failing rows (preterm birth; LGA) hold 6 cells, of which 3 fail (preterm tertile 2; LGA tertiles 2 and 3); each row has its own check.
- Table 3, LGA rows: 10 rows, 30 printed percentages. Nine cells in three rows (mild glucose intolerance, GDM, BMI 25 to 29.9) reproduce against denominators printed in Table 1 and are sealed in one check. The other 21 cells (seven rows: GCT tertile, BMI below 25, BMI 30 to 34.9, BMI 35 and above, normal GDM testing) have no printed denominator and are not sealed; see the inventory.
- Text: four checks. The LGA total of 257 (7.8%) reproduces. The tobacco percentages 14.14, 19.00 and 17.44 reproduce. The cohort total 3286 equals the sum of the tertile n values. The text claim P < .001 for tobacco use conflicts with the printed p (8.2 × 10 -3); this is sealed as a failing check.

Sealed discrepancies (each printed value and its recomputation):

- Race, Hispanic, tertile 1: printed 15.2; 166/1096 = 15.146 (derived), giving 15.1.
- BMI category, overweight, tertile 2: printed 22.7; 248/1095 = 22.648 (derived), giving 22.6.
- BMI category, underweight, tertile 3: printed 2.34; 26/1095 = 2.374 (derived), giving 2.37 at two decimals and 2.4 at one.
- Preterm birth, tertile 2: printed 8.0; 87/1095 = 7.945 (derived), giving 7.9.
- Birth weight LGA, tertile 2: printed 8.0; 87/1095 = 7.945 (derived), giving 7.9.
- Birth weight LGA, tertile 3: printed 10.0; 108/1095 = 9.863 (derived), giving 9.9.
- Hypertensive disorders of pregnancy, Table 2: printed p .727; chi-square recomputed from the printed counts and tertile n gives p = 0.735 (derived).
- Text tobacco p: text P < .001; printed p 8.2 × 10 -3; chi-square recomputed from the printed counts gives p = 0.00822 (derived). The text value is not met.

The other 13 chi-squared p-values in Tables 1 and 2 were recomputed by hand from the printed counts, and all reproduce at the printed precision. They are listed in the inventory and not sealed.

Near-threshold passing cells (distance from the exact derived value to the nearest rounding edge, derived): tobacco tertile 2 at 19.00 (0.0004 points); European-like tertile 1 at 80.7 (0.0018); tobacco tertile 3 at 17.44 (0.0021); tertile 2 at 1.6 for the 17 count (0.0025); European-like tertile 3 at 81.6 (0.0025); tobacco tertile 1 at 14.14 (0.0027); obese tertile 3 at 23.7 (0.003); African-like tertile 2 at 10.0 (0.0043). All eight reproduce and are sealed as passing.

Unsealed items with reasons:

- One-way ANOVA for birth weight. Recomputed F from the printed means, SDs and n is 29.09 (derived; range 29.05 to 29.13 over the rounding of the printed means). The p from that F is about 3.0 × 10^-13 (derived). The printed p 3.32 × 10^-14 corresponds to F about 31.3 (derived). This is a real disagreement in the table's own summary statistics, but the kernel has no mode that accepts printed means and SDs for a one-way ANOVA and F is not printed, so it is not sealed.
- Table 3 LGA rows without printed denominators (GCT tertile, BMI 30 to 34.9, BMI 35 and above). The 30 to 34.9 and 35-and-above denominators can be back-solved from the printed percentages as 135 or 136 and 119 (derived). The pair 135 + 119 = 254 equals the printed obese count, so the subgroups are consistent with that count; this is a consistency note, not a sealed check.
- BMI below 25 LGA row. Using underweight plus normal weight from Table 1 as the denominator gives 534, 558 and 566 (derived); the printed percentages reproduce at those values (4.1, 5.9, 8.0). The paper does not state that the underweight category is part of the BMI below 25 group, so the denominator is not sealed.
- Normal GDM testing LGA row. The derived denominator (n minus mild glucose intolerance minus GDM) gives 54/1021 = 5.3, 68/1014 = 6.7 and 97/1021 = 9.5 (derived). The tertile 2 printed value is 6.8. The denominator is derived by subtraction, which the kernel cannot bind, so this is listed here and not sealed.
- Table 1 BMI category counts sum to 1074, 1068 and 1085 (derived) against column n values of 1096, 1095 and 1095. The BMI-split LGA counts sum to 61, 85 and 107 (derived) against 62, 87 and 108. The paper states no missing-data rule for these rows, so the sums are not used as conservation checks.
- Table 2 mode of delivery in tertile 2 sums to 1094 (821 + 273, derived) against n = 1095. The paper states no missing-data rule, so this is not sealed.
- Methods flow: 3865 genotyped infants minus 14 removed gives 3851 (derived), not the printed 3853. The filter is described as removing 14 pairs, not 14 individuals, so the count of removed infants is not stated.
- Results wording: the LGA comparisons for GCT below 97 and GCT 97 to 118 are described as statistically significant with P = 5.98 × 10 -2 and P = 5.82 × 10 -2. Both printed p-values are above 0.05. This is a wording issue; no kernel mode tests significance wording.
- Results sentence on birth-weight mean differences: 68 g and 65 g. The printed means give 68.5 g and 65.1 g (derived). The integer 68 is consistent with half-even rounding of 68.5 and is inside the tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed mismatch is a single printed percentage that differs from its printed count and printed denominator by more than the rounding tolerance. For a one-decimal percentage, the kernel accepts the printed value when the exact value lies within half a unit of the last printed decimal (0.05 percentage points), so a cell is flagged when the recomputed value falls outside that interval. Distances from the exact derived value to the nearest edge of the printed value's rounding interval are: Hispanic tertile 1, 0.004 points below 15.15; overweight tertile 2, 0.002 points below 22.65; preterm tertile 2 and LGA tertile 2, 0.005 points below 7.95 each; LGA tertile 3, 0.087 points below 9.95; underweight tertile 3, 0.029 points above 2.345 (all derived). Four of the six cells therefore sit within 0.005 points of a rounding boundary. The kernel allows no slack beyond half-up and half-even rounding, so they are sealed as mismatches, and the margin is recorded here so a reader can weigh them. Those four also match rounding in two steps: 15.146 to 15.15 to 15.2, 22.648 to 22.65 to 22.7, and 7.945 to 7.95 to 8.0. Two-step rounding does not reproduce the LGA tertile 3 or underweight tertile 3 values.

What value would have reproduced each printed figure, with the count implied by the printed percentage at n (derived): Hispanic tertile 1 needs 167 (or n = 1095); overweight tertile 2 needs 249; underweight tertile 3 has no integer count at n = 1095 and needs a denominator of 1109 to 1113; preterm tertile 2 needs 88; LGA tertile 2 needs 88; LGA tertile 3 needs 109 or 110.

The sign of each difference is shown in the inventory. In the two LGA cells, the count is set by the printed sum over AGA, SGA and LGA (960 + 48 + 87 = 1095; 954 + 33 + 108 = 1095, both printed counts) and by the text total of 257, so the percentage is the value that disagrees with the counts.

The text claim P < .001 is recomputed as a Pearson chi-square without continuity correction on the 2 × 3 table of printed tobacco counts and the non-tobacco counts derived as tertile n minus tobacco count. The result is chi2 = 9.603 with 2 degrees of freedom and p = 0.00822 (derived), which reproduces the printed 8.2 × 10 -3. Thus the printed table p and its counts agree, and the text P < .001 is the discrepancy.

Sensitivity: the sealed mismatches do not change any count-based comparison that the Abstract reports, because the Abstract's odds ratios come from the regression model, which was not recomputed. The discrepancies do affect the descriptive LGA percentages by tertile (Table 2) and the Hispanic and BMI descriptive rows of Table 1.

## Falsification Checks & Alternative Explanations

For each sealed mismatch the kernel was rerun under the plausible alternatives the paper does not rule out. The denominators tested were the three printed tertile n values, n minus one (1094) and n plus one (1096). Results (derived): 1094 reproduces the tertile 2 values for overweight (22.7), preterm (8.0) and LGA (8.0), but it breaks other printed percentages in the same column (for example AGA tertile 2 gives 87.8 against printed 87.7). 1096 does not reproduce any of the six values. A count of one unit higher reproduces five of the six values; these counts are reported as implied values above and not treated as clearing the check.

Missing-data disclosure: the table notes state only "Data shown as n (%) or mean ± SD" and the test used for each variable. No table footnote discloses missing data for these rows. The Methods list excluded individuals (for example 452 without glucose challenge testing and 112 with sex mismatch); the printed exclusions reconcile to the printed cohort (3994 - 708 = 3286, derived). That reconciliation supports the tertile n values but does not explain any individual percentage.

Alternative explanations not supported by the text: a different tertile denominator for one cell only (the other cells in the same column reproduce at the printed n); a rounding convention (half-up and half-even are both accepted by the kernel); a different count (the implied counts conflict with printed sums in the same table).

Benign alternative for the hypertensive disorders p: with a tertile 2 denominator of 1094 the recomputed p is 0.7268, which rounds to the printed .727. The mode-of-delivery counts in the same column also sum to 1094, so one participant without a recorded outcome is a plausible explanation. The paper states no such denominator, so the row stays sealed at the printed n. The conclusion of no difference is unchanged.

Benign alternative for the tobacco p: the non-tobacco counts depend on all participants having a tobacco status. The printed p reproduces under that assumption, which supports it, and the text claim is compared with the printed p rather than with a recomputed p alone.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the cached article XML: Tables 1 to 3, the Abstract and Results sentences that restate them, and the Methods cohort arithmetic. Figure images, the published model estimates (odds ratios, confidence intervals, AUC values and the elastic-net model), supplementary Tables S1 and S2, and Figures S1 and S3 were not retrieved or not read. Individual-level nuMoM2b data were not downloaded, so no value was recomputed from raw data.

Where a value depends on a number the paper does not print, it is listed as unsealed rather than inferred. This applies to the subgroup denominators in Table 3 and to the one-way ANOVA statistic. Derived values are labelled derived throughout. The verdict FINDING_CONFIRMED is limited to the six printed percentages, the table p-value and the text p-value named above; each affects descriptive tables rather than the headline model estimates, which is recorded as does_not_affect_headline with severity tier 2 (table arithmetic).
