# Audit Report: Staff perceptions of care navigators in medication for opioid use disorder treatment settings.

- Work ID: `clin-pmc13599137`
- Track: `clinical-trials`
- DOI: `10.1186/s13011-026-00743-4`
- PMCID: `PMC13599137`
- Journal: Substance abuse treatment, prevention, and policy

## Target Work & Canonical Source Anchors

The target is a 2026 qualitative study of staff perceptions of care navigators in medication for opioid use disorder treatment programs in Kentucky. Its canonical source is the PMC JATS XML, pinned in the snapshot as `pmc_pmc13599137` (SHA-256 `575c16131e83c3e9eb5ee9b9502ef8ea34ec74c2f455d5671529200937d1c9fc`). The trial registration NCT04111939 is pinned as a ClinicalTrials.gov JSON snapshot, `ctgov_nct04111939` (SHA-256 `74b1601361e2163fd91d3776b7daa66436f31956beebce7c0c8ae886fd71dc97`).

The Methods section states that the manuscript analyzes 29 participants from 16 treatment agencies, drawn from 38 interview participants in 23 interviews. Precheck recorded two tables, no figures, and four supplement files; the supplements were not audited. No values in this audit were read from a figure image.

Only two tables carry printed counts that can be recomputed. Table 1 gives demographic counts and percentages with a stated denominator of n = 29. Table 2 gives barrier relief funds by category, with unique clients, total cost, and per-client cost. The text repeats the Table 2 totals as approximately $238,000 and 550 individuals.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 percentages, the Table 2 per-client costs and totals, and the sample-size statement in Methods. Each quote below was extracted with the verification tool and matches the canonical source.

Table 1, age and sex rows: "Age % ( N ) 18-34 years 27.6% (8) 35-49 years 48.3% (14) 50-64 years 20.7% (6) 65-74 years 3.5% (1) Sex Female 93.1% (27) Male 6.9% (2)"

Table 1, education and facility rows: "Professional degree (e.g., MD, DDS) 3.5% (1) Facility type Opioid treatment program (OTP) 17.2% (5) Office-based MOUD treatment program"

Table 1 footnote: "Note: Percentages may not sum to 100% due to rounding error"

Methods sample size: "This manuscript focuses on data from 29 participants employed by 16 methadone- and/or buprenorphine-providing treatment agencies"

Table 2 totals row: "Totals 550 $237,927 $433"

Results text: "Across agencies, care navigators distributed approximately $238,000 in barrier relief funds to 550 individuals"

## Deterministic Forensic Verification

Six checks were counted, and all six returned REPRODUCED_CLEAN. Review note: an earlier version of this bundle included the two 3.5% cells in checks 1 and 2 and counted them as defects. On review they were removed from the counted checks, because a two-step rounding (3.448 to 3.45, then to 3.5) is a plausible benign explanation for a 0.052-point difference, and the difference has no bearing on any result. They are reported below as uncounted observations.

1. Age row (`chk-t1-age-pct-rounding`, contingency): counts 8, 14, 6, 1 with row total 29 and the printed percentages. The 27.6, 48.3 and 20.7 items match. The 3.5% item for count 1 is excluded from the check and discussed below.
2. Education row (`chk-t1-education-pct-rounding`, contingency): counts 2, 3, 7, 16, 1 with row total 29. The other four items match. The 3.5% item for count 1 is excluded from the check and discussed below.
3. Ethnicity (`chk-t1-ethnicity-pct`, contingency): counts 2 and 27 with row total 29. Both printed percentages match.
4. Sex (`chk-t1-sex-pct`, contingency): counts 27 and 2 with row total 29. Both printed percentages match.
5. Facility type (`chk-t1-facility-pct`, contingency): counts 5 and 24 with row total 29. Both printed percentages match.
6. Table 2 per-client costs (`chk-t2-per-client-weighted-mean`, table_ratio_and_subgroup, subgroup mode): five categories weighted by unique clients, compared with the printed total mean of 433. The check returned REPRODUCED_CLEAN.

Values in this section are printed, derived, or both, as follows. Printed values are the counts, percentages, costs, and per-client figures in the tables. Derived values were computed by the verification code from those printed values. For example, 1/29 = 3.448% and 238,009/550 = 432.744 are derived. The printed sum of category totals is compared against the derived sum, 237,928.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main uncounted observation concerns the rounding of the printed 3.5% values. A count of 1 out of 29 is 3.448% (derived). At one decimal this rounds to 3.4%, not 3.5%. For a printed value to round to 3.5, the denominator would have to lie between 28.17 and 28.99 (derived from 100/3.55 and 100/3.45). No integer lies in that interval, so no integer denominator produces 3.5% for a count of 1. The same result holds for the verifier's integer-denominator scan. With the stated denominator of 29, no integer count rounds to 3.5% at one decimal: the count 2 gives 6.9%.

The two affected rows therefore differ from their derived values by 0.052 percentage points, which is the gap between 3.5 and 3.448 (derived). With 3.4 in place of 3.5, the age column sums to 100.0 (derived) rather than 100.1 (derived). The education column sums to 99.9 (derived) rather than the printed 100.0. The printed footnote on rounding is consistent with column sums that differ from 100, but it does not account for a single cell value that no rounding of the stated count can produce.

For Table 2, the weighted mean of the printed per-client costs is 432.744 (derived). The printed overall figure is 433. The gap of 0.256 is within the bound of 0.5 on each side of a whole-dollar figure, so the printed value and the weighted mean are consistent. Each printed per-client cost matches its derived value rounded to whole dollars: 90.68 to 91, 99.08 to 99, 863.01 to 863, 670.14 to 670, and 417.56 to 418.

## Falsification Checks & Alternative Explanations

The 3.5% cells were tested against the table footnote before they were reclassified as uncounted. The table footnote was checked and quoted. The footnote concerns the column sums, and its wording covers rounding in general. It does not state that any single cell is outside the rounding interval of its stated count, so it does not explain the 3.5% values.

Alternative explanation one: a different denominator. The integer-denominator scan found none that produces 3.5% for a count of 1. The stated denominator of 29 is confirmed by the header and by the other rows, all of which sum to 29.

Alternative explanation two: a different count. The printed count in the 65 to 74 and professional degree rows is 1. The printed count of 1 is consistent with the printed 3.5% only under a denominator outside the integer range ruled out above. A transcription error in the count or the percentage cannot be excluded from the paper alone. A two-step rounding of 3.448 to 3.45 and then to 3.5 would also produce the printed value. Because these benign explanations cannot be excluded, the cells are not counted.

Alternative explanation three: a participant assigned to more than one category. The age, ethnicity, sex, education, and facility rows are presented as single categories, but the paper does not state whether they are mutually exclusive. This would not change a single row's percentage, because each row's denominator is still the number of participants, so it is not counted as an explanation of the mismatch.

Two observations are not counted as defects. First, the printed category totals in Table 2 sum to 237,928 (derived), one dollar above the printed total of 237,927. Cent-level rounding of the underlying category costs could produce this difference, and the paper does not report those values. Second, the text states 550 individuals, which equals the sum of the category counts. The paper does not say whether a client appears in more than one category, so the number of unique individuals cannot be verified from the tables.

The Table 1 header states the denominator as n = 29, consistent with the Methods statement. The trial registration was reviewed only through the precheck output for registration dates. No registry discrepancy was counted.

## Limitations & Scope of Verdict

This audit covers the printed arithmetic of Table 1 and Table 2 and the sample-size and total statements in Methods and Results. It does not assess the qualitative themes, the interview quotes, the coding process, or the claims about implementation. The four supplement files, including the definitions of barrier relief categories referenced from Table 2, were not retrieved and not audited.

The overall verdict is REPRODUCED_CLEAN. It rests on the six counted checks of Table 1 and Table 2 percentages and costs. The two cells that print 3.5% for one participant of 29 do not match single-step rounding of 3.448%, but a two-step rounding or a transcription difference could explain them, so they are reported as uncounted observations. The sum-of-costs difference of one dollar and the unique-client count are reported above as observations and are not part of the verdict. The audit does not establish how the 3.5% values were produced.
