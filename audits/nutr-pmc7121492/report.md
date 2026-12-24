# Audit Report: A Trial of Lopinavir-Ritonavir in Adults Hospitalized with Severe Covid-19.

- Work ID: `nutr-pmc7121492`
- Track: `nutrition-epi`
- DOI: `10.1056/nejmoa2001282`
- PMCID: `PMC7121492`
- Journal: New England Journal of Medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7121492` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7121492&retmode=xml` (SHA-256: `76e23cd3cd02854ab4c13fac769fae2a7033fcba93b73952e5b80a378223df2b`)
- `ctgov_nct02845843` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02845843` (SHA-256: `2b0c731e8d43241c212289746c3ef7cb5defd520c2e2ad9f31c67be1ee8bcebd`)

The target is an open-label randomized trial (LOTUS China) of oral lopinavir-ritonavir added to standard care in 199 hospitalized adults with severe Covid-19, published in the New England Journal of Medicine on 18 March 2020. Arms were 99 lopinavir-ritonavir and 100 standard care. The primary end point is time to clinical improvement. The paper's own registration is ChiCTR2000029308, given in the abstract. The NCT identifier in the paper (NCT02845843) is cited in the introduction for a separate MERS-CoV trial. The ClinicalTrials.gov record cached for that identifier is the MERS trial, so it was not used as a registry comparator and no `registry_diff` check was run.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages, differences and confidence intervals in Tables 1 to 4. The paper states that the primary analysis was intention to treat, and that safety analyses used actual treatment exposure. Both statements were quoted with `desk.py quote` and used as the methods quotes for the sealed checks. The sealed source locators are Table 3 (day-28 mortality; clinical improvement at day 14), Table 4 (any adverse event; neutropenia; abdominal discomfort; anemia; lipid footnote), Table 2 (mean viral load; glucocorticoid therapy), and the Results text. Each anchored number appears inside its verbatim quote.

## Deterministic Forensic Verification

I recomputed 257 printed count (percentage) cells across Tables 1 to 4 from each count and the denominator for that column. The denominators were the printed arm and subgroup sizes and, for the laboratory rows in Table 1, the sizes stated in the table footnote. Five cells miss the 0.05-point half-unit. Two are the respiratory-rate cells of Table 1, which the footnote explains (see the falsification section). Three are standard-care cells in Table 4 and are sealed as findings: neutropenia 8 (7.6), abdominal discomfort 2 (2.1) and anemia 5 (5.0). Against 99 patients these are 8.08%, 2.02% and 5.05%. The Table 4 footnote also prints 55 patients (52.4%) for standard care, and 55/99 is 55.56%; this is sealed as well.

I sealed twelve checks. Four reproduce: the day-28 mortality table (`contingency`), the day-14 clinical-improvement table (`contingency`), the any-grade adverse-event row (`contingency`), and the Table 2 viral-load mean (`table_ratio_and_subgroup`, subgroup weighted-mean conservation). Eight are findings: the four percentages above (`contingency`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`) and four comparisons between sections (`claim_consistency`, verdict `CLAIM_CONSISTENCY_MISMATCH`). The comparisons are the upper bound of the intention-to-treat hazard ratio, 1.85 in the Results text and 1.80 in Table 3, and glucocorticoid use, 33.0% and 35.7% in the text against 32.3% and 35.0% in Table 2 (one check per arm), and viral RNA detected at day 28 in the lopinavir-ritonavir group, 60.3% in Results and 40.7% in the Discussion. The overall verdict is `FINDING_CONFIRMED`, with `headline_finding_impact` set to `does_not_affect_headline`.

For the viral-load row, the Table 2 subgroup mean is the only raw mean in that table; the other rows are medians, counts and percentages. The weighted mean from arm means of 4.4 (n=99) and 3.7 (n=100) is 4.048, against the printed total of 4.0. The pooled SD range implied by the arm SDs is 2.017 to 2.134, against the printed 2.1. Under the alternative arm sizes 59 and 71, which the figure note gives as the count of patients with viral data, the weighted mean is 4.018 and the SD range is 2.019 to 2.135, so the check passes under both sizes.

Derived intervals (Wald, computed from the printed counts, not kernel-checked) reproduce the printed values to one decimal: the ITT mortality difference of -5.8 has interval -17.31 to 5.69; the modified-ITT difference of -8.3 has -19.63 to 2.96 on 96 patients in the lopinavir-ritonavir arm; the day-14 improvement difference of 15.5 has 2.16 to 28.75; and the early- and late-onset mortality differences of -8.0 and -3.8 have intervals -25.33 to 9.26 and -19.14 to 11.59.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the neutropenia row, the printed standard-care count of 8 with the printed denominator 99 gives 8.08%, which prints as 8.1. The printed 7.6% is 8 divided by about 105. A one-digit change to the count does not close the gap: 7 gives 7.07% and 9 gives 9.09%. The kernel returned exact value 8.081 and reported that the percentage is feasible for some integer denominator (105), so the impossibility is specific to the printed denominator. Under the benign alternative denominator 100 (the randomized standard-care count), 8 gives 8.00%, which also misses. The lopinavir-ritonavir cell 4 (4.2) reproduces as 4/95 = 4.21%.

The abdominal discomfort value 2.1 fits a denominator from 94 to 97, and the anemia value 5.0 fits 100 or 101. The lipid value 52.4 fits 105 (55/105 = 52.38%), the same denominator that reproduces the neutropenia value. The paper prints no standard-care group of 105. The two cells may share an earlier or different denominator, but the paper does not say so.

The mismatches are in safety, treatment and virology percentages and one interval bound. The interval bound belongs to the primary outcome, but the interval includes 1 with either value, so the conclusion of no significant difference is the same. The day-28 mortality and day-14 improvement figures reproduce. The rounding allowance is 0.05 points. The misses are 0.48 points for neutropenia, 0.08 for abdominal discomfort, 0.051 for anemia and 3.16 for the lipid value. The anemia miss is marginal, and the same table prints 5 (5.1) for the same count and group in the aspartate aminotransferase row.

## Falsification Checks & Alternative Explanations

The paper's denominators were tested as alternatives. For the day-28 mortality, day-14 improvement and any-grade adverse-event checks, the printed arm sizes reproduce every percentage, so no alternative denominator was needed. For the neutropenia finding, I reran the kernel under denominator 100 and under the any-integer-denominator option; the first still misses, and the second finds a feasible denominator only at 105, which the paper does not print as a group size. The footnote to Table 4 states that only adverse events occurring in more than one patient are listed. The neutropenia row is listed, so the footnote does not explain the mismatch. The missing-data footnote is quoted in the check.

Items seen and not sealed, with the reason for each. First, the respiratory-rate row of Table 1 gives 37/199 = 18.6% against the printed 18.8%, and 21/99 = 21.2% against the printed 21.6%. Both reproduce with denominators 197 and 97, and the table footnote states that values are based on available data. Second, the abstract prints a hazard ratio of 1.24 (0.90 to 1.72), while Results and Table 3 print 1.31 for the intention-to-treat population. The abstract sentence does not name its population or model, so the contexts cannot be matched. Third, the Wald p-value from the printed interval for the ratio 1.31 is about 0.10 (0.098 with the 1.80 bound), while the paper prints P=0.09. The paper does not say whether the log-rank test or the Cox model gives 0.09, so the test is unstated.

For viral RNA at day 28, both sentences describe RNA as detected in the lopinavir-ritonavir group. A reversed share is a possible explanation: 100 minus 60.3 is 39.7, close to the "approximately 40%" in the limitations paragraph, but it is not 40.7. The day-14 values show the same pattern (55.2% in Results, approximately 45% in the limitations paragraph); that second value is printed as approximate, so it was not run. Table S2 was not available to settle the direction.

For the hazard-ratio bound, the kernel's log-ratio check accepts either interval, so it does not identify which bound is correct; the log-scale midpoint is 1.308 with 1.80 and 1.326 with 1.85. For glucocorticoid use, the text percentages reproduce with denominators 97 and 98, which neither the text nor a footnote states, while the Table 2 percentages reproduce with the printed arm sizes. The Results text gives 94 patients as receiving treatment, and Table 4 uses N=95 for the lopinavir-ritonavir arm; the paper does not state that these are the same group.

The prior-scrutiny record is a PubPeer thread with two comments, last dated 2020-04-21, recorded in `proof.json` as `prior_scrutiny`. This report does not evaluate the content of those comments.

## Limitations & Scope of Verdict

The verdict covers the printed tables and the text figures listed above. The trial's underlying records and the supplementary appendix were not available, so no check uses them. The sealed checks test arithmetic consistency of printed counts, percentages and summary statistics. They do not test whether the randomization, ITT analysis, or the outcome definitions are correctly applied. The derived confidence intervals are Wald intervals computed from the printed counts. They are not the trial's own intervals, and they are not counted as kernel checks. The findings are provisional. They concern four standard-care percentages, two glucocorticoid percentages, one virology percentage and one interval bound, and they do not affect the primary or mortality conclusions. Values in this report are printed (from Tables 1 to 4 and the Results text), derived (recomputed from printed counts or means), or read from figures. No figure was read for a value in this report.
