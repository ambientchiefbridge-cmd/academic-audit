# Audit Report: Prevalence and Risk Factors of Moral Distress Among Surgeons Specialized in Oncology Care.

- Work ID: `psyc-pmc13774216`
- Track: `psych-behavior`
- DOI: `10.1245/s10434-026-20363-3`
- PMCID: `PMC13774216`
- Journal: Annals of surgical oncology

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML record for PMC13774216, fetched through the NCBI efetch endpoint and cached locally (SHA-256 `3d96a6051606f5f6d380f7130a58ba1a844e87972b09eed13ef10262062e3921`, as recorded in the scaffold). The article is a cross-sectional survey of surgeons in oncology care at one comprehensive cancer center, using the Measure of Moral Distress for Healthcare Professionals (MMD-HP). The Results section states that the survey was completed by 45 individuals, with a response rate of 19.3 % (45/233). The recomputed rate is 45/233 = 19.31 %, which rounds to the printed value.

The article prints three tables and three figures. Precheck found no retracted references, no Crossref update or relation records, no trial registration number, and no linked code repository. Publication dates in the JATS metadata are received 2026-03-11, accepted 2026-07-16, and published 2026-09-12. Precheck reports two supplement files (Table S1 and Table S2 are cited in the text). Those supplements were not read, and the figures were not used for any check.

## Audited Claims & Verbatim Quotes

The Results text states: "The survey was completed by 45 individuals, with a response rate of 19.3 % (45/233)." It also states: "Of the 45 respondents, 13 (28.9 %) were trainees and 32 (71.1 %) were faculty." The Statistical Analysis section states: "Participant characteristics were summarized using frequencies and percentages for categorical variables." Footnote e of Table 1 states: "Prefer not to respond responses are excluded from statistical analysis."

The audited claims are the printed counts and percentages of Table 1. Each row's count total is checked against the respondent denominator printed in the table header (n = 45) or in the Results text (32 faculty). Each printed percentage is recomputed from its count and denominator. The verbatim source window for every sealed check is the full Table 1 block, extracted with `desk.py quote` and stored in each check's `source_locator`.

The Results text also gives trainee and faculty medians as "58 vs 65" (p = 0.670). Table 1 prints the trainee median as 59.0, and the Discussion gives "65 vs 59". This is discussed under the falsification section below.

## Deterministic Forensic Verification

Rows run: 11 categorical count blocks in Table 1 (age, gender, race and ethnicity, role, surgical specialty, ICU or acute care practice, faculty rank, years in service, ever left or considered leaving, currently considering leaving, previous palliative care training). Rows sealed: 9, as `supplement_conservation` checks in `denominator_conservation` mode (`chk-1` through `chk-9`). Two rows were run but not sealed (race and ethnicity, years in service), for the reasons given in the falsification section.

Each sealed row's counts sum to the printed denominator: 45 for age, gender, role, surgical specialty, ICU or acute care, left or considered leaving, currently considering leaving, and previous palliative training, and 32 for faculty rank. Every printed percentage in those nine rows reproduces at one decimal place. Count totals and percentages were computed in Python from the printed counts.

Sibling check: the same count-sum and percentage test was run on every categorical block in Table 1, so no failing sibling was left unlisted. None of the 11 rows failed its sum test or its percentage test. Table 2 has no counts. Table 3 reports medians with ranges and no counts, so it has no conservation test.

Printed, derived, and figure values: the counts, percentages, p-values, medians, and interquartile ranges are printed in the tables, and the 45, 32, and 233 denominators are printed in the text or header. The sums and recomputed percentages are derived. No value was read off a figure image.

Abstract restatements: the abstract's 48.9 % female (n = 22), 28.9 % trainees (n = 13), 28.9 % ICU or acute care (n = 13), 26.7 % palliative care training (n = 12), 8.9 % (4) considering leaving, and 24 % (n = 11) considering or having left all match Table 1. The abstract's 24.4 % racial and ethnic minorities (n = 11) equals the sum of the four non-white race rows (4 + 3 + 3 + 1), but the paper does not define the grouping, so that statement is not counted. The abstract median of 61 (IQR 33 to 86) matches the Results text and cannot be recomputed.

Rounding bounds (derived): for each printed percentage, the only integer count out of the stated denominator that rounds to it at one decimal is the count printed in the table. Examples: 44.4 % of 45 is 20 only; 28.1 % of 32 is 9 only; 43.8 % of 32 is 14 only. The largest gap between a derived percentage and its printed value is 0.05 points, in the 14/32 row (43.75 printed as 43.8). That gap sits exactly on the half-unit boundary and reproduces under both round-half-up and round-half-even, so it is listed as near a threshold but not as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the arithmetic link between printed counts, the printed denominator, and the printed percentages. Because all nine sealed rows reconcile, no counterfactual count is implied. The sensitivity threshold used in the kernel flags a row only when the derived and printed values differ by more than two half-units. At one decimal place that is 0.10 points. No percentage in the nine sealed rows is within 0.10 points of that threshold, and the largest gap is 0.05 points, so no row would be flagged under that tolerance.

For the two rows not sealed, the same arithmetic gives the same reconciliation, but the statement that the row partitions the respondents is not confirmed by the paper (race and ethnicity), or the denominator is not printed for that row (years in service). Those two cases are discussed in the next section.

## Falsification Checks & Alternative Explanations

Race and ethnicity (not sealed). Its counts sum to 45 and its percentages reproduce (62.2, 8.9, 6.7, 6.7, 2.2, 13.3). The categories are not labeled as mutually exclusive, and the labels "Non-Hispanic white" (28) and "Non-Hispanic" (4) sit beside the separate "Hispanic" (3) row. The paper does not state the partition rule, so this row was not counted as a conservation check. The label "Non-Hispnic white" also contains a spelling error, which is noted here only.

Years in service (not sealed). Its counts sum to 32 (7, 14, 11), and the printed percentages reproduce using 32 (21.9, 43.8, 34.4). The table does not print this denominator. The number 32 is the faculty count in the Results text, but the paper does not state that this row is restricted to faculty. Using 32 as the printed denominator would rely on a number inferred from the same sum, so this row was not sealed.

Text and table mismatch (not counted). The Results text gives the trainee median as 58 (vs 65 for faculty, p = 0.670). Table 1 prints 59.0 for trainees, and the Discussion gives "65 vs 59". The table and the Discussion agree with each other and disagree with the Results text by one point. This is a single printed value that the other sources contradict, so it is recorded here and is not a counted finding.

Repeated value tuple (not counted). The rows for assistant professor (n = 9) and years in service 0 to 5 (n = 7) both print the same MMD-HP median and interquartile range, 76.0 (64.0 to 108.0). The rows differ in count and in their percentages, and no whole row is duplicated. This is recorded as a coincidence that cannot be confirmed or excluded from the printed values alone.

Unverified printed statistics (not checked). The Table 1 p-values depend on Fisher's exact test (categorical) or Mann-Whitney and Kruskal-Wallis tests (continuous). These require the group-level cell counts or the raw scores, which are not printed. The same applies to the Table 3 p-values, the trainee-within-cohort p = 0.015 cited in the text, and the overall median of 61.0 (IQR 33.0 to 86.0). None of these were recomputed.

Label note (not counted). The Table 3 column headers read "Trainees n (range)" and "Faculty n (range)", but the cells contain medians with ranges (for example 9.0 (5.0 to 25.0)). This is a labeling issue and was not treated as a count.

Alternative explanation for all sealed rows: a row could reconcile by chance when a printed count was transcribed from a different row. The rounding-bound analysis above shows each printed percentage maps to one count only, which makes a transposition between rows of the same block detectable. No such pattern was found.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the nine sealed Table 1 checks: that the printed category counts sum to the printed denominator and that the printed percentages reproduce at one decimal place. It is not a finding about the validity of the survey, its sampling, or the response rate beyond recomputing the printed 19.3 %. The verdict does not cover p-values, medians, interquartile ranges, or the Table 3 and Figure 2 and 3 values, because no group-level data or raw responses were printed or available in the cache. The two supplement tables (Table S1 and Table S2) were not read. Figures were not used. Because the survey has 45 respondents, a single respondent changes most percentages by about 2.2 points, and the verdict makes no claim about the representativeness of the sample.
