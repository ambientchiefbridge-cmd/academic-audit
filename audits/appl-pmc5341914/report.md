# Audit Report: Prospective randomized controlled study on the effects of Saccharomyces boulardii CNCM I-745 and amoxicillin-clavulanate or the combination on the gut microbiota of healthy volunteers.

- Work ID: `appl-pmc5341914`
- Track: `applied-econ`
- DOI: `10.1080/19490976.2016.1267890`
- PMCID: `PMC5341914`
- Journal: Gut microbes

## Target Work & Canonical Source Anchors

The target is a 2017 randomized trial in Gut microbes of the probiotic yeast Saccharomyces boulardii CNCM I-745 and amoxicillin-clavulanate, given alone or in combination, in healthy volunteers. The canonical source is the JATS XML record `pmc_pmc5341914` retrieved from NCBI efetch (SHA-256 `8770f971589704a07a42b992acbc861ee4eb7a995c1132e6eb73fb8c8db5a5c6`). The article prints four tables and five figures. Precheck reports one supplementary file, which was not available to this audit.

The text states that 53 subjects were enrolled and 49 were analysed. The printed group sizes in the table headers are 13, 12, 12 and 12, which sum to 49. The printed stool-log totals and symptom-score totals are internally consistent with these group sizes, as reported below.

## Audited Claims & Verbatim Quotes

Table 1a prints, for each study period, the group mean, standard deviation and total for the Gastrointestinal Symptom Rating Scale (GSRS). One printed row, extracted with `desk.py quote`, reads: "Mean ( ± SD) 18.7 ( ± 5.4) 18.7 ( ± 3.8) 17.3 ( ± 2.4) NA ( ± NA) 18.2 ( ± 4.0)". The same table prints the total for each of the four periods: 18.2 (±4.0) for Days -7 to 0, 21.9 (±9.7) for Days 0 to 7, 18.1 (±4.3) for Days 7 to 14 and 17.5 (±4.5) for Days 14 to 21.

Table 1b prints, for three stool-log blocks, the count and percentage of formed and unformed stools by group and for the total. One printed cell, extracted with `desk.py quote`, reads: "Formed 109 (90.1%) 100 (87.7%) 97 (88.2%) NA (NA%)(a) 306 (88.7%)". The audited claims are the printed counts, the printed percentages and the printed totals in these two tables.

## Deterministic Forensic Verification

Rows run: 7. Rows sealed: 7. The seven checks are chk-1 to chk-4 (Table 1a, one per study period) and chk-5 to chk-7 (Table 1b, one per stool-log block).

Checks chk-1 to chk-4 used `table_ratio_and_subgroup` in the `subgroup_weighted_mean_conservation` mode with raw, unadjusted group means and standard deviations, sample SD assumed. Derived values: the implied weighted means are 18.2459 (Days -7 to 0), 21.9020 (Days 0 to 7), 18.1553 (Days 7 to 14) and 17.4809 (Days 14 to 21). The feasible pooled SD ranges are [3.9876, 4.0953], [9.6724, 9.7877], [4.2839, 4.4031] and [4.4594, 4.5763]. Each printed total SD lies inside its range, and each printed total mean lies inside its rounding window. Printed values: all group means, group SDs, group N values and totals. Derived values: the implied weighted means and the SD ranges.

Checks chk-5 to chk-7 used `contingency` with the printed group counts as a two-row table. Each block's row sums, column sums and percentages were recomputed from counts. Derived values: for Days -7 to -1, formed 306 of 345 (88.7%) and unformed 39 of 345 (11.3%); for Days 0 to 9, formed 469 of 621 (75.5%) and unformed 152 of 621 (24.5%); for Days 10 to 21, formed 512 of 604 (84.8%) and unformed 92 of 604 (15.2%). All printed cell percentages reproduce to one decimal place.

Sibling runs: every time-point row of Table 1a and every stool-log block of Table 1b was run. No sibling failed. Table 1b group-level cells were all reproduced, including the Group 4 column for Days 0 to 9 and Days 10 to 21. The Group 4 column for Days -7 to -1 is printed as NA and was excluded.

Rows near a rounding threshold: chk-7, Group 4 unformed, 22 of 160 is 13.75%, printed as 13.8%. This sits on the half-unit boundary and reproduces only under round-half-up. chk-7, Group 4 formed, 138 of 160 is 86.25%, printed as 86.3%, also on the boundary. chk-3, the Days 7 to 14 weighted mean, has an implied rounding window of [18.105, 18.205] around a printed 18.1, so it sits near the lower edge of the window but inside it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is arithmetic conservation: a pooled mean and SD must equal the sample-weighted combination of the group means and SDs. For Days 0 to 7, the implied weighted mean is 21.902. Under the kernel tolerance for weighted means (twice the half-unit of one decimal, so 0.10), a printed total mean would have been flagged only if it were below 21.80 or above 22.00. A printed total mean of 22.0 would therefore have sat on the flag boundary.

For the stool-log blocks, a printed percentage is accepted when it equals the exact count-over-denominator value rounded to the printed decimal, including the round-half variants. Changing one count by one moves its percentage by 1/denominator, which is 0.29 to 0.91 points across the denominators in Table 1b. For example, if the Group 1 formed count for Days -7 to -1 were 110 rather than 109, with the denominator held at 121, the percentage would be 90.9% rather than the printed 90.1%. Derived bounds are computed from the printed denominators only.

## Falsification Checks & Alternative Explanations

The main benign alternatives were examined for the Table 1a pooled-SD checks. The paper does not state whether SDs are sample or population estimates, so the checks assumed sample SDs, the usual convention. The Table 1b denominators are stool records, not subjects, and the paper does not state the denominator explicitly. Each denominator was taken as the sum of the printed counts in the same column, and the printed percentages reproduce under that denominator.

The following discrepancies were seen and were not counted as checks, because each is either within the rounding tolerance, a labeling matter, or a test that is not named in the paper.

First, the text reports that 94.4% of treatment-group subjects took at least 80% of prescribed doses. The treatment groups total 37 subjects (13, 12 and 12). With denominator 37, the nearest count gives 35/37 = 94.6%, a difference of 0.19 points, which is below the 0.2-point threshold. The printed 94.4% reproduces exactly with 34/36, so the denominator is ambiguous. Not counted.

Second, the text places the unformed percentages of 11.3% at Day 0 and 24.5% at Day 10. Table 1b labels these blocks Days -7 to -1 and Days 0 to 9. This is a labeling difference, not a numerical one. Not counted.

Third, the text reports "8.25 (±2.74) [13.78; 2.72]; non-adjusted p-value = 0.0044" for the AC group's change from Day 0 to Day 7. The paper does not name the test, does not state whether ± denotes an SD or an SE, and does not state the degrees of freedom. The printed interval midpoint equals 8.25, but the p-value cannot be recomputed deterministically from printed values. Not counted.

Fourth, the text reports a Fisher's exact p = 0.24 for adverse events, with counts 5/13, 6/12, 2/12 and 1/12 in the text. The kernel's exact Fisher test supports only 2x2 tables, and the comparison underlying the printed p is not stated. Not recomputed.

Fifth, Table 2 (genus percentages) prints group means without denominators or a printed total, so no conservation check applies. Table 3 lists inclusion and exclusion criteria and contains no numeric statistics.

Sixth, the sequence statistics are 3,036,204 sequences over 285 samples, with an average of 10,653 per sample. The derived quotient is 10,653.35, consistent with the printed average. This is a consistency observation and was not counted as a check.

## Limitations & Scope of Verdict

This audit covers arithmetic conservation of the printed numbers in Table 1a and Table 1b. It does not evaluate the randomization, the blinding, the choice of outcomes, the microbiota sequencing pipeline, the statistical models or the conclusions of the article. No individual-level data were available, and the supplement was not accessible, so the group-level sums could not be compared against supplementary counts. Values read from figures were not used in any check. The verdict REPRODUCED_CLEAN means that the seven substantive checks listed above passed under the stated assumptions, and it does not establish that the study design or inference is correct.
