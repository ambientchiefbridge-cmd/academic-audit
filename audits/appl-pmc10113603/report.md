# Table 1 counts the weekly earnings standard error twice

## Target Work & Canonical Source Anchors

Gopi Shah Goda and Evan J. Soltas study the labor supply lost when workers miss a week of work. Their [2023 article](https://doi.org/10.1016/j.jpubeco.2023.104889) reports the earnings equivalent of that loss in [Table 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC10113603/#t0005). This audit uses version 1 of PMC10113603 and the [authors' replication deposit](https://osf.io/hrdu3/), file 8xckg, version 1 dated April 27, 2023.

The numerical extract records the displayed amounts from the released CSV and the inputs to each of twelve addition formulas. The driver file `code/01paper.do` assigns `cost_per_absence.do` to Table 1 at line 22. The extraction utility verifies the exact bytes of these two programs and the CSV against individual SHA-256 digests. It parses the additions without executing Stata. The archive's full digest comes from OSF metadata. Only selected byte ranges were retrieved. To verify the extract independently, run `python verify_osf.py --online` from the audit directory. It compares 147,197 bytes across two range requests against the pins in `source_snapshot.json` and rebuilds `data/osf_table1.json` in memory. An existing ZIP also works with `python verify_osf.py --archive FILE`.

## Audited Claims & Verbatim Quotes

Section 4.2 says “Column 6 adds Columns 3–5” for the losses. The table note states “Standard errors, reported in parentheses, are clustered by worker.” The final row contains the dollar amounts 903, 2,148, 5,781 and 8,832. The row beneath contains “(28) (232) (1,305) (1,593)”. The primary question here is whether the final uncertainty can describe the sum of the same components. The paper does not prescribe adding standard errors linearly.

## Deterministic Forensic Verification

The offline script `repro.py` compares the 32 dollar entries in the article to the deposited output, assigning structural zeroes to hours and job earnings in the absence week. It then withholds both grand totals from the calculation. The three periods give 903 + 2,148 + 5,781 = 8,832. The later periods represent 89.78 percent of that amount.

For components with a common, positive semidefinite covariance matrix, the standard error of their sum cannot exceed the sum of their standard errors. This follows by applying the triangle inequality to the centered estimation errors. It allows arbitrary correlations, including perfect positive dependence. Across periods the printed ceiling is 28 + 232 + 1,305 = 1,565. Across margins it is 534 + 728 + 303 = 1,565. These are two partitions of one table.

![How the weekly term appears in two places](diagrams/weekly.svg)

## Counterfactual Mechanism & Sensitivity Analysis

In `code/cost_per_absence.do`, line 210 includes `stderr_earnweek` in the employment subtotal. At the printed precision, 28 + 86 + 420 = 534. Line 219 takes the employment, hours and job earnings subtotals and adds the weekly term again. Its four inputs give 534 + 728 + 303 + 28 = 1,593. The formula determines which term recurs independently of the size of the discrepancy. Lines 198 and 207 include the absence week once in the point estimate.

The first run computes the single-count ceiling under the linear convention seen in the subtotals. The second follows the deposited final assignment. The verifier assigns `UNDECLARED_SUBSET_DEPENDENCE` to this mechanism replay. The evidence concerns how often an input enters a sum. It shows no exclusion of workers, observations or regressions.

## Falsification Checks & Alternative Explanations

Allowing half a dollar per printed amount gives the three-component sum a ceiling of 1,566.50. The printed aggregate requires at least 1,592.50, leaving a gap of at least 26 dollars. The counterfactual permits 2.50 dollars for rounding four inputs and their output. Its actual deviation is zero. The first run misses by 28 dollars, exceeding the three-dollar threshold.

Expanding both partitions and the point formula gives the same seven elementary terms once each. Removing the extra weekly input from the final formula makes the reproduction of 1,593 fail. Raising the weekly term by one dollar and updating its subtotal increases the ceiling by one dollar and the final formula by two. It preserves the product uncertainties and the common earnings input. Assuming independent earnings and effect errors does not imply independence among periods. A separate adjustment to the total could alter the interpretation of a covariance bound. The posted final addition contains the repeated weekly term and no separate adjustment. The one-dollar difference between summed point margins and the printed grand total fits rounding.

## Limitations & Scope of Verdict

The single-count ceiling is not a replacement estimate of the joint standard error. Estimating it requires the joint covariance or resampling the complete procedure by worker. Line 66 uses `earnwt` for the mean and standard error of lagged weekly earnings. The six regressions on lines 81–140 use `wtfinl` and cluster by worker (`cpsidp`). No microdata models were rerun. The reported loss and its approximate 90 percent share after the first week survive this arithmetic check. The wage model and early-month projection require separate analysis.
