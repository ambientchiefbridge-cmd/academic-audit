# Audit Report: An outbreak of food poisoning likely caused by Bacillus cereus at a secondary school in Mukono District, Uganda, July 2023

- Work ID: `educ-pmc12540817`
- Track: `education-policy`
- DOI: `10.1038/s41598-025-20586-6`
- PMCID: `PMC12540817`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc12540817` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12540817&retmode=xml` (SHA-256: `6b7d610b2180143fec32e80b07d4d13489792ba4902cc6b47c2e1c2f79b26691`)

The target is a 2025 Scientific Reports outbreak report on a suspected food-poisoning event at a secondary school in Mukono District, Uganda, in July 2023. The design is descriptive. It contains an epidemiologic curve, attack rates among boarding students (Table 1), a questionnaire of 93 case-patients (Table 2), laboratory and environmental results (Table 3), and a retrospective cohort of 299 evaluable boarding students with risk ratios calculated on Anscombe-corrected cells (Table 4). The canonical source is the PMC JATS XML cached at the anchor above. Precheck found four tables, two figures, no supplement, no registry entry, no retraction, and no linked code repository. The cached metadata gives two published dates, 2025-10-01 in the work metadata and 2025-10-21 in the JATS editorial metadata. Those are bibliographic fields, not paper figures, and were not counted.

## Audited Claims & Verbatim Quotes

Four claims were recomputed from the printed values. First, the text states "Among the 299, 229(77%) developed symptoms." The computed proportion is 229/299 = 76.6%, which rounds to the printed 77%. Second, the Table 1 caption reads "Attack rates among the boarding students at a secondary school, Mukono District, July 2023 (N = 229)." The Total number column sums to 299 in every split, and the case column sums to 229. The caption figure therefore matches the case count rather than the denominator, which is a label inconsistency that was not counted. Third, the Table 4 rows carry the risk ratios and intervals listed in the checks below. Fourth, the text states "Among the cohort, 295 (99%) had had at least one meal ... and of these 229 (78%) got sick." The computed values are 295/299 = 98.7% and 229/295 = 77.6%, both consistent with the printed figures. Verbatim quotes for each sealed check are stored in the `source_locator` field of `proof.json`.

## Deterministic Forensic Verification

Rows run through the kernel: 7. Rows sealed: 7, each as REPRODUCED_CLEAN. Checks chk-1 to chk-4 are denominator conservation for the Table 1 splits: Sex (183 + 116 = 299), Class (six rows, totals 299), Dormitory (five rows, totals 299), and Meals (four rows, totals 299). Each split's case counts also sum to 229, a recomputation that is not sealed separately. Checks chk-5 to chk-7 are the log-scale CI midpoint tests for the three risk ratios: lunch only (7.50, CI 0.52 to 108.0), dinner only (7.68, CI 0.55 to 107.0), and lunch plus dinner (7.76, CI 0.56 to 107.9).

Sibling-split review. Before counting the denominator checks, I ran the same conservation test on every Table 1 split. The Dormitory block fails when read as only the three rows labelled Upper, Main and Lower, which sum to 157 cases and 185 students. Two further rows, A level (28 cases of 42) and O level (44 of 72), follow without a block header. With those two rows included, the five rows sum to 229 cases and 299 students, which matches the Methods statement of five dormitories. This reading is my inference from the sums. The paper does not explain the labels "A level" and "O level," and the dormitory check was counted only on that reading. The Sex, Class and Meals splits pass without any inclusion.

Attack-rate percentages. Sixteen of the 17 printed attack rates reproduce at the printed integer. The exception is A level, where 28/42 = 66.67% and the printed value is 66%. A printed 66 requires a true value in [65.5, 66.5), so the computed value misses by 0.17 point. That is under the 0.2-point threshold, so it is recorded here and not counted. Rows near a rounding boundary that do reproduce: Female (84.70%, printed 85), Lunch plus dinner (77.68%, printed 78), and S1 (74.71%, printed 75).

Risk ratios. Lunch only (4.5/6 divided by 0.5/5 = 7.500) and lunch plus dinner (174.5/225 divided by 0.5/5 = 7.756) reproduce at the printed two decimals. Dinner only gives 51.5/67 divided by 0.5/5 = 7.6866, printed as 7.68. The printed value requires a true value in [7.675, 7.685), so the computed value misses by 0.0016. That is under the threshold and was not counted.

Intervals. I applied a Wald interval on the log scale with 0.5 added to all four cells of each row, which matches the printed cell values. The results are lunch only (0.519 to 108.29), dinner only (0.552 to 106.95), and lunch plus dinner (0.559 to 107.66). The lower bounds and the dinner upper bound reproduce at the printed precision. The lunch-only upper bound, printed as 108.0, misses its rounding interval [107.95, 108.05) by about 0.24. The lunch-plus-dinner upper bound, printed as 107.9, misses [107.85, 107.95) by about 0.19. Using 0.5 on the reference row only, or unadjusted exposed cells, did not reproduce the printed intervals either. The paper does not name its interval method. No desk.py mode recomputes a ratio interval from cell counts, so the lunch-only upper bound is not sealed and is listed as unresolved in the Limitations section.

Other printed values. The Table 2 percentages (100, 97, 53, 12, 8) are consistent with integer counts out of 93 (93, 90, 49, 11, 7). No check was sealed on them. Table 3 gives sample counts (10 stool, 52 blood, one of four flour samples) and no statistics, so nothing was recomputed. The Table 1 P values (below 0.001) are not recomputed because the paper does not name its test, and no nhst check was run. The Table 4 totals (231, 72, 303) equal the raw cells plus 0.5 per cell and reproduce.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation path. The evaluable cohort of 299 and the 229 cases link the Table 1 denominators to the Table 4 cells, and the Anscombe correction adds 0.5 to each cell before each ratio is formed. No counterfactual value is asserted. Printed values are the cohort size (299), the case count (229), the Table 1 counts and percentages, and the Table 4 ratios and bounds. Derived values are the sums, the attack rates, the ratios from the corrected cells (7.500, 7.687, 7.756), and the Wald bounds (0.519 to 108.29, 0.552 to 106.95, 0.559 to 107.66). No value was read off the two figure images. Sensitivity to the 0.5 pseudo-count is not assessed here, and the paper itself states that the intervals are wide.

## Falsification Checks & Alternative Explanations

The Table 1 denominators reconcile with the Methods statement that day scholars were excluded from the attack-rate calculations, so no alternative denominator was needed. No whole-row duplication was found in Table 1 or Table 4. The reference row has zero cases in the sick column, so no uncorrected ratio exists, and the Anscombe correction stated in the Methods is the only way the ratios can be formed. The Discussion attributes a third symptom peak and three non-eating case-patients to possible mass hysteria. That explanation concerns the epidemiologic interpretation and was not tested by this audit. The unresolved lunch-only upper bound has an unstated interval method as its most plausible explanation, and it was not counted.

## Limitations & Scope of Verdict

The verdict covers the seven sealed checks and the recomputations listed above. Figures 1 and 2 were not recomputed. The laboratory results in Table 3 are not numeric and were not tested. The verdict does not extend to the paper's causal conclusion that Bacillus cereus caused the outbreak, which this audit did not assess.

Four items remain open. First, the lunch-only upper confidence bound, printed as 108.0, does not reproduce under the stated pseudo-count with a Wald interval on the log scale (108.29). Under the brief's rules it is not on the exempt list and no kernel mode covers it, so it is reported here as unresolved and not sealed as a finding. Second, the lunch-plus-dinner upper bound differs by 0.19, inside the exempt band. Third, the Table 1 caption N of 229 labels the case count, while the denominators total 299. Fourth, the dormitory row labels "A level" and "O level" are unexplained, and the dormitory check depends on reading them as the two missing dormitories.

The risk-ratio intervals are very wide, from about 0.5 to above 100. The paper's statement that risk ratios did not vary significantly is not a test that this audit recomputed, because no test is named and no p-value is reported for the ratios. This audit tests arithmetic consistency only. It does not evaluate the epidemiologic design, the case definition, or the environmental conclusions.
