# Audit Report: Local US officials' views on the impacts and governance of AI: Evidence from 2022 and 2023 survey waves.

- Work ID: `psyc-pmc12500108`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0332919`
- PMCID: `PMC12500108`
- Journal: PLoS one (2025)

## Target Work & Canonical Source Anchors

This audit covers a survey of local US elected officials (county, municipal, and township level) collected by CivicPulse in two waves, May and June 2022 and May and June 2023. The article reports 1,028 complete responses, with 524 from 2022 and 504 from 2023. The article contains six tables and six figures, and 27 supplementary files that the precheck listed. This audit covers the six frequency and demographic tables (Tables 1 to 3). The three regression tables (Tables 4 to 6) were not sealed, as explained in the limitations.

The canonical source is the PMC JATS XML record (source `pmc_pmc12500108`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12500108&retmode=xml`, SHA-256 `1fb781e56700b9485e20d0665daa3b5ce9cc67d8b40e97dc156c6d83ef36e482`). The article names no ClinicalTrials.gov registrations, so no registry source was retrieved. The supplementary files were not retrieved.

## Audited Claims & Verbatim Quotes

The following printed passages were located with the quote tool and are the basis of the checks.

- Sample size, from the sample description: "We obtained a total of 1028 complete survey responses across both waves, with 524 and 504 responses from 2022 and 2023, respectively."
- Scope of descriptive statistics, from the methods: "they do not contain imputed data and are unweighted."
- Table 1 government level row: "Township 125 111 236 23.85% 22.02% 22.96%".
- Table 2 party row: "Democrat 197 174 371 37.81% 34.73% 36.30%".
- Table 3 gender row: "Women 149 89 238 29.33% 24.86% 27.48%".
- Table 3 race row: "White 443 302 745 86.02% 87.79% 86.73%".

The audited claims are the printed counts and percentages in Tables 1 to 3, together with the stated sample sizes in the text. All counts and percentages in this report are printed values except where marked as derived.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Verdict on every sealed row: REPRODUCED_CLEAN. Each row is a `contingency` check on one frequency table, with each printed count-sum and printed percentage recomputed from the table's own counts.

Sealed checks, with the derived column totals:

- Table 1, government level: column totals 524, 504, and 1028, matching the stated sample sizes. Row totals 236, 645, and 147 reconcile. All nine cell percentages and the three total percentages reproduce to two decimals.
- Table 2, party identification: column totals 521 (2022), 501 (2023), and 1022 (total). Row totals 371, 69, and 582 reconcile. All nine cell percentages and three total percentages reproduce, but only with the 521, 501, and 1022 denominators.
- Table 3, gender: column totals 508, 358, and 866. Row totals 238, 621, and 7 reconcile. All nine percentages reproduce, with the same caveat on denominators.
- Table 3, race and ethnicity: column totals 515, 344, and 859. Row totals 745 and 114 reconcile. All six printed percentages (two categories, each for 2022, 2023, and the total) reproduce.
- Table 3, education level: column totals 521, 498, and 1019. Row totals reconcile. All 21 printed percentages reproduce.
- Table 3, age (birth-year bins): column totals 515, 333, and 848. Row totals reconcile. All 51 printed percentages reproduce.

Conservation against the stated sample sizes, run on every table variable as required, with the failures listed. The stated sizes are 524 (2022), 504 (2023), and 1028 (total):

- Table 1 government level: 524, 504, 1028. No difference.
- Table 2 party: 521, 501, 1022. Differences of minus 3, minus 3, and minus 6.
- Table 3 gender: 508, 358, 866. Differences of minus 16, minus 146, and minus 162.
- Table 3 race and ethnicity: 515, 344, 859. Differences of minus 9, minus 160, and minus 169.
- Table 3 education: 521, 498, 1019. Differences of minus 3, minus 6, and minus 9.
- Table 3 age: 515, 333, 848. Differences of minus 9, minus 171, and minus 180.

These conservation failures are listed and not counted as findings. The printed Table 2 and Table 3 percentages use the variable-specific sums as denominators, so each mismatch disappears under that denominator. The article does not report item-level nonresponse counts for these variables. Its only stated exclusion is the 46 incomplete responses collected in 2022, which the text says were excluded from the analysis. That exclusion does not account for the 2023 gaps.

Rows that sit near a rounding threshold but reproduce:

- Table 1, 2022 township: 125 of 524 is 23.85496 percent, printed as 23.85. The distance to the 23.855 boundary is about 0.00004 points, so it reproduces but sits on the edge.
- Table 1, county share of the total column: 147 of 1028 is 14.2996 percent, printed as 14.30. It sits 0.0046 points above the 14.295 lower rounding boundary.

Discrepancies seen but not counted:

- The stated-N conservation failures listed above.
- Table 2 and Table 3 percentages match the variable-specific sums and do not match percentages computed from the stated 524, 504, or 1028 totals. For example, 371 of 1028 would be 36.09 percent, not the printed 36.30. The printed 2023 gender share 24.86 percent is 89 of 358, not 89 of 504, which would be 17.66 percent.

Regression tables 4 to 6 were not run. They print 95% confidence intervals and significance stars with Benjamini-Hochberg adjusted p-values but no standard errors or t statistics. A check that uses only the printed interval tests containment and is not substantive, so these rows were not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each printed percentage is tested by asking whether some integer count over the table's denominator rounds to the printed value. A value reproduces when at least one integer count gives it. For Table 1 the denominators are the stated 524, 504, and 1028, and every cell reproduces. For Table 2 and Table 3 the printed percentages reproduce with the variable-specific sums (521, 501, 1022; 508, 358, 866; 515, 344, 859; 521, 498, 1019; and 515, 333, 848), but not with the stated totals.

Derived values, computed for this audit: 371 of 1028 is 36.09 percent, against 36.30 percent printed. 89 of 504 is 17.66 percent, against 24.86 percent printed for 89 of 358. 302 of 504 is 59.92 percent, against 87.79 percent printed for 302 of 344. If the 2023 race sub-totals had been computed on 504 responses, the printed percentages would not reproduce. No counterfactual summary is sealed because no finding was sealed.

## Falsification Checks & Alternative Explanations

The methods statement that descriptive statistics use only original data, unweighted, is carried in each sealed check. Because the descriptives contain no imputed values, the imputation explanation does not account for the gaps in Tables 2 and 3.

Alternative explanations for the conservation failures, none of which can be tested from the article:

- Item-level nonresponse on the party, gender, race, age, or education questions, which the article does not count or report.
- Exclusion of responses that were incomplete for those items, which the article does not state for 2023.
- Transcription or table-construction error in the sub-totals.
- Use of a different sample for each variable, which the article does not state.

Supplementary sample-representativeness material (S8) may address item counts, but it was not retrieved, so this audit cannot decide between these explanations. The Table 1 totals match the stated sizes, so the sample-size statement is consistent with the government-level table.

## Limitations & Scope of Verdict

The audit covers the six frequency and demographic tables in the JATS XML record and the sample-description and methods sentences quoted above. Regression Tables 4 to 6 were not sealed because their printed intervals do not allow a substantive check. The six figures were not read, and no value was taken from an image. The 27 supplementary files were not retrieved, so the supplementary sample-representativeness and full regression results are outside the scope of this verdict.

The verdict REPRODUCED_CLEAN means that the six sealed frequency tables reconcile internally within rounding tolerance. It does not show that the stated sample of 1,028 responses is the denominator used for each variable. The per-variable shortfalls against that total are listed above as uncounted discrepancies, and the verdict does not resolve them. It makes no claim about the substantive survey findings or the regression results.
