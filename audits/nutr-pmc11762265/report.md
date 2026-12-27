# Audit Report: Joint association of objective and subjective aging with premature mortality.

- Work ID: `nutr-pmc11762265`
- Track: `nutrition-epi`
- DOI: `10.1038/s41514-024-00190-0`
- PMCID: `PMC11762265`
- Journal: npj aging

## Target Work & Canonical Source Anchors

- `pmc_pmc11762265` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11762265&retmode=xml` (cached full text; the hash is recorded in the source snapshot)

The study is a UK Biobank cohort of 369,741 participants free of cardiovascular disease and cancer at baseline, followed to 31 December 2022, with a median follow-up of 13.74 years and 22,934 premature deaths. Four self-reported indicators (hearing loss, tooth loss, falls and subjective aging) were counted, giving 0 to 4 indicators in five groups of 149,499, 144,958, 60,549, 13,417 and 1,318 participants. The analysis uses Cox proportional hazards models (Models 1 to 3, with Model 3 adding frailty), a replication in the Health and Retirement Study, and an additive-interaction analysis with frailty (Table 3). The printed tables that were tested are Table 1 (baseline characteristics by group) and Table 2 (hazard ratios by group and cause), together with the Results text that restates them. Figure values, supplementary tables and the replication cohort were not retrieved and are not tested.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 group sizes and the binary covariate percentages; the Results statement that 40.4%, 39.2%, 16.4%, 3.6% and 0.4% of participants had 0 to 4 indicators; the Table 2 hazard ratios and intervals that the abstract and Results restate (1.81 (1.59 to 2.07), 1.96 (1.47 to 2.60), 1.55 (1.26 to 1.91) and 2.14 (1.73 to 2.65) with all four indicators); the 22,934 deaths; and the Table 3 interaction estimates (RERI 0.43 (0.22 to 0.64); attributable proportion 16.08% (7.91 to 24.25%); synergy index 1.35 (1.12 to 1.62)). Each sealed check carries as its source locator the verified quote of the printed row or sentence it tests, taken from the cached full text. The methods statement used as the methods quote for the contingency checks reads: "A touch-screen questionnaire was used to assess most of the covariates at baseline". The methods statement used for the hazard-ratio checks reads: "Cox proportional hazards regression was used to quantify the associations between the number of aging indicators and the risk of all-cause and cause-specific premature mortality."

## Deterministic Forensic Verification

Twelve checks were sealed as REPRODUCED_CLEAN: two contingency checks and ten log-scale CI midpoint checks.

Check chk-1 covers 44 printed Table 1 cells in ten binary covariate rows (men, moderate alcohol consumption, hypertension, anti-hypertensive drug use, type 2 diabetes, insulin use, high cholesterol, lipid-lowering drug use, never smoking and frailty). Each cell whose printed percentage reproduces, rounded as printed, on the overall group n is included, and all 44 pass. Check chk-2 recomputes the Results percentages (40.4, 39.2, 16.4, 3.6 and 0.4) from the five group sizes on the 369,741 total; the group sizes sum to 369,741, and every percentage reproduces at the printed decimals. Checks chk-3 to chk-12 each test one Table 2 hazard ratio against its printed interval on the log scale: Model 3 all-cause at exposure levels 1 to 4, Model 3 CVD at levels 3 and 4, Model 3 cancer and other causes at level 4, Model 1 all-cause at level 4, and Model 2 all-cause at level 4. All ten pass. Each has an interval width of at least 0.07, so none is containment-only.

Rows run and sealed: Table 1 binary rows, 85 printed cells in total, of which 44 were sealed and 41 were not (listed below). Table 2, 48 hazard ratios with intervals: 10 sealed; all 48 were recomputed by hand, and every interval contains its ratio and has a geometric midpoint within the rounding bounds of the printed ratio. Table 3: three estimates, recomputed by hand. The lead search reported 16 count and percentage leads, all in Table 1. Those that reproduce on the group n are included in chk-1 and chk-2; the rest are reported as inconclusive below, with their implied denominators, and are not sealed as findings.

Table 1 cells not sealed, with the denominator each printed percentage implies (computed from the printed count and the printed percentage, using half-unit bounds):

| Row | Group 0 | Group 1 | Group 2 | Group 3 | Group 4 |
| --- | --- | --- | --- | --- | --- |
| Whites | 149,048 to 149,207 | 144,508 to 144,659 | 60,319 to 60,381 | 13,384 to 13,397 | 1,313 to 1,314 |
| Never smoking | 148,927 to 149,168 | fits N | 60,208 to 60,331 | 13,341 to 13,372 | 1,311 to 1,314 |
| High physical activity | 126,575 to 126,780 | 121,048 to 121,251 | 49,385 to 49,469 | 10,587 to 10,605 | 1,007 to 1,008 |
| Healthy diet | 144,694 to 145,059 | 140,536 to 140,923 | 58,570 to 58,744 | 12,944 to 12,985 | 1,270 to 1,274 |
| Healthy sleep pattern | 125,894 to 126,192 | 122,052 to 122,379 | 50,557 to 50,708 | 10,995 to 11,032 | 1,107 to 1,111 |
| Frailty | fits N | fits N | 59,080 to 60,144 | 13,120 to 13,256 | fits N |

Each of these rows is below the group n, and none fits the group n. The paper states that "missing covariates" were handled with missing indicators for categorical variables and mean imputation for continuous variables. Table 1 prints neither a per-variable n nor a missing category, so the denominator for each row is not stated, and the implied denominators above are not verified. These cells are therefore reported as inconclusive, not as findings. Their implied denominators are one plausible explanation among others, and no kernel mode can establish which denominator the authors used.

The three education rows (low, medium, high) do not fit the group n. In each group, the three counts sum to less than N: 148,339 against 149,499 in group 0, 143,718 against 144,958 in group 1, 59,888 against 60,549 in group 2, 13,269 against 13,417 in group 3, and 1,297 against 1,318 in group 4. The printed percentages reproduce in every group on that group's own three-count sum. That pattern is the table's denominator for education, so the rows fit their own block and are not findings. The shortfall is an unanswered-item gap that the paper does not state; the block sums and N are listed here as unsealed.

Table 1 continuous rows (chronological age, body mass index, Townsend index) are means and standard deviations with mean imputation, and cannot be recomputed from the printed values.

Text figures checked and not sealed as kernel checks: 22,934 deaths equal 4,332 plus 11,384 plus 7,218; the abstract's 16.08% (7.91 to 24.25%) and the Table 3 attributable proportion 16.08 (7.91 to 24.25) are the same printed value, and the interval is symmetric on the linear scale (midpoint 16.08); the RERI interval is symmetric (midpoint 0.43); the synergy index interval has geometric midpoint 1.347, which rounds to the printed 1.35.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed Table 1 cells, the denominator that reproduces each printed percentage is the printed group n, with no adjustment. For the 41 unsealed cells, the sensitivity is the implied denominator range given in the table above. Each range is computed from the printed count and the printed percentage at their printed precision. These ranges are derived values, not printed values. Each cell is unsealed because the printed percentage fits a denominator other than the group n, and that denominator is not stated.

For the hazard ratios, the sensitivity analysis is the rounding bound on the printed interval limits. The printed ratio is inside the rounding-bound range of the geometric midpoint in all ten sealed rows; the ranges themselves are not reported here.

## Falsification Checks & Alternative Explanations

The alternative explanation for the Table 1 percentages that fail the group n is non-response in the covariates. That explanation is stated in general terms in the Methods, and the implied denominators are consistent with it, so the cells are not treated as findings and are not sealed as findings. The alternative explanation that the Results percentages use a different total was rejected: the 369,741 total in the text equals the sum of the five printed group sizes. The alternative explanation for the education rows is the block-sum denominator, which reproduces every printed education percentage in every group.

For the hazard ratios, the alternative explanations considered were a different model, a different interval method and a different scale. The sealed rows are the Model 3 all-cause, CVD, cancer and other-cause estimates that the abstract and Results text state, plus the other listed rows of Models 1 to 3. The log-scale check does not depend on which covariates were used, and the printed ratios are consistent with their intervals in every model. The abstract's percentage statements (81%, 96%, 55% and 114%) are the Model 3 hazard ratios minus one, and their printed interval limits are the hazard-ratio interval limits minus one.

## Limitations & Scope of Verdict

The verdict covers the printed Tables 1 to 3 and the Results and abstract statements that restate them, as they appear in the cached full text. It does not cover the figures, the supplementary tables, the replication cohort in the Health and Retirement Study, or the multiplicative-interaction P value of 0.345, which has no printed test statistic. The age-stratified hazard ratio of 2.06 (1.31 to 3.25) for younger participants and the frailty-stratified hazard ratio of 3.23 (2.46 to 4.23) appear in the text and figures; they are not in the cached tables and were not recomputed. The supplementary tables were not downloaded.

The sealed checks establish internal consistency of the printed counts and the printed hazard-ratio intervals. They do not establish the accuracy of the underlying data or the appropriateness of the models. Forty-one Table 1 cells are reported as inconclusive because their denominators depend on covariate missingness that the paper describes but does not count, and the verdict does not extend to them.
