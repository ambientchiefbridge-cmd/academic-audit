# Audit Report: Second versus first wave of COVID-19 deaths: Shifts in age distribution and in nursing home fatalities.

- Work ID: `appl-pmc7875012`
- Track: `applied-econ`
- DOI: `10.1016/j.envres.2021.110856`
- PMCID: `PMC7875012`
- Journal: Environmental research

## Target Work & Canonical Source Anchors

- `pmc_pmc7875012` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7875012&retmode=xml` (SHA-256: `3ad75c5b9c875a713a5a2bfb8c155f0f70ef22e12546c64cf15bbffb1dfad37b`)

The target is Ioannidis, Axfors and Contopoulos-Ioannidis, published in Environmental research in 2021. The study is an ecological comparison of COVID-19 death counts drawn from national situational reports. Table 1 lists 14 countries whose first-wave and second-wave death counts were separated at a trough between June 1 and August 28, 2020. Table 2 gives the age-group counts and printed percentages for the first wave (FW) and second wave (SW) in those 14 countries, using the cut-offs below 50, 50 to 69, and 70 or above. Table 3 gives nursing-home resident deaths for 11 countries. Figures 1 and 2 display random-effects pooled prevalence ratios. The canonical source is the PMC JATS full-text XML cached at retrieval (2026-12-15T10:18:45Z). This audit used the printed tables in that XML. The figure images were not read, and no value read from a figure is used as an input. The supplementary tables cited in the text were not examined.

## Audited Claims & Verbatim Quotes

The audit tested the arithmetic of the printed Table 2 and Table 3 and the pooled estimates stated in the text. The text states that "the summary prevalence ratio was 0.81, 95% CI 0.71–0.92" for deaths under 50 among all deaths (Figure 1a), with "I2 = 82%". It states "0.96 (95% CI 0.86–1.06)" for the share among deaths under 70 (Figure 1b), with "I2 = 73%". For nursing-home deaths it states prevalence ratios "0.36 to 0.78" for eight countries with reduced shares, and "prevalence ratio 2.9, 95% CI 2.1–3.9" for Australia. It also states that there were "no significant differences in Denmark and Norway".

The Table 2 quote used as the source anchor for the first-wave check reads "Austria # 3 (0.5) 35 (5.4) 607 (94.1) 19 (0.3) 365 (5.9) 5799 (93.8) 645 6183". The methods quote used for both checks reads "When data were not provided for the cut-offs of 50 and 70 years for COVID-19 deaths, we used the closest cut-offs available provided it was not more than 5 years off (45 and 65 years)."

## Deterministic Forensic Verification

Two substantive checks were run with the contingency kernel. Each check covers all 14 countries for one wave, so each row is a country and each column an age group.

- chk-1 (FW, 14 rows by 3 age groups): every row sum equals the printed total first-wave count. All 42 printed first-wave percentages reproduce at one decimal from their count and the printed row total.
- chk-2 (SW, 14 rows by 3 age groups): every row sum equals the printed total second-wave count. 40 printed second-wave percentages were included, and all 40 reproduce at one decimal. Two printed percentages were left out of the list, as described in the discrepancy section below.

Derived values, not counted as checks. I recomputed the pooled prevalence ratios from the Table 2 counts with a DerSimonian-Laird random-effects model on the log scale. For deaths under 50 among all deaths (Figure 1a), the pooled ratio is 0.807 (95% CI 0.708 to 0.919) with I2 = 81.9%, against the printed 0.81 (0.71 to 0.92) and I2 = 82%. For deaths under 50 among deaths under 70 (Figure 1b), the pooled ratio is 0.956 (0.863 to 1.060) with I2 = 72.5%, against the printed 0.96 (0.86 to 1.06) and I2 = 73%. These two values are derived, so they are not counted as checks.

From Table 3 I derived each country's nursing-home share and prevalence ratio with a log-scale 95% confidence interval. Australia's ratio is 2.86 (2.10 to 3.90), which matches the printed 2.9 (2.1 to 3.9). The eight countries with a lower second-wave share have ratios from 0.357 (France) to 0.783 (Sweden), which matches the printed range 0.36 to 0.78. The Denmark ratio is 1.106 (0.968 to 1.263) and the Norway ratio is 1.042 (0.906 to 1.198), so neither interval excludes 1, consistent with the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chain runs from the printed table cells to the recomputed row totals and percentages, and then to the pooled and per-country ratios. The counted checks test only the first two steps. The pooled and ratio results are derived and are reported for comparison with the text.

Rounding bounds for the cells that were not counted are as follows. Each printed percentage is a one-decimal value, so it is consistent with the count and denominator only if the exact percentage lies in the half-open interval from the printed value minus 0.05 to the printed value plus 0.05.

- Belgium, SW 50 to 69: printed 5.9, exact 638/10,613 = 6.011. The printed value requires an exact value in [5.85, 5.95), so the exact value is 0.061 points above the upper bound.
- Switzerland, SW 70 or above: printed 92.5, exact 5,791/6,264 = 92.449. The printed value requires an exact value in [92.45, 92.55), so the exact value is 0.001 points below the lower bound.
- UK, Table 3 second wave: printed 20.0, exact 7,438/37,710 = 19.724. The printed value requires an exact value in [19.95, 20.05), so the exact value is 0.226 points below the lower bound.

For the UK cell, the printed count with the printed denominator would reproduce 20.0 only if the count were between 7,524 and 7,560. Keeping the printed count of 7,438, the printed value would reproduce only if the denominator were between 37,098 and 37,283. Neither alternative appears in the printed tables.

## Falsification Checks & Alternative Explanations

Age-group labels. For Austria, Belgium, France, the UK and the USA, a table footnote states that the age groups are below 45, 45 to 64, and 65 or above, while the column headings read below 50, 50 to 69, and 70 or above. The methods text describes the substitution of 45 and 65. The count sums and percentages reproduce under the printed labels, so the labelling does not affect the arithmetic checks. It does affect how the 50-year cut-off should be read for those five countries.

Wave boundaries differ between tables. Table 3 uses first-wave end dates from June 1 to June 23, 2020, taken from the June 26 report. Tables 1 and 2 use trough dates between June and August. The two analyses therefore do not share one wave boundary.

Cross-table totals. The age-known first-wave totals in Table 2 exceed the first-wave totals in Table 1 for Sweden (5,821 against 5,739) and for Ukraine (781 against 735). The Table 1 footnote says that the most proximal date with data was used when the trough date was unavailable. That may explain the difference, but the printed tables do not confirm it.

Text against Table 1. The text states that second-wave deaths exceeded first-wave deaths in all countries with eligible data except Spain and Sweden. Table 1 shows the same pattern for the UK: 56,653 deaths in the first wave and 32,590 in the second. This sentence does not match Table 1 and is reported here only.

## Limitations & Scope of Verdict

The verdict is limited to the printed arithmetic of Table 2 and the derived pooled and nursing-home values. It does not assess the data sources, the classification of nursing-home deaths, or the causal explanations offered in the discussion. Two checks were counted, which is the minimum for a clean verdict. Both use the same Table 2 and differ only in wave, so they are a narrow basis for the verdict.

The figure images were not read. The per-country prevalence ratios in Figures 1 and 2 were not compared with the derived values. The pooled values were reproduced from the table counts with a DerSimonian-Laird estimator, which may differ in detail from the software used by the authors. The supplementary tables were not examined. The citation-integrity pass in the precheck returned an HTTP 429 error, so references were not screened for retractions in this audit.

The discrepancies listed above were not counted. The Belgium and Switzerland cells and the UK Table 3 cell miss their rounding intervals, and the cross-table, wave-boundary and text observations are reported for the reader. No discrepancy listed here is counted as a finding.
