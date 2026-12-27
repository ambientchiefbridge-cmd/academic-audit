# Audit Report: Stress and Sleep: Results from the Hispanic Community Health Study/Study of Latinos Sociocultural Ancillary Study.

- Work ID: `nutr-pmc5663240`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ssmph.2017.08.004`
- PMCID: `PMC5663240`
- Journal: SSM - population health

## Target Work & Canonical Source Anchors

- `pmc_pmc5663240` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5663240&retmode=xml` (SHA-256: `3541f81c744ddc67374ada409be7a6bcc0cb36d67758ad692aafb801cad185a3`)

The study is a cross-sectional analysis of 5,313 Hispanic/Latino adults in the sociocultural ancillary study to the Hispanic Community Health Study/Study of Latinos. Three stressors (acculturation stress, ethnic discrimination, chronic moderate/severe stress) are related to insomnia symptom scores, daytime sleepiness scores and sleep-duration categories. Per the Methods, models are weighted generalized linear models (gamma distribution, log link) or weighted multinomial logistic regressions, combined across imputed datasets with Rubin's rules. The cached JATS XML contains the abstract, the results text and four tables. Supplemental files were not retrieved.

## Audited Claims & Verbatim Quotes

Three claims were compared with the tables as matched pairs, and three sleep-duration ratios (RRR) were tested against their own intervals:

- Insomnia, acculturation stress, individual models: the Results text prints exp(b) = 1.14 (95% CI 1.11, 1.18) for each SD, and Table 2 prints `1.14 ***` (1.11, 1.18) in the Model 2 column.
- Insomnia, chronic stress, aggregate final model: the Results text prints exp(b) = 1.07 (95% CI 1.05, 1.09) and says it is adjusted for depressive symptoms; Table 2 prints `1.07 ***` (1.05, 1.09) in the aggregate Model 3 column.
- Daytime sleepiness, ethnic discrimination, aggregate models: the Results text prints exp(b) = 1.05 (95% CI 1.01, 1.08) and states the estimates were unchanged after final adjustment; Table 3 prints `1.05 **` (1.01, 1.08) in both the Model 2 and final columns.

- Sleep duration, ethnic discrimination, Table 4: 1.16 (1.02, 1.31) for short sleep and 1.13 (1.00, 1.27) for long sleep in the aggregate final models, both also in the abstract, and 1.14 (1.04, 1.26) for short sleep in individual Model 2, also in the Results text.

The verbatim passages for each check are stored in `proof.json` as source locators.

## Deterministic Forensic Verification

Rows run: 60 printed exp(b) estimates in Tables 2 to 4 (15 in Table 2, 15 in Table 3, 30 in Table 4), 4 count blocks in Table 1, and 3 matched text-to-table pairs. Sealed: 3 matched claim checks and 3 log-scale interval checks, all passing. Count blocks were not sealed (see below).

For each printed estimate with stars, a two-sided Wald p was derived from the printed 95% CI on the log scale: SE = (ln upper - ln lower) / 3.92 and p = 2(1 - Phi(|ln est| / SE)). The p range was taken over all combinations of the printed estimate and limits moved by the half-unit (0.005). Every printed star is consistent with its rounding range. This is a derived value, not a kernel check: no SE or t statistic is printed, so `regression_consistency` would test only CI containment.

Log-scale interval checks (`table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`): a Wald interval for a ratio is centered on the estimate on the log scale. The derived midpoints are 1.156 for the printed 1.16 (1.02, 1.31), 1.127 for 1.13 (1.00, 1.27) and 1.145 for 1.14 (1.04, 1.26), each inside rounding. The same kernel was run on every printed estimate in Tables 2 to 4 and none failed. Only these three were sealed, because the insomnia and sleepiness intervals are narrow and the test has little power there.

Rows near a threshold, with the point p and the rounding-range p:

- Table 4, individual Model 2, long sleep, ethnic discrimination, 1.12 (1.00, 1.24), no star: point p 0.039, range 0.025 to 0.057. A star is expected at the point value, but the range includes non-significance. The degrees of freedom of the Rubin-combined estimates are not stated, and a small df would move p upward. Not sealed.
- Table 3, individual Model 4, chronic stress, 1.03 * (1.01, 1.05): point p 0.0029, range 0.0000 to 0.046. The star is consistent with the range, which includes p < 0.05; the point value alone would suggest two stars. Not sealed.
- Table 2, aggregate Model 2, acculturation stress, 1.06 ** (1.03, 1.10): point p 0.0005, range 0.00001 to 0.0052. Not sealed.
- Table 2, individual Model 3, acculturation stress, 1.07 *** (1.04, 1.11): range up to p 0.00091. Consistent.
- Table 4, individual Model 1, chronic stress, short sleep, 1.08 * (1.01, 1.15): point p 0.020, range 0.008 to 0.042. Consistent.
- Table 3, aggregate Model 4, acculturation stress, 1.05 * (1.01, 1.09): point p 0.012, range 0.0017 to 0.044. Consistent.

Table 1 counts: the four blocks (Hispanic ancestry, nativity, alcohol use, cigarette use) each sum exactly to N = 5313. The printed percentages are weighted and the counts are unweighted, so the percentages cannot be reproduced from the counts. The sums are therefore not counted as substantive checks. Percentages in the ancestry block sum to 100.00.

Additional passing pairs, recorded and not sealed: the abstract's chronic-stress value 1.07 (1.05, 1.09) is the same cell as the sealed pair chk-02. Sleep-duration RRRs in the abstract (1.16, 1.02 to 1.31) match Table 4 aggregate short-sleep values in Models 2 and 3. Long-sleep RRR 1.13 (1.00, 1.27) matches the Model 3 aggregate cell. The text does not name the model for these sentences, so they are recorded and not counted.

Other text-to-table observations: the abstract's sleepiness sentence pairs the final-model point 1.05 with the Model 2 interval (1.02, 1.10). The Model 2 column of Table 3 prints 1.06 (1.02, 1.10) and the final column prints 1.05 (1.01, 1.09). Each difference is 0.01, the sum of two half-units, so it is inside tolerance. Table 1 prints 54.85 for female sex, which the abstract gives as 54.8% and the Results as 54.9%. The Results give 15.7% for Puerto Rican ancestry against a printed 15.75; the true value could lie between 15.745 and 15.749.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For two-decimal values, the matched-pair tolerance is 0.01 (two half-units of 0.005). All three sealed pairs have a gap of 0. A text value would have to differ from its printed cell by more than 0.01 to produce a finding. The sleepiness estimate for acculturation stress is the one place where the text's word "unchanged" differs from the printed cells: 1.06 (1.02, 1.10) in Model 2 becomes 1.05 (1.01, 1.09) in the final column. The point and both limits each move by 0.01, which is at the tolerance boundary, and the star changes from ** to *. Both values remain significant (derived p about 0.003 and 0.012). This wording is recorded and not counted.

## Falsification Checks & Alternative Explanations

- Different model for the same sentence: for the insomnia and chronic-stress pairs, the Results text names the adjustment (Model 2 or final Model 3), and the Methods quote defines Model 3 as Model 2 plus depressive symptoms. For the sleepiness pair, the text does not state which aggregate model it quotes. The printed value is 1.05 in both Model 2 and the final column, so the alternative does not change the outcome.
- Table 3 labels: the header prints the final column as Model 4 while footnote e describes Model 2 plus depressive symptoms as Model 3. Both readings refer to the same column, so the check uses that column.
- Discussion sensitivity analysis: the Discussion reports estimates adjusted for sleep duration as not reported, and gives exp(b) = 1.05 (1.00, 1.09) for acculturation stress. That analysis is not in any table, so it is not a same-model comparison and is not a finding.
- Rubin's rules and unstated degrees of freedom: the star-versus-CI results depend on a df that the paper does not state. Under a t distribution, p values rise for small df, which could explain the Table 4 row with no star. For that reason the star checks were not sealed.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML text and four tables. Supplemental Tables 1, 2 and 4 and the sensitivity analyses were not retrieved, and their values are not compared. The Table 1 weighted percentages and means cannot be recomputed without survey weights or the underlying data. No regression statistics other than printed exp(b) and 95% CI values are available, so no substantive regression check was sealed. The REPRODUCED_CLEAN verdict rests on three matched text-to-table pairs and three log-scale interval checks, each passing. It does not assess the model specification, the imputation, the choice of covariates or the causal reading of the associations. Prior scrutiny: precheck reported no retraction, correction or expression of concern for this article.
