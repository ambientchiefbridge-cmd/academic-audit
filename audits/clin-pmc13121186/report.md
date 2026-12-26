# Audit report: long-term dupilumab safety and efficacy in children aged 6 months to 5 years

## Target Work & Canonical Source Anchors

The target is "Long-Term Safety and Efficacy of Dupilumab Treatment in Children Aged 6 Months to 5 Years with Severe Atopic Dermatitis" (Paediatric drugs, 2026; DOI 10.1007/s40272-026-00747-4; PMC13121186). The canonical source is the PMC JATS full text. The electronic supplementary material (a PDF of Supplementary Tables 1 to 6 and Supplementary Figures 1 to 2) was not retrieved, so nothing in this audit depends on it. The two registrations named in the paper (NCT02612454 and NCT03346434) were not compared with the publication, so no registry check was run.

The analysed population is the subgroup of 121 patients aged 6 months to 5 years with an Investigator's Global Assessment score of 4 at parent-study baseline, followed in the open-label extension with a data cutoff of February 21, 2024. The paper states that all analyses were descriptive, that no formal hypothesis test was used, and that no missing values were imputed.

## Audited Claims & Verbatim Quotes

The audit covered the demographic table (Table 1), the baseline clinical characteristics and the OLE-baseline IGA distribution (Table 2), the safety table (Table 3), the efficacy table at weeks 4, 16, 52 and 104 (Table 4), and the proportions quoted in the Results text.

Claims tested against their printed counts:

- Table 1, weight group 5 to <15 kg, all patients: printed "35 (28.4)".
- Table 1, race, not reported row: placebo "1 (1.7)", dupilumab "2 (3.2)", all patients "6 (5.0)".
- Table 3, patients with any serious TEAE: printed "17 (14.1)", with the text stating "14.0%".
- Table 3, herpes viral infections (HLT): printed "17 (14.1)".
- Table 4, CDLQI improvement n/N1 at week 4: printed "55/66 (84.3)"; at week 52: "52/61 (85.3)".
- Table 4, EASI-75 at week 16: printed "88 (74.0)".
- Abstract, week 104 CDLQI improvement: "89% (23/26)".
- Results text, IGA of 2 or lower at OLE baseline: "43.6% dupilumab vs 17.0% placebo".

The paper's own statement on missing data, quoted for the falsification fields: "No missing values were imputed."

## Deterministic Forensic Verification

Thirty kernel checks were sealed. Twenty reproduced: contingency checks whose printed counts sum to the printed arm sizes and whose printed percentages match the exact value at the printed precision. Ten did not reproduce. Each of the ten is sealed as a FINDING_CONFIRMED check with a severity tier and a headline impact.

Discrepancies sealed as findings:

1. Table 1, weight 5 to <15 kg, all patients, 35 (28.4): 35/121 = 28.93%, printed 28.4. Tier 2.
2. Table 1, race, not reported row: placebo 1 plus dupilumab 2 equals 3, but the all-patients cell prints 6. The all-patients race column sums to 124 against N = 121. Tier 2.
3. Table 3, serious TEAE patients, 17 (14.1): 17/121 = 14.05%, which rounds to 14.0. Tier 3.
4. Table 3, herpes viral infections, 17 (14.1): same count and same miss. Tier 3.
5. Table 4, CDLQI week 4, 55/66 (84.3): 55/66 = 83.33%, printed 84.3. Tier 2.
6. Table 4, CDLQI week 52, 52/61 (85.3): 52/61 = 85.25%, printed 85.3. Tier 3.
7. Table 4, EASI-75 week 16, 88/119 (74.0): 88/119 = 73.95%, printed 74.0. Tier 3.
8. Results text, dupilumab IGA of 2 or lower, 43.6%: the 62 patients give a proportion that cannot be 0.436 at three decimals; the Table 2 counts give 27 (43.55%). Tier 3.
9. Results text, placebo IGA of 2 or lower, 17.0%: the 59 patients give 10 (16.95%); no integer count gives 0.170 at three decimals. Tier 3.
10. Abstract, week 104 CDLQI, 89% (23/26): 23/26 = 88.46%, which rounds to 88. Table 4 and the Results text print 88.5 for the same count. Tier 3.

Checks run: 30 kernel checks in total, of which 10 are findings. Every printed count and percentage in Tables 1 to 4 was tested, except the cells listed under limitations. Passing checks cover the age, sex, race (except the Asian cell printed with a space inside its decimal, noted below), ethnicity, BMI, country, weight, age at onset, IGA distribution, the Table 3 summary and common-event blocks, and the Table 4 proportions for IGA, EASI-50, EASI-75 (weeks 4, 52, 104), EASI-90, IDQoL and the week 104 CDLQI.

Near-threshold rows that pass: the Table 3 TEAE rate for related TEAEs is printed 22.8 in the table and 22.7 in the text; the two differ by 0.1, which equals the combined half-unit tolerance for two one-decimal values, so it is not treated as a finding. The same applies to the total TEAE rate (1655.9 in the table, 1655.8 in the text), to skin infection rates (8.9 in the table, 8.8 in the text) and to the duration-of-AD standard deviation at parent baseline (1.4 in Table 2, 1.3 in the text).

## Counterfactual Mechanism & Sensitivity Analysis

For each finding, every integer denominator up to one hundred times the printed count was tested against the printed value at its printed precision. No integer denominator reproduces any of the seven one-decimal percentage values (28.4, 14.1, 84.3, 85.3, 74.0, 43.6, 17.0). The printed numbers therefore cannot be explained by a different denominator. The arm sizes (59 and 62) and the all-patients size (121) are printed and consistent with each other. For these seven values, the implied correct figures are: 28.9 for the weight cell, 14.0 for serious TEAEs and herpes, 83.3 for CDLQI week 4, 85.2 for CDLQI week 52, 73.9 for EASI-75 week 16, 43.5 for the dupilumab IGA-2 text value and 16.9 for the placebo IGA-2 text value. For the race finding, the implied correct all-patients count for the not-reported cell is 3, the sum of the two arm counts.

Seven of the nine percentage findings fit one pattern, in which a value was rounded twice: 14.0496 to 14.05 to 14.1 (two cells), 85.246 to 85.25 to 85.3, 73.9496 to 73.95 to 74.0, 43.548 to 43.55 to 43.6, and 16.949 to 16.95 to 17.0. The seventh is the abstract's 89% (88.46 to 88.5 to 89). The remaining two, 28.4 and 84.3, do not fit it and each differ from the count-based value by one digit. This is a possible explanation; the printed values still differ from the correctly rounded ones.

Sensitivity to the headline figures: the abstract percentages were compared with Tables 3 and 4. Any TEAE (88%), conjunctivitis (19%), serious TEAEs (14%), EASI-75 (96%), IGA 0/1 (27%) and IGA of 2 or lower (92%) at week 104 all match their counts at whole-percent precision. The CDLQI figure of 89% is the exception and is sealed as finding 10; it is one point above the count-based value. The Results text quotes 14.0% for serious TEAEs, which matches the printed count of 17 out of 121 at one decimal; the table value of 14.1% does not, and is recorded under the serious-TEAE finding. Every printed IGA, EASI and CDLQI cell in the main efficacy table that is not in the findings reproduces. A one-point difference in one secondary outcome does not change the abstract's conclusion of sustained efficacy, so the headline impact is recorded as not affecting the headline.

Implied person-year rates: the rate columns of Table 3 cannot be recomputed because person-years are not printed. Back-solving each row gives different implied exposures: 59.1 person-years for any TEAE (107 patients at 181.0 per 100 person-years), 80.9 for mild TEAEs, 129.2 for moderate TEAEs, 210.5 for severe TEAEs, 212.5 for serious TEAEs and 222.2 for discontinuation. Total TEAE events at 1655.9 per 100 person-years also imply 59.1. The rows cannot share one exposure denominator, so the rate column is recorded as unresolved and was not sealed.

## Falsification Checks & Alternative Explanations

Alternative explanations were checked for each finding. For the weight cell, the arm columns sum to 59 and 62, the all-patients column sums to 121, the BMI and ethnicity blocks reconcile to 121, and no missing-data footnote applies to weight. For the race row, the paper does not describe race as multi-select, so a column sum above the total was not counted on its own. The finding rests instead on the two-operand reconciliation of the not-reported row, where the arm columns sum exactly and the printed all-patients value does not. For the CDLQI and IDQoL rows, the table footnote defines N1 as patients with non-missing scores, so the denominators are stated; the week 4 and week 52 CDLQI cells fail under every integer denominator. For the IGA text values, the 62 and 59 denominators are the OLE-baseline arm sizes, and the IGA counts in Table 2 sum to 62 and 59.

Items not sealed, with reasons:

- Table 2 CDLQI and IDQoL overall means (9.4 and 10.7 printed). The paper assigns CDLQI to patients aged 4 years and over and IDQoL to patients under 4, but prints no subgroup n for either measure. Weighting by the arm sizes gives 9.5 for CDLQI and 10.4 for IDQoL. The weighted-mean comparison is inconclusive without those n's.
- Table 2 age at disease onset: the table has parent and OLE sub-columns, and the single row was read as placebo, dupilumab and all patients (42, 36 and 78 for the first category). That reading was sealed, and it is recorded as an assumption.
- Week-level denominators in Table 4: the four printed values per row were matched to weeks 4, 16, 52 and 104 by their denominators (119, 119, 111 and 49), since the all-patients cell is not printed in the rows. The text reports 113 patients completing week 52 and 50 completing week 104, against 111 and 49 in the table. The paper does not define these groups, so the difference is unresolved.
- Herpes subtypes in the text (herpes simplex 2, eczema herpeticum 2, oral herpes 5, varicella 10; sum 19) against 17 patients. The paper says "including" and does not state that the subtypes are exclusive, so the sum above 17 is not a finding.
- Dupilumab Asian race cell printed "4 (6. 5)" with a space inside the decimal. The value 6.5 reproduces (4/62 = 6.45%), but the printed token cannot be bound, so that cell was not sealed.
- The text describes EASI-75 at week 104 as achieved by "all patients" while the week 104 column has N = 49. This is a wording issue; the count and percentage reproduce.
- Text rates for 14.0% serious TEAEs and 14.1% in the table: the text value matches the count and the table value does not; this is recorded under the serious-TEAE finding.

## Limitations & Scope of Verdict

This verdict covers only the printed numbers in the cached full text. It does not cover the supplementary PDF, the registry entries, the figures (Figures 2 to 4 were read only through their printed numbers and not from the images), or the person-year denominators, which the paper does not print. Percentages printed with a stray space, and any decimal that would require a middle dot, were left unbound. The weighted-mean comparisons that depend on unstated subgroup sizes were recorded as inconclusive rather than sealed.

The design is a non-randomised, uncontrolled open-label extension with observed-data analyses, as the paper itself states. This audit tests arithmetic consistency between printed tables and text. It does not assess whether the efficacy or safety conclusions follow from the design. The ten findings are small, at the level of rounding or single-cell arithmetic. One changes a whole-percent figure in the abstract (89% to 88%), and none changes the paper's conclusions.

![Mechanism of the arithmetic checks](diagrams/mechanism.svg)
