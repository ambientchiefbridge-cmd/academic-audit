# Audit Report: The Effectiveness of Plecanatide for Treating Constipation and Bloating in Patients Aged 18 to 40 Years With Irritable Bowel Syndrome: Utilization of a New Composite Trisymptom Endpoint.

- Work ID: `clin-pmc12666612`
- DOI: `10.1111/jgh.70119`
- PMCID: `PMC12666612`
- Trial registrations: NCT02387359 and NCT02493452

## Target Work & Canonical Source Anchors

The target is a post hoc pooled analysis of two identically designed phase 3, randomized, double-blind, placebo-controlled trials of plecanatide 3 mg versus placebo in adults aged 18 to 40 years with irritable bowel syndrome with constipation (IBS-C) and baseline bloating. The study defines an exploratory trisymptom composite response (simultaneous improvement in abdominal pain, bloating and complete spontaneous bowel movements for at least 6 of 12 weeks) at several thresholds. The canonical source is the PubMed Central JATS XML record (`pmc_pmc12666612`); the record was retrieved from the NCBI efetch endpoint and its hash is recorded in source_snapshot.json.

The analysed population is 605 patients (plecanatide n = 313; placebo n = 292). The examined material is Tables 1 to 3 (baseline demographics, baseline characteristics by bloating intensity, and adverse-event summary), the Abstract, and the Results text. Figures 1 and 2 are graphical and were not digitised. No supplementary files are listed in the source record.

## Audited Claims & Verbatim Quotes

The Abstract states that a significantly larger share of plecanatide patients were trisymptom responders at stringent thresholds, "(23.3% vs. 13.4%; p = 0.002)" and "(19.5% vs. 8.9%; p < 0.001)". The Results state that for the mild bloating subgroup the most stringent response was "18.1% vs. 6.5%, respectively; p = 0.02", and for the moderate/severe subgroup "15.1% vs. 7.9%; p = 0.02". The Results also state that "Demographic and baseline characteristics were comparable between the plecanatide (n = 313) and placebo groups". The Methods state that "p-values were calculated using the Cochran-Mantel-Haenszel test, with stratification by gender and a two-sided significance level of 0.05."

The printed counts for every tabulated cell were recomputed. The abstract and results percentages were compared with the tabulated denominators.

## Deterministic Forensic Verification

The audit ran 72 printed counts and 79 printed percentages across 15 contingency checks, and sealed all 15 checks as REPRODUCED_CLEAN. The checks cover: Table 1 sex, race/ethnicity and bloating intensity by arm (column totals 313 and 292); Table 2 sex and race/ethnicity within the mild and moderate/severe strata (column totals 94 and 77, and 219 and 215); and the Table 3 adverse-event rows (any AE, drug-related AE, serious AE, discontinuation, diarrhea-related AE, diarrhea, headache and upper respiratory tract infection), each split into mild and moderate/severe strata with the overall counts as column totals.

Every printed percentage equals its count divided by the printed denominator, rounded half-up to one decimal, and every printed count sums to its printed total. The sibling splits were all run: for each row of each table the mild and moderate/severe counts sum to the overall count, and the plecanatide and placebo counts sum to the arm totals. No split failed. Across the strata, the Table 2 counts also sum to the Table 1 counts (for example, female plecanatide 65 + 155 = 220 and female placebo 51 + 162 = 213).

Subgroup-weighted means were checked as raw means. Age, abdominal pain, bloating and CSBM means in Table 1 agree with the Table 2 subgroup means weighted by the subgroup counts. Each printed value lies within the two-half-unit tolerance of the weighted value at the rounding bounds. Those means were not sealed as checks, but the results are listed in the examination inventory.

Text values were compared with the tables where both state the same quantity. Completion (514 of 605, 85.0%), female share (433 of 605, 71.6%) and moderate/severe share (434 of 605, 71.7%) reproduce from printed counts. The diarrhea rate of 3.2% (10 of 313) reproduces, and 9 of the 10 diarrhea cases are in the moderate/severe stratum, as the text states. The one withdrawal due to diarrhea is in the mild plecanatide column.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No kernel check failed, so no counterfactual value is needed. The Abstract and Results percentages for the responder analyses were considered. Their printed denominators are 313 and 292 (overall), and 94 and 77 (mild) or 219 and 215 (moderate/severe). Each printed percentage is consistent with exactly one integer count at one decimal. The implied counts are 73 of 313 (23.3%) and 39 of 292 (13.4%); 61 of 313 (19.5%) and 26 of 292 (8.9%); 17 of 94 (18.1%) and 5 of 77 (6.5%); and 33 of 219 (15.1%) and 17 of 215 (7.9%). These counts are derived from the percentages and are not printed in the source, so they were not sealed as checks.

## Falsification Checks & Alternative Explanations

The reported p values are Cochran-Mantel-Haenszel tests stratified by sex, as the Methods state. The test needs the sex-by-arm-by-response counts, which are not printed. Because the stratum counts are absent, the p values cannot be recomputed from the printed numbers, and an unstratified test on the implied counts would not be the test the paper names. These p values are therefore untested and are not treated as discrepancies. The same applies to the p values for the subgroup responder comparisons and to the statement that p is at most 0.01 for all comparisons.

The Results describe the mild bloating baseline abdominal pain as "approximately 4.4 for both" arms. Table 2 prints 4.4 for plecanatide and 4.5 for placebo. The wording is approximate and no exact value is stated, so the difference is listed as inconclusive rather than as a discrepancy.

The denominators used in the checks are the printed column totals. No alternative denominator was needed, because every printed count reproduced from the printed total for its stratum. The trisymptom responder percentages are not tested with an alternative denominator, because the responder counts are not printed.

## Limitations & Scope of Verdict

The verdict covers the printed tables, the Abstract and the Results text. Individual-level records were not available, so the responder p values, the Cochran-Mantel-Haenszel stratified tests, the composite endpoint definitions and the Figure 1 and Figure 2 values could not be recomputed. The subgroup and mean comparisons use the printed rounded values and are limited to the tolerance of one decimal. The verdict is REPRODUCED_CLEAN because 15 substantive contingency checks reproduce every printed count and percentage in Tables 1 to 3, with no discrepancy. The scope does not extend to the trial designs, the choice of composite thresholds, the post hoc nature of the analysis, or the conclusions in the Discussion.
