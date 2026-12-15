# Audit Report: Sex differences in immune responses that underlie COVID-19 disease outcomes.

- Work ID: `appl-pmc7725931`
- Track: `applied-econ`
- DOI: `10.1038/s41586-020-2700-3`
- PMCID: `PMC7725931`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc7725931` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7725931&retmode=xml` (SHA-256: `be129a57ec17ef448592008396326f91a827b33f8e4440d7e91adff2b2daf3cb`)

The target is a 2020 Nature article on sex differences in immune responses in patients with COVID-19, with uninfected healthcare workers (HCWs) as a comparison group. The cached JATS full text contains seven tables (Extended Data Tables 1 to 7) and seven figure blobs. This audit reads printed table and text values only. No figure image was read, so no value in this report comes from a figure.

The checks in this bundle use sample sizes. The Results text states Cohort A as 39 patients (17 men and 22 women) and says that the characteristics of 98 subjects in Cohort B are given in Extended Data Table 1. The HCW totals (64 for the comparison group, 43 for the cytokine measurements and 51 for the flow cytometry measurements) appear only in the Extended Data Table 1 header.

## Audited Claims & Verbatim Quotes

The bundle checks the sex-specific subgroup counts printed in Extended Data Table 1 against their stated totals. Each quote below was returned by the quote tool and is verbatim from the source.

- Cohort A size (text): "This patient group, Cohort A, consisted of 39 patients (17 men and 22 women)"
- Cohort B size (text): "The detailed demographics and clinical characteristics of these 98 subjects are shown in Extended Data Table 1"
- Table headers (Extended Data Table 1): "Cohort A Patients (N = 39) Cohort B Patients (N = 98) Healthcare Workers (N = 64) Healthcare Workers with cytokine/chemokine measurements (N = 43)"
- Table total row (Extended Data Table 1): "Total 22 (56.4) 17 (43.6) 51 (52.0) 47 (48.0) 45 (70.3) 19 (29.7) 28 (59.5) 15 (40.5) 45 (88.0) 6 (12.0)"
- Statistical method (text): "P-values and 95% confidence intervals were calculated with a Tukey correction for multiple pairwise comparisons"

## Deterministic Forensic Verification

Three rows were run and all three were sealed. Each is a `supplement_conservation` check in `denominator_conservation` mode, applied to the printed counts. Counts are printed values. Percentages and differences are derived by this audit from the printed counts. A printed one-decimal value is consistent with a derived value when the absolute difference is at most 0.05.

- `chk-1`, Cohort A: stated N = 39 (printed). Printed female 22 and male 17 sum to 39 (derived). Derived percentages are 56.410 and 43.590, which round to the printed 56.4 and 43.6 (differences 0.010). Clean.
- `chk-2`, Cohort B: stated N = 98 (printed). Printed female 51 and male 47 sum to 98 (derived). Derived percentages are 52.041 and 47.959, which round to the printed 52.0 and 48.0 (differences 0.041). Clean.
- `chk-3`, healthcare workers: stated N = 64 (printed, header only). Printed female 45 and male 19 sum to 64 (derived). Derived percentages are 70.312 and 29.688, which round to the printed 70.3 and 29.7 (differences 0.013). Clean.

Rows that miss or sit near a threshold. None of these is counted as a finding.

- Extended Data Table 1, healthcare workers with flow cytometry (stated N = 51): printed 45 (88.0) and 6 (12.0). Derived percentages are 88.235 and 11.765, so each differs from its printed value by 0.235 points. That is 0.185 points beyond the 0.05 rounding half-unit, which falls under the 0.2-point exclusion for percentages. The kernel tolerance is 2 x 0.05 = 0.10 points, so this row would be flagged under that tolerance. It is not counted.
- Extended Data Table 1, healthcare workers with cytokine/chemokine measurements (stated N = 43): printed 28 (59.5) and 15 (40.5). Derived percentages are 65.116 and 34.884, a difference of 5.616 points on the disclosed N. The counts 28 and 15 match the Extended Data Table 3 footnote (N HCW_F = 28, N HCW_M = 15). The printed percentages come close only at a denominator of 47, which gives 59.574 and 40.426 (rounding to 59.6 and 40.4, each 0.024 points beyond the bound). Denominator 47 is not disclosed for this column, and it would require a male count of 19 rather than 15. This is a mismatch that disappears under another denominator, so it is not counted.
- Cohort B, printed 48.0 for the male share: derived 47.959, a difference of 0.041. This is inside the bound but near its edge.
- Extended Data Table 1 ethnicity rows, marked with the missing-data footnote. For example, the flow cytometry female White cell reads 38 (84.1), while 38 of 45 gives 84.4. The footnote discloses missing data for these rows, so they are not counted.

Discrepancies seen but not counted.

- Extended Data Table 3, IL-1RA, male patients vs male healthcare workers: printed estimate 0.56 with CI (0.09, 0.32). The estimate lies outside its own CI. Adjacent arithmetic supports 0.56: the row's difference-in-differences of -0.01 equals the difference of the first two columns, and the sister column (0.55 minus 0.56) also gives -0.01. The CI cell therefore appears to be the outlier. Treated as a single-cell transcription issue, not counted.
- Extended Data Table 3: the CCL4 CI reads "(-0.25, 0.9)" and the G-CSF CI reads "(-0.94, 083)", both malformed.
- Extended Data Table 4, footnote for the T cells (10^6 cells/mL) row: "N Pt_M = 33, N Pt_M = 40", where the first label appears to be the female count.
- Extended Data Table 3, difference-in-differences column: where checked by hand, the value equals the difference of the two preceding columns within 0.01 (for example T Cells: 3.57 minus 2.55 equals 1.02). Adjusted estimates were not recomputed.

Counts from the Extended Data Table 2 patient listing were tallied by hand. There are 22 female and 17 male rows, which match the Table 1 Cohort A counts. The deteriorated rows are 6 female and 6 male, and the stable rows are 16 female and 11 male, which match the Extended Data Table 6 footnote. These tallies are derived and are not sealed as checks.

Rows run: 3. Rows sealed: 3. Rows not run: all adjusted estimates, CIs and p-values in Extended Data Tables 3 to 6, and all main-text figures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps: printed counts from Extended Data Table 1, the denominator reconciliation, and the verdict. For the three sealed rows, the printed counts sum to the stated totals, and the derived percentages round to the printed values. The largest derived difference among the sealed rows is 0.041 points (Cohort B), which is inside the 0.05 half-unit.

Sensitivity thresholds. Under the kernel tolerance of 0.10 points (2 x half-unit), two rows would be flagged: the flow cytometry pair 88.0 and 12.0 (differences 0.235) and the cytokine pair 59.5 and 40.5 (differences 5.616 on the disclosed N). Neither row is counted. No integer denominator reproduces 88.0 from the count 45; the denominator would have to lie between 51.11 and 51.17. The count 6 reproduces 12.0 only at denominator 50, not at 51. The flow cytometry pair therefore cannot both come from one denominator. The audit does not assert a corrected value for either row.

## Falsification Checks & Alternative Explanations

Each sealed row was checked against the table footnotes. The missing-data footnote applies to the ethnicity and BMI rows, not to the total rows. No covariate rule applies to raw counts. The methods quote for each row is listed above.

Alternative explanations considered for the two rows not counted:

1. A different denominator was used for the percentages. For the cytokine pair, the alternative is 47, which is not disclosed for that column and would imply a male count of 19. For the ethnicity rows, the alternative is the non-missing count, which the paper discloses.
2. Rounding or truncation. Truncating 28/47 gives 59.5, but truncating 19/47 gives 40.4, not the printed 40.5. Truncation therefore does not explain the cytokine pair. For the flow cytometry pair, truncation of 45/51 gives 88.2, not 88.0.
3. A single-cell transcription error. This does not explain the cytokine pair, because both printed percentages fit one alternative denominator and not the disclosed one. It cannot be resolved from the paper alone.

No benign explanation was needed for the sealed rows, because they reproduce without adjustment.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means only that the three sex-specific denominator reconciliations in Extended Data Table 1 hold, and that the printed percentages for those three groups reproduce within the rounding bound. It does not cover the regression estimates, confidence intervals or p-values in Extended Data Tables 3 to 6, or the main-text figures. Those rows print CIs and p-values without standard errors, t statistics or degrees of freedom. A regression check on them would test CI containment only and is not counted. The paper also states that P-values and 95% confidence intervals use a Tukey correction for multiple pairwise comparisons, so a direct comparison of a printed CI with a printed p-value is not a like-for-like test.

The supplementary GitHub repository listed in the metadata was not accessed. The routing metadata lists the track as applied-econ, while the paper is a clinical immunology study. This audit applied only count reconciliations. The healthcare worker total of 64 appears only in the table header and not in the body text. No figure image was read, and no value was taken from a figure.
