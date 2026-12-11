# Audit Report: Human hippocampal replay during rest prioritizes weakly learned information and predicts memory performance.

- Work ID: `psyc-pmc6156217`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-018-06213-1`
- PMCID: `PMC6156217`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC6156217, fetched through the NCBI efetch endpoint with SHA-256 `6590ea591092db148c355e2d1bc15d0f575ad2a043424f77fc3b833f54f390e2`. The article reports a sleep versus wake comparison of memory for learned satellite items, a rest-period hippocampal replay analysis, and correlations between replay and later memory, with two behavioral sessions and a scanner session. The precheck found five figure images, no parsed tables, one supplement file, and three funding groups. It found no leads in the NHST, fabrication, fragility, or seeded-RNG screens. The reference list contained 54 DOIs, and the bioRxiv preprint `10.1101/173021` is linked as a preprint version.

Group sizes printed in the figure legends are n = 12 per group for the behavioral comparison and n = 24 for the replay analyses. These are printed values and were not altered in any recomputation.

## Audited Claims & Verbatim Quotes

This audit covers the statistical statements in the results text. Each audited statement is a t-test reported with a degrees-of-freedom subscript, a printed p-value, and in some cases a tailedness label. The six statements checked are shown here with their printed numeric strings. The first three are behavioral comparisons of Sleep and Wake groups from the first to the second behavioral session: `t [22] = 2.110, p = 0.023, one-tailed` (overall memory, averaged across feature types), `t [11] = 2.498, p = 0.015, one-tailed` (Sleep group, averaged across feature types), and `t [11] = 4.187, p = 0.001, one-tailed` (change in shared-feature memory, Sleep group). The remaining three are replay-memory correlation tests: `t [23] = 3.442, p = 0.002` (Session 1 correlation, collapsed across hemispheres), `t [23] = 4.785, p = 0.00008` (Session 2 correlations compared with Session 1), and `t [22] = 0.462, p = 0.649` (alertness at the beginning of Session 1).

The methods text states that the behavioral analyses used one-tailed t-tests. The replay correlation tests carry no tailedness label in the text. The verified source locators for each statement are stored in `proof.json` and were produced by `desk.py quote`.

## Deterministic Forensic Verification

Six checks of kind `nhst` were run. Each takes the printed t statistic and degrees of freedom, recomputes the p-value from the exact t survival function, and compares it with the printed value at the printed number of decimals. The tails parameter was set to 1 for the three statements labeled one-tailed and to 2 for the other three.

Printed values are the t statistics, degrees of freedom, and p-values as they appear in the text. Derived values are the recomputed p-values and the rounding bounds, which were computed by widening each printed t statistic by plus or minus 0.0005 and recomputing p. No values were read off a figure image. The recomputed p-values were 0.02323 for check 1, 0.01481 for check 2, 0.000759 for check 3, 0.002220 for check 4, 0.0000796 for check 5, and 0.6486 for check 6. All six agree with the printed values at the printed precision, and all six returned REPRODUCED_CLEAN from the forensic kernel.

Check 4 is worth a note on tailedness. Its printed p = 0.002 matches the two-tailed value, while the one-tailed value of 0.00111 would print as 0.001. The text does not label the tailedness for this test, so the match to the two-tailed reading is an observation and not a determination of the intended test.

One statement was reviewed and not counted. The Wake-group test `t [11] = 1.333, p = 0.896, one-tailed` gives a one-tailed value of 0.10474 in the direction of the reported positive mean. The printed 0.896 equals one minus that value. The complement's rounding bounds are 0.89518 to 0.89534, so 0.896 lies outside them. The difference is in the third decimal and does not change any reported significance decision. It was not included as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a direct recomputation. A printed t statistic and its degrees of freedom determine a p-value. The printed p-value agrees with that recomputed value at the printed precision when the t statistic lies within its rounding interval, and the bounds show that each of the six statements does. For the one-tailed statements, the recomputed values are 0.02323, 0.01481, and 0.000759. For the two-tailed replay statements, they are 0.002220 and 0.0000796, and the alertness statement gives 0.6486.

Sensitivity to t rounding is small. Widening each t statistic by 0.0005 moves the recomputed p-value by about 0.000024 in check 1 and by about 0.0000001 in check 5. For the six audited statements, no rounding interval crosses alpha = 0.05, so the printed significance decisions are preserved under the rounding bounds.

The checks take the printed t statistics as the values the authors used. They do not test the underlying data. For these six statements, the recomputation required no change to any printed value.

## Falsification Checks & Alternative Explanations

Each check supplied a methods quote as its falsification field. The one-tailed checks use the methods sentence stating that one-tailed t-tests were employed. The replay correlation checks use the methods sentence describing how the mean correlation across subjects was assessed. The alertness check uses the sentence stating that the alertness measures showed no group differences. Each quote is stored verbatim in `proof.json`.

Alternative explanations were considered. A printed p-value could come from a different test than the printed t statistic, such as a permutation test. The text and the figure legends label these comparisons as t-tests, so this explanation was not supported for the six statements. A printed p-value could come from a model with adjusted degrees of freedom. The printed degrees of freedom are 22 for the two-group comparisons (24 participants minus 2), 11 for the within-group tests (12 per group minus 1), and 23 for the replay tests (24 participants minus 1), and no adjustment is described for these statements. A printed p-value could come from a corrected threshold. The text does not describe a multiple-comparison correction for these six statements, and none was applied in the recomputation.

## Limitations & Scope of Verdict

The verdict covers six reported t-tests and nothing else. The audit did not examine the figures as images, the raw behavioral or neuroimaging data, the replay-template construction, or the supplement file that the precheck located. It did not check subject or trial counts beyond the printed group sizes, and it did not test whether the analyses were pre-specified. Other t-tests appear in the text, and this summary is limited to the six selected for recomputation.

The REPRODUCED_CLEAN verdict means that the six printed statistics and p-values agree arithmetically under the stated tailedness. It does not assess whether the analysis was appropriate for the design. The tailedness of the replay correlation tests is not labeled in the text, so the two-tailed recomputation for those statements is an interpretation. The unlabeled Wake-group value noted in the verification section was not counted. This audit makes no statement about the scientific conclusions of the paper beyond the arithmetic of the reported statistics.
