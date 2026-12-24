# Audit Report: Electrocardiographic criteria for silent myocardial infarction: Impact of different definitions on detection rates and prognostic significance in the atherosclerosis risk in communities (ARIC) study: A comparison with evolving bundle branch blocks.

- Work ID: `nutr-pmc13493133`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jelectrocard.2025.154174`
- PMCID: `PMC13493133`
- Journal: Journal of electrocardiology

**Correction (2026-12-23): this audit was first published as reproducing cleanly; it now reports a finding.** The first version found that a Table 1 race column failed the arithmetic test, called it a likely swap of two cells, and removed it from the checks. It also left out smaller mismatches in sex and age and the difference between the abstract and the Results. These are now sealed. The two Table 2 checks are unchanged.

## Target Work & Canonical Source Anchors

- `pmc_pmc13493133` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13493133&retmode=xml` (SHA-256: `e542f08c11dac8809e482da64a5d4ace1a44402f1cd918c1be2557d3adc7d8c0`)

The paper analyses 9,188 participants of the ARIC cohort. Six ECG criteria each define a silent myocardial infarction, and Cox models relate each definition to later fatal or non-fatal infarction. Table 1 splits the same 9,188 people six ways, into those who met a criterion (Yes) and those who did not (No). Table 2 gives prevalence, incidence rates and hazard ratios. The six figures were not read, and no supplement was available.

## Audited Claims & Verbatim Quotes

- Results: "This analysis included 9188 participants (age at 4th ARIC visit was 62.6 (± 5.7) years, 56.9 % women, and 20.3 % African American)."
- Abstract: "This analysis included 9188 participants (57.4 % women, 20 % black, age 62.6 ± 6.0 years)".
- Table 1, race: "Afro-American 21.2 % 20.3 % 20.5 % 20.3 % 22.0 % 20.3 % 20.3 % 22.0 % 36.2 % 19.2 % * 23.2 % 20.3 %". Columns run Yes then No for each criterion.
- Table 1, sex: "Female 40.8 % 57.6 % 37.4 % 57.7 % * 35.7 % 56.9 % * 33.9 % 56.9 % * 55.9 % 57.6 % 53.7 % 56.8 %".
- Table 2, Model 2: "2.20 (1.33-3.63) 0.002" and "1.39 (0.80-2.40) 0.245".

## Deterministic Forensic Verification

Each Table 1 column contains everyone in the study. Weighting its Yes and No values by their printed group sizes must therefore return the cohort value. All values are printed to one decimal, so rounding can explain a gap of at most 0.1.

| Column (Yes n) | African American, cohort 20.3 % | Female, cohort 56.9 % | Mean age, cohort 62.6 |
| --- | --- | --- | --- |
| Standard MC MI (361) | 20.34 | 56.94 | 62.66 |
| Major Q wave only (295) | 20.31 | **57.05** | 62.65 |
| Standard serial Q (54) | 20.31 | **56.78** | **62.71** |
| Expanded serial Q (57) | **21.99** | **56.76** | **62.71** |
| Serial Q or ST/T (639) | 20.38 | **57.48** | 62.59 |
| Evolving BBB (75) | 20.32 | **56.77** | **62.72** |

The nine values in bold miss by more than 0.1, and each is a sealed check. The largest are the race value (1.69 points) and the female share in the serial Q or ST/T column (0.58 points). The others miss by 0.11 to 0.15.

The abstract and the Results give different shares of women, 57.4 % and 56.9 %, for the same 9,188 participants. That is sealed as a separate check.

Five further checks test the Yes-group female percentages against their group sizes. A share of 54 people must be a whole number divided by 54. The printed values 40.8 % (n = 361), 37.4 % (n = 295), 35.7 % (n = 54), 33.9 % (n = 57) and 53.7 % (n = 75) are not possible for those sizes. For example, 40 of 75 is 53.3 % and 41 of 75 is 54.7 %.

The two Table 2 checks agree. The midpoint of 1.33 to 3.63 is 2.198 on the log scale, printed 2.20. The midpoint of 0.80 to 2.40 is 1.386, printed 1.39. Each interval also agrees with its p-value on which side of 0.05 it falls.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed and recomputed cohort values](diagrams/mechanism.svg)

In the expanded serial Q column, the No group holds 9,131 of 9,188 people. For the cohort to be 20.3 %, that group has to be about 20.3 % as well. The printed value is 22.0 %. The neighboring standard serial Q column prints 20.3 % for a No group of 9,134, which is almost the same people. Replacing 22.0 with 20.3, or exchanging the two cells in the column, would remove the gap. Neither correction is confirmed by the paper.

The female share of 57.48 % in the serial Q or ST/T column is close to the abstract's 57.4 % and far from the Results value of 56.9 %. The other five columns are closer to 56.9 %. No single cohort value fits all six columns.

## Falsification Checks & Alternative Explanations

Missing data was tested first. The Methods exclude participants "with missing one or more of baseline cardiovascular disease (CVD) risk factors", and every column's groups sum to 9,188. In the race column, any weighting of 20.3 and 22.0 that returns 20.3 would have to ignore nearly everyone in the No group.

A different base for Table 1 is a second possibility. Every Yes percentage in the evolving BBB column fits a group of 82, not the printed 75, and five of six in the expanded serial Q column fit 59, not 57. The table may have been computed on a slightly different sample from the one named in its header. The paper does not say so, and it would not reconcile the columns with one another.

The other Yes-group percentages with the same problem are:

- Race: 21.2 (n = 361), 20.5 (295), 22.0 (54), 20.3 (57), 23.2 (75).
- Smoking: 17.9 (361), 16.9 (54), 16.9 (57), 13.4 (75).
- Hypertension: 56.6 (361), 55.4 (54), 55.9 (57), 61.0 (75).
- Statin use: 10.6 (361), 9.9 (295), 17.9 (54), 17.0 (57), 17.1 (75).
- Diabetes: 35.7 (54), 33.9 (57), 23.2 (75).

These 21 cells are the same defect in the same five columns, so one check per column was sealed.

Observations that may have an explanation, and are not sealed:

- The listed exclusions sum to 6,709, and 15,792 minus 6,709 is 9,083, not 9,188. Participants may fall into more than one category.
- The Crude and Model 1 p-values for evolving BBB (0.055 and 0.181) are higher than a symmetric interval implies (0.036 and 0.155). The intervals are not symmetric on the log scale, and the paper does not name its interval method.
- The abstract gives the standard deviation of age as 6.0 and the Results give 5.7. The abstract does not name the visit.
- One incidence interval is printed as "0.66 (0.49-0.0.86)" with a malformed upper bound. The Table 2 footnote lists HDL and omits study field center from Model 2, while the Methods do the reverse.

## Limitations & Scope of Verdict

The verdict concerns the description of the sample in Table 1, the abstract and the Results. The headline results are the prevalence range of 0.6 % to 7.0 % and the Model 2 hazard ratios. The six prevalence figures do equal their printed counts divided by 9,188. The hazard ratios are not computed from the Table 1 percentages. Nothing here shows that they are wrong, and they could not be re-estimated without participant data. If Table 1 was built on a different sample, the paper would need to say which sample the models used. Citation integrity was not assessed. This report does not state how any difference arose.
