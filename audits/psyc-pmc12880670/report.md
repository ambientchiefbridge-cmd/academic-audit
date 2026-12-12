# Audit Report: Effect of race and sex on lupus diagnosis in primary care: A randomized factorial survey study.

- Work ID: `psyc-pmc12880670`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0342328`
- PMCID: `PMC12880670`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12880670` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12880670&retmode=xml` (SHA-256: `9a677b03f5aa130cbe12ed6d5eea78dff08de854bd184321705fe6ba6167c8ee`)

The target is a 2026 factorial survey experiment in which 1,031 primary care clinicians read one of four randomized versions of a lupus (SLE) vignette, differing only in the race (Black or White) and sex (female or male) of the patient. Table 1 summarises the participants, and Table 2 reports the proportion of correct initial and final diagnoses, with chi-square P values for heterogeneity across the four versions. The Methods state that heterogeneity was assessed with chi-square tests.

The audit covered the printed counts and percentages in Table 1, and the counts, percentages and chi-square P values in Table 2. Table 3 (review times) gives medians and interquartile ranges without counts, so it was not recomputed. No value in this report was read from a figure image.

## Audited Claims & Verbatim Quotes

Six printed items were counted. Each quote is the Gate-A verified source text for the table row or sentence it names.

1. Gender counts (Table 1): "Woman 440 (42.7) Man 588 (57.0) Not listed 3 (0.3)". The sample is stated in the Results as "In total, 1031 PCPs (42.7% women, 52.1 ± 12.1 years) finished the survey".
2. Race counts (Table 1): "White 700 (67.9) Asian 252 (24.4)", with the remaining rows of the block.
3. Initial correct diagnosis within the differential (Table 2): "190 (72.2) 172 (68.0) 152 (60.1) 145 (55.3)", with P for heterogeneity below 0.001.
4. Final diagnosis of SLE (Table 2): "183 (69.6) 167 (66.0) 153 (60.5) 156 (59.5)", with P for heterogeneity 0.055.
5. SLE-specific final diagnosis (Table 2): "161 (61.2) 144 (56.9) 133 (52.6) 129 (49.2)", with P for heterogeneity 0.035.
6. Correct first-diagnosis counts (Table 2): "83 (31.6) 57 (22.5) 55 (21.7) 28 (10.7)", with the second and third rank rows.

The statistical method is stated as: "We assessed for heterogeneity with respect to the proportion of correct initial and final diagnoses by race-sex version using chi-square tests". Three further Table 1 rows, "Academic 317 (30.8)", "Hispanic 50 (4.9)" and "Patient care 883 (85.7)", are discussed as uncounted observations.

## Deterministic Forensic Verification

Count blocks from Table 1 were run as single-row contingency tables with the printed total of 1,031 as the reported row total. Each printed percentage was recomputed as count divided by 1,031 and rounded half-up to one decimal. Table 2 P values were recomputed as uncorrected Pearson chi-square tests on 4 by 2 tables of correct and incorrect counts, using the randomized totals of 263, 253, 253 and 262 as denominators. The rank rows were tested as a 3 by 4 table against the printed column totals.

| Claim | Printed | Recomputed (derived) | Verdict |
| --- | --- | --- | --- |
| Gender counts, 1,031 | 440, 588, 3; 42.7, 57.0, 0.3 | Sum 1,031; 42.68, 57.03, 0.29 | REPRODUCED_CLEAN |
| Race counts, 1,031 | 700 to 33; 67.9 to 3.2 | Sum 1,031; all seven percentages reproduce | REPRODUCED_CLEAN |
| Initial heterogeneity | P below 0.001 | P = 0.00020 | REPRODUCED_CLEAN |
| Final SLE heterogeneity | P = 0.055 | P = 0.0547 | REPRODUCED_CLEAN |
| SLE-specific heterogeneity | P = 0.035 | P = 0.0351 | REPRODUCED_CLEAN |
| Rank rows against totals | 190, 172, 152, 145 | Column sums match exactly | REPRODUCED_CLEAN |

The vignette chi-square results reproduce. The three P values in Table 2 are each matched by the uncorrected chi-square test, and the rank rows sum exactly to the printed within-differential counts. All 24 printed Table 2 percentages were also checked against their counts and arm totals, and each reproduces at one decimal.

Across the whole of Table 1, 44 of the 47 printed percentages reproduce from their counts over 1,031. The other three are described below.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three Table 1 percentages that print one tenth above the value recomputed from count over 1,031, and how close each exact value sits to its rounding boundary. All values here are derived.

- Practice setting, Academic: 317 of 1,031 is 30.7468 percent, which rounds to 30.7; the printed value is 30.8. The exact value lies 0.0032 points below the 30.75 boundary.
- Ethnicity, Hispanic: 50 of 1,031 is 4.8497 percent, which rounds to 4.8; the printed value is 4.9. The exact value lies 0.0003 points below the 4.85 boundary.
- Clinical work, Patient care: 883 of 1,031 is 85.6450 percent, which rounds to 85.6; the printed value is 85.7. The exact value lies 0.0050 points below the 85.65 boundary.
- Rounding first to two decimals and then to one would print all three values as shown, but would also print 17 of 1,031 (1.6489 percent) as 1.7 rather than the printed 1.6, so no single rounding rule reproduces every row.
- A denominator of 1,030 reproduces the three values but breaks eight other rows, for example Man 588 (57.09 percent, would print 57.1) and White 700 (67.96 percent, would print 68.0).

The vignette P values are not affected by these three items, because the chi-square tests use only the Table 2 counts.

## Falsification Checks & Alternative Explanations

The counted results were tested against the following alternatives.

1. Test-variant check. The Methods name chi-square tests without a continuity correction being stated. The uncorrected Pearson test reproduces all three printed P values, so no alternative test was needed.
2. Totals check. Each Table 1 block sums to 1,031, the sample stated in the Results, and the Table 2 arm totals sum to 1,031.
3. Rank-decomposition check. The first, second and third rank rows sum exactly to the within-differential counts in every arm.

The three Table 1 percentages were not counted as a finding. Each departs by one tenth, each exact value lies within 0.005 points of the boundary that would print the shown value, and the departures do not change any comparison in the paper. A rounding step in the software that produced the table, such as rounding from a stored value with fewer decimals, is a plausible benign source that the publication does not rule out. They are recorded here so that the clean verdict does not hide them.

## Limitations & Scope of Verdict

The scope is the arithmetic of printed Table 1 and Table 2 counts, percentages and P values, and the Methods description of the test. No individual response data were available, and Table 3 review times were not recomputed. Model-based analyses in the paper were not tested, and no figure value was used.

Further observations were consistent and not counted. The Results report 63.9 percent (659 of 1,031) for correct initial identification, which equals the Table 2 within-differential counts summed across the four versions. The Results also state that 76.4 percent completed residency 11 or more years ago; the Table 1 categories 11 to 20 years and over 20 years sum to 788 of 1,031, which is 76.4 percent. The three near-boundary Table 1 percentages are discussed above.

The verdict is REPRODUCED_CLEAN for the six counted checks. It does not evaluate whether the vignette design isolates the effect of race and sex.
