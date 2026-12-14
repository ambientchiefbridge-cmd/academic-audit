# Audit Report: Reproducibility of Water Diuresis: Implications for Establishing the Beverage Hydration Index of a Sugar-Free Caffeinated Electrolyte Beverage.

- Work ID: `nutr-pmc13666951`
- Track: `nutrition-epi`
- DOI: `10.3390/nu18193279`
- PMCID: `PMC13666951`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The target is a 2026 article in Nutrients by Bassett, Hack, Harp and Millard-Stafford, affiliated with the Georgia Institute of Technology and Georgia College & State University. The canonical source is the JATS XML record from NCBI PMC, `pmc_pmc13666951` (`jats_xml`), at `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13666951&retmode=xml`, with SHA-256 `cc2b4ae8cc8b310a7916cd62df423b2ef4dc91f0720d14a0cae5c9fe9352f19d`. The funding statement names Liquid-IV as the funder. The precheck metadata lists one academic editor and the dates received 2026-08-31, accepted 2026-10-01 and published 2026-10-06. No newer published version, linked preprint, supplement file or code repository was found.

The study is a crossover, within-subject design. The text reports 24 adults (14 men, 10 women) who drank one liter of water or a sugar-free caffeinated electrolyte beverage over 30 min, with urine collected for 240 min. A sub-group of 15 (10 men, 5 women) completed a second water trial about six months later. The article contains two tables and five figures. Table 1 gives physical characteristics for the sub-group of 15 (men, women and total) and for the total of 24. Table 2 gives 24 h dietary records for the sub-group of 15 across the two water trials and the caffeinated beverage trial.

## Audited Claims & Verbatim Quotes

The audited claims are the sex-specific subgroup values in Table 1 and the statement that they describe the same participants as the total column. The methods sentence that defines the sub-group reads: "A sub-group of 15 participants (10 men, 5 women), performed an additional water ingestion trial approximately 6 months apart." The methods sentence that introduces the table reads: "Table 1 indicates the mean (±SD) physical characteristics and habitual caffeine intake of participants who completed all trials." Each audited row was located with `desk.py quote` and is stored verbatim in the corresponding check's `source_locator`. The six rows audited are Age (24.5 ± 4.0 men, 22.4 ± 3.4 women, 23.8 ± 3.8 total), Height (cm) (181.9 ± 6.8, 163.9 ± 8.4, 175.9 ± 11.3), Body Mass (kg) (76.5 ± 8.4, 60.7 ± 8.3, 71.2 ± 11.2), % Body Fat (12.4 ± 5.2, 22.3 ± 5.7, 15.7 ± 7.1), Total Body Water (L) (47.6 ± 5.9, 33.1 ± 3.6, 42.8 ± 8.7) and CAF (mg/kg/day) (1.1 ± 1.3, 1.6 ± 0.7, 1.3 ± 1.2). The n = 24 column of Table 1 is not audited, because its sex-specific means are not printed.

Table 2 reports the mean dietary intakes for the sub-group of 15 without any subgroup split, so it contains no subgroup conservation that can be recomputed. Visual inspection of the rows of Table 1 and Table 2 found no whole-row duplication.

## Deterministic Forensic Verification

Six checks use the `table_ratio_and_subgroup` kernel in `subgroup_weighted_mean_conservation` mode. Each check passes the men row (n = 10) and the women row (n = 5) as subgroups, the total n of 15, the printed total mean and total SD, one decimal for means and SDs, and the sample-SD convention. The kernel verifies that the subgroup n values sum to the total, that the n-weighted mean of the subgroup means lies within the rounding band of the printed total mean, and that the printed total SD lies inside the feasible pooled-SD range from the ANOVA within-plus-between identity. All six checks returned REPRODUCED_CLEAN with no anomaly.

The results were as follows. Age: implied weighted mean 23.8 (printed 23.8); feasible pooled SD 3.766 to 3.886 (printed 3.8). Height: implied 175.9 (printed 175.9); feasible SD 11.202 to 11.339 (printed 11.3). Body mass: implied 71.233 (printed 71.2); feasible SD 11.088 to 11.226 (printed 11.2). % Body fat: implied 15.7 (printed 15.7); feasible SD 7.002 to 7.140 (printed 7.1). Total body water: implied 42.767 (printed 42.8); feasible SD 8.658 to 8.793 (printed 8.7). CAF: implied 1.267 (printed 1.3); feasible SD 1.076 to 1.191 (printed 1.2).

The implied means and SD ranges are derived values. The printed values are the means, SDs and n values in Table 1. Each implied mean is the n-weighted average of the two subgroup means, computed as (10 times the men mean plus 5 times the women mean) divided by 15. Because the subgroup sizes are exact integers, the weighted mean of subgroup means equals the mean of the individual values for any variable, so the check does not depend on how the caffeine variable was defined per kilogram.

Separate from the six sealed checks, I recomputed several printed statistics by hand for context. The urine-mass paired comparisons report a mean difference of 72 g with an SD of 295 g at 120 min and 30 g with an SD of 277 g at 240 min. Treating these as derived t statistics on 14 degrees of freedom gives t = 0.945 (p = 0.361) and t = 0.419 (p = 0.681), which match the printed p values of 0.36 and 0.68. The test statistics themselves are not printed, so these values were not sealed as nhst checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three stages used for each row: the printed subgroup rows and total row, the recomputation of the weighted mean and feasible pooled SD, and the verdict for each row. Since all six rows reproduce, no counterfactual value is required for the verdict.

The rounding threshold used by the kernel sets the sensitivity of each row. For one-decimal means, the half-unit is 0.05, so a row flags only when the implied and printed means differ by more than 0.10. The largest mean gap in the six rows is 0.033 (body mass, total body water and CAF), which is one third of the flag threshold. For one-decimal SDs, the printed SD plus or minus 0.05 is compared with the feasible pooled-SD range padded by the larger of 0.10 or 2 percent of the printed SD. The SD ranges shown above all overlap the printed rounding bands, so no SD row flags.

Thresholds stated in this paragraph are derived from the kernel tolerance and were not asserted from the paper. A total mean would need to differ from the implied weighted mean by more than 0.10 in order to flag, and a printed total SD would need to fall outside the feasible range by more than the padded tolerance in order to flag. Neither occurred.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the total column in Table 1 uses a different denominator. The printed total for the sub-group is labeled n = 15, and the subgroup labels sum to 15 (10 + 5). The table header also contains a separate total of n = 24. Only the n = 15 total was audited, so the alternative does not apply to the sealed checks.

The second alternative is that rounding of the printed subgroup values could account for the total. The kernel uses the full rounding band of each printed value. The implied mean for every row lies within the band of the printed total, and the SD ranges overlap the printed total bands, so rounding alone reproduces each total.

A third alternative is that the SD values follow a different variance convention. The sealed checks use the sample-SD convention, with n minus 1 in the denominator. Under that convention all six rows reproduce. I did not run a population-convention version of the checks, so this report does not state whether the printed SDs would also reproduce under that convention.

Several other printed values were discrepancies that I did not count. They are not sealed as checks, because no kernel check covers them, or because the printed denominator or significance decision does not support a finding. They are listed here so the reader can see them.

First, the Section 2.3 sentence "115 mg sodium [~44 mmol], and 882 mg [~18 mmol] potassium" does not match the molar masses. 115 mg of sodium at 22.990 mg per mmol is 5.00 mmol, and 882 mg of potassium at 39.098 mg per mmol is 22.56 mmol. The printed mmol values are therefore not consistent with the mg values under the stated conversion, and no kernel check covers unit conversions.

Second, the Section 2.1 sentence "with a mean caffeine intake of 136.6 ± 77.7 mg/day" does not state its denominator. Table 1 reports 1.1 mg/kg/day for the total of 24, with a mean body mass of 68.8 kg, and the product of those two printed means is about 76 mg/day. The two figures may describe different subsets, so this was not counted.

Third, the Section 4.1 interval "95% CI = ±145 g" matches 1.96 times the standard error of 73.8 g, which I computed as 286 divided by the square root of 15. A t-based interval with 14 degrees of freedom uses a critical value of 2.145 and gives ±158.4 g. Zero lies inside the interval under either choice, and no kernel check verifies interval width from SDs, so this was not counted.

Fourth, the 60-min BHI comparison against the water standard of 1.0 is printed as p = 0.008 for the water 2 trial. A one-sample t-test on the printed mean of 0.83, SD of 0.23 and n = 15 gives a two-tailed p of 0.0125. The water 1 comparison (0.75 ± 0.21) gives p = 0.0004, consistent with the printed p below 0.001. The significance decision is unchanged, so the p mismatch was not counted.

Fifth, the sex comparisons of CAF BHI are printed as p = 0.82 (water 1), p = 0.29 (water 2) and p = 0.47 (all 24). Student t-tests on the printed means and SDs give p = 0.836, p = 0.304 and p = 0.475. The differences are in the second decimal place, the test statistic is not printed, and the significance decisions are unchanged, so these were not counted.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed Table 1 subgroup rows, using the printed values and a deterministic rounding model. Six substantive checks reproduced, which meets the two-check minimum for REPRODUCED_CLEAN. The verdict does not evaluate the study design, the statistical model, the choice of tests, the reliability conclusions, or the BHI interpretation.

Several inferential results are not audited as nhst checks because the article does not print test statistics or degrees of freedom for them. These include the Friedman test, the mixed ANOVA, the ICC values and the Bonferroni-corrected post hoc comparisons. The ICC p-values in the Figure 2 caption were not recomputed, because the ICC form (one-way, two-way, or consistency) is not stated in the text. The derived paired-test values reproduce the printed p values but were not sealed.

No supplementary data, raw urine records, or individual-level data were available in the source record, so the individual-level claims in Section 4.1 could not be checked. Figure values were not read off the images and no figure-derived numbers appear in this report. Printed values are those in the text, the table cells and the captions. Derived values are the ones computed in this report from those printed values.
