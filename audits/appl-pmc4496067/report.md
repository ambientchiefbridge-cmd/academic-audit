# Audit Report: The Brazilian Version of the Edmonton Symptom Assessment System (ESAS) Is a Feasible, Valid and Reliable Instrument for the Measurement of Symptoms in Advanced Cancer Patients.

- Work ID: `appl-pmc4496067`
- Track: `applied-econ`
- PMCID: `PMC4496067`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited work is a cross-sectional psychometric validation of a Brazilian Portuguese version of the Edmonton Symptom Assessment System (ESAS), conducted at a cancer hospital with 249 adults with advanced cancer. The only source used is the PubMed Central full-text record, `pmc_pmc4496067` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4496067&retmode=xml` with SHA-256 `3c7c0ce4de7a5d334301906979583adfeef5645541220c6019dde45270623de4`. The supplementary files (two Word documents) were not retrieved, so no supplementary table was read.

## Audited Claims & Verbatim Quotes

Every quote in the bundle is a verbatim passage from the full-text record. The table quotes are flattened row sequences: each row's counts and printed percentages appear in the order the table prints them. The audited claims fall into four groups. First, the Table 1 demographic blocks (gender, years of formal education, work activity, distant metastasis, locoregional recurrence, current treatment, primary tumor site and metastasis site). Second, the Table 2 symptom prevalence column, which carries counts and percentages. Third, the sex, retest-sample and HADS-D statements in the text and abstract, two Results sentences that print a count and a percentage (the active-work share and the one-of-24 comprehension share) and one Results sentence that prints the breast-cancer share. Fourth, the Table 5 responsiveness counts, the sample size printed in the Methods and in the Table 5 header, and the Table 3 anxiety correlation and its interval. Quotes for the denominators are the Table 1 header, the sentence "Out of 249 questionnaires administered", the Results sentence with the final sample of 249, and the Methods sentence with 80 retested patients.

## Deterministic Forensic Verification

This audit ran 28 checks: 10 passed and 18 are sealed as discrepancies. The 10 passing checks are ten table blocks or rows whose printed counts and percentages reproduce exactly at the printed decimals: four Table 1 blocks that sum to 249 (education, work activity, distant metastasis and locoregional recurrence), plus gender, current treatment, the primary tumor site rows other than breast, the metastasis site rows, eight symptom prevalence rows in Table 2, and two Table 5 rows (anxiety and drowsiness) whose classification counts sum to 80. The 18 discrepancies are listed below. Each one was computed from printed counts, printed denominators, or a printed interval, and no value was taken from a figure.

1. Table 1 breast cancer row: 85 of 249 is 34.137 percent, which rounds to 34.1. The table prints 34.2. The Results text prints 34.1, so the table cell is the outlier. No whole count out of 249 rounds to 34.2.
2. Results text, active work: 174 of 249 is 69.880 percent, which rounds to 69.9. The text prints 70.0.
3. Results text, pre-test comprehension: 1 of 24 is 4.167 percent, which rounds to 4.2. The text prints 4.1. The same sentence's 8.3 and 12.5 values reproduce exactly.
4. Table 2 anxiety prevalence: 162 of 249 is 65.060 percent, which rounds to 65.1. The table and the Results text print 65.5. The printed percentage implies 163 of 249 (65.462 percent).
5. Table 2 drowsiness prevalence: the Results state that one patient gave no answer for drowsiness, so the denominator is 248. Then 151 of 248 is 60.887 percent, which rounds to 60.9. The printed 60.5 corresponds to 150 of 248 (60.484 percent). With the full 249 as denominator, 151 gives 60.643 percent and no whole count gives 60.5.
6. Table 5 responsiveness rows: the Methods state that 80 patients retook the test. Eight of ten symptom rows have classification counts that exceed 80: pain 26+49+7=82, fatigue 28+43+11=82, nausea 24+53+5=82, depression 21+54+7=82, loss of appetite 29+40+12=81, feeling of well-being 27+48+6=81, dyspnea 15+63+3=81 and sleep disturbance 27+49+5=81. The anxiety and drowsiness rows sum to 80. Each of the eight rows is sealed as a separate margin check.
7. Responsiveness sample size: the Methods give 80 retested patients; the Table 5 header gives n = 90 for the same follow-up analysis. The two printed sizes differ by 10. This is sealed as a claim-consistency mismatch.
8. Table 3 anxiety row against EORTC emotional functioning: the printed estimate is -0.62, and the printed interval is (-0.52; 0.70). The estimate lies outside its own interval. Reading the upper limit as -0.70 would put the estimate inside it, so the most likely error is the sign of the upper limit.
9. Sex labels: the Results text says the majority of the patients were women (158/249, 63.5%). Table 1 prints Male 158 (63.5) and Female 91 (36.5). The counts agree and the labels are reversed in one of the two places. The gender block's percentages reproduce, which is a separate check.
10. Test-retest sample: the abstract says 90 clinically stable patients were retested after 4 to 96 hours. The Methods say 84 for the same interval.
11. HADS-D interval: the text prints 0.42-60 and Table 3 prints 0.42 to 0.60. The text most likely lost the leading zero and decimal point.

Ten checks reproduce cleanly: they are the counts and percentages listed under the first paragraph of this section.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows each sealed row as its printed value, the count or denominator it is computed from, and the value that results. For the percentage rows, the printed value is compared with the exact fraction at the printed number of decimals. The rounding band for a printed 34.2 spans 34.15 to 34.25, which at a denominator of 249 contains no whole count. The same test gives no whole count for 70.0 out of 249 or 4.1 out of 24. For anxiety, the printed 65.5 corresponds to 163 of 249, one more than the printed 162. For drowsiness, the printed 60.5 corresponds to 150 of the 248 patients who answered, one fewer than the printed 151. For the Table 5 rows, each row sum is checked against the Methods count of 80. Under a denominator of 90, as printed in the Table 5 header, all eight rows fit. The claim check therefore records the conflict between the two printed sizes, not a choice between them. Values read from the printed tables are marked as printed. Values computed from them are marked as derived.

## Falsification Checks & Alternative Explanations

For each percentage discrepancy, the denominator was tested against the printed alternatives. For the breast row, the denominator of 249 is stated in the Table 1 header and in the Results, and no alternative denominator in the paper is given. For anxiety, the only stated non-response concerns drowsiness, so 249 is the denominator. For drowsiness, the paper's own statement that one item was unanswered gives 248, and the printed percentage still does not follow from 151 at 248 or at 249. The Results text repeats the drowsiness and anxiety percentages, so the printed value is consistent across the paper but not with the counts.

For the Table 5 rows, the alternative denominator is 90, the header value. Under 90, the eight rows pass. This alternative is not treated as a clearing rule. The Methods state 80 explicitly, and the header's 90 is not explained by any footnote. The rows are therefore sealed as provisional discrepancies, and the claim check records the disagreement between the two printed sizes. A missing-data explanation for the responsiveness rows would have to appear in the paper, and none is printed. The Table 5 footnote states only that significant results are shown in bold.

For the Table 3 anxiety interval, the alternative explanation is a sign error in the upper limit, which would make the estimate fall inside its interval. The paper's other reversed-order intervals (for example -0.57 with (-0.49; -0.64)) are consistent when read as intervals, so the printed order is not itself the defect. The interval method (Fisher z, bootstrap, or other) is not stated, so no recomputation of the other interval limits is claimed.

## Limitations & Scope of Verdict

The verdict covers the printed counts, percentages, sample sizes and one interval in the full text. It does not cover the Mann-Whitney p-values in Table 4 or the Wilcoxon p-values in Table 5, because those tests need rank sums that are not printed. It does not cover the Table 2 item means and standard deviations, because their precision is finer than the sample size can test. It does not cover the Cronbach alpha values or the intraclass correlation intervals, whose method is not stated. One Table 1 financial income mean (2.93) differs from the Results mean (2.94) by 0.01, which equals the sum of the two half-units and is inside tolerance. The abstract names Spearman correlations and the Methods name Pearson correlations; this is a wording difference that no recomputation can settle. The two performance-status groups in Table 4 (99 and 148) sum to 247 against the title's n of 249; two missing scores would explain this and the paper does not rule them out, so the sum is unsealed. The Results say inpatients had higher medians for every symptom, while Table 4 prints equal medians of 0 for nausea and dyspnea. The overall verdict is provisional: the Table 5 discrepancies depend on the Methods sample size, and the headline impact of that sample size is unclear. The paper's psychometric conclusions (reliability and convergent validity) do not depend on the percentage rows. The test-retest sample size (90 or 84) and the responsiveness sample size (80 or 90) are unresolved.
