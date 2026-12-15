# Blarcamesine in early Alzheimer disease: audit report

![Mechanism diagram of the verified checks](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is the randomized, double-blind, placebo-controlled Phase IIb/III trial of blarcamesine (ANAVEX2-73) in early Alzheimer disease, reported in a Research Article with 48-week clinical and biomarker endpoints. The canonical source is the PMC JATS XML recorded in the source snapshot. The trial registrations NCT03790709 (48-week study) and NCT04314934 (open-label extension) are listed in the same snapshot. All statistics below come from the article text and Tables 1 to 3. No value was read from a figure image, and the supplementary tables and figures were not analyzed.

The intent-to-treat population contains 462 participants: 154 assigned to blarcamesine 30 mg, 144 to 50 mg, and 164 to placebo. The blarcamesine group is 298 (154 plus 144). The primary endpoint is the change in ADAS-Cog13 at week 48, and the secondary endpoint is the change in CDR-SB.

## Audited Claims & Verbatim Quotes

The audited claims are the printed baseline means and standard deviations in Table 1 for the pooled blarcamesine group, the two primary and secondary mean differences against placebo with their 95 percent confidence intervals and p-values, one adverse-event count partition in Table 3, and one baseline genotype partition in Table 1. The abstract reads "ADAS-Cog13 difference of -2.027 [95% CI -3.522 to -0.533]; P = 0.008; CDR-SB difference of -0.483 [95% CI -0.853 to -0.114]; P = 0.010". The Table 1 row reads "Age, Mean (SD) 73.7 (6.6) 74.1 (6.3) 73.9 (6.5) 73.5 (6.3)". The Table 3 row reads "TEAE, n (%) 159 (95.2) 165 (98.2) 324 (96.7) 129 (76.8)".

## Deterministic Forensic Verification

Rows run: 9. Rows sealed: 9. Rows released: 0.

Rows chk-1 to chk-5 use the subgroup_weighted_mean_conservation mode of table_ratio_and_subgroup on the raw baseline means of Table 1, which are unadjusted. They test whether the 30 mg and 50 mg means and SDs, weighted by their printed n (154 and 144), reproduce the printed pooled mean and SD. The implied weighted means and the feasible pooled SD ranges are derived. The subgroup counts, means, SDs, and pooled values are printed.

Row chk-1 (age): derived weighted mean 73.893 against printed 73.9. Feasible pooled SD range 6.3974 to 6.5007 contains printed 6.5. Result: consistent.

Row chk-2 (ADAS-COG13 baseline): derived weighted mean 28.642 against printed 28.6. Feasible pooled SD range 8.6826 to 8.7855 contains printed 8.7. Result: consistent.

Row chk-3 (ADCS-ADL baseline): derived weighted mean 66.845 against printed 66.9. The printed value lies inside the rounding envelope, since each subgroup mean may move by 0.05. Feasible pooled SD range 7.5832 to 7.6853 contains printed 7.6. Result: consistent.

Row chk-4 (CDR-SB baseline): derived weighted mean 3.8 against printed 3.8. Feasible pooled SD range 1.6469 to 1.7472 contains printed 1.7. Result: consistent.

Row chk-5 (MMSE baseline): derived weighted mean 23.6 against printed 23.6. Feasible pooled SD range 2.904 to 3.0042 contains printed 2.9. Result: consistent.

Rows chk-6 and chk-7 test the printed mean differences against placebo. The abstract gives the ADAS-Cog13 and CDR-SB differences with their intervals and p-values. The nhst check in t mode needs a test statistic, which the paper does not print, so a t value was derived as the printed estimate divided by the interval-implied standard error, (upper minus lower) divided by 2 times 1.96. Degrees of freedom were not printed and were set to 300 as an assumption. Row chk-6 (ADAS-Cog13 pooled): derived t = -2.658, printed p = 0.008. Row chk-7 (CDR-SB pooled): derived t = -2.562, printed p = 0.010. Both rows are consistent under the kernel tolerance.

Rows chk-8 and chk-9 are denominator partitions. Row chk-8 (Table 3, TEAE): printed group count 324 equals 159 plus 165. Printed percentages reproduce: 159 of 167 is 95.2, 165 of 168 is 98.2, and 324 of 335 is 96.7. Row chk-9 (Table 1, APOE epsilon-4 genotype in the placebo arm): printed counts 46, 106, and 12 sum to 164. Derived percentages 28.05, 64.63, and 7.32 reproduce the printed 28.0, 64.6, and 7.3.

Table 3 percentages were also recomputed for every row against its printed denominator (167, 168, 335, 148, 153, 301, 161, and 168). All of them reproduce to one decimal place. These were not sealed as separate rows.

Near-threshold rows and discrepancies:

- Row chk-7 (CDR-SB pooled). The derived p is 0.0104 with a normal approximation and 0.0109 with df 300. The second value would round to 0.011, while the printed value is 0.010. The kernel accepted the printed value, but the result depends on the df assumption.
- Subgroup ADAS-Cog13 in SIGMAR1 rs1800866 carriers, printed -1.593 [95% CI -4.174 to 0.989], P = 0.225. The printed estimate and interval give a derived p of 0.2274 with df 300 and 0.2266 with the normal approximation. Both lie outside the rounding bound of 0.2245 to 0.2255. The decision (not significant) does not change, so this was not counted.
- Tipping-point paragraph. The text says the observed treatment difference is -1.973. Table 2 and the abstract give -2.027 for the same pooled comparison, a gap of 0.054 that is not explained by rounding. This was not counted.
- Early discontinuation paragraph. The text gives 16 (57.2%) for placebo, which is 16 of 28 (57.14 percent, a miss of 0.06 points). The denominators 96 (blarcamesine) and 28 (placebo) are not defined in the text and differ from the ITT counts of 298 and 164. This was not counted.
- The Results text says 338 were assigned to blarcamesine and 170 to placebo. These totals sum to 508 randomized participants, not the 462 ITT participants of Table 1. The wording was read as the randomized count and was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

For the baseline rows, the rounding envelope is the sensitivity test. Each printed subgroup mean and SD may move by half a unit at one decimal, which is 0.05. A row flags only when the derived and printed values differ by more than 2 times that half-unit, which is 0.10 point for the means. Under this rule, none of the five baseline rows flags. The largest gap between the derived weighted mean and the printed pooled mean is 0.055 point for ADCS-ADL (66.845 against 66.9), which is below 0.10.

For the mean differences, the sensitivity test is the degrees of freedom. For CDR-SB, the derived p is 0.0104 under a normal approximation and 0.0109 under df 300, the second of which would round to 0.011 against the printed 0.010. The result for the primary endpoint is unchanged under either assumption (0.0079 normal, 0.0083 df 300, printed 0.008).

The adjusted mean differences in Table 2 were not sealed as weighted-mean checks. They come from a mixed model with covariates, so the mode's requirement for raw means is not met.

## Falsification Checks & Alternative Explanations

The first alternative is that the baseline pooled values were computed on a different population. The checks show that the printed pooled values are consistent with the two printed arms, so the pooled group matches the 30 mg and 50 mg arms as printed.

The second alternative is that the p values come from a different model than the one reported. The derived t values are based on the printed interval and are an independent test of the printed p. The methods state that the primary comparison is the least-squares contrast at week 48 from the mixed model. Because the model is not reproducible from the printed summary, agreement is the only test available.

The third alternative is that the adverse-event partitions omit a category. The printed group count equals the sum of the two arms in each partition, so no arm appears to be missing from those splits.

The methods quote for the baseline rows and the genotype partition is the sentence that baseline characteristics of the ITT population are summarized by blarcamesine group. The methods quote for the mean-difference rows is the sentence that the primary comparison is the least-squares contrast at week 48. The methods quote for the adverse-event partition is the sentence on the safety population.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that nine substantive rows reproduced from the printed summaries. It does not assess the trial design, the choice of co-primary endpoints, the handling of missing data under the mixed model, the tipping-point analysis, the multiplicity rule, or the biomarker and MRI results.

The mixed-model estimates were not refitted, the degrees of freedom were not printed, and the supplementary tables were not analyzed. The subgroup and SIGMAR1 analyses were checked only for the printed p value of the carrier ADAS-Cog13 row, which is recorded above and not counted.

The report describes printed values and the deterministic outputs of the checks listed above. It makes no claim about the cause of any printed discrepancy.
