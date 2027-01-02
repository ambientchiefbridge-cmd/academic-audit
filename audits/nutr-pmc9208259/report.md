# Audit Report: Low-dose methylprednisolone treatment in critically ill patients with severe community-acquired pneumonia.

- Work ID: `nutr-pmc9208259`
- Track: `nutrition-epi`
- DOI: `10.1007/s00134-022-06684-3`
- PMCID: `PMC9208259`
- Journal: Intensive care medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9208259` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9208259&retmode=xml` (SHA-256: `9c2c8fa8eaabac5eee60a3500fe667e7da2f15a65b483d18634fa893d5d56fde`)

The target is a double-blind, randomized, placebo-controlled trial run at 42 Veterans Affairs medical centers (January 2012 to August 2016). Adults with severe community-acquired or health-care-associated pneumonia admitted to intensive or intermediate care were randomized 1:1 to a 20-day methylprednisolone course or placebo. The final randomization count was 586; two participants were excluded because their consent was improper, leaving 584 analysed (297 methylprednisolone, 287 placebo). The primary outcome was 60-day all-cause mortality. The article was received 2021-12-14, accepted 2022-03-16 and published 2022-05-13, as recorded in the source metadata.

The audit used the two printed tables in the JATS XML: Table 1 (baseline characteristics) and Table 2 (primary and secondary outcomes), with their footnotes. The key-message box was read but contains no separate statistics. The supplementary tables (S1 to S12), the figures (survival curves and the subgroup forest plot) and the statistical analysis plan were not retrieved, so nothing in this report was read from a figure image. No individual-level data were available.

## Audited Claims & Verbatim Quotes

The primary claim is the 60-day mortality comparison. The Methods state: "Sixty-day all-cause mortality was compared by Chi-square test." Table 2 prints the counts as "47/286 (16)" for methylprednisolone and "50/277 (18)" for placebo, with an unadjusted odds ratio of 0.89 (0.58, 1.38) and p = 0.61. The Results text repeats these values as "16% vs. 18%" with p = 0.61.

The baseline claims checked against Table 1 are the text statements that the mean age was 68.8 years, 96% were male, 83% were White, 34% met health-care-associated pneumonia criteria, 15% had bacteremia, 11% had ARDS and 13% had vasopressor-dependent shock. Each was recomputed from the printed counts. The Results text also reports 193 (33%) participants on mechanical ventilation at randomization, 382 (65%) and 513 (88%) starting treatment within 48 h and 72 h, and 167 (56.2%) and 162 (56.4%) participants with serious adverse events. All of these reproduce from the printed counts or means at the printed precision.

The six sealed blocks are the smoking status, ACE27 comorbidity score, PSI class, ethnicity, and initial antibiotic blocks of Table 1, plus the primary-outcome table row of Table 2. Each block's printed counts were transcribed into the check and the verbatim quote is in the proof file.

## Deterministic Forensic Verification

Six `contingency` checks were sealed. Every check is a partition: the printed counts in each block add to the printed group denominators. The primary-outcome check also tests the chi-square p-value. Rows run: 44 printed percentage cells across the six checks. Rows passed: 44. Checks sealed: 6, all REPRODUCED_CLEAN. A script recomputed every count-and-percentage pair in Tables 1 and 2 (131 pairs) and each pair reproduces at half-up rounding to whole numbers, which is the printed precision in both tables.

The primary-outcome Pearson chi-square, computed without continuity correction from the 2x2 table [[47, 50], [239, 227]], gives chi-square = 0.258 and p = 0.6115, which rounds to the printed 0.61. The non-event counts 239 and 227 are derived as 286 minus 47 and 277 minus 50; they are not printed. The paper names the chi-square test, so only this uncorrected form was tested. The Yates-corrected p (0.69) and the Fisher exact p (0.66) were computed for reference and were not used as the comparison. The likelihood-ratio p equals the Pearson p at this precision.

Unadjusted odds ratios and confidence intervals were recomputed by hand from the printed counts with the Wald log-scale method. The primary outcome gives OR 0.8928 (95% CI 0.5763 to 1.3831), which matches the printed 0.89 (0.58, 1.38). Hospital mortality gives 1.1954 (0.7040 to 2.0298) against the printed 1.2 (0.7, 2.03). The re-hospitalization outcome gives 1.2394 (0.8733 to 1.7590) against 1.24 (0.87, 1.76). The 180-day mortality gives 0.8623 (0.5780 to 1.2865) against 0.86 (0.58, 1.29). The 1-year mortality gives 0.8781 (0.6054 to 1.2737) against 0.88 (0.61, 1.27). The vasopressor-dependent shock outcome gives 1.0750 (0.4815 to 2.4003) and the ARDS outcome gives 1.1422 (0.4433 to 2.9430). The three cardiovascular outcomes give 0.8479 (0.3667 to 1.9607), 1.0322 (0.5193 to 2.0518) and 1.0196 (0.5972 to 1.7409). All of these match the printed values at their printed precision. Absolute risk differences were recomputed the same way: the primary outcome gives -1.6 percentage points (footnote: -2%), the 1-year outcome -2.8 (footnote: -3%) and the re-hospitalization outcome 5.4 (footnote: 5%).

Text values were compared with the tables. The weighted mean of the two printed age means, 69 (n = 297) and 68.6 (n = 287), is 68.80, which matches the text value of 68.8. The overall male proportion, 562 of 583, is 96.4%, and the White proportion, 472 of 568, is 83.1%. The overall multilobar proportion, 404 of 582, is 69.4%. These match the text values.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each sealed block is a partition: a one-unit change to any printed count would break its column total, and a change to a printed denominator would break the column sums and the percentages. The closest printed percentage to a rounding boundary is 10 of 286, which is 3.497% and prints as 3; it sits 0.0035 below the 3.5 boundary and still reproduces. The next closest are 34 of 271 (12.546%, printed 13) and 232 of 278 (83.453%, printed 83), each within 0.05 of a boundary. The check therefore allows no slack beyond the printed rounding.

The primary p-value has a rounding window of 0.605 to 0.615 at two decimals. The uncorrected Pearson value, 0.6115, lies inside that window. The Yates value of 0.69 would not, but it is not the named test.

No value was reconstructed or adjusted to make a check pass. No figure value was read.

## Falsification Checks & Alternative Explanations

Several discrepancies were found in the text and tables. Each is unsealed for the concrete reason given below.

The race block of Table 1 does not partition the group denominators. The methylprednisolone counts 245, 36 and 15 sum to 296 against the printed denominator of 287, and the placebo counts 227, 48 and 10 sum to 285 against 281. The paper does not state that race categories are mutually exclusive, so the excess is not treated as a finding. The individual race percentages do reproduce from their counts and the printed denominators.

The baseline vasopressor-dependent shock row of Table 1 (44 of 296 methylprednisolone; 32 of 285 placebo) and the Table 2 denominators for new shock (274 and 271) cannot both describe the same people if they refer to one time point: 274 plus 44 is 318, above the 297 randomized. The Table 1 label reads "at or prior to study entry" and the Table 2 label reads "at randomization". The labels state different definitions, so this is reported as unresolved, not as a finding. The ARDS rows do reconcile under the same test (265 against 271 and 241 against 246 possible).

The text gives 25 participants (12 vs. 13) who developed new shock or ARDS; read in the order the paper uses elsewhere, that is 12 in the methylprednisolone group and 13 in placebo. The Table 2 shock and ARDS counts are 13 and 10 in methylprednisolone and 12 and 8 in placebo. Anyone with new shock belongs in a combined shock-or-ARDS count, so 12 in the methylprednisolone group would be below the 13 shock cases in Table 2. The text sentence prints "25 (12 vs. 13)" without naming the arm order or the observation period, and no kernel check tests a lower bound, so the comparison is unsealed.

The influenza positivity row of Table 1 prints 14 of 144 (10%) and 11 of 131 (8%) for participants "who were tested for influenza", while the row above prints 182 and 173 tested. Both percentages reproduce from the printed denominators of 144 and 131, but the label implies 182 and 173. No footnote explains the difference.

The one-year mortality row (79 of 260; 84 of 253) and the time-to-death row (79 of 297; 84 of 287) print the same death counts over different denominators. Both percentages reproduce. The paper does not state why the denominators differ.

The duration of mechanical ventilation in the ventilated stratum is printed with a hazard ratio of 1.44 (95% CI 1.04 to 1.99) and Bonferroni-adjusted p = 0.21. The Wald p-value implied by the printed confidence interval on the log scale is 0.028 unadjusted, which becomes 0.33 after a factor of 12. The Methods name the log-rank test for this outcome, whose unadjusted p cannot be recovered from the printed values. Because the p value is adjusted, it was not tested with a p-value kernel, and the result is unresolved.

The stated sample size of 1406 for 85% power to detect 21% versus 28% mortality does not reproduce under the standard two-proportion formula, which gives 1353 without continuity correction and 1381 with the Fleiss continuity correction. The sample size method is not stated, so the comparison is not deterministic and is unsealed.

The ventilated-stratum denominators in footnote e (92 and 89 of 97 and 96 at entry) and footnote m (91 and 94), the MODS-free day denominators (288 and 275), and the re-hospitalization and cardiovascular denominators are smaller than the arm sizes without a stated reason. No printed total conflicts with them, so there is no failing check to seal.

Adjusted odds ratios and their p-values (footnote c) come from mixed-effects models that cannot be refit from printed counts. The Kaplan-Meier estimates, restricted mean survival time and hazard ratios cannot be recomputed from the printed summaries.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and covers 6 sealed contingency checks on printed counts in Tables 1 and 2. It says that the printed counts, denominators, percentages and one chi-square p-value reproduce. It does not assess the trial design, the choice of analysis, the comparisons of subgroups, or the safety data, which were not printed as checkable counts.

The supplementary tables, the figures and the statistical analysis plan were not retrieved. The subgroup analyses, the per-protocol analyses, the cause-of-death tables and the serious adverse event tables are in the supplement and were not checked. The verdict rests on printed values only, and none of the unresolved items above changes a sealed check.
