# Audit Report: Identifying risk profile for adolescent e-cigarette use: A sex-stratified machine learning analysis.

- Work ID: `psyc-pmc12996931`
- Track: `psych-behavior`
- DOI: `10.1016/j.dadr.2026.100427`
- PMCID: `PMC12996931`
- Journal: Drug and alcohol dependence reports (2026)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC12996931, recorded in `source_snapshot.json` as source `pmc_pmc12996931`. The paper reports a cross-sectional analysis of adolescents from the first wave of the EPIC Study, a spring 2024 electronic survey of ninth graders in Southern California. The Methods section states that 1,854 students completed the survey and that the analysis was restricted to 1,829 students with complete data on the outcome and on sex at birth. Table 1 reports participant characteristics for the overall sample and for the female and male subgroups. Tables 2 and 3 report scaled variable importance from gradient boosting models. The audit covers Table 1 and the sample-size statements in the Methods and in the Results. It does not cover the model fitting, the tuning, or the predictive performance statistics, because those values are not printed in the tables and cannot be recomputed from the printed text.

## Audited Claims & Verbatim Quotes

The Methods section states the analysis sample: "the sample was restricted to 1829 students with complete data on the study outcome (e-cigarette use) and the stratification variable (sex at birth)." A footnote to Table 1 states the exclusions: "Participants who did not disclose their sex (n = 17) or did not provide a response (n = 8) were excluded from the study." The Results state that Table 1 covers "a sample of 1829 adolescents." The abstract reports that the sample is 54.7% female. Dividing the printed female count of 1,001 by 1,829 gives 54.73 percent, which rounds to the reported value.

The four Table 1 rows used as checks are sexual minority identity (335 overall, 256 female, 79 male), past 30-day e-cigarette use (66 overall, 37 female, 29 male), and parents who attended college (935 overall, 503 female, 432 male). The overall sex split (1,829 overall, 1,001 female, 828 male) is the fourth check. Each check asks whether the subgroup counts sum to the overall count, after accounting for the printed exclusions.

## Deterministic Forensic Verification

Precheck reported three tables in the JATS text, all of which were read. No NHST candidates, fabrication leads, correlation-matrix leads, or retraction flags were produced by precheck. The paper has one supplement file that was detected but not parsed.

Four substantive checks were run through the `supplement_conservation` denominator kernel and sealed as `chk-1` through `chk-4`. Each returned REPRODUCED_CLEAN with a raw gap of zero. Check 1 used main-text N = 1,829 with subgroup counts 1,001 and 828 and 25 declared exclusions (17 plus 8, printed in the Table 1 footnote). Check 2 used 335 against 256 and 79. Check 3 used 66 against 37 and 29. Check 4 used 935 against 503 and 432. Each check passes under the raw convention, which is the only convention the kernel needs to pass.

Sibling sweep: before counting the conservation checks, the same kernel check was run on every other block in Table 1. This covers the six Race/ethnicity categories (886, 485, 44, 230, 126, and 58 overall, each against its female and male counts). All ten blocks returned REPRODUCED_CLEAN with a raw gap of zero. No sibling failed. The race/ethnicity block was not sealed as a separate check because the categories are labelled but not stated to be mutually exclusive, and it is listed here only as a sibling result.

Percentages: the kernel does not test percentages, so each printed percentage was recomputed by hand. All 27 printed percentages (nine rows, each in overall, female, and male columns) reproduce to the printed one-decimal value under round-half-up. The rows closest to a rounding boundary are female Parents attended college, 503 divided by 1,001 gives 50.2498 percent (printed 50.2); female Hispanic or Latino, 494 divided by 1,001 gives 49.3506 percent (printed 49.4); and male Non-Hispanic Black, 17 divided by 828 gives 2.053 percent (printed 2.1). None of these is a discrepancy.

P-values in the Table 1 p column were examined but not counted. The paper does not name the test. Recomputing 2x2 chi-square tests with Yates correction gives p = 0.92 for past 30-day use and p = 0.44 for parents who attended college, matching the printed values. The sexual minority comparison gives p far below .01, consistent with the printed "< .01". The age p-value of .44 cannot be tested from one-decimal means that round to the same value in both groups. None of these p-values is used as a check.

Rows run: 10 blocks by the kernel (1 overall sex split, 3 sealed rows, 6 race/ethnicity categories sibling only), plus 27 hand-recomputed percentages. Rows sealed: 4. Rows that failed: none.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the sample flow printed in the paper. 1,854 students completed the survey. 25 were excluded for missing sex or no response (17 plus 8). 1,829 remained, split into 1,001 female and 828 male students. The counts flow through the same subgroup structure in each Table 1 row.

Sensitivity to the denominator: if the sex split were taken against the 1,854 completers with the 25 exclusions declared, the kernel would still pass, so the conservation test alone does not distinguish the two denominators. The printed percentages do. Sexual minority identity at 335 divided by 1,854 gives 18.07 percent, which would print as 18.1, but the paper prints 18.3, which matches 335 divided by 1,829. The printed percentages therefore use the 1,829 denominator.

Sensitivity to a single count: a one-count change in a subgroup would produce a nonzero raw gap of one in that block and would flag under the kernel. For percentages, the female Parents attended college count of 503 is the value that reproduces the printed 50.2. A count of 502 gives 50.1499 percent, which would print as 50.1. The printed percentage therefore pins the count to 503 within the one-decimal tolerance.

Values printed in the paper: 1,854, 1,829, 1,001, 828, 25, 17, 8, 335, 256, 79, 66, 37, 29, 935, 503, 432, and the percentages in Table 1. Values derived by this audit: all sums, the 54.73 percent female share, all hand-recomputed percentages, the 18.07 and 50.15 percent sensitivity values, and the Yates-corrected p-values. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The main alternative is that the female and male counts were drawn from a different sample than the overall column. If so, the subgroup sums would fall short of the overall counts. All four blocks and all six sibling race/ethnicity blocks conserve the overall count exactly under the raw convention, so this alternative is not supported by any sealed check.

A second alternative is that the 25 exclusions were a mistake in the Table 1 header rather than a true exclusion. This is not testable from printed values alone. The text and the footnote both state the exclusions, and the 1,854 minus 25 arithmetic matches the 1,829 analysis count, so the paper is internally consistent on this point.

A third alternative is that the percentages were computed on a different denominator for some rows. The overall-column percentages reproduce with 1,829. The female and male percentages reproduce with 1,001 and 828. A mixed denominator would have produced mismatches in at least one column, and none were found.

Discrepancies not counted: none failed a kernel check. The age p-value and the race/ethnicity p-value cannot be recomputed from the printed values and were not counted. The race/ethnicity category rows were run as siblings only.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to the sample-size and Table 1 count reconciliations described above, plus the hand-recomputed Table 1 percentages. It is not a verdict on the machine learning results, the variable importance rankings in Tables 2 and 3, the predictive performance, or the causal or predictive interpretation in the Discussion. Those values are not printed as recomputable statistics and the gradient boosting models cannot be re-fit from the published text.

Figure 1 was not read and was not used for any value. The single supplement file detected by precheck was not parsed, so statements about supplementary tables are outside this audit. The raw survey data are not available to the audit, so no check depends on individual-level records. The p-values in the Table 1 p column were checked only against Yates-corrected chi-square tests that the paper does not name, and were not counted as checks.

The verdict covers only the printed numbers in the cited tables and text as they appear in the canonical JATS source. This report makes no statement about the study beyond these arithmetic checks.
