# Audit of clin-pmc11986416

![Audit mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is a phase II, single-arm, open-label trial of sitravatinib plus nivolumab in patients with metastatic clear cell renal cell carcinoma who progressed on an immune checkpoint inhibitor (The Oncologist, 2025, DOI 10.1093/oncolo/oyaf053, PMC11986416, trial NCT04904302). The canonical source is the PMC JATS full text, retrieved for this audit and hashed in the source snapshot. The ClinicalTrials.gov record for NCT04904302 was retrieved as a second source and read by hand. The supplementary Figure S1 was not retrieved. Figure 1 (response bars), Figure 2 (waterfall plot) and Figure 3 (progression-free survival curve) were not read from the image files; where the paper's alt-text is mentioned, it is labelled as alt-text.

The study enrolled 14 patients in three cohorts: cohort A (2 patients), cohort B (6) and cohort C (6). The trial was terminated early after the sponsor discontinued sitravatinib development, so the planned enrollment of 88 patients was not reached. The verdict below concerns only the printed tables and text of the article and the cached registry record.

## Audited Claims & Verbatim Quotes

The audited claims are the response rates in the abstract, results and discussion, the best-response table (Table AT4), the patient characteristics table (Table AT3), the adverse event table (Table 1), the median age, and the 24-week disease control rate. The abstract states an overall objective response rate of 15.4% (2/13, 1 not evaluable). The Discussion states an overall rate of 14.3%. Table AT4 prints "Number of patients evaluated for efficacy 14" and "Response assessment, PR 2 (2%)". Table AT3 prints the sex, ECOG, IMDC and prior-therapy splits as counts with percentages. Table 1 prints seven overall-cohort adverse event rows with percentages of 14.

The verbatim quotes used by the checks are taken from the cached JATS text through the desk quote tool. The abstract quote is "Across all cohorts, the ORR was 15.4% (2/13, 1 not evaluable) and DCR at 24 weeks was 35.7% (5/14)." The Discussion quote is "In the overall cohort, ORR was 14.3% and DCR at 24 weeks was 35.7%." The Table AT4 quote is "Response assessment, CR 0 (0%) Response assessment, PR 2 (2%) Response assessment, SD 7 (50%) Response assessment, PD 5 (35.7%)" with the efficacy denominator printed as 14. The age quotes are "Age: median (range) 55 years" from Table AT3 and "Median age at enrollment was 50 years (range 40-75)" from the text.

## Deterministic Forensic Verification

Twenty-three printed percentage rows were run as contingency checks, with each count tested against its printed denominator of 14. Of these, twenty-two reproduce to the printed decimals and one fails: the Table AT4 row for partial response prints 2 (2%), while 2/14 is 14.3%. One claim-consistency check was run on the median age of the enrolled patients, comparing Table AT3 (55 years) with the text (50 years), and it fails. Eight checks were sealed in total. The printed PR count of 2 and the row sum of 14 are consistent; only the printed percentage fails.

Four further comparisons were read and not sealed, for the reasons given in the next sections: the overall objective response rate (15.4% in the abstract, 14.3% in the text), the 24-week disease control rate (35.7% printed; the best-response rows of Table AT4 sum to 9 of 14 = 64.3%, derived), the ClinicalTrials.gov enrollment count (15, type ACTUAL, against 14 in the article), and the abstract's label "DCR at 24 months" against the defined 24-week endpoint. Other values were checked by hand and reproduce: the progression-free survival median of 5.5 months, the overall survival median of 13.3 months (the confidence limit 8.77 in the text and 8.8 in the table agree at one decimal), the cohort A + B values of 2/8 = 25.0% and 5/8 = 62.5%, the cohort C value of 0/6, the cohort split 2 + 6 + 6 = 14, the 42.9% grade 3-4 adverse event rate, and the 14.3% immune-mediated adverse event rate. All printed values are read from the article text or tables; derived values are labelled as derived. No value was taken from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

For the response table, the printed count of 2 partial responses and the printed evaluated-for-efficacy denominator of 14 give 14.3%. The printed percentage of 2% would require a denominator between 81 and 133, and the paper prints no such number. Under the denominator of 13 that the abstract uses, the value is 15.4%, which is also not 2%. The Results and Discussion print 14.3%, which agrees with the count and the denominator of 14. The printed 2% therefore cannot be produced from any denominator the paper states.

For the median age, the two printed values differ by 5 years (derived). Two whole-number values can differ by at most one year through rounding. The range in the text, 40 to 75, contains both values, so it does not show which one is right.

For the overall response rate, the abstract's 15.4% equals 2/13 (derived 15.38%), and the text's 14.3% equals 2/14 (derived 14.29%). Each percentage reproduces on its own denominator.

The headline claim in the lessons-learned box rests on the cohort A + B results (25.0% and 62.5%, derived), which reproduce from the printed counts. Neither the partial-response percentage nor the median age is used there, so the headline impact is recorded as does_not_affect_headline for both findings.

## Falsification Checks & Alternative Explanations

For the response-table finding, the table has no footnote, so the printed denominator of 14 is the only denominator stated in the table. Two benign alternatives were rerun: a denominator of 13 (the abstract's figure) and the sum of the table's own response block, which is also 14. Neither reproduces 2%. A rounding explanation does not apply, because the printed value differs by about 12 points. A transposition explanation does not apply, because 2% is not a single-digit change of 14.3%.

For the median age finding, the candidate explanations are a different population, a different time point and a rounding difference. Table AT3 is the patient characteristics table, and its sex, risk-group and prior-therapy counts each sum to 14. The text gives the same sex, risk-group and prior-therapy percentages in the same paragraph as its median age. The table prints no footnote, subgroup or time point for age. None of the three explanations is supported by the printed material.

The overall response rate is not a finding. The abstract states its own denominator, "2/13, 1 not evaluable", and the text uses all 14 patients. One point is left open: Table AT4 prints 14 patients evaluated for efficacy, and its four response rows sum to 14 (derived), so the table does not show the patient whom the abstract calls not evaluable.

Passing checks were run with the same denominator of 14 for each block: the sex split, the ECOG split, the IMDC split, the prior-therapy split and the Table 1 adverse event rows. Each reproduces to the printed decimals. The Table 1 rows are not a partition and no totals were tested.

Three other items were read and not sealed. The 24-week disease control rate of 35.7% is printed beside a best-response table in which partial responses plus stable disease total 9 of 14 (64.3%, derived). The 24-week rate and the best response can differ only if some stable-disease patients progressed before week 24, which the article does not state, so the item is listed as unsealed. The registry record shows an actual enrollment of 15 with no date on the count, against 14 in the article; the time basis of the registry count is not stated, so it is listed as unsealed. The abstract's phrase "DCR at 24 months" conflicts with the defined 24-week endpoint in the same abstract; the numerical value of 63% matches 62.5% after rounding, so this is a label issue, not a kernel check.

## Limitations & Scope of Verdict

This verdict covers the printed tables and text of the article, the cached ClinicalTrials.gov record, and the arithmetic that can be recomputed from printed counts and denominators. It does not cover the figure images (alt-text only), the supplementary figure (not retrieved), or any patient-level data, which the article states will be shared on reasonable request. The trial's small size (14 patients) limits the precision of every percentage: one patient changes the overall rate by about 7 points, so the checks test internal consistency rather than the clinical result.

The finding is provisional in the sense that the sponsor's or the authors' full response adjudication, which is not in the article, could resolve the abstract's denominator and the 24-week disease control rate. The registry comparison was read by hand and is recorded as unsealed. The verdict does not assess the clinical interpretation, the choice of cohort split, or the decision to report cohorts A plus B separately from cohort C.
