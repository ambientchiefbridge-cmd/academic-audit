# Audit Report: Effects of integrated chronic care models on hypertension outcomes and spending: a multi-town clustered randomized trial in China.

- Work ID: `appl-pmc5346199`
- Track: `applied-econ`
- DOI: `10.1186/s12889-017-4141-y`
- PMCID: `PMC5346199`
- Journal: BMC public health (2017)

## Target Work & Canonical Source Anchors

- `pmc_pmc5346199` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5346199&retmode=xml` (SHA-256: `4a486aeea29b449a04cb0698dff6e46297f1fc384df70037ee644f4d27c8d5ba`)

The study is a clustered randomized trial in six rural towns of Qianjiang county, China. Two towns received an integrated care model (Group 1), two received the integrated care model with provider-level financial incentives (Group 2), and two were controls. The main-text sample flow is 1800 sampled patients (300 per town), 1641 who consented, 1408 with valid baseline surveys and 1245 with valid end-point surveys. Inpatient claims cover 5789 registered hypertensive patients across ten 5-month periods, giving the 57,890 person-period observations printed in Table 4. The audit used the JATS full text in the source snapshot listed above. The paper prints Table 1 (town characteristics), Table 2 (baseline comparisons), Table 3 (systolic blood pressure difference-in-differences) and Table 4 (hospitalization and spending models). Figures 2 and 3 were not read for numeric values.

## Audited Claims & Verbatim Quotes

Seven claims were audited. Six are interval claims in the main text or abstract that restate a coefficient from Table 3 or Table 4. One is a sample-flow denominator claim in the Methods section. The verbatim quotes are carried in the locator of each check in `proof.json`. In summary, the sample-flow sentence states 1800 sampled, 1641 agreed (91.2%), 1408 with valid baseline data (85.8%) and 1,245 (75.9%) with valid end-point data. The integrated care blood pressure effect is stated as 1.93 mmHg (95% CI 0.063-3.8). The financial incentive blood pressure effect is stated as 1.76 mmHg (95% CI 0.73-2.79). The integrated care hospitalization effect is stated as 0.17 percentage points (95% CI 0.094-0.24), and the financial incentive effect as 0.096 percentage points (95% CI 0.029-0.16). The spending effects are stated as $9.40 (95% CI 6.16-12.64) and $5.21 (95% CI 2.55-7.86).

## Deterministic Forensic Verification

Each check below is a REPRODUCED_CLEAN verdict. Printed values come from the text or table cited. Derived values were computed by the auditor from printed values using the normal critical value 1.96, since no degrees of freedom are printed.

1. Sample-flow denominators (`supplement_conservation`, denominator_conservation). Printed counts 1800, 1641 and 1408 and 1245 with printed percentages 91.2, 85.8 and 75.9. Derived: 1641/1800 = 91.17, 1408/1641 = 85.80, 1245/1641 = 75.87. All three percentages reproduce at one decimal. The 159 non-consenting and 233 consented-but-invalid counts are derived by subtraction and are labelled as such in the params. The subgroups 1408, 233 and 159 sum to 1800.
2. Systolic blood pressure, integrated care (`regression_consistency`). Printed coefficient -1.93 and printed SE 0.95 (Table 3, column 2). Derived interval -3.79 to -0.068. Printed interval 0.063 to 3.8 in magnitude. The printed SE carries a half-unit of 0.005, so the lower magnitude can lie between 0.058 and 0.078, and 0.063 falls inside that range.
3. Systolic blood pressure, financial incentives (`regression_consistency`). Printed coefficient -1.76 and printed SE 0.53 (Table 3, column 2). Derived interval -2.80 to -0.72. Printed interval 0.73 to 2.79. Allowing the half-unit on coefficient and SE, the lower magnitude ranges from 0.706 to 0.736 and the upper from 2.784 to 2.814, so both printed endpoints fall inside those ranges.
4. Hospitalization rate, integrated care (`regression_consistency`). Printed coefficient -0.00167 and printed SE 0.000373 (Table 4, column 1, fraction units). Derived interval in percentage points 0.0939 to 0.2401, matching the printed 0.094 to 0.24.
5. Hospitalization rate, financial incentives (`regression_consistency`). Printed coefficient -0.000955 and printed SE 0.000338 (Table 4, column 2). Derived interval 0.0293 to 0.1617 percentage points, matching the printed 0.029 to 0.16.
6. Total inpatient spending, integrated care (`regression_consistency`). Printed coefficient 9.398 and printed SE 1.654 (Table 4). Derived interval 6.156 to 12.640, matching the printed 6.16 to 12.64.
7. Total inpatient spending, financial incentives (`regression_consistency`). Printed coefficient -5.208 and printed SE 1.354 (Table 4). Derived interval 2.554 to 7.862 in magnitude, matching the printed 2.55 to 7.86.

Derived t statistics from the printed coefficient and SE: -2.03 (blood pressure, integrated), -3.32 (blood pressure, financial), -4.48 (hospitalization, integrated), -2.83 (hospitalization, financial), 5.68 (spending, integrated) and -3.85 (spending, financial). The check outputs for checks 2 to 7 are carried in `proof.json`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three steps used: printed values from the paper, recomputed intervals from printed coefficients and standard errors, and the comparison within printed rounding. No counterfactual value was needed to reproduce a printed figure, because every printed interval reproduces within its rounding bounds.

For the integrated care blood pressure interval, the printed endpoints imply a standard error of about 0.953 (derived as (3.8 - 0.063) / (2 x 1.96)), which lies inside the printed SE rounding range of 0.945 to 0.955. The derived normal-approximation p value for that coefficient is 0.042. The text states p < 0.001 for the same coefficient, and the table note defines ** as p < 0.05. Because the derived p value remains below 0.05, the significance decision at the 0.05 level is unchanged. This mismatch is recorded as a discrepancy and is not counted as a finding.

Derived percentages of baseline reproduce the text within rounding: 1.93/149.3 = 1.29 percent (text 1.3 percent), 1.76/149.3 = 1.18 percent (text 1.2 percent), 9.40/70.89 = 13.26 percent (text 13.3 percent), and 5.21/65.68 = 7.93 percent (text 7.9 percent). These are derived from printed values and were not counted as checks.

## Falsification Checks & Alternative Explanations

The tests used the printed coefficients, printed standard errors and printed intervals only. The first alternative explanation for any mismatch is the critical value. Table 3 uses robust standard errors and Table 4 uses bootstrap standard errors, and neither the degrees of freedom nor the bootstrap replication count is printed. The normal critical value 1.96 was used. For these sample sizes the t and normal critical values are close, but the bootstrap standard errors are not reproduced here. A second alternative is rounding of the printed coefficient. The half-unit bounds were applied, and every printed interval reproduced inside them.

Discrepancies seen but not counted, following the audit rules:

- Blood pressure, integrated care: text p < 0.001 against a derived p of 0.042 and a table note of ** (p < 0.05). The significance decision is unchanged.
- Observation count: Table 3 reports 19,965 observations for the December 2011 start and 16,221 for the June 2012 start. The text says BP measures were available for 1,245 randomly selected patients and refers to 16 measures. If each patient contributed at most one observation per measure, the ceiling is 19,920, and the printed 19,965 is 45 above it. The number of measurement occasions per patient and the panel construction are not stated, so this is not counted.
- Town population: the text says the average town population is approximately 18,000. The six towns in Table 1 sum to 134,693, a mean of 22,449. The text refers to Qianjiang's 24 rural towns, so the comparison may not be like for like. Not counted.
- Income: the text says average annual income per capita is under USD 480. Table 1 prints values in CNY, and the paper does not print an exchange rate, so the two figures were not compared.
- Table 2 differences: all printed difference columns reproduce within rounding, but no per-group standard deviations or group sizes are printed, so the baseline distribution test could not be run. Not counted.
- Table 3 and Table 4 stars: the printed stars are consistent with the derived normal p values at the thresholds in each table note. No printed t statistic or p value sits in those cells, so the stars were not used as a check.

Alternative explanations that the printed material cannot rule out include clustering at the town level. With six towns randomized in two clusters of three, the robust and bootstrap standard errors may not capture town-level variation fully. This concerns inference rather than arithmetic, and it was not tested.

## Limitations & Scope of Verdict

The verdict covers the seven checks listed above and nothing else. It rests on printed text, tables and the sample-flow sentence in the main text. No supplementary material was present in the cache and no person-level data were available, so the coefficients were not re-estimated. Figure values for quality-of-life changes (Figure 3) and the blood pressure trend (Figure 2) were not read or recomputed, so no claim in this report depends on a figure image.

The interval checks use the normal critical value, so a small difference from the authors' t or bootstrap intervals would not appear at the printed precision. The sample-flow checks rely on counts that the paper prints, with two counts derived by subtraction. The REPRODUCED_CLEAN verdict means that the printed arithmetic in the audited checks is internally consistent within printed rounding. It does not assess the causal design, the randomization procedure, the choice of outcome measures, or whether the estimates would hold with other specifications.
