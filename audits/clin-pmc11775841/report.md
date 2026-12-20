# Audit Report: Preoperative estimated glomerular filtration rate to predict cardiac events in major noncardiac surgery: a secondary analysis of two large international studies.

- Work ID: `clin-pmc11775841`
- Track: `clinical-trials`
- DOI: `10.1016/j.bja.2024.10.039`
- PMCID: `PMC11775841`
- Journal: British journal of anaesthesia

## Target Work & Canonical Source Anchors

- `pmc_pmc11775841` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11775841&retmode=xml` (SHA-256: `d2106a5d9e6eac158410ef7685a6060b06eca86c7dd1cd89eeb6b809b55e1d52`)
- `ctgov_nct00512109` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00512109` (SHA-256: `643b0412284e9d3a2c78ab8f31004278c87834af3844fd10e0925a6675f8c0a4`)
- `ctgov_nct01082874` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01082874` (SHA-256: `67fca814397a71abf6ae36e5734246597fd0ab7ab1b41920d5fa1723570e95b8`)

The paper is a secondary analysis of two cohorts: the VISION cohort study (N = 35,815) and the POISE-2 trial (N = 9,219). Both sample sizes are printed in the abstract, in a body-text sentence, and in the column headers of Table 1. The JATS record is the only table source, and it contains one table (Table 1) with count-and-percentage cells for both cohorts, plus missing-data percentages in its footnote. The paper reports that outcome models were pooled across 20 imputed datasets. The Table 1 footnote states that its values are presented before imputation, so every check in this report uses the printed pre-imputation counts.

The four figures were not read, and no value in this report was read from a figure image. The two ClinicalTrials.gov records were retrieved by the pipeline but were not used in any sealed check. The precheck found no retraction, expression of concern, or public scrutiny record for this work. The citation-integrity lookup returned HTTP 429 and did not complete, so no reference-level checks were made.

## Audited Claims & Verbatim Quotes

The audited content is the sex counts and the cardiac-outcome subgroup counts in Table 1, together with the printed percentages beside them. The two table fragments that the sealed checks rely on are these (table id tbl1):

> Female 17,767 (49.6) 4310 (46.8) Male 18,048 (50.4) 4909 (53.2)

> MINS 4670 (13.0) 1881 (20.4) Isolated ischaemic myocardial injury 3582 (10.0) 1307 (14.2) Myocardial infarction 1088 (3.0) 574 (6.2)

The cohort sizes come from the body-text sentence in section sec2, which reads, in part, "death owing to a cardiac cause occurring within 30 days after nonurgent noncardiac surgery in 35,815 patients in VISION and 9219 patients in POISE-2". The outcome definition used for the two MINS checks comes from section sec1.3, which describes the primary composite as one "that included myocardial infarction and isolated ischaemic myocardial injury". The body text also states that the composite occurred in 4725 patients in VISION and 1903 in POISE-2, and those printed values match the Table 1 composite rows.

## Deterministic Forensic Verification

Four kernel checks were run, and all four were sealed with verdict REPRODUCED_CLEAN. Two are denominator-conservation checks on the sex rows, one per cohort (supplement_conservation, mode denominator_conservation). Two are flow checks on the MINS split, one per cohort (claim_consistency, mode flow, partition true). Each check passed with zero discrepancy:

- chk-1, VISION sex: 17,767 female plus 18,048 male equals the printed N of 35,815.
- chk-2, POISE-2 sex: 4,310 female plus 4,909 male equals the printed N of 9,219.
- chk-3, VISION MINS: 3,582 isolated injury plus 1,088 myocardial infarction equals the printed MINS count of 4,670.
- chk-4, POISE-2 MINS: 1,307 isolated injury plus 574 myocardial infarction equals the printed MINS count of 1,881.

Sibling blocks. The same partition test was applied to every Table 1 block that the paper presents as a partition. Both sex blocks and both MINS blocks pass in both cohorts, so no sibling failure exists to list. Several blocks were deliberately not counted as conservation checks. The six surgery-type rows (orthopaedic, general, thoracic, urogenital, vascular, spine) are not described as mutually exclusive. The composite outcome rows are unions of overlapping events, so their components can exceed the composite.

Printed percentages (derived). Each percentage was recomputed as the printed count divided by the cohort N, or by the non-missing denominator where the Table 1 footnote gives a missing count. Thirty-one printed percentages were recomputed with the primary denominator, and two additional rows were recomputed with an alternative denominator. Thirty of the 31 reproduce at their printed precision. The one that does not is the VISION open-surgery row, discussed below.

Recomputations run: 33 percentage recomputations (31 with the primary denominator and 2 with the alternative denominators described under Falsification Checks). Kernel checks run: 4. Checks sealed: 4. Checks failed: 0.

Discrepancies seen but not counted:

- VISION open surgery, 27,723 (77.5). The derived value is 77.41 at N = 35,815, which is 0.04 point below the lower rounding bound of 77.45. The printed count reproduces as 77.45 at the denominator of 35,793, which is N minus the 22 open-surgery values the footnote declares missing. This is a miss of less than 0.2 point, and the footnote explains the denominator, so it is recorded here and not sealed.
- Near-threshold rows that reproduce but sit within 0.002 point of a rounding bound: POISE-2 female 46.8 (derived 46.7513), POISE-2 male 53.2 (derived 53.2487), POISE-2 myocardial infarction composite 6.6 (derived 6.6493), POISE-2 missing hemoglobin 2.5 (derived 2.5491), and VISION missing hemoglobin 3.4 (derived 3.4483).
- Non-partition sums, checked against bounds only. The VISION primary composite of 4,725 lies between 4,670 (MINS alone) and 4,816 (MINS plus cardiac arrest plus cardiac death), so it is consistent with overlap. The POISE-2 composite of 1,903 lies between 1,881 and 1,955. The VISION myocardial infarction composite of 1,174 lies between 1,088 and 1,234, and the POISE-2 value of 613 lies between 574 and 648.
- VISION missing-data components. The listed missing counts for estimated GFR (2,281), hemoglobin (1,235), and open surgery (22) sum to 3,538, which exceeds the printed VISION total of 2,643. This is consistent with patients missing more than one variable, so no conservation test is applied to it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed count failed its kernel check, so no counterfactual value is required. Printed values are the Table 1 counts, percentages, and cohort sizes. Derived values are all sums, percentages, and rounding bounds in this report, which were computed by the audit. No value was read off a figure image.

For a one-decimal printed percentage, the rounding window is 0.05 point on each side of the printed value. For the VISION open-surgery row, the printed 77.5 implies a count between 27,739 and 27,774 at N = 35,815, and a count between 27,722 and 27,757 at N = 35,793. The printed count of 27,723 falls only in the second window. The sensitivity result is therefore determined by which denominator is used, and the footnote's declared missing count supplies the second denominator.

The sex and MINS checks depend on the printed rows being mutually exclusive. The table layout and the body-text outcome definition are consistent with that reading, and both cohorts conserve under it. If the MINS subcategories overlapped, the flow check would not hold as a partition, but no overlap is printed.

## Falsification Checks & Alternative Explanations

- Alternative denominator for the sex rows. No missing count is printed for sex, so only the cohort N values were tested. Both reproduce exactly, so no alternative denominator is needed to explain them.
- Alternative denominator for the VISION hypertension row. The footnote declares 31 missing hypertension values. The count 18,217 divided by 35,784 gives 50.9, which matches the printed value and also matches the value at N = 35,815. The row is not a discrepancy under either denominator.
- Alternative explanation for the VISION open-surgery row. The 22 declared missing values reproduce the printed 77.5 at a denominator of 35,793. This is the only denominator tested for that row that reproduces the printed value, and it is the footnote's own implied denominator.
- Overlap alternative for the MINS split. The body text defines the composite as including myocardial infarction and isolated injury, and the table places them as indented subrows of MINS. No overlap is printed, and both cohorts conserve, so no sibling failure needs explanation.
- Overlap alternative for the composite rows. Components of the composite may overlap, so the composite rows were checked only against the bounds listed above, not as partitions.
- Imputation. Table 1 is printed before imputation, and the analyses use 20 imputed datasets. The checks here do not test the imputed analyses.
- Prior scrutiny. The precheck returned no retraction, expression of concern, or public scrutiny notice, so no prior_scrutiny entry is recorded in proof.json.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the Table 1 counts, the printed percentages next to them, and the four partition checks described above. It does not test the regression models, the estimated GFR analyses, the predictive-information and C-statistic results, the net-benefit analyses, the four figures, the supplementary material (one supplement file was reported by the precheck and was not read), or the imputed analyses. The citation-integrity lookup did not complete, so references were not checked. The verdict describes only whether the printed counts and percentages agree with one another. It does not assess the study design or the conclusions drawn from the analyses.
