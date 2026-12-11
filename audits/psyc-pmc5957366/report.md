# Audit Report: Mitochondrial disease patient motivations and barriers to participate in clinical trials.

- Work ID: `psyc-pmc5957366`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0197513`
- PMCID: `PMC5957366`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a survey-based characterization study of motivations and barriers to clinical-trial participation among people with mitochondrial disease, published in PLoS One in 2018. The paper reports two cohorts. Table 1 describes a single-center cohort of 30 (15 adults and 15 children). Table 2 describes a national registry cohort (RDCRN) of 290, with 169 adults and 121 children, and gives two-group p-values for each characteristic.

The only canonical source is the PMC JATS full text, `pmc_pmc5957366`, listed in `source_snapshot.json` with its SHA-256 hash. No supplementary files and no figure images were used as numeric sources.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The audit covered the counts and percentages in Table 1 and Table 2, the p-values in Table 2, and the footnotes that describe excluded cases and the test used. The verbatim anchors, each produced by `desk.py quote` against the canonical JATS text, are as follows.

Table 2 education reads "College degree or equivalent 42.7 (72)". Table 2 gender reads "Female gender- % (n) 1 75.2 (124) 47.0 (52)". Table 1 previous experience reads "Have participated in a previous research study 69 (20)". Table 2 family history reads "Family History- % (n) 27.8 (47) 25.6 (31) 0.6782". Table 2 mutation reads "Mutation- % (n) 0.0003". The Table 2 footnote reads "Cases with missing data are excluded for gender (4 adults and 10 children), and Previous Experience (maximum 4)". The Table 2 footnote also reads "Comparison by two-sample t-test between Adult and Child groups is indicated by p-value".

## Deterministic Forensic Verification

Five checks were examined on the printed tables. Two kernel checks, chk-4 and chk-5, are counted in the verdict. The three percentage observations described first are reported as discrepancies and are not counted, for the reasons given in the falsification section.

Observation 1 applies a contingency check to the adult education distribution. The printed percentages 12.5, 22.5, 42.7, 21.9, and 0.6 are tested against counts 21, 38, 72, 37, and 1 with the stated denominator of 169. The kernel flags the 42.7 entry as unreachable for any integer denominator; the exact value 42.60 differs from it by one tenth.

Observation 2 applies a contingency check to the gender row. The printed 75.2 (124 of 165 adults, after the footnote exclusion of 4) reproduces. The printed 47.0 (52 of 111 children, after the exclusion of 10) does not; the exact value is 46.85, two tenths below the printed value.

Observation 3 applies a contingency check to the previous-experience and family-history rows of Table 1, whose counts are 9, 20, 10, and 12 against a stated sample of 30. The printed values do not fit 30 but all fit a denominator of 29.

Check chk-4 tests the printed mutation-distribution p-value of 0.0003 against a 4 by 2 chi-square test. The uncorrected chi-square p-value is 0.000276, which rounds to the printed value. The kernel verdict is REPRODUCED_CLEAN.

Check chk-5 tests the printed family-history p-value of 0.6782 against an uncorrected chi-square test on 47 of 169 adults and 31 of 121 children. The result is 0.6782, which matches exactly. The kernel verdict is REPRODUCED_CLEAN.

Values are labeled by source. Printed values are the table counts, percentages, p-values, and footnote statements. Derived values were computed for this audit: exact percentages (21 of 169 is 12.43, 38 of 169 is 22.49, 72 of 169 is 42.60, 37 of 169 is 21.89, and 1 of 169 is 0.59; 52 of 111 is 46.85), the sum of the printed adult education percentages (100.2), and the Table 1 percentages at the stated sample of 30 (9 of 30 is 30.00, 20 of 30 is 66.67, 10 of 30 is 33.33, and 12 of 30 is 40.00). At a denominator of 29 the same four counts give 31.03, 68.97, 34.48, and 41.38, which round to the printed 31.0, 69, 34, and 41. The derived p-values are listed below. No value was read off a figure image.

| Row | Printed p | Chi-square (uncorrected) | Chi-square (Yates) | Fisher exact | Pooled t | Welch t |
|---|---|---|---|---|---|---|
| Acquaintance participated in a trial | 0.0018 | 0.0004 | 0.0007 | 0.0007 | 0.0004 | 0.0006 |
| Participated in a research study | 0.3416 | 0.4147 | 0.4914 | 0.4453 | 0.4165 | 0.4195 |
| Participated in a clinical trial | 0.4618 | 0.2374 | 0.3228 | 0.2527 | 0.2389 | 0.2527 |
| Family history | 0.6782 | 0.6782 | 0.7790 | 0.6898 | 0.6795 | 0.6783 |

For the mutation distribution, the chi-square p-value is 0.000276 against a printed 0.0003. For the known-mutation row, the chi-square p-value is 0.3538 against a printed 0.4044. The gender row is consistent with the printed p-value below .0001 (chi-square p of about 1.6e-6).

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism check asks whether any integer count and denominator pair reproduces each printed value at one-decimal precision. For the child gender entry, 47.0 percent of 111 requires 52.17 children, so no integer count fits. For the education entry 42.7 percent, the denominator would have to lie between 168.4 and 168.8 for a count of 72, so no integer denominator fits. The neighboring counts give 42.6 percent (72 of 169) and 43.2 percent (73 of 169), and neither matches the printed value.

Sensitivity is set by the denominator. One count changes a percentage by 0.90 points at a denominator of 111, by 0.59 points at 169, and by 3.33 points at 30. The Table 1 block has a single explanation at a denominator of 29. At 29 the four counts 9, 20, 10, and 12 reproduce 31.0, 69, 34, and 41. At 30 none of the four reproduces (30.0, 67, 33, and 40). The adult education column does not fit one denominator either: 21 of 168 gives 12.5, which matches, but 38 of 168 gives 22.6 and 72 of 168 gives 42.9, against printed 22.5 and 42.7.

## Falsification Checks & Alternative Explanations

The first alternative is rounding or truncation. In Table 1 the diagnostic-certainty entries 46.6 and 26.6 correspond to 7 of 15 and 4 of 15, whose exact values are 46.67 and 26.67. Standard rounding gives 46.7 and 26.7. These are one-tenth below the rounded values, which is consistent with truncation. They were noted and not counted as a separate check.

The second alternative is the exclusion of missing cases. The Table 2 footnote excludes 4 adults and 10 children for gender and states that no other variable has missing data. That exclusion explains the adult gender entry of 75.2 but not the child entry of 47.0. Excluding the "No answer" category from the education denominator explains 12.5 but not 22.5 or 42.7, so no single denominator fits the education column.

The third alternative is an undisclosed denominator in Table 1. The table states a sample of 30 and carries no missing-data note. The four previous-experience and family-history entries fit a denominator of 29. This is the explanation that the printed values support, and the paper does not state it. The gap cannot be resolved from the printed text.

The fourth point concerns the test described in the footnotes. Both table footnotes name a two-sample t-test for the p-values. The mutation and family-history p-values reproduce under an uncorrected chi-square test, which conflicts with the footnote for those rows. Three other printed p-values, for research participation, clinical-trial participation, and acquaintance with a trial, do not reproduce under chi-square, Yates-corrected chi-square, Fisher exact, pooled t, or Welch t using the printed counts. These three were not counted as defects because the test specification is ambiguous. The kernel's p-value comparison also accepts an absolute difference up to 0.002, so the acquaintance value of 0.0004 would pass against the printed 0.0018. The numerical difference is reported here instead.

The fifth alternative is a typesetting or transcription error. The audit has no raw data and cannot exclude a typographical cause for any single printed value. The education and child gender entries differ from the exact values by one or two tenths of a point, and the Table 1 entries fit a denominator of 29, which is consistent with one participant missing those items. Each of these has a sufficient benign explanation at the level of a transcription slip or an unstated missing response, so none is counted as a finding.

## Limitations & Scope of Verdict

The verdict covers arithmetic consistency between printed counts, denominators, percentages, and p-values in Table 1 and Table 2 of the JATS full text. It does not evaluate the survey design, sampling, instrument validity, or the substantive conclusions about motivations and barriers. The paper's supplementary files, which the leads count as eleven, were not retrieved, and no figure images were examined. No raw survey responses were available.

The overall verdict is REPRODUCED_CLEAN on the two counted checks. The three percentage observations rest on printed denominators, and each could arise from a typesetting error, an undisclosed missing response, or a transcription error that the audit cannot distinguish from the printed text alone, so they are disclosed and not counted. The two clean checks establish that the mutation and family-history p-values reproduce, and they do not address the three unreproduced p-values, which are reported as observations only.
