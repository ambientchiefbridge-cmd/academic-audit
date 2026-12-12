# Audit Report: Phase 1 double-blind randomized safety trial of the Janus kinase inhibitor tofacitinib in systemic lupus erythematosus

- Work ID: `clin-pmc8185103`
- Track: `clinical`
- PMCID: `PMC8185103`

## Target Work & Canonical Source Anchors

The canonical source is the JATS XML full text for PMC8185103 (`pmc_pmc8185103`). The trial is a phase Ib/IIa, double-blind, placebo-controlled study of tofacitinib 5 mg twice daily in adults with mild-to-moderate systemic lupus erythematosus (SLE). Thirty subjects were enrolled and all were analysed. Subjects were randomized in a 2:1 block, which gives 20 on tofacitinib and 10 on placebo. Subjects were also stratified by presence or absence of the STAT4 risk allele, giving four baseline groups of 10, 10, 5 and 5. The study was registered as NCT02535689 in the Methods. The precheck found one ClinicalTrials.gov identifier in the text and four supplementary items. The audit covers the baseline characteristics in Table 1 and the arithmetic of the group summaries. The longitudinal analyses are outside the scope of this verdict.

## Audited Claims & Verbatim Quotes

The first audited claim is the baseline race comparison. The text states: "There were significantly more African American subjects in the STAT4 risk allele-negative subgroup in both tofacitinib and placebo groups ( P = 0.002)." The corresponding Table 1 row reads "Race/ethnicity, N (%) African American 1 (10%) 8 (80%) 0 (0%) 4 (80%) 13 (43.3%) 0.002**".

The second audited claim is the sex comparison in Table 1, where the row reads "Gender, N (%) 0.70 Female 8 (80%) 9 (90%) 5 (100%) 4 (80%) 26 (86.7%) Male 2 (20%) 1 (10%) 0 (0%) 1 (20%)".

The third and fourth audited claims are the overall means and SDs for age and SLEDAI-2K, which read "Age (years) mean ± SD 44 ± 16.9 53.8 ± 13.9 35.6 ± 15.9 44.4 ± 7.2 45.9 ± 15.2 0.16" and "SLEDAI 2 K, mean ± SD 5.2 ± 2.7 4.9 ± 1.79 5.6 ± 4.34 5.4 ± 3.44 5.2 ± 2.7 0.97". The methods footnote states that "The baseline variables were compared using the mean values using analysis of variance (ANOVA) for continuous variables and Chi-square test for categorical variables."

## Deterministic Forensic Verification

Four checks were sealed. The first two are Pearson chi-square tests on the printed baseline counts, with the four baseline groups as columns. For race, the 4 by 4 table has a grand total of 30 and gives a chi-square of 25.96 with an uncorrected p-value of 0.00207. This rounds to the printed 0.002, so the check reproduces. For sex, the 2 by 4 table gives a chi-square of 1.442 and an uncorrected p-value of 0.6956. This rounds to the printed 0.70 at two decimals. At the default three-decimal setting, the same value would be recorded as a mismatch, so the check was run at the printed precision.

The third and fourth checks test the subgroup arithmetic for age and SLEDAI-2K. For age, the four subgroup means and SDs, weighted by n (10, 10, 5 and 5), give an overall mean of 45.933, which matches the printed 45.9. The total SD consistent with the subgroup values lies between 15.174 and 15.293, which contains the printed 15.2. For SLEDAI-2K, the weighted overall mean is 5.2, matching the printed value, and the feasible total SD range is 2.699 to 2.797, which contains the printed 2.7.

Several other computed values were checked for internal consistency and found to agree. The adverse-event table in Table 2 sums correctly. The tofacitinib column gives 43 events (32 mild, 11 moderate, 0 severe) and the placebo column gives 28 (23 mild, 3 moderate, 2 severe), for 71 in total. The category totals are 55 mild, 14 moderate and 2 severe, which sum to 71. The printed percentages for these counts were recomputed, including 74.4% and 25.6% for tofacitinib and 82.1%, 10.7% and 7.1% for placebo. The infection row gives 16 of 43 mild events on tofacitinib (37.2%) and 4 of 28 on placebo (14.3%). Table 1 race and sex counts sum to 30 within each column, and the grand totals are 13 of 30 African American (43.3%) and 26 of 30 female (86.7%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the chain from printed baseline counts to the chi-square p-value. The printed race p-value of 0.002 depends on the chi-square approximation applied to a table with several expected counts below 5. Under the stated method this approximation gives 0.00207. An exact test would be a different calculation and was not run, so its value is not reported here. The sensitivity of the sex p-value to rounding was also computed: at two decimals the printed 0.70 is consistent with 0.6956, and at three decimals it is not consistent with the printed precision.

The rounding bounds for the subgroup checks are the feasible total-SD intervals stated above. These are computed from the printed subgroup means, SDs and sizes with each printed value treated as exact to one decimal place. They were not asserted. The printed overall means were compared against the weighted subgroup means, and both agree at the printed precision.

Values in this report are classed as follows. Printed values are the counts, means, SDs, p-values and sample sizes as written in the paper. Derived values are the chi-square statistics and uncorrected p-values from the counts, the weighted means and the feasible SD ranges, and the adverse-event sums and percentages. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Each sealed check cites the methods footnote quoted above as its methods statement. The methods state that chi-square tests were used for categorical baseline variables and ANOVA for continuous variables, which matches the kernels used. The alternative explanation for the race result is that a different test, such as Fisher's exact test, produced the printed 0.002. Such a test was not stated, so this was not counted.

A second alternative explanation concerns the wording of the race claim. The text attributes the difference to the STAT4 risk allele-negative subgroup in both arms, but the printed p-value of 0.002 is the single test across all four baseline groups, not a comparison within the negative subgroup. The text wording and the table test do not describe the same comparison. This is noted and was not counted as a numerical defect, because the printed p-value reproduces as a four-group test.

A third alternative concerns the group sizes. Subgroup counts sum to 30 and the randomization ratio is 2:1, which is consistent with 20 and 10 subjects. The subgroup checks therefore use the counts printed in the table rather than any other denominator.

Several results were noted in the text but not recomputed, and no verdict is made about them. These include the p-values for pSTAT1 (P = 0.023), low-density granulocytes (P = 0.048 and P = 0.014), HDL-related changes, and arterial stiffness. These rely on mixed-effects or repeated-measures models and on per-subject longitudinal values that the paper does not print, so they cannot be recomputed deterministically from the text. The adverse-event p-value of 0.09 in Table 2 was also not counted, because the unit of analysis (events or subjects) is not stated.

## Limitations & Scope of Verdict

This verdict covers the baseline Table 1 counts and summary statistics, the two chi-square tests on those counts, and the subgroup arithmetic for age and SLEDAI-2K. It does not cover the longitudinal mixed-effects models, the RNA sequencing or NanoString analyses, the cardiometabolic and vascular outcome tests, or the adverse-event comparisons beyond their internal sums. The supplementary tables and figures were not available in the cached text, and the precheck recorded four supplementary items, so supplementary content is outside scope. The trial is small (30 subjects, 20 and 10 by arm) and is described by its authors as exploratory without adjustment for multiple comparisons. A REPRODUCED_CLEAN verdict on baseline arithmetic does not indicate that the trial's efficacy or safety conclusions are supported or unsupported. The verdict is scoped to the baseline table as printed.
