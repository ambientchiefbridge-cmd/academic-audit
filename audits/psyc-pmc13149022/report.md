# Audit Report: The role of institutional trust in shaping the relationship between vaccine concerns and ongoing COVID-19 vaccination in a US national cohort.

- Work ID: `psyc-pmc13149022`
- Track: `psych-behavior`
- DOI: `10.1093/aje/kwag012`
- PMCID: `PMC13149022`
- Journal: American journal of epidemiology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13149022 (SHA-256 `459a3a80dc95674a614e031d2b57747f457ad12a408239a3067d682c61bd65da`). The study is a cohort analysis of 4,253 adults who had completed a primary COVID-19 vaccine series by October 2022, with outcome receipt of at least one additional dose from November 2022 to December 2023. Precheck reported three tables, one figure, and zero scanned NHST statistics, so the tables were opened before any release decision. They hold counts, printed percentages, risk ratios with 95% confidence intervals, and a relative excess risk due to interaction, all of which can be recomputed, so the paper was not released.

Run totals: 30 kernel checks were run, and all 30 were sealed. Nine are discrepancies (`chk-01`, `chk-02` and `chk-24` through `chk-30`) and 21 are clean. Value types: printed values come from the table text and the methods and results sentences; derived values are sums, percentages, and implied denominators that were computed from printed counts.

## Audited Claims & Verbatim Quotes

The primary claim is the adjusted risk ratio of 1.60 (95% CI 1.47 to 1.74) for having no vaccine concerns and receiving an additional dose, sealed as `chk-13`. The Table 1 cohort counts were checked in full for the total column, and the additional-dose column header was checked against its own counts. The Table 2 and Table 3 risk ratios were checked for log-scale midpoint symmetry. The methods sentence that anchors the ratio checks reads: "Crude and adjusted log-binomial regression models were used to estimate risk ratios (RRs) and 95% CIs." The Table 1 caption and the Table 3 caption both state the cohort size of 4,253.

## Deterministic Forensic Verification

Two column headers do not match their columns (tier 2).

- The additional-dose column header reads "( n = 2002)". The five age-group counts in that column are 364, 570, 412, 327 and 529, which sum to 2202 (`chk-01`). The printed Yes row for additional doses also reads 2202.
- The "No COVID vaccine concerns" column header reads "( n = 1238)". The five age-group counts in that column are 582, 833, 581, 414 and 602, which sum to 3012 (`chk-24`). The total column prints 3012 participants with no concerns and 1238 with concerns, so the header carries the count of the opposite group.

Eight printed percentages are 0.1 point above the value their counts give (tier 3).

| Check | Table 1 cell | Count / denominator | Exact % | Printed % |
|---|---|---:|---:|---:|
| `chk-02` | Age 65+, total | 793 / 4253 | 18.646 | 18.7 |
| `chk-25` | No additional dose, total | 1685 / 3887 | 43.350 | 43.4 |
| `chk-26` | One vaccine concern, total | 614 / 4250 | 14.447 | 14.5 |
| `chk-27` | Age 18-29, trusts public health institutions | 780 / 915 | 85.246 | 85.3 |
| `chk-27` | Age 30-39, trusts public health institutions | 1004 / 1196 | 83.946 | 84.0 |
| `chk-28` | College graduate, trusts healthcare providers | 2039 / 2838 | 71.846 | 71.9 |
| `chk-29` | Out of work, trusts public health institutions | 205 / 271 | 75.646 | 75.7 |
| `chk-30` | No prior infection, trusts public health institutions | 1484 / 1772 | 83.747 | 83.8 |

The value for `chk-25` is 43.3496 before rounding to three decimals. The denominators 3887 and 4250 are derived sums of the printed rows.

Seven Table 1 count blocks reproduce exactly with denominator 4,253 and were sealed as clean: gender, race/ethnicity, education, employment, prior infection, knowing someone who died of COVID-19, and ZIP-code political share (`chk-03` through `chk-09`). Fourteen ratio rows from Tables 2 and 3 pass the log-scale midpoint test and were sealed as clean (`chk-10` through `chk-23`).

Rows that were checked by hand and not sealed:

- Table 1 COVID vaccine concerns row. The printed 70.9% and 29.1% reproduce with the row total of 4,250, not 4,253 (3,012/4,253 = 70.8%). The row is marked with a missing-data symbol and its counts sum to 4,250, so the shortfall of 3 is a missing-data subgroup denominator.
- Table 1 row percentages in the no-concerns column. Eleven of them, such as 582 of 915 (printed 63.7%), miss when the full row total is used and reproduce when up to 3 participants are removed from the row. That matches the 3 participants with a missing concerns value, so these are footnote-explained.
- Table 1 chronic condition, barriers to care and urbanicity rows. Their row totals are 4,182, 4,067 and 4,026, and their total-column percentages reproduce with those totals. The shortfalls (71, 186 and 227 respondents) fall under the printed missing-data footnotes.
- Table 3 subgroup counts. Derived sums 79 + 336 = 415 and 193 + 222 = 415 match the Table 1 additional-dose count among participants with concerns, and 135 + 1,650 and 364 + 1,421 both equal 1,785, the no-concern count. The Table 3 percentages need denominators that are not printed, so these were not sealed.
- Table 3 relative excess risk due to interaction. Using the printed adjusted ratios, 2.77 - 2.38 - 2.07 + 1 = -0.68, which matches the printed value. For the provider-trust row, 1.67 - 1.48 - 1.02 + 1 = 0.17, against a printed 0.16. Rounding the four inputs gives a range of 0.155 to 0.185, so 0.16 is inside that range. Not sealed because the relative excess risk is not a kernel mode.
- Text against table. The text states 2,739 doubly exposed participants (64.4%) and 405 doubly unexposed participants (9.5%). Both reproduce from Table 1 (2,739/4,253 and 1,238 - 833 = 405, with 405/4,253 = 9.5%).

Near-threshold rows, listed in full:

- Table 2 crude risk ratio for no vaccine concerns, 1.71 (1.50 to 1.86). The kernel passed this row (`chk-10`) because its log-midpoint gap is 0.040 against a kernel tolerance of 0.051. The gap is well outside half a unit of rounding (0.005). Using derived counts from Table 1 (1,785 of about 2,777 without concerns and 415 of about 1,106 with concerns), the point estimate reproduces at 1.71, but a Wald log-binomial interval from those counts is about 1.58 to 1.86. The upper limit matches the printed 1.86, and the lower limit does not match the printed 1.50. The paper does not state the variance method for the crude models, and the denominators are derived from rounded percentages, so this row is recorded as near-threshold.
- Table 3 within-stratum ratio for provider trust, 1.63 (1.46 to 1.82). The derived value from 1.67 and 1.02 is 1.64. Given the rounding of those inputs the range is 1.624 to 1.650, so 1.63 is inside it.
- Table 1 age row, if the denominator were 4,250. The 18.7% value reproduces at 4,250 (793/4,250 = 18.66%). That rerun is an alternative only. The education and employment percentages reproduce at 4,253 and fail at 4,250, so 4,250 is not the table's denominator.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The diagram shows how the header and age-row discrepancies were reached. The additional-dose column is internally consistent when the header is read as 2202. The age-group counts, the Yes row, and the printed 56.7% share of 3,887 (the Yes and No totals, 2,202 + 1,685) all agree. The implied denominators for the age-row percentages (818, 1,100, 705, 526 and 738, derived) sum to 3,887, and the implied No counts (454, 530, 293, 199 and 209, derived) sum to the printed 1,685. No printed subgroup combination yields 2002, so the header is the value that does not reconcile.

The no-concerns header would agree with its column if it read 3012. The printed row percentages also describe people without concerns: 582 of 915 participants aged 18-29 is close to the printed 63.7%.

All eight percentage misses share one pattern. Each exact value lies just below a rounding midpoint, between 0.045 and 0.050 above the lower tenth. Rounding it first to two decimals and then to one gives the printed value every time (for example, 18.646 to 18.65 to 18.7). The paper does not describe its rounding steps, so this is an inference.

For the age column, the printed 18.7% is consistent with counts from 793.2 to 797.4 at N = 4,253 (the window 18.65% to 18.75%). The printed count of 793 sits just below that window, and the printed total of 4,253 is consistent with the age-group counts, so the percentage is the value that does not reproduce. The percentage that the printed count and N imply is 18.6. A count of 794 would give 18.7%, but the column would then sum to 4,254, not the printed 4,253.

The kernel accepts a one-decimal percentage when the exact value rounds to it. The eight exact values fall outside that window by 0.0004 to 0.004 points. No ratio check moves when any of these discrepancies is removed, because the ratio checks use only printed risk ratios and confidence bounds.

## Falsification Checks & Alternative Explanations

For `chk-01`, the falsification fields are the matched context (the Yes row and the 3,887 total) and the alternative explanation that no subset of printed age counts gives 2002. Neither gives 2002. For `chk-24`, missing data was considered: only 3 participants lack a concerns value, far fewer than the gap of 1,774.

For `chk-02`, the table footnotes were read. They give missing-data bands of less than 1%, 5% and 10%, and they attach to variables that have missing values. The age variable has no missing-data symbol, and its counts sum to the full 4,253, so the footnote does not explain the 18.7% value. The denominator alternative of 4,250 was rerun and reproduces the value. It is not accepted as the explanation because the same table's education and employment rows reproduce only at 4,253.

For `chk-25` through `chk-30`, the row totals or printed row sums were used as denominators. The trust columns carry no missing-data symbol, and their printed chi-square p-values for age (.3493) and prior infection (.6912) reproduce with the full row totals, so missing trust data does not explain those misses.

Benign alternatives that the paper does not rule out were considered. For the ratio rows, a profile-likelihood interval would be asymmetric, which the kernel would not flag if the method were disclosed; the methods state log-binomial models only, so no disclosure is present. For the counts, a different denominator was considered for every row that failed, as described above.

## Limitations & Scope of Verdict

The audit covers the three printed tables, the methods sentence, and the risk-ratio and interaction values in the results text. It does not include the supplement, which is not in the cached source, or the deposited data set. The adjusted risk ratios depend on covariate models that cannot be refitted from the printed tables, so they were checked only for log-scale arithmetic. The verdict is FINDING_CONFIRMED on the basis of two mismatched column headers and eight minor percentage misses, all in descriptive Table 1 and none shown to affect the headline ratios. The verdict does not address causation, the study design, or the choice of covariates.
