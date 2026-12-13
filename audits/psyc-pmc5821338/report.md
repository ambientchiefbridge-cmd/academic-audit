# Audit Report: Burnout and self-reported suboptimal patient care amongst health care workers providing HIV care in Malawi.

- Work ID: `psyc-pmc5821338`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0192983`
- PMCID: `PMC5821338`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5821338` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5821338&retmode=xml` (SHA-256: `fe4b6869c23b612b15775976f32c9fb1866e2f3625386c895f67e98e47f5fd23`)

The target is a cross-sectional survey of health care workers who provide HIV care at 89 public health facilities in Malawi (August 2015 to January 2016), published in PLoS One in 2018. The Methods state that 539 eligible workers were approached and 535 consented; the Results state that 15 incomplete surveys were excluded, leaving 520 analysed. The paper has three tables and one figure, and the precheck reported one supplement file (the Maslach adaptation) which was not opened. The burnout measure is a Maslach Burnout Inventory with emotional exhaustion and depersonalization cut-offs, and the outcome is self-reported suboptimal patient care reported at a frequency of more than monthly up to a few times a month.

## Audited Claims & Verbatim Quotes

The Methods state the univariate analysis plan: "Chi-square test, two-sample t-test, and Fisher’s exact test were used to explore the associations between potential factors and sub-optimal patient care practiced monthly." The Results state that "The only variable found to be significantly associated with self-reported suboptimal patient care (p<0.05) was burnout." Table 3 prints the counts for the no-care and care groups (347 and 173 in total), the univariate p values, and the burnout comparison.

Table 3 prints burnout as "Burnout: MBI, mod-high EE or mod-high DP <0.0001 No 162 (81.4) 37 (18.6) Yes 185 (57.6) 136 (42.4)", which the Results restate as 42.4% versus 18.6%. Table 3 also prints the gender row "Male 139 (64.7) 76 (35.3)", the marital row "Married 205 (68.1) 96 (31.9)", the children row "Yes 129 (69) 58 (31)", the cadre row "Medical Officer/Clinical officer/Medical assistant 118 (62.1) 72 (37.9)", the clinical-care row "No 69 (69.7) 30 (30.3)", the facility row "District Hospital 99 (73.9) 35 (26.1)", the time-spent row "All of my time 172 (69.1) 77 (30.9)", the history row "Yes 14 (58.3) 10 (41.7)", the depression-screen row "No 327 (67.7) 156 (32.3)", and the alcohol row "No 330 (67.8) 157 (32.2)". Each of these is one of the eleven sealed checks.

The Results also state that "98.3% of participants responded to all items; 9 participants had 1 item missing, 1 participant had 2 items missing, and 1 participant had three items missing." This sentence is discussed under discrepancies. The Results also report an adjusted burnout estimate "EE+DP, odds ratio [OR] 3.22, [CI 2.11 to 4.90]; p<0.0001," which is examined below.

## Deterministic Forensic Verification

All values were read from the JATS table cells and recomputed in Python. No figure image was used, and every value below is printed in a table, printed in the text, or derived from printed counts.

1. Table 1 and Table 2 percentages. All 22 n (%) cells in Table 2 reproduce against N = 520. In Table 1, 20 of the 23 n (%) cells reproduce against N = 520. The other three reproduce against the denominators reduced by their printed missing counts: children under five "No 327 (64)" against 514, hours "More than 60 hours 184 (36)" against 517, and time spent ">75%" 205 (40) against 516.
2. Table 3 row percentages. The 64 printed row-percentage cells in the 32 two-group rows of Table 3 were recomputed from the row counts. Sixty-two reproduce. The two that do not are the "More than 60 hours" row, which prints 18 (64.1) and 66 (35.9); the printed percentages imply a first count of 118 out of 184 (discrepancy D1).
3. Pearson chi-square p values. Using an uncorrected Pearson statistic, the eleven sealed checks reproduce as follows (computed value, then printed value): burnout, two groups, 2.2 times 10 to the minus 8 (printed below .0001); gender 0.3981 versus .40; marital status 0.7201 versus .72; children under five 0.3740 versus .374; cadre 0.0894 versus .09; clinical care 0.4771 versus .48; facility type 0.0708 versus .07; time spent on clinical care 0.4152 versus .42; history of depression 0.3713 versus .37; depression screen 0.0669 versus .07; at-risk alcohol 0.0553 versus .06.
4. Burnout odds ratio from Table 3 counts. The crude odds ratio for burnout on suboptimal care is (136 x 162) / (185 x 37) = 3.219, with a Woolf 95% interval of 2.114 to 4.900. These values round to 3.22 (2.11 to 4.90), the same as the adjusted estimate printed in the Results (see uncertainty U1).
5. Age and global burnout score. The age comparison (33.5 (9.8) versus 34.34 (11.0), groups of 347 and 173) gives a pooled two-sample t of -0.884 and p = 0.3773, which rounds to the printed 0.38. The global score comparison (11.47 (6.86) versus 16.15 (7.27)) gives t = -7.18 and p of about 2.4 times 10 to the minus 12, consistent with the printed value below 0.0001.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counts reproduce the printed p values under the uncorrected Pearson statistic. Rounding intervals for printed p values with two decimals are half-open intervals of width 0.01; the closest computed value to a boundary is the at-risk alcohol p of 0.05525, which lies 0.00025 above the 0.055 boundary and therefore rounds to .06 as printed.

Sensitivity to the choice of test is limited for the sealed comparisons because the Methods name Fisher's exact test without stating when it was used. For the at-risk alcohol comparison, the Yates-corrected p is 0.0843 and the Fisher p is 0.0839; for the depression-screen comparison, the Yates p is 0.0991 and the Fisher p is 0.0974. Neither correction changes the non-significant decision at 0.05. The burnout comparison is significant under all three schemes.

For the age comparison, the printed means and SDs were perturbed within their rounding half-widths (0.05 on each mean and SD, a deliberately wide box for the 34.34 mean) and the pooled-t p ranged from 0.321 to 0.439, which contains the printed 0.38. The global-score p is below 0.0001 across the same bounds.

The hours row sensitivity is informative. If the printed first count of 18 is used, the Pearson p is effectively zero, which contradicts the printed p of 0.67. Replacing 18 with 118 gives Pearson p = 0.6659, which rounds to the printed 0.67, and 118 of 184 gives the printed 64.1%. This supports reading 18 as a truncated 118 rather than as an independent value.

## Falsification Checks & Alternative Explanations

Alternative schemes were compared for every sealed comparison. The Pearson statistic without correction reproduces the printed values for ten of the eleven checks; the exception is the suicidal-ideation row, discussed below. The Results comparison "42.4% vs. 18.6%" reproduces as 136 of 321 and 37 of 199.

Discrepancies seen but not counted:

- D1. Table 3, "More than 60 hours" row: printed 18 (64.1) and 66 (35.9). The row totals 18 + 66 = 84, but Table 1 reports 184 workers working more than 60 hours (and 184 = 118 + 66). The printed percentages and printed p = 0.67 both match 118, so this is a single-digit truncation of the printed count. This is a printed-truncation pattern and is not counted.
- D2. Table 3, "Suicidal Ideation" row: printed p = 0.11. The Pearson p for the 2 by 2 table (337 and 162 for no suicidal ideation; 10 and 10 for yes) is 0.1024, which rounds to 0.10. The Yates value is 0.164 and Fisher's exact value is 0.144, so no scheme gives 0.11. The significance decision (not significant at 0.05) is unchanged, so this p mismatch is not counted.
- D3. Results, "For the MBI, 98.3% of participants responded to all items; 9 participants had 1 item missing, 1 participant had 2 items missing, and 1 participant had three items missing." The enumerated counts sum to 11 incomplete respondents, which gives 509 of 520 complete (97.9%), not 98.3%. The printed 98.3% corresponds to 9 incomplete respondents. This is a text-only statistic whose enumeration is internally inconsistent. It is not counted here, and it is flagged under uncertainties (U2).

Uncertainties for the reviewer:

- U1. The adjusted burnout estimate in the Results (OR 3.22, CI 2.11 to 4.90) reproduces the crude 2 by 2 estimate from Table 3 (3.219; 2.114 to 4.900) at every printed decimal. The Methods describe a multivariable logistic model with five covariates, so an identical adjusted and crude estimate is unexpected, but the individual-level data are not available to test the adjustment. It is recorded here and not counted as a check.
- U2. D3 above: the 98.3% statement may be an arithmetic inconsistency in the text. It is not counted as a finding in this bundle.
- Labels. Table 3's caption refers to "more than once a month," while the Yes group (173) equals the Table 2 row "a few times a month or less" (173). The Methods define the outcome as more than monthly up to a few times a month, so the labels are consistent with the Methods and are noted only.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1, Table 2 and Table 3 counts and the univariate p values and percentages recomputed from them. It does not cover the multivariable logistic model, the odds ratios for emotional exhaustion, depersonalization or the global score per unit, or the Table 3 median comparisons, because no individual-level data are printed and the rounded summaries do not determine those estimates. The Methods do not say which of the three named tests was used for each Table 3 row, so each chi-square result is an inference from the printed value. The convenience sample, the self-report measures and the cross-sectional design are outside the audit's scope. The supplement was not opened. REPRODUCED_CLEAN rests on eleven sealed chi-square checks; the uncertainties above are recorded for the reviewer and are not counted as findings.
