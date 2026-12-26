# Audit Report: Task-induced brain state manipulation improves prediction of individual traits.

- Work ID: `psyc-pmc6052101`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-018-04920-3`
- PMCID: `PMC6052101`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The audited article reports connectome-based predictive models of fluid intelligence built from task and rest functional MRI, in two samples: the Human Connectome Project (HCP, printed n = 515, of whom 241 are male and 274 female) and the Philadelphia Neurodevelopmental Cohort (PNC, printed n = 571, of whom 251 are male and 320 are female). The verified source is the JATS full text of the article, retrieved from the PMC efetch endpoint (SHA-256 recorded in the work metadata). The article contains one table (Table 1, variance explained for WRAT and PVRT). Figures and supplementary material were not downloaded, so values that appear only in figures were not read. The sex-stratified sample sizes sum to the printed totals: 241 + 274 = 515 and 251 + 320 = 571.

## Audited Claims & Verbatim Quotes

The head-motion paragraph reports three Spearman correlations between mean frame-to-frame displacement and gF, each with a printed P value: social task RL run (rs = -0.16, P = 0.00017), relational task LR run (rs = -0.15, P = 0.0008) and emotion task RL run (rs = -0.14, P = 0.0017). The sample for these correlations is stated as n = 515 and the text states that significance for post-hoc analyses was assessed parametrically. The sex-differences paragraph prints four Steiger z tests with P bounds, and the Methods say they use "corresponding one-tailed P values". The node-degree paragraph prints PNC correlations of 0.579, 0.453 and 0.422 with P bounds, and the Methods give coverage of "250 out of 268 nodes" for that data set. These quotes are the inputs to the ten sealed checks.

The abstract states that the best model explains over 20% of the variance in fluid intelligence and that rest-based models explain less than 6%. The Results give HCP male working-memory rs squared of 20.3% and rest-based values from 0% to 3.9%, which are consistent with the abstract. The Table 1 range of 8.6% to 20.8% matches the minimum and maximum cells of that table.

## Deterministic Forensic Verification

Ten nhst checks were sealed, and all reproduce. The first three cover head motion. Each recomputes a two-sided t-based P value from the printed rs with df = 513 (N of 515 less 2). The rounding interval is taken over the printed rs plus or minus 0.005. For rs = -0.16 the point P value is 0.000267 with interval [0.000169, 0.000415], which contains the printed 0.00017 at its lower edge. For rs = -0.15 the point value is 0.000638 with interval [0.000415, 0.000967], containing the printed 0.0008. For rs = -0.14 the point value is 0.001447 with interval [0.000967, 0.00214], containing the printed 0.0017. These values were computed by the audit kernel and by hand. Spearman significance is assumed to follow the t approximation; the paper does not state the procedure for these motion correlations.

Four checks cover the Steiger z tests, one-tailed as the Methods state. The recomputed P values are 0.0153 for z = 2.163 (printed P < 0.02), 0.0092 for z = 2.357 (P < 0.01), 0.0094 for z = 2.349 (P < 0.01) and 0.0013 for z = 3.016 (P < 0.005).

Three checks cover the PNC node-degree correlations, with 250 nodes and df = 248. The recomputed two-sided P values are 8.9e-24 for 0.579 (printed P < 9e-24), 4.7e-14 for 0.453 (P < 5e-14) and 3.2e-12 for 0.422 (P < 4e-12).

Ten rows were sealed. The other rows were checked by hand where the printed values allow it, and they are listed in the falsification section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the social-task row, the printed P value of 0.00017 is reproduced only if the absolute correlation is about 0.165, the upper edge of the printed rounding of -0.16. At the printed value -0.16 the recalculated P value is 0.000267. The printed value is therefore inside the rounding interval but at its extreme, and the row is reported as near the threshold rather than as a central match. The other two rows are central within their intervals. The sample size of 515 was used as printed. Recomputing at n = 514 and n = 516 moves the point P value for rs = -0.16 only between 0.000263 and 0.000270, so the conclusion about the social-task row does not depend on the exact sample size.

## Falsification Checks & Alternative Explanations

Unsealed items, each with the reason it was not sealed:

1. HCP node-degree correlations (three rows). The Methods drop 9 of 268 nodes, which leaves 259 (derived; this count is not printed). With df = 257 the two-sided P values are 2.2e-33 for 0.657 (printed P < 3e-33), 7.1e-23 for 0.561 (P < 8e-23) and 1.7e-6 for 0.292 (P < 2e-6). All agree. They are not sealed because the node count is not a printed number.

2. Mann-Whitney rank sum (one row). The text reports rank sum = 71 with two-sided P = 0.018 for task models versus rest models. The Methods pool performance across both data sets, which gives 9 task models and 3 rest models. In that grouping the total rank sum of 78 gives a rest sum of 7, and the exact two-sided P is 2/220 times 2, or 0.0182, which rounds to the printed value. No kernel check tests rank statistics, so this row is consistent but unsealed.

3. Sex-stratified variance-explained rows (eight rows). Only rs squared is printed. Taking r as the square root of the printed value and n as printed, the point two-sided P values are 2.72e-10 (printed P < 3e-10), 5.48e-6 (< 6e-6), 4.84e-5 (< 5e-5), 0.243 (> 0.05), 4.77e-7 (< 6e-7), 0.00145 (< 0.005), 1.89e-13 (< 3e-13) and 2.12e-5 (< 3e-5). These derived point values agree with the printed bounds. Rounding bounds were not evaluated for these derived values, and the kernel cannot bind a derived r, so the rows are not sealed. Several sit close to their bounds, notably the HCP female emotion row (4.84e-5 against < 5e-5) and the PNC female emotion row (2.72e-10 against < 3e-10).

4. Other node-degree ranges. The text prints 0.294 to 0.389 within data sets (all P < 2e-6) and does not say which data set gives 0.294. With 259 nodes the P value is 1.5e-6 and the bound holds. With 250 nodes it is 2.2e-6 and it would not. The row is not sealed because the data set is not stated. For 0.166 between data sets, 250 nodes give 0.0085, which agrees with P < 0.01.

5. Table 1 and cross-prediction rows. Only the percentage of variance is printed, so no printed correlation can be bound. By hand, the smallest Table 1 cell (8.6%, n = 558) gives P = 1.6e-12, which agrees with the text bound of P < 2e-12. The cross-condition and cross-data-set rows also agree with their printed bounds. The closest is PNC rest to WM (4.1%, printed P < 1e-6), which gives 1.07e-6 at the printed value and 0.92e-6 at the top of its rounding range. The printed n values (558 for WRAT, 563 for PVRT) differ from the PNC total of 571 without an explanation in the table; this was noted and not treated as a finding.

6. Count sums. HCP 241 + 274 = 515 and PNC 251 + 320 = 571 match the printed totals. These are count-only sums and are not substantive checks.

7. Statements of motion effects. The text says motion was not correlated with gF in most runs at P > 0.05 after Bonferroni correction. No correlation coefficients are printed for those runs, so these statements cannot be recomputed.

## Limitations & Scope of Verdict

The verdict covers three head-motion correlations, four Steiger z tests and three PNC node-degree correlations recomputed from printed values. It does not cover the connectome-based prediction results, which depend on permutation testing, cross-validation and figure-based values that cannot be recomputed from the text. Supplementary tables and figures were not downloaded, so supplementary values were not checked. The Spearman significance procedure is not stated in the paper and was assumed to follow the t approximation at df = 513. The rank-sum test has no kernel check and is listed without a verdict. The derived values in items 1 to 5 are the audit's own arithmetic from printed numbers and are not published results. The verdict describes only what the printed numbers reproduce.
