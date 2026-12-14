# Audit Report: Responsiveness of PROMIS and Patient Health Questionnaire (PHQ) Depression Scales in three clinical trials.

- Work ID: `clin-pmc7860196`
- Track: `clinical-trials`
- DOI: `10.1186/s12955-021-01674-3`
- PMCID: `PMC7860196`
- Journal: Health and Quality of Life Outcomes

## Target Work & Canonical Source Anchors

The target is a secondary analysis of three randomized controlled trials (CAMEO, SPACE, and SSM), totaling 651 participants. It compares how PROMIS depression short forms and the PHQ-9 and PHQ-2 respond to change, anchored to prospective and retrospective global ratings of mood change. The analysis uses within-group standardized response means (SRM), omnibus and pairwise tests of change scores, and areas under the receiver operating characteristic curve (AUC).

The canonical source is the PMC JATS full-text record, anchored in the source snapshot as `pmc_pmc7860196`. The audit used only the cached full text: Table 1 (sample characteristics), Tables 2 and 3 (change scores by global rating group), Tables 4 and 5 (AUC), and the Methods and Results text. The precheck found no supplement. No figure image was used for any number in this report.

Values are labelled as printed (stated in the paper), derived (computed by the audit from printed values), or figure-only (read from a figure image; none were used).

## Audited Claims & Verbatim Quotes

Table 1 prints a sample size for each trial: 153 (CAMEO), 240 (SPACE), and 258 (SSM). The Methods state the same sample sizes. The race rows of Table 1 are printed as counts with one-decimal percentages. Tables 2 and 3 print a total N with a breakdown into better, same, and worse groups for each trial.

The audit checked whether the printed race categories sum to each printed sample size, whether the printed race percentages reproduce, and whether the printed group totals in Tables 2 and 3 equal the sum of their groups. Quotes were extracted with the verified `quote` tool and are stored as `source_locator` objects in `proof.json`.

## Deterministic Forensic Verification

Nine `supplement_conservation` checks in `denominator_conservation` mode were run.

Race conservation in Table 1 (derived sums, all exact):

- CAMEO: 111 + 37 + 5 = 153, equal to the printed sample size.
- SPACE: 207 + 18 + 15 = 240.
- SSM: 166 + 78 + 14 = 258.

Race percentage reproduction (derived from printed counts over the printed sample size): all nine printed race percentages reproduce at one-decimal rounding. The SPACE White value is exactly 86.25 when derived, and the printed 86.2 sits at the rounding boundary, inside the half-unit bound. The SPACE Other value derives to 6.25 and prints as 6.3.

Group totals in Tables 2 and 3 (printed totals against the printed group counts, all exact):

- Table 2: CAMEO 55 + 58 + 22 = 135; SPACE 87 + 114 + 22 = 223; SSM 70 + 131 + 38 = 239.
- Table 3: CAMEO 79 + 41 + 18 = 138; SPACE 89 + 120 + 15 = 224; SSM 136 + 82 + 20 = 238.

Sensitivity: at one-decimal precision, the kernel tolerance is 0.10 points, which is twice the half-unit. The largest derived deviation among the nine race percentages is 0.05 points, so none would flag.

Figure-only values: none used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the reconciliation logic: printed group counts are summed and compared with the printed total, and the printed race percentages are recomputed from the same counts. All nine group sums reconcile exactly, so no counterfactual count is needed to explain the verdict.

Several Table 1 rows do not sum to the printed sample size. These rows are not used as checks. For Sample 2 marital status, the counts sum to 239 against N = 240. For Sample 3 education, the counts sum to 255 against N = 258. For Sample 3 marital status, the counts sum to 257 against N = 258. The printed percentages in those rows reproduce only with the smaller sums as denominators. For example, the Sample 2 married count of 135 derives to 56.5 percent over 239 but 56.3 percent over 240, and the printed value is 56.5. The text does not state how missing demographic values were handled, so the sum-based denominators are the only ones that reproduce the printed percentages.

## Falsification Checks & Alternative Explanations

Alternative explanation for the race sums: a race category could have been derived as the remainder of the total. The paper does not say how categories were computed, so the sums show internal consistency only.

Alternative explanation for the Table 1 shortfalls: missing demographic data excluded from each row. The Results describe the analysis sample as participants with complete psychometric data. They do not describe missing demographic data, so this explanation is consistent with the printed percentages but is not disclosed in the text.

Text and table disagreement in the agreement analysis: the Results give 136 CAMEO participants and 238 SSM participants for the agreement between retrospective and prospective anchors. Table 2 gives 135 and 239. The 223 SPACE figure matches. These differences are not counted.

Table 5 interval, single cell: the PHQ-2 CAMEO interval is printed as 0.597 to 0.690 around an AUC of 0.598. Its midpoint is 0.6435, a difference of 0.0455 from the printed AUC. Of the 76 AUC intervals extracted from Tables 4 and 5 by pattern match, 72 have midpoints within 0.002 of the printed AUC. Three others (Table 4 PROMIS 4-item prospective SPACE at 0.819, Table 4 PROMIS 8-item prospective SSM at 0.687, and Table 5 PROMIS 6-item prospective SPACE at 0.712) are off by 0.002 to 0.005, which is consistent with an asymmetric interval method. This pattern looks like a single-cell typo in the lower bound, but the paper does not say so, and the kernel does not test AUC interval centering. It is not counted.

Duplicated rows: no whole row is duplicated in Tables 1 through 5. Each row differs in its counts or estimates.

Discrepancies seen but not counted:

1. Table 5, PHQ-2 CAMEO interval, described above.
2. Table 1 demographic rows that sum to less than the printed sample size, described above.
3. Results text against Table 2 for the CAMEO and SSM agreement counts, described above.
4. Table 2 row formatting: some interval lower bounds are printed with a stray character or missing parenthesis (for example, the CAMEO PHQ-2 same row in Table 2 and the CAMEO PROMIS 8-item row in Table 5). These do not change a value.

## Limitations & Scope of Verdict

The verdict covers the internal arithmetic of the Table 1 race rows, the Table 1 race percentages, and the group totals in Tables 2 and 3. It does not verify the SRM values, the standard deviations used to compute them, the omnibus or pairwise p values, the AUC confidence intervals, or any figure value. The underlying trial data are not in the audit scope, so no statistic was re-computed from patient-level data.

Nine checks were recorded, all of them count-conservation checks. That meets the two-substantive-check minimum for a clean verdict. Discrepancies listed above were not counted and are not findings. The Table 1 shortfalls and the single Table 5 interval are reported so a reader can see them, and neither changes the verdict.
