# Vaporized cannabis versus placebo for acute migraine: audit report

![Mechanism diagram of the verified checks](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

The target is the randomized, double-blind, placebo-controlled crossover trial of vaporized cannabis flower for acute migraine published in Headache (DOI 10.1111/head.70025; PMCID PMC12872409; 2026). The canonical source is the PMC JATS XML recorded in the source snapshot. The trial registration NCT04360044 was taken from the ClinicalTrials.gov snapshot in the same bundle. All statistics below come from the article text and Tables 1 to 3. No value was read from a figure image, and the supplementary files (Tables S1 to S3 and the Supporting Information) were not analyzed.

Four arms were compared: placebo flower, a cannabidiol-dominant arm (CBD), a 6 percent THC-dominant arm (THC), and a combined arm (THC + CBD). The primary outcome was 2-hour pain relief. The modified intention-to-treat (mITT) population contains 234 attacks, with arm sizes 58 (THC + CBD), 61 (THC), 57 (CBD), and 58 (placebo) as printed in the text.

## Audited Claims & Verbatim Quotes

The audited claims are the printed odds ratios with 95 percent confidence intervals and p-values for the 2-hour comparisons against placebo, and the printed counts and percentages in Table 1. The verbatim source for the four odds-ratio claims is the Results paragraph that reads "In the mITT analysis, 2-h pain relief was achieved by 67% (39/58) with THC + CBD (OR [95%] 2.85 [1.22 to 6.65], p = 0.016), 69% (42/61) with THC-dominant (3.140 [1.35 to 7.30], p = 0.008)". A second Results sentence gives the THC + CBD 2-hour pain freedom odds ratio of 3.30 [1.24 to 8.80], p = 0.017, and the 2-hour most bothersome symptom (MBS) freedom odds ratio of 3.32 [1.45 to 7.64], p = 0.005. The Table 1 quotes are the birth-sex block (Female 76 (83%), Male 16 (17%), n = 92) and the MBS block (Photophobia 148 (63%), Phonophobia 38 (16%), Nausea 48 (21%), N = 234).

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Rows released: 0.

Four rows test the printed odds ratio, interval, and p-value with the table_ratio_and_subgroup check in log_ratio_ci_midpoint mode. Two rows test the denominators of Table 1 with supplement_conservation in denominator_conservation mode. The odds ratios, the geometric midpoints, and the interval-implied p-values are derived. The printed ratios, intervals, p-values, counts, and percentages are printed.

Row chk-1 (THC + CBD, 2-hour pain relief): printed OR 2.85, CI 1.22 to 6.65, p 0.016. Derived geometric midpoint 2.8483, derived interval-implied p 0.01548. Result: consistent within rounding.

Row chk-2 (THC, 2-hour pain relief): printed OR 3.140, CI 1.35 to 7.30, p 0.008. Derived midpoint 3.1393, derived p 0.00787. Result: consistent within rounding.

Row chk-3 (THC + CBD, 2-hour pain freedom): printed OR 3.30, CI 1.24 to 8.80, p 0.017. Derived midpoint 3.3033, derived p 0.01693. Result: consistent within rounding.

Row chk-4 (THC + CBD, 2-hour MBS freedom): printed OR 3.32, CI 1.45 to 7.64, p 0.005. Derived midpoint 3.3284, derived p 0.00465. Result: consistent within rounding. The derived midpoint is 0.0084 above the printed value, which is under the flag threshold of 0.01 (two half-units at two decimals).

Row chk-5 (Table 1 MBS denominator): printed N = 234 with subgroups 148, 38, and 48. The subgroups sum to 234 (148 + 38 + 48). Derived percentages are 63.25, 16.24, and 20.51, which reproduce the printed 63%, 16%, and 21%. Result: partition confirmed.

Row chk-6 (Table 1 birth-sex denominator): printed n = 92 with subgroups 76 and 16. The subgroups sum to 92. Derived percentages are 82.61 and 17.39, which reproduce the printed 83% and 17%. Result: partition confirmed.

Count-sum reconciliations that were computed but not sealed as checks: the ITT, mITT, and sensitivity attack totals reproduce as sums of printed arm counts (61 + 62 + 60 + 64 = 247; 58 + 61 + 57 + 58 = 234; 50 + 50 + 49 + 53 = 202). The Table 2 two-hour arm sizes (58, 57, 58, 61) sum to 234. The remaining Table 1 categorical blocks (race, primary language, last cannabis use, frequency of use, ethnicity) each sum to 92 and their printed percentages reproduce to the printed integer.

Discrepancies recorded but not counted (each under 0.2 percentage point, or within the kernel tolerance):

- 2-hour pain freedom, THC + CBD, printed 35% (20/58). Derived 34.48 percent. The printed integer bound is [34.5, 35.5), so the miss is 0.017 points.
- 2-hour pain freedom, THC + CBD, allodynia subgroup, printed 40% (15/38). Derived 39.47 percent. Miss 0.026 points.
- 24-hour sustained pain freedom, THC + CBD, printed 28% (14/49). Derived 28.57 percent. Miss 0.071 points.
- 24-hour sustained pain freedom odds ratio, printed 3.45. Derived midpoint 3.4598, a difference of 0.0098, below the 0.01 flag threshold.
- The text reads "68%%" for 2-hour MBS freedom in the allodynia subgroup. The count 26/38 gives 68.4 percent, so this is a typographical repeat of the percent sign.

## Counterfactual Mechanism & Sensitivity Analysis

The printed odds ratios come from a generalized linear mixed model with a random intercept per participant, because participants contributed several attacks. Crude two-by-two odds ratios from the printed mITT counts are lower: 2.357 for pain relief (THC + CBD versus placebo, 39/58 against 27/58), 2.865 for 2-hour pain freedom (20/58 against 9/58), and 2.891 for 2-hour MBS freedom (35/58 against 20/58). These crude values are derived. The difference from the printed model-based odds ratios is expected from the clustering and cannot be resolved from printed counts, so these crude values were not treated as a discrepancy.

Derived flag thresholds follow the kernel tolerance. For a percentage printed as an integer, a row flags only when the derived and printed values differ by more than 1.0 percentage point. For an odds ratio printed to two decimals, a row flags only when the derived midpoint and printed ratio differ by more than 0.01. For a p-value printed to three decimals, a row flags only when the derived and printed p differ by more than 0.001. Under these thresholds none of the six sealed rows flags, and none of the discrepancies listed above flags. The largest percentage difference is 0.517 points (35 against 34.48), and the largest ratio difference among the rows listed is 0.0098.

No counterfactual reanalysis was attempted beyond these crude contrasts, because the attack-level data behind the mixed model are not printed.

## Falsification Checks & Alternative Explanations

The first alternative is that the printed odds ratios are not reproducible from the printed counts. This is expected for a mixed model, and the check tested only whether each printed odds ratio, interval, and p-value agree with one another. All four rows agree within the stated tolerance, so the check does not show an internal inconsistency in the reported statistics.

The second alternative is that the p-values come from a different test than the Wald-type normal approximation used here. The derived p is the interval-implied p on the log scale. Because the paper reports model-based p-values, agreement within rounding is the only comparison available, and it was obtained in all four rows.

The third alternative is that denominators differ between analyses. The intention-to-treat population (247 attacks), the modified intention-to-treat population (234), and the sensitivity population (202) each reproduce as sums of printed arm counts, and the printed percentages in the text match the mITT counts.

The methods statement that the analysis used a generalized linear mixed model with a logit link for binary outcomes was recorded as the methods quote for each row.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that six substantive checks were verified against the printed statistics. It does not assess the trial design, the choice of primary outcome, the handling of blinding, or the adverse-event reporting. The Bang's blinding indices were not recomputed. The Table 2 highness means and standard deviations were not tested with a bounded-distribution check, so they are not part of the verdict.

No registry comparison was sealed. The registration NCT04360044 is cached but was not compared row by row with the published primary and secondary endpoints.

The supplementary files and Supporting Information tables were not analyzed, so the sensitivity analyses reported only in those files are outside the scope of this report. Attack-level data were not available, so the mixed model cannot be refitted. The report describes the printed values and the deterministic outputs of the checks listed above, and it makes no claim about the cause of any difference beyond those outputs.
