# Audit Report: Maintenance of Acromegaly Control in Patients Switching From Injectable Somatostatin Receptor Ligands to Oral Octreotide.

- Work ID: `clin-pmc7470473`
- Track: `clinical-trials`
- DOI: `10.1210/clinem/dgaa526`
- PMCID: `PMC7470473`
- Journal: The Journal of clinical endocrinology and metabolism

## Target Work & Canonical Source Anchors

The target is a phase 3, randomized, double-blind, placebo-controlled trial of oral octreotide capsules in adults with acromegaly whose disease was controlled on injectable somatostatin receptor ligands (CHIASMA OPTIMAL, NCT03252353). The paper randomized 56 patients, 28 per arm, and reports a 36-week double-blind period. The canonical source is the PMC JATS XML record (`pmc_pmc7470473`). The three NCT records in the snapshot were retrieved for registry context only. Every number, table, and methods sentence used below was taken from the JATS XML.

The registry context is limited. For NCT03252353 the first-posted date (2017-08-17) precedes the start date (2017-09-01) by 15 days, which is consistent with prospective registration. No supplementary files were found in the cache, and the paper states that the data sets are not publicly available. The audit therefore covers published aggregate values only.

## Audited Claims & Verbatim Quotes

Four printed values were audited. Table 1 reports the age of the 28 oral octreotide participants as a mean of 55.3 with SD 11.97. The results section reports that 16 of 28 oral octreotide participants and 5 of 28 placebo participants met the primary endpoint. A separate passage reports that 21 of 27 oral octreotide participants and 7 of 25 placebo participants maintained growth hormone response.

The verbatim passages used are these. Table 1, footnote b: "Age in years = year of study day 0 - year of birth." Results, study end points: "In the OOC group, 16 of 28 participants (adjusted proportion, 58.2%; see Materials and Methods) met the primary end point." Results, growth hormone: "21 of 27 patients in the OOC group (adjusted proportion, 77.7%) and 7 of 25 patients in the placebo group."

## Deterministic Forensic Verification

Four checks were run and each returned a clean verdict. Two are GRIM-type checks on the Table 1 age row. The GRIM check tests whether a printed mean is possible for n = 28 integer ages at one decimal. For n = 28 the integer sums 1547, 1548 and 1549 give means of 55.25, 55.29 and 55.32, and each rounds to the printed 55.3 under half-up rounding. The GRIMMER check tests the mean and SD pair together. A search found 28 integers between 18 and 90 with sum 1548 (mean 55.2857) and sample SD 11.9687, which print as 55.3 and 11.97. This shows the pair is feasible. The witness set is a construction for feasibility only.

Two contingency checks test the responder tables. The primary table [16, 12; 5, 23] has row totals 28 and 28 and grand total 56, matching the printed denominators. The growth hormone table [21, 6; 7, 18] has row totals 27 and 25 and grand total 52. Both tables are internally consistent. Unadjusted two-sided Fisher exact p-values are 0.00516 for the primary table and 0.00067 for the growth hormone table. The growth hormone value matches the abstract's P = .0007 at four decimals.

A precheck lead flagged the baseline IGF-1 mean of 0.84 (SD 0.210) with n = 28 as a possible GRIM impossibility. That lead was not counted. The variable is IGF-1 divided by the upper limit of normal, a continuous ratio that is not an integer count, so the GRIM test does not apply to it.

All values in this section are either printed in the paper or derived by the computations described. The derived values are the sums, the sample SD witness, the Fisher p-values, and the crude odds ratios. No value was read from a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed primary and growth hormone contrasts come from a covariate-adjusted exact logistic model that adjusts for prior SRL dose and baseline IGF-1 or GH. The unadjusted crude odds ratios from the same counts are 6.13 for the primary table and 9.00 for the growth hormone table. The printed adjusted values are OR 5.77 and OR 7.96. The covariate-level data needed to reproduce the adjusted estimates are not public, so the adjusted values were not recomputed.

The sensitivity to one patient is computed directly from the primary table. If the oral octreotide responder count were 17 of 28, the crude OR would be 7.11. If it were 15 of 28, the crude OR would be 5.31. The printed OR of 5.77 lies between these bounds, which shows that a single-patient change in the count moves the crude odds ratio by roughly 0.8 to 1.0 units (6.13 to 5.31 or 7.11). The primary endpoint also uses worst-observation carry-forward, with discontinuation counted as failure. The post hoc last-observation-carried-forward count of 18 of 28 (64.3%) and the completers count of 16 of 21 (76.2%) are printed in the paper and were not recomputed.

## Falsification Checks & Alternative Explanations

The GRIM and GRIMMER checks would have failed if the printed age could not come from integer ages in 28 participants. Neither failed. A benign alternative is that Table 1 uses a different denominator, such as the safety population, but the printed n of 28 matches the randomized arm size and the double-blind population, so that alternative is not supported by the table.

For the primary contrast, the difference between the crude OR of 6.13 and the printed adjusted OR of 5.77 is consistent with the stated covariate adjustment for prior SRL dose and baseline IGF-1. The audit did not test that adjustment directly. For the growth hormone contrast, the unadjusted Fisher p of 0.00067 matches the abstract's P = .0007. That agreement is observed. It does not confirm the adjusted model, and it could be coincidental at four decimals.

The contingency and GRIM checks do not test whether the randomization or blinding was carried out as described. Those claims were not audited.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks on printed aggregate values: two GRIM-type checks on the oral octreotide age row and two contingency checks on the responder tables. The adjusted exact logistic estimates, the time-to-event analyses, the post hoc imputation results, and the adverse event tables were not recomputed. The participant-level records are not public, and no supplement was available.

Several discrepancies were seen and not counted. First, the results section gives target dosages for oral octreotide participants completing the double-blind period on study drug as 40 mg (n = 7), 60 mg (n = 2), and 80 mg (n = 19). These sum to 28, while the same section reports 21 oral octreotide completers. Second, the abstract reports P < .0001 for time to loss of response, while the results report P < .001 for both cutoffs. Third, the octreotide percentages in Table 1 (67.8% and 64.2%) differ at one decimal from 19 of 28 (67.86%) and 36 of 56 (64.29%), which suggests truncation rather than rounding. These items do not change the four checks above, and they are reported here for the record. The verdict is limited to the arithmetic of the checked values and does not assess the trial's clinical conclusions.
