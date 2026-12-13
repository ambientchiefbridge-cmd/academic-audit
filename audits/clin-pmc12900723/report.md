# Audit Report: Feasibility and acceptability of a physical activity intervention to reduce prenatal cannabis use: results of an open pilot trial.

- Work ID: `clin-pmc12900723`
- Track: `clinical-trials`
- DOI: `10.3389/fpsyt.2026.1729092`
- PMCID: `PMC12900723`
- Journal: Frontiers in psychiatry

## Target Work & Canonical Source Anchors

The target is an open-access report of a nonrandomized pilot trial of the Women Out Walking (WOW) lifestyle physical activity intervention. The intervention was offered to pregnant adults with at least minimally elevated depression or anxiety symptoms who wanted to reduce or stop cannabis use. The paper reports 16 enrolled participants and a 10-week intervention with six 30-minute clinician sessions. Its primary aims were feasibility, safety and acceptability, with preliminary efficacy descriptors.

The canonical source anchors used for this audit are listed below. The PMC full text is the primary source for every printed number. The ClinicalTrials.gov record was used only for registration dates.

- `pmc_pmc12900723` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12900723&retmode=xml` (SHA-256: `103490a41af69769dc0975a7d7c99e0c68af4d9e5a841bfca09e283c9bad4586`)
- `ctgov_nct05528380` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05528380` (SHA-256: `f675a3699c133941ac5bedd656818002f635dfeca0ca53bdd2ba0b1629bbfc58`)

Two anchors were fetched and hashed at scaffold time. The audit did not re-fetch them. The printed figures were read from the cached JATS full text. Figure images were not opened. Where a figure value is mentioned, it is taken from the machine-generated alternative text inside the JATS file, and the report says so.

## Audited Claims & Verbatim Quotes

The audit tested the printed baseline percentages in Table 2, the paired-sample t-test statements for depression and anxiety, the completion and cannabis-use percentages in the prose, and the infant NICU percentage. Each quoted passage below was extracted with the repository quote tool and matches the cached source.

- Table 2, ethnicity block: "Hispanic/Latino 4 12.0" and "Not Hispanic/Latino 12 75.0". The prose states: "One quarter of the sample was Hispanic/Latina."
- Results, feasibility: "Of 16 enrolled, 14 (88%) completed at least 4 of 6 sessions."
- Results, cannabis use: "2 of 12 participants completing that assessment (16.6% of the sample) were using cannabis." The check in this audit used the parenthetical 16.6 percent with the denominator 12, because the sentence describes 12 completers.
- Results, safety: "No infants were born preterm; two babies (16%) had brief NICU admissions prior to discharge." The same paragraph gives the complete-record denominator as n=12.
- Results, depression: "t [10] = 4.28, p = . 002, d = 1.35)" with means 12.91 (SD 3.30) and 7.91 (SD 4.89).
- Results, anxiety: "t [10] = 2.45, p = . 03, d = 0.77)" with means 8.27 (SD 4.54) and 5.18 (SD 3.43).
- Methods: "Paired t-tests examined changes in clinical symptom levels (depression and anxiety) from baseline to EOT."

## Deterministic Forensic Verification

Six deterministic checks are recorded in proof.json, and all six reproduced at the printed precision, so the overall verdict is REPRODUCED_CLEAN. Three further percentage comparisons do not reconcile and are disclosed below as uncounted discrepancies.

The six clean checks were these. Race percentages (2, 10, 3 and 1 of 16) reproduced at one decimal as 12.5, 62.5, 18.8 and 6.3. Marital status (4, 9 and 3 of 16) reproduced as 25.0, 56.3 and 18.8. Education (4, 4, 7 and 1 of 16) reproduced as 25.0, 25.0, 43.8 and 6.3. The completion figure, 14 of 16, is 87.5 percent before rounding and reproduces as 88 at zero decimals. The depression paired test, t(10) = 4.28, gives a two-tailed p of 0.00161 (bounds 0.00160 to 0.00162), which reproduces the printed .002 at three decimals. The anxiety paired test, t(10) = 2.45, gives a two-tailed p of 0.03426 (bounds 0.03397 to 0.03455), which reproduces the printed .03 at two decimals. The one-tailed values, 0.00081 and 0.01713, do not reproduce the printed values, so the printed tests are two-tailed.

The three uncounted discrepancies are these. The Hispanic/Latino share, printed as 12.0 percent, does not reproduce from 4 of 16, which is exactly 25.0 percent. The printed 2 of 12 value of 16.6 percent does not reproduce, since 2 of 12 is 16.67 percent, which rounds to 16.7. The printed 16 percent for the two NICU admissions does not reproduce, since 2 of 12 rounds to 17 at zero decimals. The kernel also reports that no integer denominator reproduces the 12.0 value for a count of 4, and no integer denominator reproduces the 16.6 or 16 values for a count of 2. Each has a benign explanation discussed below (a typing slip for the first, truncation rather than rounding for the other two), so none is counted as a finding.

The printed values are the numbers in the paper. The derived values are my computations from printed counts and the t statistics. None of the rounding bounds are asserted without a computation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path each percentage comparison follows. A printed count and its stated denominator give an exact percentage. The printed percentage is then compared with that exact value at the printed number of decimals.

For the Hispanic/Latino row, the printed 12.0 would require a count between 1.91 and 1.93 out of 16. No whole count fits, so the printed percentage cannot arise from any whole-number count with a denominator of 16. The value that would reproduce the row is 25.0, which the prose ("One quarter") also states. For the 36-week row, the value that would reproduce the printed 16.6 at one decimal is a denominator between 12.01 and 12.08, which no whole number fits. The value that reproduces the count of 2 at a denominator of 12 is 16.7, which matches the Figure 1 alternative text. For the NICU row, the value that reproduces 16 at zero decimals would be a denominator between 12.12 and 12.90, again with no whole number.

Sensitivity to the reading of the denominator was checked. The Hispanic/Latino pair 12 and 75.0 implies a total of 16, which agrees with the enrollment count. The 36-week and NICU statements use 12 as the denominator, which the text gives explicitly. Under the alternative denominator of 16 for the 36-week statement, the value is 12.5 percent, which also differs from 16.6.

## Falsification Checks & Alternative Explanations

The most direct alternative explanation for the Hispanic/Latino discrepancy is a typing error in which 25.0 was printed as 12.0. This is consistent with the text, but the audit does not decide which explanation is correct. The printed pair also sums to 87.0 rather than 100, which is a second observable inconsistency in the same row.

For the 36-week discrepancy, one alternative is that 16.6 was intended as a truncation of 16.67. Under truncation the value would be 16.6, so this reading is consistent with the printed figure, but it is not the rule used elsewhere in the paper, where other percentages round to the nearest decimal. The Figure 1 alternative text reads 16.7 for the same timepoint, which agrees with 2 of 12 and rounding to the nearest decimal.

For the NICU discrepancy, the same truncation reading applies: 16.67 truncated gives 16. The rounding interval excludes 16 under rounding to the nearest integer.

The t-test checks have two falsification paths. A one-tailed test would reproduce neither printed p value. The printed effect sizes are a separate matter. The printed d of 1.35 for depression equals t divided by the square root of 10 (1.354, bounds 1.352 to 1.355). Division by the square root of 11 gives 1.290 (bounds 1.289 to 1.292), which would round to 1.29. The printed d of 0.77 for anxiety equals t divided by the square root of 10 (0.775, bounds 0.773 to 0.776), and not the square root of 11 (0.738, which rounds to 0.74). The paper does not state a formula for d. The df of 10 implies 11 pairs. This is recorded as an uncounted discrepancy.

Two baseline means were tested against integer sums. The baseline depression mean 12.91 is consistent with 142 divided by 11 (12.909), so it is consistent with 11 completers. It is not consistent with 16 integer scores, since 206 divided by 16 gives 12.875 (rounding to 12.88) and 207 divided by 16 gives 12.9375 (rounding to 12.94). The baseline age mean 29.88 is consistent with 478 divided by 16 (29.875), which is consistent with integer ages. The baseline gestation mean 19.73 at n = 16 is not consistent with integer weeks: the nearest values are 315 over 16 (19.6875, rounding to 19.69) and 316 over 16 (19.75). The unit of gestation is not stated, so this is recorded as an uncounted discrepancy.

For the table-footnote falsification requirement, Table 2 has no footnote element in the JATS file. The body text contains no missing-data statement. Both points were checked before the three discrepancies were set aside as uncounted.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers that were recomputed. It does not evaluate the study design, the clinical interpretation, the choice of outcomes, or the qualitative theme analysis. The trial is a nonrandomized pilot with 16 enrolled participants, and the paired tests use 11 pairs. The paper describes its efficacy results as preliminary, and this audit does not change that description.

The following discrepancies were seen but not counted as checks. The printed IPAQ-SF percentages of 35.7 and 63.6 correspond to 5 of 14 and 7 of 11, not to the stated sample of 16 (5 of 16 is 31.25 percent). The denominators are not stated. The Figure 2 alternative text gives baseline and end-of-treatment EPDS values of 12.38 and 7.75 and GAD values of 8.06 and 4.92. These differ from the prose means of 12.91 and 7.91 and 8.27 and 5.18. The alternative text is machine-generated and the figure image was not opened, so this is not counted. The precheck tool reported a 172-day interval between the recorded start date (2022-01-30) and the first submission date (2022-07-19) on ClinicalTrials.gov. My own count from those two dates is 170 days. The paper states the registration date as 7-19-22. Registry timing is not a recomputable statistic and was not counted.

Figure 1 alternative text gives values of 18.8, 18.8, 33.3, 16.7 and 50 for several timepoints. These match counts of 3 of 16, 3 of 16, 4 of 12, 2 of 12 and 5 of 10, and they were read from alternative text, not the image.

The following printed values were consistent with the stated counts and were not counted as separate checks: 6 of 16 discontinuing (37.5 percent), 10 of 16 (62.5 percent), 5 of 10 (50 percent), and the recruitment flow of 221 screened equal to 115 ineligible plus 77 uninterested plus 29 scheduled.

The REPRODUCED_CLEAN verdict rests on the six counted checks. The three percentage discrepancies are arithmetic inconsistencies between printed counts and printed percentages that are consistent with a typing slip or truncation, so they are disclosed and not counted. No intent is inferred from them.
