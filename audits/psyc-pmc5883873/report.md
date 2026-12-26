# Audit Report: Evaluating the reliability and validity of SF-8 with a large representative sample of urban Chinese.

- Work ID: `psyc-pmc5883873`
- Track: `psych-behavior`
- DOI: `10.1186/s12955-018-0880-4`
- Journal: Health and quality of life outcomes (2018)
- PMCID: `PMC5883873`

## Target Work & Canonical Source Anchors

- `pmc_pmc5883873` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5883873&retmode=xml` (SHA-256: `6f5ddf52520b063e9cb0ad62f5d732d111d34945ee75f615420d0fbf4efdb04f`)

The study is a psychometric analysis of the Chinese version of the eight-item Short Form (SF-8) health survey. It uses a telephone random-digit-dial sample of 10,885 adults in 35 mainland Chinese cities, surveyed in 2017. The sample was split in half: the first half was used for exploratory factor analysis and the second for confirmatory factor analysis, as described in the Methods. The paper reports sample counts (Table 1), item statistics (Table 2), exploratory loadings (Table 3), confirmatory fit indices (Table 4) and known-groups effect sizes (Table 5).

## Audited Claims & Verbatim Quotes

Ten checks were sealed in `proof.json`.

Four sample-count blocks in Table 1 (age, gender, education and income) were checked as one-row contingency tables against the sample total printed in the Methods (10,885). Each block sums to 10,885, and each printed percentage equals the exact value rounded to one decimal.

Three text-to-table comparisons were sealed as findings:

1. The Results give the three-factor CFI as 0.94: "Out of the 3 models, the 3-factor model had the best model fit (SRMR = 0.04; RMSEA = 0.09; CFI = 0.94; NFI = 0.96)." Table 4 prints the three-factor CFI as 0.96. Check C05.
2. The Results state: "The scores ranged from 51.0–57.5." Table 2 prints sub-scale means between 49.2 (RE) and 56.8 (BP). The text lower bound is 1.8 points above the table minimum (check C06), and the text upper bound is 0.7 points above the table maximum (check C07).

Three further findings compare Table 4 with the Methods. The Methods state that the data "were randomly split into two equal halves" and that the confirmatory analysis "was performed with the other half of the data". Table 4 prints chi-square (df) and RMSEA for the three models: 4127.9 (19) with 0.14, 1887.5 (17) with 0.10, and 1291.4 (13) with 0.095. Checks C08 to C10.

## Deterministic Forensic Verification

Checks run: 10 sealed (4 contingency checks that reproduce, 3 matched text-to-table comparisons that do not, and 3 RMSEA recomputations that do not). Overall verdict: FINDING_CONFIRMED.

Tolerance applied to matched comparisons: the sum of half a unit of the printed decimal on each side. At two decimals the tolerance is 0.01; at one decimal it is 0.1.

- C05, CFI: text 0.94, Table 4 0.96. Gap 0.02, which exceeds 0.01. Mismatch.
- C06, lower range bound: text 51.0, Table 2 minimum 49.2. Gap 1.8, which exceeds 0.1. Mismatch.
- C07, upper range bound: text 57.5, Table 2 maximum 56.8. Gap 0.7, which exceeds 0.1. Mismatch.
- C08 to C10, RMSEA. RMSEA is the square root of (chi-square minus df) divided by (df times (N minus 1)). Half of 10,885 is 5,442 or 5,443. At N = 5,443 the three models give 0.199, 0.142 and 0.134, against the printed 0.14, 0.10 and 0.095. The gaps are 0.059, 0.042 and 0.039. At N = 10,885 the same inputs give 0.1410, 0.1005 and 0.0951, which round to the printed values. Mismatch with the stated half sample in all three.
- C01 to C04, Table 1 blocks: counts sum to 10,885 in every block (age 10,885; gender 10,885; education 10,885; income 10,885). Percentages reproduce at one decimal: age 42.9, 31.7, 16.2, 5.6, 3.5; gender 52.5, 47.5; education 2.8, 7.3, 28.9, 55.0, 6.0; income 26.5, 30.2, 28.4, 10.6, 4.3.

Computed and not sealed:

- Income below 5,000 CNY: (2884 + 3291) / 10885 = 56.73%, which matches the text figure of 56.7%. A sum of two printed counts cannot be bound to a single contingency cell, so it is listed here and not sealed.
- Text SRMR for the one-factor model (0.07) against Table 4 (0.06): the gap is 0.01, inside the matched tolerance. Not a finding.
- Text RMSEA for the three-factor model (0.09) against Table 4 (0.095): a true value between 0.0945 and 0.0950 rounds to both printed values. Not a finding.
- Text effect size range for PF, RP and BP at ages 20 to 30 (0.54 to 0.60) against Table 5 (minimum 0.53): gap 0.01, inside tolerance. Not a finding.
- Overall alpha 0.85 and alpha-if-removed range 0.81 to 0.85: matches the printed column in Table 2.
- Item-total correlations: all above 0.5 except VT (0.39), matching the text.
- Highest ceiling effect 72.4% (RP): matches Table 2.
- Sample count 10,885: the Abstract and Methods print the same value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three text-to-table comparisons and the four Table 1 blocks. For the CFI comparison, the text value equals the printed two-factor CFI (0.94), which is one possible explanation for the difference. This is a description of the printed numbers and not an inference about how the text was produced.

Sensitivity: under the table values, the three-factor model still has the highest CFI of the three models (0.96, against 0.94 and 0.87). The ranking is therefore the same. Under the table values the sub-scale mean range becomes 49.2 to 56.8. The paper's conclusion that the two-factor structure is reasonable does not depend on the range.

The RMSEA result depends only on N. If the analysis used all 10,885 respondents, the printed RMSEA values are correct and the split-sample description does not apply to the confirmatory analysis. If it used half, as described, the RMSEA values would be 0.199, 0.142 and 0.134, and the paper's own cut-off (above 0.10 is poor fit) would place all three models in the poor range. The printed numbers do not settle which statement is wrong, so the headline impact is recorded as unclear.

## Falsification Checks & Alternative Explanations

For each mismatch, the alternative explanations checked were rounding (ruled out, since each gap exceeds the tolerance), a different model or population in the text (the text uses the same model label and scale as Table 4 for the CFI, and the same Table 2 footnote for the means), and a subset for the range. The paper does not describe a second CFI analysis or a subset for the range, so neither alternative is supported by the printed text.

For the RMSEA values, the alternatives checked were the N and N minus 1 forms (they differ by less than 0.0001 here), rounding (each gap is at least 0.039) and a two-group form (the paper describes a single-group analysis). No footnote to Table 4 gives a different sample size.

For the Table 1 blocks, the alternative denominator was the sum of each block. Each block sums to the printed total, so the printed total is the denominator that reproduces the percentages.

Not sealed, with reasons:

- AIC values in Table 4. AIC minus chi-square is 34.09 (one-factor), 37.96 (two-factor) and 46.05 (three-factor). Under maximum likelihood the step from one to two factors should add 4 (two times the change in free parameters, which is 2), but the observed step is 3.87, with uncertainty of about 0.06. The estimator is not stated, so the identity cannot be tested deterministically.
- Cohen's d values in Table 5 and Cronbach's alpha in Table 2 cannot be recomputed from printed values, because group means, SDs and item covariances are not printed.
- EFA loadings in Table 3 cannot be recomputed because the correlation matrix is not printed.

## Limitations & Scope of Verdict

The verdict covers 10 sealed checks: 4 that reproduce and 6 mismatches. It does not cover statistics that need the underlying data (Cronbach's alpha, item-total correlations, Cohen's d, the EFA and the AIC). The supplementary material and the underlying survey data were not in the cached source and were not read. Nothing in this report asserts intent. Each mismatch is a difference between printed values, or between printed values and the sample the Methods describe, in the same paper. Its cause cannot be determined from the paper alone.
