# Why do the PUA and regular benefit rows have identical standard errors?

## Target Work & Canonical Source Anchors

Peter Ganong, Pascal Noel and Joseph Vavra, [US unemployment insurance replacement rates during the pandemic](https://doi.org/10.1016/j.jpubeco.2020.104273), Journal of Public Economics 191 (2020), 104273. I checked [Table 2](https://pmc.ncbi.nlm.nih.gov/articles/PMC7525248/#t0010), [Section 5.1](https://pmc.ncbi.nlm.nih.gov/articles/PMC7525248/#s0050) and [Section 5.5](https://pmc.ncbi.nlm.nih.gov/articles/PMC7525248/#s0070). The paper’s replication link resolves to [the authors’ repository](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/tree/708fc35fd03b608fe8126e34d1e373ae7ca5541a). The snapshot records the journal XML, the released code and data, and an earlier table.

The last row of Table 2 adds workers when calculating benefit levels. The code drops those workers before calculating how uncertain the numbers are. The largest change in a paired rerun was at the 75th percentile. Including the additional workers reduced the standard error by about two percentage points.

## Audited Claims & Verbatim Quotes

Section 5.5 models workers “not meeting the UC monetary eligibility threshold” as eligible for Pandemic Unemployment Assistance (PUA). The simulation uses reported earnings to identify potential recipients. It does not measure actual take-up. The row labelled “Include PUA recipients” gives 202% at the 75th percentile with 3.1 in parentheses. The note identifies these entries as standard errors in percentage points. I interpret them as measuring uncertainty for the population named on each row.

The [point-estimate script](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/plot_ui.R#L189-L204) assigns workers with zero regular benefits half their state’s weighted average positive regular benefit. The [table generator](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/generate_robustness_table.R#L100-L108) adds the $600 weekly supplement and divides by weekly earnings. The expanded sample gives 105.491%, 148.584%, 202.426% and 77.271% for the three quartiles and the share above full replacement. They round to 105%, 149%, 202% and 77%, respectively.

## Deterministic Forensic Verification

1. The [bootstrap script](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/run_bootstraps.R#L29-L42) creates an expanded object at lines 29–34 but never reads it again. Lines 38–39 filter the working sample to positive regular benefits. This removes 2,059 of 66,960 records in the [wage file](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/release/wages_with_replacement_rates.csv).
2. [Line 118](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/run_bootstraps.R#L115-L144) defines the PUA rate on the reduced sample. Lines 141–144 restrict its available replicate keys. [Line 188](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/run_bootstraps.R#L188-L215) starts reweighting from that filtered data. The PUA summary precedes a second filter at line 210, which cannot restore the omitted records.
3. For every one of the 64,901 retained records the PUA formula equals the regular rate with the supplement. Both branches use the same weights. Their four statistics coincide for any common draw. In the [archived output](https://raw.githubusercontent.com/uchicago-bfi-gnlab/ui_rep_rate/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/input/bootstrap_output.csv), all 1,200 pairs of variance and mean strings agree exactly, comparing national rows in file order within each statistic. The file has no draw identifiers.
4. The [table code](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/generate_robustness_table.R#L168-L198) uses this archive. Both rows yield standard errors of 1.6674, 1.5515, 3.1111 and 0.7020 percentage points. The separate regular-benefit control verifies the weights, earnings per week worked and the four main point estimates. In particular, the median is 145.235% and the share strictly above one is 76.146%.

### The main median in the cell and the example

The main row gives 1.6 for the standard error of its 145% median. The worked example in the same table note gives 1.4 for that median. The 0.2 gap exceeds the combined 0.1 rounding allowance. The [24 August table](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/a0a8769715f2dd90d23758062e7d7f80a2d65040/analysis/release/robustness.tex#L8) had 1.4. The [final table](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/release/robustness.tex#L8-L16) and the archive support 1.6. An earlier version could explain the wording. This comparison is independent of the PUA sample check.

## Counterfactual Mechanism & Sensitivity Analysis

I refit the job-loss model on 6,000 new bootstrap samples from the authors’ monthly CPS input. Each draw uses the same fitted probabilities for both branches. All 66,960 observations match the 2019 ASEC file on year, household serial and person number with all 160 replicate weights present. Each survey weight is multiplied once by the fitted probability. I recomputed the state benefit under each weight vector. For each draw the [conditional variance](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/run_bootstraps.R#L277-L293) equals 4/160 times the sum of squared deviations from the full-weight estimate. I added its average to the sample variance of replicate means across job-loss draws, took the square root and multiplied by 100.

Standard errors and changes in percentage points

```text
Statistic            Archive   Filtered   Expanded   Change
25th percentile        1.667      1.682      1.652   −0.029
Median                 1.552      1.543      1.416   −0.127
75th percentile        3.111      3.153      1.158   −1.995
Share above 100%       0.702      0.703      0.673   −0.030
```

The filtered and expanded columns use the same new draws. Changes use their unrounded values. The added records account for 3.075% of observations and 6.734% of the expanded weight. The 75th-percentile error fell in each of 20 batches of 300 draws. The first batch gave 3.131 versus 1.158. The Monte Carlo standard error of the pooled difference was 0.017 percentage points, measuring simulation variability.

![Standard errors of the 75th percentile across 20 paired batches](diagrams/mechanism.svg)

### Repeating the calculation

Use the original filenames from the pinned URLs in `source_snapshot.json`. The first command uses Python’s standard library and the three CSVs listed under `datasets`. The script accepts the original URL basenames or the corresponding cache filenames. The second uses the two wage files and all three files under `counterfactual_inputs`, with Python 3.11 or later, NumPy, pandas and SciPy. It uses seed 2020 and separate streams for each draw. Both scripts check file hashes and work offline. The verifier runs only the short control.

```text
python repro.py --inputs inputs
python paired.py --inputs inputs --draws 6000 --clusters 3000 --workers 4
```

## Falsification Checks & Alternative Explanations

I found only the master branch and no tags. The standalone [launcher](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/run_boot.sh#L12) calls the same script. The [master workflow](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/master.R) skips the expensive bootstrap and uses saved results. The [31 August update](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/commit/88f2542875d24aa269e09906716af2737b0759ef) updated the output and table together before electronic publication on 30 September 2020. The 2019 ASEC measures earnings in 2018. The 2017 compensation calculation concerns different rows.

Section 5.1 describes uncertainty for the main estimates. A shared approximation for other rows is a possible reading. I found no statement identifying the PUA errors as proxies for another population. Holding imputed benefits fixed at their initial state values gives a 75th-percentile error of 1.161. Using `--literal-interpolation` to change the arithmetic at tied income cutoffs changes the expanded error by less than 0.001 percentage points. An independent implementation with repeated observations and full sorting agreed within one millionth of a percentage point on the first 300 draws.

The authors’ [data preparation](https://github.com/uchicago-bfi-gnlab/ui_rep_rate/blob/708fc35fd03b608fe8126e34d1e373ae7ca5541a/analysis/source/process_basic_cps.R#L6-L46) uses the [CPSIDP person identifier](https://cps.ipums.org/cps-action/variables/CPSIDP). Resampling 29,522 identifiers with all their observed months over 3,000 draws gave a 75th-percentile error of 3.702 for regular coverage and 1.432 after expansion. This sensitivity check keeps the ASEC replicate weights and does not recreate the full CPS sampling design.

## Limitations & Scope of Verdict

The sample discrepancy follows from the row label, program flow and archived equality. The comparison kernel checks the source anchors and selected code fragments. It relies on the analyst’s judgment that the reported uncertainty should correspond to the stated population. Removing that judgment removes the code finding.

The archive lacks the original parallel draw indices. The rerun estimates the effect of including the missing workers under new, matched draws. It cannot determine an exact replacement value for the original random sample. I used the released intermediate files and did not rebuild the state benefit calculator or rerun unrelated tables. The article’s main 145% median, 76% share and the expanded row’s point estimates all reproduce.
