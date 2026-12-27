# Audit Report: Brain stimulation enhances dispositional mindfulness in PTSD: an exploratory sham-controlled rTMS trial.

- Work ID: `psyc-pmc12069409`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyt.2025.1494567`
- PMCID: `PMC12069409`
- Journal: Frontiers in psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc12069409` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12069409&retmode=xml` (SHA-256: `01283cc5b38e17ba5138a84ecef039f24b822e176763ebe2fc955d344b0d2575`)
- `ctgov_nct01806168` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01806168` (SHA-256: `f67b8096a0cb60f3abfe856c6e05d7d4db8927efdf9f29b138961660b917ce14`)

The paper reports a single-site, double-blind, sham-controlled pilot trial of right dorsolateral prefrontal rTMS in adults with non-combat-related PTSD. Thirty-one people were recruited. The analysed cohort is 28 people: 19 received active rTMS (1 Hz or 10 Hz, pooled) and 9 received sham. The Five Facet Mindfulness Questionnaire (FFMQ) total and five sub-scores were measured before treatment, after treatment, and at three-month follow-up. The paper describes the analysis as a retrospective chart analysis of data from a previously registered randomised trial (NCT01806168).

The audited material is the cached full-text JATS XML of the article (three tables; one figure, which was not analysed) and the cached ClinicalTrials.gov record. Publication metadata gives receipt on 2024-09-11, acceptance on 2025-04-07 and publication on 2025-04-29. No supplement was found. Individual-level data were not retrieved; the paper states that data are available from the corresponding author on request.

## Audited Claims & Verbatim Quotes

The rows audited against their printed statistics are the comorbidity and medication rows of Table 1, and the Kruskal-Wallis columns of Table 2. The verbatim source passages used as locators are listed below.

- Table 1, psychiatric comorbidity block: "MDD 17 (89.5%) 9 (100%) 0.491 0.484 GAD 9 (47.4%) 3 (33.3%) 0.491 0.483".
- Table 1 footnote, test named for these rows: "For gender, psychiatric comorbidities, and medications, Pearson's Chi-Square was used to compare Sham and rTMS groups, and the test statistic (X2) and P-value were reported."
- Table 1, sample sizes: "Participants (N) 19 9".
- Table 2, Acting with Awareness row: "Acting with Awareness Pre-treatment 8 21 7 16 14 4.5 6.38 0.012 0.058".
- Table 2 footnote, test named for the between-group columns: "The 'Sham vs. rTMS' column utilized the Kruskal-Wallis test to compare the treatment groups at each time point, reporting a ChiSquare and a corresponding P-value."
- Results text, baseline sub-scores: "Pre-treatment, there were no significant differences in the FFMQ sub-scores between treatment groups."
- Results text, sample: "Among the remaining 28 participants".
- Limitations text: "at baseline, we found a difference in the FFMQ sub-score, acting with awareness between the treatment groups which was no longer seen after using the FDR correction".

Text-against-table comparisons were also run for the total and sub-score medians, interquartile ranges, S statistics and p values quoted in the Results paragraphs. Each quoted median and interquartile range matches Table 2 after rounding to whole numbers. Each quoted S, uncorrected p and FDR-corrected p matches the corresponding Table 2 entry. The statement that 26 of the 28 analysed participants met criteria for MDD (17 rTMS and 9 sham, from Table 1) agrees with the text's statement that all but two did.

## Deterministic Forensic Verification

Table 1 contains 13 rows that test a count against a group comparison: gender, seven comorbidity rows, and five medication rows. For each row the printed counts and percentages were recomputed. Every printed percentage reproduces from its count and group size (for example 16/19 = 84.2%, 7/9 = 77.8%, 17/19 = 89.5%, 9/9 = 100%). The Pearson chi-square p value was recomputed for all 13 rows from the printed counts, using the uncorrected test the paper names. Twelve rows reproduce within the half-unit of the third decimal. The MDD row does not reproduce: the printed X2 is 0.491 and the printed p is 0.484, but the Pearson statistic for the printed counts (17 of 19 versus 9 of 9) is X2 = 1.020, p = 0.312. The printed X2 and p agree with each other at the printed precision; the counts do not reproduce them. Ten of the twelve passing rows and the failing MDD row were sealed as contingency checks. The two passing rows not sealed under the per-table limit were ADHD (recomputed p = 0.4834, printed 0.483) and benzodiazepine (recomputed p = 0.7011, printed 0.701).

The age row (mean 42.21 with SD 12.39 against 49.56 with SD 6.98; S = 167.5; p = 0.072) was not sealed. The paper names the Wilcoxon signed-rank test for comparing two independent groups, and the reported S depends on individual observations that were not printed, so the statistic cannot be recomputed from the summary values.

Table 2 contains 18 Kruskal-Wallis chi-square values (six outcomes at three time points, two groups). Each printed p value was recomputed from its printed chi-square. All 18 reproduce within the rounding of the printed statistic (the closest is acting with awareness at three months, where the printed p of 0.725 lies at the low edge of the range 0.72527 to 0.72634). None of the 18 rows was sealed as a kernel check: the degrees of freedom (one, for two groups) are not printed in the table, and the kernel requires a printed token for each degree-of-freedom value. These rows are therefore reported as recomputed by hand.

Table 3 cross-checks: for all six outcomes, the 1 Hz and 10 Hz sham and rTMS group sizes sum to the pre-treatment group sizes in Table 2 (sham 7 or 8, rTMS 16). This is a count reconciliation only.

Rows run: 13 Table 1 contingency rows and 18 Table 2 Kruskal-Wallis rows, 31 in total. Rows sealed: 11, namely the MDD failure and ten passing Table 1 contingency rows. Two further passing Table 1 rows (ADHD and benzodiazepine) were run but not sealed under the limit of ten passing rows per table and check type. The Table 2 rows were not sealed for the reason given above. The seal output reports one failing check and ten passing checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The MDD row was tested under each form of the chi-square and exact tests that the table admits. The uncorrected Pearson result is the form the paper names, so it is the operative comparison: X2 = 1.020, p = 0.312 (computed). The Yates-corrected result is X2 = 0.050, p = 0.822 (computed). The two-sided Fisher exact p is 1.000 (computed). None of these forms gives p = 0.484.

Rounding sensitivity: the printed X2 of 0.491 has a rounding range of 0.4905 to 0.4915 (computed from the printed precision), which corresponds to a p range of 0.48326 to 0.48370 (computed). The printed p of 0.484 is consistent with that statistic, so the statistic and the p value agree with each other. Neither reproduces from the counts.

Count sensitivity: the printed percentages fix the group counts. 89.5% of a group of 19 is 17 (computed: 17/19 = 89.47%), and 100% of a group of 9 is 9. Within those counts the Pearson statistic is fixed at 1.020. An alternative sham count of 8 of 9 would give X2 = 0.002 (computed), which the printed 100% excludes.

Other values in the same family were checked for near-threshold behaviour. The Kruskal-Wallis p for acting with awareness at three months is 0.725 printed, and the recomputed p over the printed chi-square rounding range is 0.72527 to 0.72634 (computed), so the printed value sits at the low edge of its rounding range. The Kruskal-Wallis p for nonjudge at post-treatment is 0.949 printed, and the recomputed range is 0.94926 to 0.94989 (computed). The antipsychotic row is recomputed at 0.08950 (computed) against a printed 0.090, which is within half a unit of the third decimal.

## Falsification Checks & Alternative Explanations

Benign alternatives for the MDD row were tested: the Yates correction, the exact test, and a denominator change. None reproduces 0.484. The printed percentages fix the denominators at 19 and 9, so a denominator explanation is ruled out. The chi-square statistic of 0.491 is printed in three rows of Table 1 (MDD, GAD and ADHD). The GAD and ADHD rows reproduce from their own counts, and the MDD row does not. The MDD row is the only one of the three that does not.

The Results state that psychiatric comorbidities did not differ between the groups. The recomputed p of 0.312 is also above 0.05, so the stated conclusion of no detectable difference is unchanged.

The Kruskal-Wallis p values were checked against the stated test. The degrees of freedom are not printed, so these rows were not sealed as kernel checks; the hand recomputation reproduces each printed p value, which indicates that the stated test is consistent with the printed statistics.

The FDR-corrected values in the between-group columns of Table 2 were not sealed. The paper states that a Benjamini-Hochberg correction was applied across the total and five sub-scores. Recomputed by hand, the printed values at pre-treatment for total (0.450 printed; 0.426 recomputed over six outcomes) and acting with awareness (0.058 printed; 0.072 recomputed over six outcomes) do not reproduce over six outcomes. At post-treatment, total (0.970 printed; 0.949 recomputed over six) and observing and acting with awareness (0.668 printed for each; 0.801 recomputed over six) do not reproduce. Restricting the family to the five sub-scores reproduces the acting-with-awareness pre-treatment value (0.058) and the observing and acting post-treatment values (0.668). The printed FDR-corrected values for total do not reproduce under either family. The FDR-corrected values in the Post-treatment and Three-month Wilcoxon S columns reproduce exactly under Benjamini-Hochberg over the six outcomes. The kernel's Benjamini-Hochberg mode needs the family size bound to a printed digit, and the paper gives the family only in words ("the total and five sub-scores"), so these values are reported here as unsealed.

The Wilcoxon signed-rank S statistics for post-treatment and three-month comparisons with pre-treatment were not sealed. The number of complete pairs for each comparison is not printed, and the Methods describe pairwise within-group tests while also referring to an interaction term for each time point. The one-sided p values therefore depend on information not stated.

The Table 3 F statistics and p values were not sealed. The test that produced them is not named, and no degrees of freedom are printed.

Participant counts: Table 1 reports 9 sham and 19 rTMS participants, while Table 2 reports 7 sham and 16 rTMS at pre-treatment, 8 and 17 at post-treatment, and 6 and 15 at three-month follow-up. The Results text attributes the reduction from 31 to 28 to three named participants and refers to missing data points generally. The three-month follow-up gap cannot be attributed to named participants from the text alone: the text names two analysed participants who lack three-month data, while the printed three-month counts total 21 of 28. This is reported as unexplained rather than as a finding, because the text discloses missing data.

## Limitations & Scope of Verdict

The verdict covers the three printed tables, the Results text, and the cached ClinicalTrials.gov record. Figure 1 (box plots of FFMQ distributions) was not analysed. Individual-level data were not retrieved, so no statistic that depends on raw observations (the Wilcoxon S values, the Table 3 F statistics and the age comparison) was recomputed. The cached registry record lists one primary outcome (CAPS-IV) and five secondary outcomes, none of which is the FFMQ. The paper describes the FFMQ as an additional secondary outcome. This relationship between the registration and the reported outcome is stated here for the reader and was not sealed as a kernel check.

The only sealed defect is the MDD row. It affects a baseline characteristic, not the mindfulness outcomes that the paper reports, and its recomputed p value leaves the stated conclusion unchanged. The FFMQ results were checked only for the between-group Kruskal-Wallis values and the text-table agreement. The one-sided signed-rank p values and the FDR-corrected values for the between-group columns were not sealed and are listed above. The verdict is FINDING_CONFIRMED because one kernel-failing row was sealed; it is provisional under the scope above.
