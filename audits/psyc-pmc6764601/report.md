# Audit Report: Layer-dependent activity in human prefrontal cortex during working memory

- Work ID: `psyc-pmc6764601`
- Track: `psych-behavior`
- DOI: see `work_meta` in `proof.json`
- Journal: published 2019 (see `work_meta`)

## Target Work & Canonical Source Anchors

The article reports high-resolution functional MRI of the dorsolateral prefrontal cortex during a delayed-response working memory task, with activity compared across cortical depth (superficial and deeper layers), trial type (manipulation versus maintenance, action versus non-action) and trial period (delay versus response). The canonical source is the PMC JATS XML recorded in `source_snapshot.json`. The article contains no tables. Its statistics are in the Results text and the figure legends: two-way repeated-measures ANOVAs with F(1,14) statistics, and paired t tests with t(14) statistics. The sample is stated as 15 sessions from 13 unique subjects. Eight supplementary files are listed; they were not retrieved into this bundle.

## Audited Claims & Verbatim Quotes

Nine statistics in the Results text were tested: seven F(1,14) tests and two paired t tests. The F tests are interaction and main-effect tests on layer, trial type and trial period; the t tests compare accuracy and reaction time between manipulation and maintenance trials.

Quotes were taken from the cached JATS XML with the verified quote tool. Each F test quote contains its printed statistic, numerator and denominator degrees of freedom, and p value. The Methods sentence "we report the Greenhouse-Geisser-corrected p-value for all tests" is the methods quote used for every ANOVA check.

## Deterministic Forensic Verification

Of the nine statistics, 6 checks were sealed. Four F tests with decimal p values (F = 0.19, 26.0, 13.4 and 30.5) fail: their printed p values do not match the exact p for the stated F at df 1 and 14. These are sealed as failing nhst checks (chk-f-0190, chk-f-26, chk-f-134, chk-f-305). Two paired t tests (t = -3.28, p = 0.01; t = 1.29, p = 0.22) reproduce within rounding and are sealed as passing checks (chk-t-3.28, chk-t-1.29).

Three further statistics could not be bound. Their printed p values are written with a superscript exponent, which the article text flattens into a form that cannot be bound to a numeric token. They are listed as unsealed: F(1,14) = 34.7 (p = 7.7e-5), F(1,14) = 92.7 (p = 6.9e-6) and F(1,14) = 123.0 (p = 2.6e-8). By hand, F = 34.7 and F = 92.7 do not reproduce their printed p values at df 14 or df 12, and F = 123.0 does reproduce at df 14.

The four failing results, with their exact p values (derived from the F distribution):
- F(1,14) = 0.19, p = 0.68: exact p at df 14 is 0.6696; at df 12 it is 0.6707 (both derived).
- F(1,14) = 26.0, p = 0.002: exact p at df 14 is 0.000162; at df 12 it is 0.0002622 (both derived).
- F(1,14) = 13.4, p = 0.004: exact p at df 14 is 0.00257; at df 12 it is 0.003263 (both derived).
- F(1,14) = 30.5, p = 0.0003: exact p at df 14 is 7.512e-05; at df 12 it is 0.0001314 (both derived).

Rows run: 9 statistics. Checks sealed: 6 (4 failing, 2 passing). Unsealed: 3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing F test, the counterfactual is the F statistic that would give the printed p at df 14. The printed p values of the four failing tests correspond to df values that differ from 14 and from 12, and no single df reproduces all four. Across df 1 to 60, the df values that reproduce each printed p are: F = 0.19, df 5 to 7; F = 26.0, df 6 only; F = 13.4, df 10 to 11; F = 30.5, df 10 only. None of these matches the stated df of 14 (15 sessions) or 12 (13 subjects). The F statistic would need to be about 0.19 for p = 0.68 at df 14, which it is not: at df 14 the F statistic of 0.19 corresponds to p = 0.67 (derived). The rounding interval of F (0.185 to 0.195) gives p between 0.6656 and 0.6738 at df 14, which does not contain 0.68.

The Greenhouse-Geisser correction that the Methods say was applied to all tests has no effect on these statistics. For a two-level within-subject factor the numerator degrees of freedom are 1, so the sphericity estimate is 1 and the corrected p equals the uncorrected p. The p values are therefore not explained by that correction.

## Falsification Checks & Alternative Explanations

Alternative denominators were tested: 14 and 12 degrees of freedom were both rerun, and every df from 1 to 60 was searched. No single df reproduces the four failing p values together. The two t tests use df 14 and reproduce at the printed precision, which supports df 14 as the stated sample size for the paired tests.

Tailedness: the F tests are reported as two-tailed (an F test is an upper-tail test, and its two-sided p equals that upper tail). The t tests are reported without a tail statement; the two-sided p is used, and the one-sided p for t = -3.28 at df 14 (0.0027, derived) would not reproduce the printed 0.01 under any rounding either, so the conclusion for the t tests does not depend on tailedness.

Each failing result keeps its significance decision. F = 26.0 (p = 0.002 printed, about 0.0002 exact) and F = 30.5 remain significant at p < 0.001; F = 13.4 (about 0.0026 exact) remains significant at p < 0.01; F = 0.19 (0.67 exact) remains non-significant. The discrepancies change the reported magnitudes, not the decisions.

Figure legends repeat the text p values (for example p = 0.68 and p = 0.004 in Figure 2b). Because the legends repeat the same printed values, they add no independent test of the F statistics.

## Limitations & Scope of Verdict

The audit covers the Results text, the figure legends and the article's own degrees of freedom. The supplementary files (Figures S1 to S7 and supplementary material) were not retrieved, so no check uses them. The underlying fMRI data and analysis code were not retrieved, so the F statistics themselves are not recomputed from data. Three statistics are unsealed because their printed p values cannot be bound to a quotation; this is a limit of the text encoding, not a judgement about the values.

The verdict is limited to arithmetic agreement between each printed F statistic, its degrees of freedom and its printed p value. The four failing tests do not change any significance decision reported in the article. The verdict does not assess the experimental design, the layer-depth method, the vascular confounds noted by the authors, or the interpretation of the layer-dependent results.
