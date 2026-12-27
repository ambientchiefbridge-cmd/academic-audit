# Audit Report: Physical multimorbidity, health service use, and catastrophic health expenditure by socioeconomic groups in China

- Work ID: `psyc-pmc7241981`
- Track: `psych-behavior`
- DOI: `10.1016/s2214-109x(20)30127-3`
- PMCID: `PMC7241981`
- Journal: The Lancet. Global health (published 2020-05-21)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC7241981 (`pmc_pmc7241981`, `jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7241981&retmode=xml` with SHA-256 `3daba5b66fdfb13922abf9596d65fa21339410fadb44be8c364297127deed324`. The source snapshot was taken on 2026-12-19.

The study is a population-based panel analysis of three waves (2011, 2013, 2015) of the China Health and Retirement Longitudinal Study. Of 17,708 baseline respondents, 11,817 were eligible for analysis, as the Findings paragraph states. The authors fit random-effects logistic regression models for physical multimorbidity and catastrophic health expenditure and random-effects negative binomial regression models for outpatient visits and inpatient hospital days. Each model is adjusted for age, sex, marital status, education, residence, socioeconomic quartile, health insurance and economic development region. The main tables are Table 1 (adjusted odds ratios for multimorbidity) and Table 2 (adjusted incidence rate ratios and odds ratios for health service use and catastrophic expenditure). The supplementary appendix was not retrieved, so its over-dispersion test and sensitivity analyses are outside this audit.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit tested every printed ratio in Tables 1 and 2 against its own confidence interval. Table 2 gives the number of non-communicable diseases as a printed adjusted incidence rate ratio for outpatient visits, with the printed interval quoted here verbatim: "1·29 (1·27–1·31)". The Group 5 cell for inpatient hospital days is quoted verbatim as printed: "1·70 (1·45–1·20)", with the interval shown in the source as 1·45 to 1·20.

The Findings paragraph states "odds ratio 2·93, 95% CI 2·71–3·15" for age, "2·70, 2·04–3·57" for women and "1·50, 1·24–1·82" for quartile 4. Each of these reproduces the printed Table 1 values exactly. The Findings also state that 7320 (61·9%) of 11,817 eligible participants had physical multimorbidity and that 5766 (48·8%) were male. Recomputed by hand, 7320/11817 is 61.94% and 5766/11817 is 48.79%, which match the printed one-decimal values. The non-multimorbid count is not printed, so the first figure was not sealed as a kernel check.

## Deterministic Forensic Verification

The ratio kernel ran on every printed odds ratio and rate ratio with a printed interval: 18 cells in Table 1 and 57 cells in Table 2, 75 in total. Each was tested for point containment and for the symmetry of the interval on the log scale. Of these, 74 passed and 1 failed.

Twenty-one checks were sealed. Ten passing Table 1 cells and ten passing Table 2 cells were taken in table order, and the failing cell was sealed as a finding. The remaining 54 passing cells were run and passed but were not sealed because of the per-table cap of ten passing rows.

The failing cell is Table 2, Group 5 (most deprived), inpatient hospital days, printed as 1.70 with interval 1.45 to 1.20. The printed upper limit is 0.50 below the estimate, so the interval does not contain the point estimate. The kernel reports both the inverted bounds and the point outside the interval. The overall verdict is therefore FINDING_CONFIRMED.

Two passing cells sat closest to the asymmetry threshold. Table 2 cells 1.17 (1.15–1.20) and 1.14 (1.12–1.17) gave asymmetry statistics of 0.37, against a flag threshold of 0.35. Both passed because their intervals overlap under rounding, and both are among the sealed checks.

Printed p values were compared with the p implied by each interval under a Wald construction, over the full rounding box of the printed estimate and limits. Of 46 printed p values in Tables 1 and 2, 45 fall within rounding of the implied range. One does not: Table 2, residence rows, catastrophic health expenditure, 1.29 (1.12–1.48) with printed p 0.0010, whose implied range is 0.00018 to 0.0006. The paper does not state its confidence-interval method, so this difference was not sealed and is listed as unsealed.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows the path from the canonical source to the kernel check and to the finding. The finding rests on printed values alone. The printed estimate is 1.70 and the printed lower limit is 1.45. Under the symmetric log-scale construction used in the paper's random-effects models, the upper limit consistent with those two values and the half-unit rounding bounds lies between 1.97 and 2.01. The log-scale midpoint of the printed limits (1.45 and 1.20) is 1.319, 0.38 below the printed estimate.

The printed p value below 0.0001 is consistent with an upper limit near 2.0. At an upper limit of 1.99 the Wald p value computed here is 5.0e-11. The discrepancy therefore lies in the printed upper limit rather than in the significance decision. These implied values are computed from the printed numbers. They are not read from any figure.

## Falsification Checks & Alternative Explanations

The kernel was rerun with the asymmetric-method flag set, as a benign alternative in which the paper uses a non-Wald interval. The containment anomaly remained, because no interval construction places a point estimate outside its own interval. Swapping the two printed limits gives 1.20 to 1.45, which also excludes 1.70. Rounding of all three printed values cannot move 1.70 inside an interval whose upper limit is 1.20. The Group 5 inpatient-days ratio is not quoted in the Findings or the methods text. The Findings statement that effects were similar across socioeconomic groups concerns the direction and significance of the estimates, and the printed estimate and p value in this cell are unaffected by the upper limit.

Setting the asymmetric-method flag can only remove the asymmetry anomaly, so every passing row remains passing under it. No other row failed. The unsealed p-value difference in the residence rows of Table 2 was not sealed because its outcome depends on an interval method the paper does not state.

## Limitations & Scope of Verdict

The verdict is limited to the printed numbers in Tables 1 and 2 and to the Findings paragraph. No person-level data, model code or supplementary appendix was retrieved, so the covariate models, the over-dispersion test and the sensitivity analyses were not recomputed. The per-table cap left 54 passing ratio cells unsealed, which are reported as passing but not sealed. The finding concerns one printed upper limit. It does not assess whether the underlying model estimate is correct, and no inference about the cause of the printed value is made.
