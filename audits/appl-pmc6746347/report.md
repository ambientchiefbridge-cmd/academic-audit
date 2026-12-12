# Audit Report: Simplified clinical algorithm for identifying patients eligible for same-day HIV treatment initiation (SLATE)

- Work ID: `appl-pmc6746347`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002912`
- PMCID: `PMC6746347`
- Journal: PLoS medicine (2019)

## Target Work & Canonical Source Anchors

- `pmc_pmc6746347` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6746347&retmode=xml` (SHA-256: `43161a50b9e7d32fe72592dc7a5f06a0e022a1bb2cccec5873f73854414fae6c`)
- `ctgov_nct02891135` (`clinicaltrials_json`): the ClinicalTrials.gov record for NCT02891135 (SHA-256 recorded in `source_snapshot.json`)

The audited article reports an individually randomized trial of a single-visit antiretroviral therapy (ART) initiation algorithm in South Africa (600 randomized, 302 standard and 298 intervention) and Kenya (477 randomized, 237 standard and 240 intervention). The primary outcomes were initiation within 28 days and initiation within 28 days with retention at 8 months. The JATS full text is the canonical source for every printed count and percentage used here. The registry record was present in the snapshot but was not used by any counted check, because the registry comparison was not counted (see the Deterministic Forensic Verification section).

The printed sample-size statement of 197 patients per arm was compared with an exact Fisher calculation for 65 percent versus 80 percent at two-sided alpha 0.05 and power 0.90. That calculation gives power of 0.901 at 197 per arm (derived by enumeration), which is consistent with the printed design. This was a consistency check and is not counted.

## Audited Claims & Verbatim Quotes

Seven deterministic contingency and ratio checks were run. Each check's source locator is a verbatim printed row, extracted with `desk.py quote` and stored in `proof.json`. The rows used are: the Table 2 record-found row for the standard arm; the Table 1 CD4 block for the intervention arm; the Table 1 CD4 validity row for the South Africa standard arm; the Table 1 site counts for the South Africa intervention arm; the Table 2 initiation-within-28-days row for South Africa; the Table 2 same-day RR row for South Africa; and the Table 2 Kenya retention row.

For the 2 by 2 checks, the complement counts (non-initiators and non-retained patients) are derived by subtracting the printed count from the printed arm total. The complements are not printed in the article, and each check states that it uses derived complements.

## Deterministic Forensic Verification

Values marked as printed are read from the article. Values marked as derived are computed for this bundle.

- Uncounted observation 1 (Table 2, record found but did not initiate within 28 days, standard arm): the printed 78 of 302 gives 25.83 percent (derived), printed as 25 percent, where ordinary rounding gives 26. The three standard-arm values in this block (204, 78 and 20 of 302) round to 68, 26 and 7 percent, which sum to 101; the printed 68, 25 and 7 sum to 100 (derived). Removed from the counted set on review.
- Uncounted observation 2 (Table 1, CD4 categories, intervention arm, denominator 288): 60 of 288 gives 20.83 percent (derived), printed once as 20 and once as 21 percent. Ordinary rounding of the five categories (60, 45, 69, 54 and 60 of 288) gives 21, 16, 24, 19 and 21 percent, which sum to 101; the printed 20, 16, 24, 19 and 21 sum to 100 (derived). Removed from the counted set on review.
- chk-3, contingency (Table 1, CD4 validity for the South Africa standard arm): 4, 29 and 269 sum to the printed 302 (derived). The printed percentages 1, 10 and 89 match the exact values 1.32, 9.60 and 89.07 at zero decimals (derived). Verdict REPRODUCED_CLEAN.
- chk-4, contingency (Table 1, South Africa intervention-arm site counts): 124, 90 and 84 sum to 298 (derived). The printed 42 percent for site 1 matches 41.6 percent at zero decimals (derived). Verdict REPRODUCED_CLEAN.
- chk-5, contingency (Table 2, initiation within 28 days, South Africa): 204 of 302 gives 67.55 percent and 232 of 298 gives 77.85 percent (derived), matching the printed 68 and 78. Verdict REPRODUCED_CLEAN.
- chk-6, table_ratio_and_subgroup (log-scale midpoint, same-day initiation RR, South Africa): the printed RR of 4.94 lies at the geometric midpoint of its printed interval 3.52 to 6.94 (kernel output, 4.943). Verdict REPRODUCED_CLEAN.
- chk-7, contingency (Table 2, Kenya retention, initiation within 28 days and retained): 136 of 237 gives 57.38 percent and 137 of 240 gives 57.08 percent (derived), matching the printed 57 and 57. Verdict REPRODUCED_CLEAN.

The registry comparison was run once through the kernel and returned REGISTERED_ENDPOINT_DIVERGENCE. The divergence came from a lexical comparison of outcome titles: the registry titles are short ("Treatment initiation") while the article uses longer names. The registry descriptions for the two primary outcomes match the article's definitions (28 days; 28 days and retention at 8 months), and the registry enrollment of 1,077 matches the printed 600 plus 477. The registry start date of 2017-03-06 and registration date of 2016-09-01 match the article's statements. The kernel verdict is therefore treated as a lexical artifact and the check is not counted.

Several printed risk-difference intervals were recomputed by hand from the printed counts (derived). Using Wald intervals for the risk difference and log-scale Wald intervals for the risk ratio, the South Africa 90-day row gives a risk difference of 7.10 percentage points with interval 1.03 to 13.17, against a printed 7 percent (0% to 11%). The RR interval for the same row (1.012 to 1.174) excludes 1, but the printed risk-difference interval includes 0. The no-record-within-90-days row gives a derived risk difference of -7.10 with interval -13.17 to -1.03, against a printed -7 percent (-13% to 1%); the printed interval includes 0 while the printed RR interval (0.47 to 0.95) excludes 1. Newcombe intervals give 0.99 to 13.16 and -13.16 to -0.99 respectively (derived), so neither standard method reproduces the printed intervals. These differences are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets out the two percentage observations and the Kenya retention row. Neither percentage observation is counted. In both columns, ordinary rounding of the printed counts sums to 101 percent and the printed values sum to 100 percent, and in each column exactly one cell sits one point below ordinary rounding. That is the signature of a column forced to total 100 percent, a common presentation convention, so neither value is treated as a defect. For the Table 2 value, the printed 25 percent would require an integer count from 74 to 77 out of 302 under ordinary rounding (derived from the rounding interval 24.5 to 25.5 percent, which is 73.99 to 77.01 patients); under a sum-to-100 adjustment the printed 78 is consistent with 25 percent.

For the Table 1 value, the printed 20 percent for a count of 60 would require a denominator between 292.7 and 307.7 under ordinary rounding (derived), and the printed 288 gives 21 percent. Under a sum-to-100 adjustment applied to the intervention-arm column, one of the two cells with 60 patients is reduced to 20, which matches the printed column.

For the Kenya retention row, the printed risk ratio of 1.02 cannot be derived from the printed counts, which give 0.995 (derived). The printed risk difference of -1 percent has the opposite sign to the printed RR above 1. Under the printed counts the risk difference is -0.30 percentage points (derived). The derived values use integer counts, so no rounding range applies to them, and the printed risk difference and RR cannot be reconciled with each other under any single rounding convention.

## Falsification Checks & Alternative Explanations

For the Table 2 value, the most direct alternative is that the printed percentage was adjusted so that the column sums to 100. The standard-arm column prints 68, 25 and 7 percent, which sum to 100, while ordinary rounding gives 68, 26 and 7, which sum to 101. That adjustment explains the 25 percent. It is not stated in the article, but it cannot be excluded, so the value is not counted.

For the Table 1 value, the same adjustment explains the printed column: ordinary rounding of the five intervention-arm CD4 categories sums to 101 percent and the printed values sum to 100. A second alternative is that the two cells use different denominators (60 of 298 gives 20.13 percent, derived). Either explanation is benign, so the value is not counted.

The Kenya CD4 rows use the total arm size of 237 as the denominator (for example 38 of 237 gives 16 percent), while the valid-result line for Kenya standard arm gives 145. That denominator choice is not labelled, and it is not counted as a discrepancy here. It does show that the CD4 percentages in the table do not share one denominator across arms.

Other textual differences were noted and are not counted. The Discussion describes "exactly half" of South Africa patients as initiating on the same day, while the printed 161 of 298 is 54.0 percent (derived). The Results describe 161 of 298 as "just over half". The Abstract and Discussion describe increases of 10 percent and 27 percent for initiation within 28 and 7 days; these are percentage-point risk differences, not relative increases, and the printed relative risks are 1.15 and 1.72. The 7-day outcome is reported as an additional outcome and is not a registered primary outcome, which the article discloses.

## Limitations & Scope of Verdict

This audit ran seven contingency and ratio checks, of which five are counted, on printed counts, percentages and interval midpoints, and one consistency check on the printed sample-size statement. It does not audit the individual-level trial records, the randomization, the statistical models, the supplementary tables, or the registry comparison, which was not counted after the lexical artefact was identified. Risk-difference intervals were recomputed by hand and are reported as derived observations only.

The overall verdict is REPRODUCED_CLEAN on five counted checks, which reproduce their printed values within rounding. The two percentage observations are not counted because a sum-to-100 rounding adjustment explains both. The derived risk-difference intervals and the Kenya retention ratio (printed RR 1.02 and risk difference -1 percent against 0.995 and -0.30 points from the printed counts, derived) are also not counted; they are open observations that need the underlying data to resolve, and the verdict makes no statement about the trial's conclusions.
