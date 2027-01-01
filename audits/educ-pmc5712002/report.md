# Audit Report: Preschool Phonological and Morphological Awareness As Longitudinal Predictors of Early Reading and Spelling Development in Greek

- Work ID: `educ-pmc5712002`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2017.02039`
- PMCID: `PMC5712002`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5712002` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5712002&retmode=xml` (SHA-256: `489183e8f0d25dff24ba5b0eddcdfd68f10aebe6bc55879cda74b808b3010322`)

The study is a longitudinal study of 104 Greek children (54 girls and 50 boys). Predictors were measured in the middle of kindergarten (mean age 67.3 months) and the outcomes at the end of Grade 1, about 14 months later. The predictors were receptive and expressive vocabulary, phonological awareness and morphological awareness. The outcomes were word accuracy, pseudoword accuracy, text reading fluency, reading comprehension and spelling. The analysis uses hierarchical regression in three steps, with the coefficients of the final model (Table 3), and commonality analysis. The paper states that there were no missing data and that N = 104 in all analyses. The full text was taken from the JATS XML cached for this audit. The supplementary material was not available, and the original publisher PDF was not retrieved.

## Audited Claims & Verbatim Quotes

The main claim is that morphological awareness makes a significant unique contribution to every outcome except fluency. The Results text states: "There was a significant unique contribution of morphological awareness, beyond vocabulary and phonological awareness, to every outcome variable except fluency, for which only phonological awareness made a significant unique contribution." It describes the contribution as "sizeable (9–14% of variance, depending on outcome measure)".

The regressions are defined in one sentence: "For each outcome variable, a hierarchical regression analysis was conducted in three steps: receptive and expressive vocabulary were entered at the first step, as proxies for language development and verbal ability in general; phonological awareness was entered at the second step, and morphological awareness at the third and final step." Table 3 prints the R2 after each step. Table 2 prints the correlations among the same variables. The Results also state: "There were no missing data for this group of participants (N = 104 in all analyses)."

For an ordinary least-squares regression, the R2 is fixed by the correlations among the predictors and the outcome. Table 2 and Table 3 can therefore be checked against each other.

## Deterministic Forensic Verification

The kernel mode `ols_reconstruction` rebuilt the R2 of each step from Table 2, using only the predictors entered at that step, and allowed every correlation to move within its three-decimal rounding. Fifteen values were run. Fourteen fail and one reproduces:

- Word accuracy, step 3 R2 (Table 3): printed 0.250; least squares on the Table 2 correlations gives 0.2512, with a rounding interval of 0.2503 to 0.2520, which overlaps the printed value's rounding range. Reproduced.
- Word accuracy, step 1 R2 (Table 3): printed 0.018; least squares on the Table 2 correlations gives 0.0264, with a rounding interval of 0.0262 to 0.0266. Not reproduced.
- Word accuracy, step 2 R2 (Table 3): printed 0.106; least squares on the Table 2 correlations gives 0.1112, with a rounding interval of 0.1107 to 0.1118. Not reproduced.
- Pseudoword accuracy, step 3 R2 (Table 3): printed 0.251; least squares on the Table 2 correlations gives 0.2537, with a rounding interval of 0.2529 to 0.2546. Not reproduced.
- Pseudoword accuracy, step 1 R2 (Table 3): printed 0.031; least squares on the Table 2 correlations gives 0.0448, with a rounding interval of 0.0445 to 0.0450. Not reproduced.
- Pseudoword accuracy, step 2 R2 (Table 3): printed 0.138; least squares on the Table 2 correlations gives 0.1467, with a rounding interval of 0.1462 to 0.1473. Not reproduced.
- Fluency, step 3 R2 (Table 3): printed 0.247; least squares on the Table 2 correlations gives 0.2021, with a rounding interval of 0.2012 to 0.2031. Not reproduced.
- Fluency, step 1 R2 (Table 3): printed 0.081; least squares on the Table 2 correlations gives 0.0557, with a rounding interval of 0.0553 to 0.0560. Not reproduced.
- Fluency, step 2 R2 (Table 3): printed 0.227; least squares on the Table 2 correlations gives 0.1949, with a rounding interval of 0.1941 to 0.1958. Not reproduced.
- Comprehension, step 3 R2 (Table 3): printed 0.322; least squares on the Table 2 correlations gives 0.3296, with a rounding interval of 0.3287 to 0.3306. Not reproduced.
- Comprehension, step 1 R2 (Table 3): printed 0.202; least squares on the Table 2 correlations gives 0.2151, with a rounding interval of 0.2145 to 0.2157. Not reproduced.
- Comprehension, step 2 R2 (Table 3): printed 0.231; least squares on the Table 2 correlations gives 0.2424, with a rounding interval of 0.2416 to 0.2432. Not reproduced.
- Spelling, step 3 R2 (Table 3): printed 0.325; least squares on the Table 2 correlations gives 0.2499, with a rounding interval of 0.2488 to 0.2509. Not reproduced.
- Spelling, step 1 R2 (Table 3): printed 0.075; least squares on the Table 2 correlations gives 0.0452, with a rounding interval of 0.0449 to 0.0455. Not reproduced.
- Spelling, step 2 R2 (Table 3): printed 0.240; least squares on the Table 2 correlations gives 0.2077, with a rounding interval of 0.2069 to 0.2085. Not reproduced.

Comparison with the commonality columns. In a commonality analysis, the Total for a predictor equals its squared correlation with the outcome. Squaring the Table 2 correlations (derived) gives 20 values to compare with the 20 printed Totals. Nine match at three decimals. The 11 that do not match are all five for receptive vocabulary and the other three each for fluency and spelling. For example, morphological awareness and spelling correlate at 0.392 in Table 2, which squares to 0.154, and the printed Total is 0.238. Morphological awareness and word accuracy correlate at 0.482, which squares to 0.232, and the printed Total is 0.232.

Table 3 by itself. Taking the square roots of the printed Totals as the outcome correlations, with the sign from Table 2 and the predictor correlations of Table 2, reproduces all 15 printed R2 values within 0.002 (derived). The printed p values for the added R2 also follow from the printed R2 values: for morphological awareness, F(1, 99) is 19.0, 14.8, 2.5, 13.3 and 12.5 for the five outcomes (derived), in line with the printed p values. Table 3 is therefore consistent within itself.

Coefficients. Table 3 labels its coefficients with the symbol for beta and does not say whether they are standardized. Read as standardized values they do not fit: the word accuracy model would print 0.748 where about 0.44 is expected. Read as unstandardized values, using the Table 1 standard deviations and the correlations implied by the Totals, all 20 reproduce within 0.03 (derived); for morphological awareness the recomputed values are 0.748, 0.409, 0.329, 0.167 and 0.222 against printed 0.748, 0.409, 0.333, 0.168 and 0.223. The coefficients are therefore explained by their scale and are not sealed.

Other values recomputed. The correlation of 0.033 between age and morphological awareness gives p = 0.740 at N = 104, as printed. The largest correlation of age with an outcome, 0.155, gives p of about 0.116, which agrees with the statement that all exceed 0.11. The full Table 2 matrix is positive definite, with a smallest eigenvalue of 0.204 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The size of the gap depends on the outcome. For word accuracy, pseudoword accuracy and comprehension, the printed and rebuilt R2 values differ by 0.014 or less. For fluency and spelling they differ by 0.025 to 0.075. The largest gap is the final spelling model, 0.325 printed against 0.250 rebuilt.

The unique contribution of morphological awareness to spelling is 0.085 in Table 3 and would be 0.042 from the Table 2 correlations (derived). That second value is below the 9 to 14 percent range in the text. The contribution to fluency stays small under both (0.019 printed, 0.007 rebuilt). The direction of the main claim does not change under either table, and the conclusions in the text follow Table 3.

## Falsification Checks & Alternative Explanations

Winsorization. The paper replaced six extreme values: "two low values in receptive vocabulary, one low and one high in fluency, and two high in spelling". These are exactly the three variables whose Table 2 correlations do not match Table 3. The simplest reading is that Table 2 was computed before this replacement and Table 3 after it. The paper does not say this. It states that Table 1 follows the cleanup and then introduces Table 2 without naming a different version of the data. The explanation is likely but it does not remove the disagreement between the printed tables.

Missing data. The paper reports none and gives N = 104 for all analyses, so pairwise deletion is excluded.

Rounding. The rounding intervals above are at most 0.003 wide, and the 14 failing values lie outside them.

Adjusted R2 or extra covariates. Adjusted values would fall below the unadjusted ones in every model, but fluency and spelling are printed above the rebuilt values. The paper states that age was not entered as a predictor, and no other covariate is named. Table 3 also reproduces from its own Totals without any adjustment.

Items left unsealed. The M% column of Table 1 equals the mean divided by the number of items. Expressive vocabulary allows two points per item over 28 items, and its observed maximum is 44, so the printed 90.0 is not a share of the 56 possible points, which would be 45.0 (derived). The paper does not define M%, so there is no stated quantity to test. The single squared correlations cannot be run because the kernel needs at least two predictors; the step models above cover the same difference. Shapiro-Wilk values cannot be recomputed from printed summaries.

## Limitations & Scope of Verdict

The audit used the text and Tables 1 to 3 from the cached JATS XML. Figure 1 was not read as an image. The raw data and analysis code were not available, so the winsorization explanation could not be tested directly. The 14 failing checks are not independent: they share one cause, which is that the Table 2 correlations of three variables differ from those behind Table 3. The verdict is limited to that disagreement. It does not say that the regressions are wrong, and Table 3 agrees with itself.
