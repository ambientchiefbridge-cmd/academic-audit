# Audit Report: Developmental 'awakening' of primary motor cortex to the sensory consequences of movement.

- Work ID: `ml-pmc6320070`
- Track: `ml-compbio`
- DOI: `10.7554/elife.41841`
- PMCID: `PMC6320070`
- Journal: eLife

## Target Work & Canonical Source Anchors

The target is a 2018 eLife research article (DOI 10.7554/elife.41841) reporting extracellular recordings from the forelimb representation of primary motor cortex (M1) in unanesthetized rat pups aged P8 to P12. It also reports recordings from the external cuneate nucleus (ECN) at P9 and P12, and a before-and-after comparison of bicuculline and saline injections at P12. The canonical source is the JATS XML record `pmc_pmc6320070` (SHA-256 966c925ddbd2fcf4eac144e75a65f658d68c351e2add4447aa5531d921b91906). The XML holds two tables and fifteen figures. Table 1 lists animals, weight, neuron counts, neuronal classification (unresponsive, responsive, wake-only, twitch-only and both) and mean movement counts. Table 2 lists medians with 25th and 75th percentiles.

Table 1 prints 160, 112, 123, 197 and 165 M1 neurons at P8, P9, P10, P11 and P12, which sum to 757. It prints 16 and 20 ECN neurons at P9 and P12, and 107 and 99 neurons for the saline and bicuculline groups, with six pups in each group. The Results text gives the same pup and neuron counts for every one of these groups. The Methods give 49 pups for the M1 recordings and 15.4 neurons per pup on average. The raw data deposited at Dryad and the MATLAB code on GitHub were not downloaded, so every check below uses only the printed text and tables.

## Audited Claims & Verbatim Quotes

Table 1 saline rows, as flattened from the source: "Saline Pre 12 6 31.1 ± 1.27 107 73 38 30 2 6" and "Saline Post 69 34 25 3 6". The text gives the saline group size as "injection of saline (n = 6 pups, 107 neurons".

Table 1 M1 rows, as flattened from the source: "M1 8 10 19.0 ± 0.40 160 84 76 0 64 12", followed by the rows for P9 to P12. Each row lists the unresponsive count, the responsive count, then the wake-only, twitch-only and both counts.

Statistical claims audited: "F (1,10) = 0.12, p=0.74", "F (1,10) = 4.0, p=0.07", "F (4,44) = 11.4, p<0.0001", "F (4,44) = 1.1, p=0.37", "χ4 2 = 5.3, p = 0.26" (text: "There was no age-related difference in the percentage of neurons classified as unresponsive"), and "H (4,321) = 85.4, p<0.001".

Percentage claims audited: "At P11, of the responsive M1 neurons, 73% were twitch-responsive; by P12, that percentage had decreased to just 24%", and "restored twitch responsiveness to 71%". ECN claims audited: "11 of 16 neurons" at P9 and "15 of 20 neurons" at P12.

## Deterministic Forensic Verification

Seven kernel checks were sealed. Four recompute printed F statistics to their printed p values, and all four reproduce. Two are count-sum checks on saline rows of Table 1, and both fail. One is a contingency check of the printed chi-square claim against the Table 1 counts, and it fails.

The four F-test checks are chk-1 (F(1,10) = 0.12, p = 0.74), chk-2 (F(1,10) = 4.0, p = 0.07), chk-3 (F(4,44) = 11.4, p < 0.0001) and chk-4 (F(4,44) = 1.1, p = 0.37). Recomputed two-sided p values are 0.738 (rounds to 0.74), 0.073 (rounds to 0.07), below 0.0001, and 0.369 (rounds to 0.37). The precheck flag on chk-2 was a false drift caused by comparing at three decimals; at the printed two decimals it is consistent.

The two count-sum checks are chk-5 and chk-6. chk-5 is the saline pre row: the unresponsive count 73 and the responsive count 38 sum to 111, while the row prints 107 neurons. chk-6 is the saline post row: 69 and 34 sum to 103, while the saline group is given as 107 neurons in the text and in the pre row. The post row prints no neuron total of its own. The responsive sub-columns close in both rows (30 + 2 + 6 = 38 and 25 + 3 + 6 = 34).

chk-7 tests the printed chi-square claim (chi-square 5.3, df 4, printed p = 0.26) against the five-age table of unresponsive and responsive counts (5 x 2, 757 neurons). The Pearson chi-square from those counts is 3.46, df 4, p = 0.484. The likelihood-ratio statistic is 3.46, also p = 0.484. A permutation test with fixed margins (20,000 shuffles) gives p = 0.485. The printed statistic of 5.3 is internally consistent with its printed p (df 4 gives p = 0.258), but it does not correspond to the Table 1 counts.

Hand-run count checks: for each of the eleven rows of Table 1 with printed counts, I checked that the unresponsive and responsive counts sum to the neuron count, and that the responsive count equals the sum of its wake-only, twitch-only and both sub-counts. That is 22 sums in all. Twenty close exactly. The two that fail are chk-5 and chk-6. The bicuculline pre row (56 + 43 = 99) and post row (34 + 65 = 99) close on the same 99 neurons.

Hand-run percentage checks, none sealed: 61 / 84 = 72.6% (printed 73%, where 61 = twitch-only 18 plus both 43 and 84 is the P11 responsive total); 15 / 63 = 23.8% (printed 24%, where 15 = twitch-only 3 plus both 12 and 63 is the P12 responsive total); 46 / 65 = 70.8% (printed 71%, where 46 = twitch-only 7 plus both 39 and 65 is the bicuculline post responsive total). The ECN counts reproduce on the category the text names: twitch-only 11 of 16 at P9, and both 15 of 20 at P12. The numerators of these percentages are sums of two printed cells, and the kernel binds single cells, so these three percentages are recorded as hand-computed passes and not sealed.

Statistics not sealed: see the falsification section for the t-test, z-test and Kruskal-Wallis values and the reasons they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-5 the saline pre row needs 4 fewer neurons among its unresponsive cells to close at 107. Replacing the unresponsive cell 73 by 69 does close it (69 + 38 = 107), but that change alters two digits (7 to 6 and 3 to 9). Changing one digit of the responsive cell (38 to 34) also closes the total, but then the responsive cell no longer equals its sub-columns (30 + 2 + 6 = 38). No single-digit change closes the row consistently.

For chk-6 the saline post row needs 4 more neurons to reach 107. Replacing the unresponsive cell 69 by 73 closes it (73 + 34 = 107), again through two digits (6 to 7 and 9 to 3). A one-digit change of the responsive cell (34 to 38) closes the total but breaks its sub-column sum (25 + 3 + 6 = 34).

For chk-7 the printed p of 0.26 would need a statistic near 5.3 with df 4, and the Table 1 counts give 3.46. Neither the Pearson nor the likelihood-ratio test, nor the permutation test, reaches 0.26 from these counts. The printed p is not recomputable from the counts as printed.

Sensitivity bounds for the printed statistics that were not sealed. For t(34) = 1.8 with printed p = 0.09: over the rounding interval of t, 1.75 to 1.85, the two-sided p runs from 0.073 to 0.089. The printed 0.09 needs p from 0.085 to 0.095, which is reached for t from 1.75 to about 1.77. For z = 1.8 with printed p = 0.08: over z from 1.75 to 1.85, the p runs from 0.064 to 0.080. The printed 0.08 needs p from 0.075 to 0.085, which is reached for z from 1.75 to about 1.78. Both printed values are therefore inside the rounding of their statistics.

## Falsification Checks & Alternative Explanations

chk-5 and chk-6 were rerun under the alternative that a neuron was excluded by the stability rule in the Methods ("Neurons were only included in the final analysis if their signal remained stable throughout the recording session"). That rule applies to the whole recording session, which includes both the pre and post periods, so it cannot separate the two rows. The Methods describe a single session that begins with the 30 min Pre baseline and ends with the Post period. The rows therefore share one neuron set, and the text states the saline group as 107 neurons. No footnote in Table 1 states a missing-data rule or an exclusion for these groups. The table footnote describes only the animal, weight, classification and movement columns.

chk-7 was rerun under Pearson, likelihood-ratio and permutation forms. The Yates correction is restricted to 2 x 2 tables and does not apply here, and scipy's fisher_exact accepts only 2 x 2 tables, so the exact form was approximated by permutation. Every form gives p of about 0.48. The text does not name the test or its unit. If the unit were pups rather than neurons, the counts per pup are not printed, so that alternative cannot be recomputed. The check is therefore sealed as a failure under the form-based rule, with that limitation recorded.

Statistics not sealed, and the reason for each:

- t(34) = 1.8, p = 0.09 (ECN twitch-responsive neurons, P9 against P12). The printed p is consistent with the rounding of t, as shown in the sensitivity section. The test unit is per-neuron fit values, which are not printed, so the test cannot be recomputed from the counts.
- Z_65 = 1.8, p = 0.08 (bicuculline, change in adjusted r-squared for wake movements). The printed p is consistent with rounding of z. The subscript 65 is not a degree-of-freedom statement that the kernel can bind, and the test name is not stated.
- H(4,321) = 85.4 and H(4,321) = 119.6, both p < 0.001. The printed p values are consistent: a chi-square with 4 degrees of freedom gives p below 10 to the minus 17 for 85.4 and below 10 to the minus 24 for 119.6. The second subscript, 321, does not match the 324 responsive M1 neurons that Table 1 prints (the sum of the responsive column), and its meaning is not stated. The Figure 3 supplement prints H(4,238) for twitch-responsive and H(4,169) for wake-responsive neurons, where Table 1 gives 243 and 172 neurons. The gaps are 3, 5 and 3, so no single rule (n or n minus 5) links the subscripts to the table. It depends on per-neuron values that are not printed, so it is not sealed.
- F(1,10) = 0.12 and 4.0 for twitch and wake counts between the bicuculline and saline groups. The p values are sealed as chk-1 and chk-2, which recompute them from the printed statistics. The text does not state the factor or the unit of the F test. Table 1 gives means and standard deviations for the Pre and Post periods (twitches 177 ± 43 and 186 ± 29 for saline, 112 ± 19 and 131 ± 37 for bicuculline, six pups each). A between-group comparison of those means would not be consistent with F = 0.12, so the comparison being tested is not identified from the paper. The statistic cannot be reproduced from the printed summaries.
- "At P8-10, all responsive neurons were twitch-responsive" (Discussion, and the Results paragraph on receptive fields). Table 1 prints 10 wake-only responsive neurons at P10 (out of 50 responsive), so this sentence does not agree with the printed counts. It is a qualitative "all" claim, with no kernel check that tests it, so it is not sealed. It is recorded here as a text-table disagreement.
- "Whereas ECN neurons at P9 were predominantly responsive to twitches (11 of 16 neurons)". The 11 is the twitch-only count. The M1 percentages in the text count all twitch responses (twitch-only plus both), which for P9 ECN would be 15 of 16. The two usages differ in definition, so the values are not compared directly and the sentence is not sealed.
- Table 2 medians with 25th and 75th percentiles for fit parameters and percentage responding. These are medians of per-animal or per-neuron values, and no count or denominator is printed that would allow a recomputation.

Alternative explanations considered for the counts: a footnote or exclusion that would explain a shortfall (none found in Table 1, its footnote, or the Methods); a subgroup denominator (none printed); a rounding explanation (not applicable: the counts are integers).

## Limitations & Scope of Verdict

This verdict covers the printed text and the two tables of the cached JATS record. It does not cover the figures, which were not read numerically, the Dryad raw data, or the GitHub analysis code, which were not downloaded. The verdict therefore cannot say whether the underlying recordings or per-neuron fits are correct; it says only that three printed count or test values do not reproduce from the printed summaries.

Two of the seven sealed checks are count sums in one table, and they are small (4 neurons in each saline row). Neither changes any comparison in the text that is stated in terms of per-neuron fit values. The chi-square check (chk-7) is the only sealed failure that involves a test statistic. Its conclusion, that there is no age difference in the unresponsive fraction, is the same under the printed p and the recomputed p, so the decision is unchanged.

Checks sealed: 7 (4 pass, 3 fail). Rows run by the script after the final change: see the verification output. Items not sealed are listed in the falsification section with the reason for each.
