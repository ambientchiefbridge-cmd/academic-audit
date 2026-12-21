# Audit Report: Artificial intelligence chatbots as a source of virtual social support: Implications for loneliness and anxiety management.

- Work ID: `psyc-pmc12309430`
- Track: `psych-behavior`
- DOI: `10.1111/nyas.15400`
- PMCID: `PMC12309430`
- Journal: Annals of the New York Academy of Sciences (published 26 June 2025 per the JATS record)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC12309430 (`pmc_pmc12309430`, `jats_xml`, SHA-256 `446f13494e1bf28f36d4ccf68da75a95c78df6cf24954db4944787c4e091fae3`). The article reports a two-by-two online experiment with an AI chatbot. A pilot study used N = 96 participants recruited from Prolific. The main study reports a final sample of N = 140 with cell sizes of 40, 31, 34 and 35. The JATS record contains one table (Table 1, measurement-scale descriptive statistics and correlations) and no figures. One supplement is linked, an OSF deposit at https://osf.io/gz2a4/. That deposit was not retrieved, so no raw data were available to this audit. Precheck found no retracted references and no prior-scrutiny notices. The citation-integrity lookup returned HTTP 429 (rate limited), so zero references were checked.

## Audited Claims & Verbatim Quotes

The audited statistics are the manipulation-check t tests (df = 138), the four interaction F tests (df = 1, 136), the omnibus regression F (df = 3, 136), the pilot manipulation-check t test (df = 94), and the Table 1 correlation matrix. Each quoted fragment was located with `desk.py quote` and is stored in `proof.json` as a verified source locator. Representative fragments are "( t (138) = 0.97, p = 0.33)" for the manipulation check on emotional validation, "( F (1, 136) = 0.08, p = 0.78" for the interaction on emotional validation, "( F (3, 136) = 32.14, p < 0.001" for the omnibus regression, "( t (94) = 11.15, p < 0.001, d = 1.43)" for the pilot, and the Table 1 row beginning "QSS 3.59 1.98 0.96 1 0.89" for the correlation matrix. Printed values are taken from the article text. Values marked derived below were computed in this audit from the printed values.

## Deterministic Forensic Verification

Rows run: 11. Rows sealed: 11. Ten rows are `nhst` checks that recompute a two-tailed p from a printed t or F statistic and its degrees of freedom. One row is a `correlation_matrix_forensics` positive semi-definite (PSD) check on the Table 1 correlations. Each `nhst` row was run at the printed precision of its p value (two decimals for the manipulation-check and interaction p values, three decimals for the inequality p values). Recomputed p values are derived.

| Check | Printed | Derived two-tailed p (4 dp) | Result |
|---|---|---|---|
| t(138), emotional validation | 0.97, p = 0.33 | 0.3337 | consistent at 2 dp |
| t(138), QSS | 0.15, p = 0.88 | 0.8810 | consistent at 2 dp |
| t(138), perceived IW | 1.06, p = 0.29 | 0.2910 | consistent at 2 dp |
| t(138), social presence | 1.19, p = 0.24 | 0.2361 | consistent at 2 dp |
| F(1,136), emotional validation | 0.08, p = 0.78 | 0.7777 | consistent at 2 dp |
| F(1,136), QSS | 1.03, p = 0.31 | 0.3120 | consistent at 2 dp |
| F(1,136), IW | 1.18, p = 0.28 | 0.2793 | consistent at 2 dp |
| F(1,136), social presence | 0.60, p = 0.44 | 0.4399 | consistent at 2 dp |
| F(3,136), omnibus | 32.14, p < 0.001 | 9.1e-16 | consistent |
| t(94), pilot | 11.15, p < 0.001 | 6.8e-19 | consistent |
| Table 1 PSD | 4 x 4 correlations | eigenvalues 0.091, 0.201, 0.217, 3.491 | PSD, no failure |

Each manipulation-check p value sits inside the band implied by the rounding of its printed statistic. For example, rounding t = 0.97 to its printed two decimals gives a p range of 0.3313 to 0.3362, which overlaps the printed-p band of 0.325 to 0.335. The same overlap holds for the other seven nhst rows.

Discrepancies seen but not counted. First, the pilot effect size d = 1.43 cannot be reconciled with the printed statistics. For a two-group t test, d equals t times the square root of (1/n1 + 1/n2). With N = 96, the smallest possible value of that square root factor is sqrt(4/96) = 0.204, so d must be at least 11.15 x 0.204 = 2.28 (derived). Independently, the printed means and SDs (M = 5.38, SD = 1.25; M = 2.11, SD = 1.62) give a pooled SD of 1.447 and d = 2.26 (derived). No kernel mode covers Cohen's d, so this row is reported here and not sealed. Second, the printed percentages for the demographic sample do not reproduce against N = 140. Women (n = 73) is printed as 51%, but 73/140 = 52.14% (derived, miss of 0.64 point). Men (n = 64) is printed as 45%, but 64/140 = 45.71% (derived). Income of $50,000 or more (n = 92) is printed as 65%, but 92/140 = 65.71% (derived). The gender and income percentages reproduce at a denominator of 142, while the degree (n = 80, 57%) and race (n = 102, 73%) percentages reproduce at 140. No single denominator reproduces all printed percentages. No kernel applies to running-text demographic percentages, so these are not sealed. Third, the mediation statement "( b = 0.27, t = 2.45, p = 0.01)" has a derived two-tailed p of 0.0156 at df = 136, which prints as 0.02 at two decimals. The printed 0.01 matches a truncation pattern, and the significance decision is unchanged, so this is not counted. Fourth, the Table 1 rows for emotional validation and perceived warmth both print M = 3.33 and SD = 1.97 with different alphas (0.92 and 0.96). The rows are not duplicated as whole rows, so this is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism under test is the arithmetic that links each printed statistic to its printed p value. The diagram shows the path from the printed statistic and degrees of freedom to the recomputed p value and then to the printed p value. Rounding of the printed statistic widens the derived p. For the four manipulation-check t tests, rounding the statistic by plus or minus 0.005 gives p ranges of 0.3313 to 0.3362, 0.8770 to 0.8849, 0.2887 to 0.2933, and 0.2341 to 0.2381 (derived). Each band overlaps the printed-p band. No printed value would have to change to reproduce the reported p values under this rounding model. For the pilot d, the value that would reproduce the printed t and N is any d at or above 2.28 (derived), which is a different value from the printed 1.43. The counterfactual for the demographic percentages is a denominator of 142, which reproduces the gender and income percentages but not the degree or race percentages (derived).

## Falsification Checks & Alternative Explanations

Each `nhst` row cites the methods sentence that defines the test. The independent-samples t test is named in the manipulation-check paragraph ("An independent samples t-test showed that the health context"). The interaction and omnibus F tests are described under the "All analyses were performed in R" methods statement and the linear regression description. The pilot test is described as a Prolific pilot in the methods. Degrees of freedom are consistent with the stated sample: 138 equals 140 minus 2 for the two-group t test, and 136 equals 140 minus 4 for the four-cell interaction and the regression.

Alternative explanations were considered for the discrepancies listed above. For the demographic percentages, a denominator of 142 would be consistent with the gender and income rows, but the paper states N = 140 and the degree and race rows reproduce at 140, so no single benign denominator is established. For the pilot d, a different effect-size formula or a different pooled SD would change the value, but no formula in the paper is given, and the printed means and SDs still yield 2.26. For the mediation p value, the derived 0.0156 would need to fall below 0.015 to print as 0.01 at two decimals, and that is not the case at the printed df of 136 (derived). The discrepancies are therefore reported as they stand.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics that could be recomputed from the article text: 10 `nhst` rows and one PSD check. It does not cover any analysis of raw data, because the OSF deposit was not retrieved. Mediation and moderated-mediation results (PROCESS bootstrap confidence intervals) are not recomputable from the printed values and were not counted. Regression rows that print only b, SE and p (for example b = 2.46, SE = 0.26) were not counted as substantive. The pilot d and the demographic percentages were not sealed because no kernel check covers them. Citation-integrity lookups were rate limited, so no reference was verified. The verdict is REPRODUCED_CLEAN because at least two substantive checks reproduced. It makes no statement about the design, the measures, or the interpretation of the results.
