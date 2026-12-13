# Audit Report: The FGF21 analog pegozafermin in severe hypertriglyceridemia: a randomized phase 2 trial.

- Work ID: `clin-pmc10353930`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02427-z`
- PMCID: `PMC10353930`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC10353930, retrieved through the NCBI efetch endpoint and pinned in the snapshot with SHA-256 `565bef447c605640c9151bc08d9094232c188682f6c3c67367c968e52d6add2f`. The study is a randomized phase 2 trial of the FGF21 analog pegozafermin in adults with severe hypertriglyceridemia, published in Nature Medicine in 2023. The Results section reports that 489 patients were screened between November 2020 and February 2022 and that 85 patients (17.4%) were randomized and treated. The printed arm sizes are placebo n = 18, pegozafermin 9 mg once weekly n = 16, 18 mg once weekly n = 17, 27 mg once weekly n = 18, and 36 mg every two weeks n = 16, giving a pooled pegozafermin group of n = 67. The safety table prints different arm sizes for two of the pegozafermin columns (n = 12 and n = 21), and its footnote attributes that difference to participant reassignment between the 9 mg and 18 mg columns.

The audit used the five tables present in the cached XML. Table 1 gives baseline demographics and lipids. Table 2 gives treatment-emergent adverse events. The three extended data tables had no cell content in the cached XML, so they were not audited.

## Audited Claims & Verbatim Quotes

The audit tested printed counts with percentages, printed subgroup denominators and printed subgroup means. The verbatim anchors used for those checks are listed below. Each was located with the quote tool against the canonical source.

- Enrollment: "with 85 (17.4%) patients randomized and treated"
- Baseline type 2 diabetes row, Table 1: "Type 2 diabetes, n (%) 11 (61.1) 32 (47.8) 9 (56.3) 6 (35.3) 10 (55.6) 7 (43.8) 43 (50.6)"
- Baseline HbA1c of 6.5% or more row, Table 1: "HbA1c ≥ 6.5%, n (%) 7 (38.9) 30 (44.8) 9 (56.3) 6 (35.3) 9 (50.0) 6 (37.5) 37 (43.5)"
- Liver fat by MRI-PDFF row, Table 1: "Liver fat fraction by MRI-PDFF, % ( n = 24) 16.5 ( n = 6) 21.3 ( n = 18) 19.8 ( n = 3) 18.0 ( n = 5) 22.4 ( n = 7) 25.5 ( n = 3) 20.1 ( n = 24)"
- Any TEAE row, Table 2: "TEAEs 9 (50.0) 41 (61.2) 7 (58.3) 13 (61.9) 14 (77.8) 7 (43.8)"
- Safety set footnote, Table 2: "Safety analysis set is defined as all participants who received at least one dose of investigational product."

The printed values in these rows are the values tested. Counts that appear in the tests but are not printed, such as the 7 and 35 non-diabetic participants in the diabetes row, were derived by subtraction from the printed arm sizes and are labelled as derived in the checks. Percentages were recomputed from the printed counts and denominators. Subgroup means in the liver-fat check are printed to one decimal place. No value in this report was read from a figure image.

## Deterministic Forensic Verification

Nine checks were sealed under the REPRODUCED_CLEAN verdict. Four were contingency checks on printed count and percentage pairs: the type 2 diabetes row (11 of 18 gives 61.1%, 32 of 67 gives 47.8%), the HbA1c row (7 of 18 gives 38.9%, 30 of 67 gives 44.8%), the any-TEAE row (9 of 18 gives 50.0%, 41 of 67 gives 61.2%), and the enrollment percentage (85 of 489 gives 17.4%, computed as 17.38%). Each recomputed percentage matches the printed value at the printed precision.

Three supplement-conservation checks tested the denominators. The placebo and pooled pegozafermin arms sum to the printed total of 85. The four pegozafermin arms of Table 1 (16, 17, 18 and 16) sum to the printed pooled 67. The four safety-table columns (12, 21, 18 and 16) also sum to 67, with zero excluded participants declared in the check, because the footnote describes reassignment rather than exclusion.

Two subgroup weighted-mean checks tested the liver-fat means. The four pegozafermin arms (19.8 with n = 3, 18.0 with n = 5, 22.4 with n = 7, and 25.5 with n = 3) produce a weighted mean of 21.26 (derived). Because each subgroup mean is itself rounded to one decimal, the implied weighted mean lies between 21.21 and 21.31 (derived bounds from plus or minus 0.05 on each arm mean). The printed pooled value of 21.3 is consistent with the point estimate. The placebo (16.5, n = 6) and pooled pegozafermin (21.3, n = 18) rows produce a total of 20.10 (derived; bounds 20.05 to 20.15), which matches the printed total of 20.1 for n = 24.

Age, BMI, sex and white-race percentages were also recomputed as an unsealed cross-check. All of them matched the printed values at the printed precision. These were not entered as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No printed value failed its recomputation, so no counterfactual value is reported for any sealed check. The diagram shows the three stages: the canonical JATS source, the forensic kernel checks, and the verdict. The sensitivity of the verdict to rounding was tested by the bounds stated above. The only check with a non-trivial rounding interval was the liver-fat weighted mean, and its printed value lies inside the interval.

The paper reports a placebo-corrected median percent change in triglycerides of minus 43.7% and also prints medians of minus 57.3% for pooled pegozafermin and minus 11.9% for placebo. The difference between the two printed medians is minus 45.4 percentage points (derived). This value was not counted as a discrepancy, because the paper does not state the estimator for the placebo-corrected figure, and that figure is not recomputable from printed values.

## Falsification Checks & Alternative Explanations

Each sealed check carries a methods or population quote in its falsification fields. For the enrollment and baseline checks the quote is the Results sentence giving the randomized population. For the safety checks it is the Table 2 footnote defining the safety analysis set.

Several mismatches were seen and not counted. First, the Table 2 note says the safety set is summarized on planned treatment, but the same note then describes four participants by the treatment they actually received. The two reassignment rules are stated differently, and the printed column sizes are internally consistent with the stated counts, so this is recorded as a methods ambiguity and not as a check failure. Second, the pooled lipoprotein(a) value of 45.4 nmol per litre differs from the weighted mean of the four pegozafermin arm values (45.59, derived) by 0.19. The row label does not state whether the figure is a mean or a median, so the comparison may not apply, and the gap is below two-tenths of a point. Third, the triglyceride row is labelled as a median, and the pooled median cannot be recomputed from the printed arm medians.

An alternative explanation for the safety denominators is that the 12 and 21 figures reflect a different analysis population. The footnote attributes the difference to four participants, and the arithmetic supports that attribution, so no undisclosed exclusion was inferred.

## Limitations & Scope of Verdict

The verdict covers only the nine checks listed above, applied to the printed tables in the cached JATS XML. The three extended data tables had no cell content in the cached record, and the figures were not parsed, so no value was taken from a figure image. The supplementary material was not retrieved. The efficacy estimates in the text, including the placebo-corrected percent changes, the proportion achieving triglyceride targets and the confidence intervals, depend on estimators that are not printed in the tables, so they were not recomputed. The verdict does not evaluate the statistical model, the handling of missing post-baseline values, or the choice of analysis set beyond what the printed footnotes state. It is a statement about internal arithmetic consistency of the printed tables and nothing more.
