# Audit Report: Can role model women in politics help married women reduce suicides? Evidence from a quasi-experimental study in Brazil.

- Work ID: `appl-pmc11771139`
- Track: `applied-econ`
- DOI: `10.3389/fpubh.2024.1513669`
- PMCID: `PMC11771139`
- Journal: Frontiers in public health

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text for PMC11771139, cached as source `pmc_pmc11771139` (kind `jats_xml`, SHA-256 `f6f7ab3bd73dcc5e9bcd2789debf24012ad2b544d3d5a42ad61add884b2b10e5`). The paper is a regression-discontinuity study of women leadership and women suicides in Brazilian municipalities. Table 1 reports covariates separately for municipalities with an elected man and municipalities with an elected woman, and the outcome in Table 2 is women suicides. The audited material is the two printed regression tables: Table 1 (descriptive statistics and RD estimates on covariates) and Table 2 (effect of women leadership on women suicides, backward and forward results). Both tables are present in the XML as `table-wrap` elements with identifiers `tab1` and `tab2`.

The table note states the star convention and the estimator: significance at the 10 percent, 5 percent and 1 percent levels is marked with one, two and three stars, robust standard errors are clustered at the municipal level, and the coefficients are bias-corrected RD estimates with a robust variance estimator. All coefficient, standard error and count values used below were read from the table text in the cached XML. They are printed values unless labelled as derived.

## Audited Claims & Verbatim Quotes

The audited claims are the star assignments printed beside selected coefficients and the observation counts printed in the table columns. Each check carries a verified `source_locator` in `proof.json`, produced by `desk.py quote`. The quoted table rows are:

- Table 1, covariate row "Graduated from college": coefficient 0.260 with robust standard error 0.0549, starred three times.
- Table 1, row "Graduated from secondary school": coefficient -0.0543 with robust standard error 0.05559, unstarred.
- Table 1, row "The 2012 mayoral elections": coefficient 0.113 with robust standard error 0.0564, starred twice.
- Table 2, backward results row "Women suicides (schooling of between 1 and 3 years)": coefficient -8.985 with standard error 4.040, starred twice.
- Table 2, forward results row "Women suicides (Indian)": coefficient 0.210 with standard error 0.127, starred once.
- Table 1, row "Per capita municipal GDP": observation count 2,593 in the RD columns, next to the group counts 1,522 and 1,071.

## Deterministic Forensic Verification

Six checks were run with the repository kernels. Five are `nhst` checks that take the printed coefficient and robust standard error, form the normal statistic z = coefficient / SE, compute a two-sided p-value, and compare it with the star threshold. The sixth is an `economics_forensics` cross-table sample-conservation check.

| Check | Printed coefficient / SE | Derived z | Derived two-sided p | Star or threshold | Verdict |
|---|---|---|---|---|---|
| chk-1 college, 1 percent | 0.260 / 0.0549 | 4.7359 | 2.18e-06 | p < 0.01 | REPRODUCED_CLEAN |
| chk-2 schooling 1 to 3, backward, 5 percent | -8.985 / 4.040 | -2.2240 | 0.026148 | p < 0.05 | REPRODUCED_CLEAN |
| chk-3 Indian, forward, 10 percent | 0.210 / 0.127 | 1.6535 | 0.09822 | p < 0.10 | REPRODUCED_CLEAN |
| chk-4 secondary school, unstarred | -0.0543 / 0.05559 | -0.9768 | 0.32867 | p > 0.10 | REPRODUCED_CLEAN |
| chk-5 2012 mayoral, 5 percent | 0.113 / 0.0564 | 2.0035 | 0.045119 | p < 0.05 | REPRODUCED_CLEAN |

The z values and p-values in the table are derived by the kernel from the printed values, not printed in the paper. Each nhst check used a tolerance of 0.5 times 10 to the minus sixth on the p-value comparison, and the kernel reported no decision flip for any of the five coefficients.

Check chk-6 compares the two printed group counts in Table 1 for the women-suicides row, 1,522 and 1,071, and the printed Table 2 forward observation count, 2,593. The derived sum is 2,593, which equals the printed count, a relative difference of 0.0. The kernel returned REPRODUCED_CLEAN. One further sum was observed but not counted as a check: the group counts 1,541 and 1,090 sum to 2,631, which matches the printed RD-column count for the schooling covariate rows, and the derived sum is therefore consistent with the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed coefficient and standard error to derived z, then to derived p-value, then to the star level. For each coefficient the rounding bounds were computed from the last printed digit of the coefficient and of the standard error, which is half a unit in that digit. Across those bounds the derived z for chk-1 spans 4.7225 to 4.7493, the derived z for chk-2 spans -2.2244 to -2.2236, the derived z for chk-4 spans -0.9778 to -0.9758, and the derived z for chk-5 spans 1.9929 to 2.0142.

The sensitivity result that matters most is chk-3. At the printed values the derived p-value is 0.09822, below the 10 percent threshold. Across the rounding bounds the derived p-value spans 0.096106 to 0.100355. The upper bound is above 0.10, so the single star on the Indian-women row is not robust to rounding of the printed inputs. The 10 percent critical value for a two-sided normal test is |z| = 1.6449. The printed inputs give z = 1.6535, which is 0.0086 above that value, and a standard error above about 0.12767, against the printed 0.127, would move the z below the threshold.

The 1 percent, 5 percent and unstarred decisions did not change across the rounding bounds. The derived p-values for chk-1, chk-2, chk-4 and chk-5 stay on the same side of their thresholds in every bound combination computed.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that the printed stars come from a different inference procedure than the normal approximation used here. The table note states bias-corrected RD estimates with a robust variance estimator, and the kernel treats the printed robust standard error as the standard error of a normal statistic. If the authors' inference used a different variance or a t-distribution with small effective degrees of freedom, the derived p-values would differ. That alternative is not tested here because the methods quote does not give the estimator's degrees of freedom or the exact procedure used for the p-value. The falsification field `model_adjustment_checked` records that the robust-SE and clustering statement was read and applied.

A second alternative is that the stars were assigned from a p-value that is not a normal approximation. The check does not test that path. A third is that the starred rows in Table 2 use different bandwidths from the unstarred rows, so the rows are not on a common sample. The bandwidth column was not used in any check.

Two table rows were not counted. Several continuation rows in Table 2 carry coefficients and stars without a row label, such as the entries with coefficients -2.129 and -1.151, so the label that owns them cannot be fixed from the flattened text. The row "Women suicides (married)—Second-degree polynomial" prints its bandwidth as 0,180 with a decimal comma. Neither was used in a check.

## Limitations & Scope of Verdict

The verdict covers five printed coefficient and standard-error pairs and one observation-count total. It establishes that the printed stars and the printed counts are arithmetically consistent with the normal approximation to the printed robust standard errors. It does not establish that the RD estimates themselves are correct, because no raw municipal data were available in this run and no bandwidth or bias-correction step was re-estimated. The verdict also does not cover the forward-results rows that lack labels, the bandwidth column, the balance-test outcomes beyond the rows used, or any figure in the paper.

The 10 percent star in chk-3 is reported as sensitive to rounding and is not presented as robust. The verdict is REPRODUCED_CLEAN because every check reproduced at the printed values; the rounding sensitivity is disclosed in the counterfactual analysis and in this section. No discrepancy among the checked values was found. The derived quantities in this report are computed from the printed text, and no value was read from a figure image.
