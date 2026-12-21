# Audit Report: Use of Rapid Online Surveys to Assess People's Perceptions During Infectious Disease Outbreaks: A Cross-sectional Survey on COVID-19.

- Work ID: `psyc-pmc7124956`
- Track: `psych-behavior`
- DOI: `10.2196/18790`
- PMCID: `PMC7124956`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC7124956, recorded in `source_snapshot.json` as `pmc_pmc7124956` (SHA-256 `ae153a11fe5ea26643c9fc8551494f1d8b263f1946077dcf6c7ef1825a359564`, retrieved 2026-12-21). The study is a cross-sectional online survey of adults in the United States and the United Kingdom, recruited through the Prolific panel in March 2020. The text reports 5974 participants in total, and the Table 1 sample sizes are 2986 for the US and 2988 for the UK. The article metadata gives received 18 March 2020, accepted 27 March 2020, and published 2 April 2020, with a medRxiv preprint (10.1101/2020.03.13.20035568) listed as a linked version. Precheck found one table, nine figure blobs, one supplement, and no retraction, expression of concern, or published correction, so no `prior_scrutiny` object is recorded. The study design is not a probabilistic sample, and the authors state that no sampling weights were used, so the audit treats the printed counts as unweighted.

## Audited Claims & Verbatim Quotes

The audited claims are the sample-size denominators and the printed percentages in Table 1 (sample characteristics). The table opens with the verbatim text "Table 1 Sample characteristics. Characteristics US UK Number of participants 2986 2988 Female, n (%) 1519 (50.9) 1531 (51.2) Age group (years), n (%) 18-27 655 (21.9) 550 (18.4) 28-37 687 (23.0) 557 (18.6) 38-47 531 (17.8) 563 (18.8) 48-57" and continues through the age, education, income, and race blocks. The table quote used as the source locator for each count-sum check is the full Table 1 block extracted by `desk.py quote`.

The methods exclusion that bears on question-level denominators is verbatim: "Those who self-reported looking up an answer online for a question were excluded from the analysis for that particular question." This sentence is the `methods_quote` for each sealed check.

The body text also restates two Table 1 income sums as percentages, 2015 of 2986 US participants and 2223 of 2988 UK participants. These restatements were recomputed from the printed income rows and are covered by the income checks below.

## Deterministic Forensic Verification

Eight count-sum reconciliations were recomputed on Table 1 (six through the kernel and two in Python only): age groups, education, household income, and race or ethnicity, for each country. Six were sealed as REPRODUCED_CLEAN. The race or ethnicity blocks were recomputed and their counts also sum exactly to the printed N (2986 US, 2988 UK), but they were not sealed. The paper does not state that the race categories are mutually exclusive, and the block lists "Race or ethnicity" with no note that it is a single-response item, so the block was treated as a possible multi-select item and not as a partition. The Chinese descent, health care provider, and student rows are not partitions and were not run.

Each sealed check is the `supplement_conservation` kernel in `denominator_conservation` mode, with `partition_confirmed` set to true and `declared_missing_or_excluded` set to 0 because the paper prints no missing or excluded category for these blocks. Each check compares the sum of the printed subgroup counts with the printed sample size.

| Check | Block | Printed N | Sum of counts | Sum minus N | Largest recomputed percentage deviation (points) |
|---|---|---|---|---|---|
| chk-1 | US age groups (years) | 2986 | 2986 | 0 | 0.04 |
| chk-2 | UK age groups (years) | 2988 | 2988 | 0 | 0.05 |
| chk-3 | US education | 2986 | 2986 | 0 | 0.04 |
| chk-4 | UK education | 2988 | 2988 | 0 | 0.05 |
| chk-5 | US household income | 2986 | 2986 | 0 | 0.05 |
| chk-6 | UK household income | 2988 | 2988 | 0 | 0.05 |

Rows run: 8 count-sum rows (US and UK for four blocks), of which 6 were sealed and 2 (race or ethnicity) were recomputed and not sealed for the reason given above. Every sealed row sums exactly to its printed N, with a difference of zero.

Printed percentages were recomputed in Python from the printed counts as 100 times the count divided by N, rounded half-up to one decimal. For all eight blocks, every printed percentage reproduces at one decimal place. The largest absolute deviation between a recomputed value and its printed value, before rounding, is 0.050 points, at UK household income: 60-67.5k. This is inside the half-unit of 0.05 points for one-decimal percentages. The two body-text restatements also reproduce: 2015 divided by 2986 is 67.5 percent, and 2223 divided by 2988 is 74.4 percent.

Values in this report are of three kinds. Printed values are the counts, percentages, and sample sizes read from the table and the text. Derived values are the sums, differences, and recomputed percentages computed from those printed values. No value was read off a figure image. The 95 percent confidence intervals attached to the percentages in the text were not recomputed, because the counts behind each printed percentage are not printed, so the interval inputs cannot be reconstructed without assumptions the paper does not state.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the only path the checks exercise: a printed sample size is compared with the sum of printed subgroup counts, and each printed percentage is compared with the count divided by that sample size. Because every subgroup count is an integer and every sum matched, the count tolerance is exactly zero and no count was flagged.

For the percentage comparisons, the kernel half-unit at one decimal is 0.05 points, and a row would flag only when the derived and printed values differ by more than two half-units, which is 0.10 points. No row exceeded that threshold. The largest deviation, 0.050 points, sits within the half-unit and so is treated as rounding. No sensitivity variant was needed because no check failed.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for a count sum that does not match N is an undisclosed exclusion, such as participants removed from one question. The paper discloses a question-level exclusion: 81 US participants and 63 UK participants who reported looking up an answer online were excluded from the analysis for particular questions. That exclusion applies to question-level results, not to the demographic table, and the Table 1 subgroup sums equal the full printed N in both countries. The exclusion therefore does not explain any gap, because there is no gap to explain.

A second alternative is that the printed percentages use a different denominator, for example the number of respondents who answered a given question. For every block checked, the printed percentages reproduce against the printed N, so no alternative denominator is needed to reconcile them.

A third alternative is that rounding alone accounts for a small mismatch. Because all percentages reproduce within the one-decimal half-unit, rounding does not need to be invoked for any sealed row.

The race or ethnicity blocks were recomputed as sibling checks of the same table. Their counts also sum exactly to N, so no failure was found in that sibling. They are reported here and were not counted because the categories may overlap.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the demographic table: count sums against the printed sample sizes, and printed percentages against recomputed values. It does not evaluate the questionnaire items, the attitude results in the figures, the regression or descriptive statistics in the body, or the confidence intervals, which were not recomputed for the reasons given above. The supplement listed by precheck was not accessed, and no figure image was used as a source of values. The race or ethnicity blocks were not sealed because the categories may be multi-select, so they are outside the verdict. The six sealed checks are the substantive basis for REPRODUCED_CLEAN, which requires at least two. Nothing in this report asserts intent or a cause for any value, and the verdict describes only what the printed numbers reproduce.
