# Audit Report: Past alcohol consumption and incident atrial fibrillation: The Atherosclerosis Risk in Communities (ARIC) Study.

- Work ID: `nutr-pmc5646789`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0185228`
- PMCID: `PMC5646789`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5646789` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5646789&retmode=xml` (SHA-256: `7e48b2d62dcc3566b3d3a9a2a2951728c6d662a43e9133482a4ae540178a709c`)

The target is a prospective cohort analysis from the Atherosclerosis Risk in Communities study, which recruited 15,792 adults aged 45 to 64 at baseline in 1987 to 1989. The paper excludes 324 participants with missing alcohol information, 214 without an ECG examination, and 32 with prevalent atrial fibrillation (AF), leaving 15,222 participants. Those counts are printed in the Results and Methods text. The three drinking-status groups are printed as 3,790 never drinkers, 8,546 current drinkers, and 2,886 former drinkers. The paper reports 1,631 incident AF cases over a median follow-up of 19.7 years. The source snapshot is the JATS XML retrieved by the orchestrator; no supplement files were present in the cache, and the precheck found no supplementary material.

Precheck found two printed tables (Table 1, baseline characteristics by drinking status, and Table 2, hazard ratios for AF among former drinkers), three figures that were not used for any value in this audit, and no clinical trial identifiers. No figure image was read, so no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The baseline group sizes are quoted from the Results section: "At baseline, 3,790 (25%) reported being never drinkers, 8,546 (56%) current drinkers, and 2,886 (19%) former drinkers." The text states the analyzed sample as "After exclusion of those with prevalent AF (n = 32), there were 15,222 participants included in our analysis." The exclusion counts are quoted from the Methods: "we first excluded individuals with missing alcohol information (n = 324), then those without an ECG examination (n = 214), and then those with prevalent AF (n = 32), for a total of 15,222 participants."

The race row of Table 1 is quoted as printed: "Race, n (%) White 2,009 (53) 7,240 (85) 1,943 (67) <0.001 Black 1,768 (47) 1,282 (15) 935 (32) Other 13 (0.3) 24 (0.3) 8 (0.3)". The Table 2 adjusted row for years abstinent is quoted as printed: "Number of Years Abstinent 0.89 * 0.81-0.99 0.033 0.80 * 0.72-0.89 <0.001".

The text claims that after adjustment "every decade abstinent from alcohol was associated with an approximate 20% lower rate of incident AF." The printed adjusted hazard ratio is 0.80, so the 20 percent figure is derived as 1 minus 0.80. The same paragraph's 13 percent and 4 percent figures are derived as 1.13 minus 1 and 1.04 minus 1 from the printed adjusted hazard ratios.

## Deterministic Forensic Verification

Three checks were run and sealed.

chk-1 (contingency) tests the 3 by 3 race table against the printed column totals, the printed percentages, and the printed race p value. The printed race counts sum to 3,790, 8,546, and 2,886 in the three columns, equal to the printed group sizes (derived sums; printed group sizes). Each printed percentage reproduces at its printed precision: White 53.0, 84.7, 67.3 rounds to 53, 85, 67; Black 46.6, 15.0, 32.4 rounds to 47, 15, 32; Other 0.34, 0.28, 0.28 rounds to 0.3 in each column. The chi-square statistic derived from the table is 1435.2 with 4 degrees of freedom, and the derived p value is about 1.6 times 10 to the minus 309, which is consistent with the printed p below 0.001. The kernel verdict is REPRODUCED_CLEAN.

chk-2 (supplement_conservation, denominator_conservation) sums the three printed drinking-status group sizes, 3,790 plus 8,546 plus 2,886, to 15,222 (derived). This equals the analyzed sample printed in the text, with zero declared exclusions in the check. The kernel verdict is REPRODUCED_CLEAN.

chk-3 (table_ratio_and_subgroup, log_ratio_ci_midpoint) tests the adjusted hazard ratio of 0.80 with its printed confidence interval of 0.72 to 0.89 and its printed p below 0.001. The log-scale midpoint of the interval gives a ratio of about 0.8 (derived), the point estimate lies inside the interval, and the implied Wald p value is far below 0.001 (derived). The kernel verdict is REPRODUCED_CLEAN. This check is supporting evidence; the two checks above carry the substantive count for the verdict.

Discrepancies that were not counted as findings. Four printed percentages in Table 1 do not reproduce from their printed counts over the group sizes. Diabetes among never drinkers is 619 of 3,790, or 16.33 percent, against a printed 17. Coronary artery disease among current drinkers is 380 of 8,546, or 4.45 percent, against a printed 5. Heart failure among current drinkers is 294 of 8,546, or 3.44 percent, against a printed 4. Graduate or professional education among current drinkers is 977 of 8,546, or 11.43 percent, against a printed 12. For each cell, the printed value is reproduced only by a denominator that is not printed and is not stated in the paper: 3,537 to 3,752 for diabetes, 6,909 to 8,444 for coronary artery disease, 6,533 to 8,400 for heart failure, and 7,816 to 8,496 for graduate education. These cells are not counted because no printed denominator reproduces them and the paper does not describe missing data for these rows, but the differences exceed the rounding bounds and are listed for the reader.

The education and smoking rows also do not sum to their group sizes. Education categories sum to 3,782, 8,534, and 2,881 across the three columns, and smoking categories sum to 3,784, 8,540, and 2,884. The table has no missing-data footnote. These gaps are small and are not counted.

Table 2 p values were compared with rounding bounds. Each printed hazard ratio and confidence interval endpoint was varied by half a unit in its last printed decimal, and the Wald p value was recomputed across those combinations. For the unadjusted years-abstinent row (0.89, 0.81 to 0.99), the printed p of 0.033 lies within the derived range of 0.012 to 0.040, although the point-estimate p is 0.023. For the adjusted years-consumed row (1.13, 1.03 to 1.25), the printed p of 0.011 lies within the derived range of 0.007 to 0.023. For the adjusted drinks-per-day row (1.04, 1.00 to 1.08), the printed p of 0.040 lies within the derived range of 0.010 to 0.119. For the text statement of former versus current drinkers (1.14, 1.00 to 1.30, printed p 0.049), the derived range is 0.036 to 0.067 and the point-estimate p is 0.050. The printed p values are therefore within rounding bounds, and at the printed values each significance statement matches the printed p value at alpha 0.05. No count was made from these rows.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the four uncounted percentages is the denominator that would reproduce each printed value. For example, the printed 17 percent for diabetes among never drinkers is reproduced only if the denominator lies between 3,537 and 3,752, while the printed group size is 3,790. The other three cells are listed in the Deterministic Forensic Verification section with their denominator ranges. Each range is derived from the printed count and the printed rounding unit of 0.5 percentage point.

For the race table, the reported percentages reproduce under the printed group sizes, so no alternative denominator is needed. For the hazard ratios, the sensitivity analysis is the rounding bound on each endpoint. Those bounds are stated above and show that the printed p values are compatible with the printed intervals.

No value in this report is read from a figure image. Values are one of three kinds: printed in the paper (the group sizes, the exclusion counts, the table cells, the hazard ratios and intervals, and the p values), derived from printed values by arithmetic performed in this audit (the percentages, column sums, chi-square statistic, Wald p values, rounding ranges, and percentage-point gaps), or derived from the kernel output (the verdict codes).

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the four uncounted percentages is an undisclosed denominator, such as missing covariate data for diabetes, coronary artery disease, heart failure, or education, that the paper does not describe. The denominator ranges above show that such a denominator would have to be substantially smaller than the group size for some rows and would be a change the paper does not report. A transcription error in a single printed cell is a second explanation, and the text does not discuss these rows. Neither explanation is established by the materials available, and no finding is asserted.

For the race table, which has three rows and three columns, only the uncorrected chi-square variant applies, since the Yates and Fisher variants are defined for two by two tables. The printed p below 0.001 is consistent with that variant. The race counts also sum to the printed group sizes, which argues against missing-data exclusion for race.

For the hazard ratios, an alternative explanation is that the printed p values come from a different variance estimator, such as robust or clustered standard errors. The paper does not state its variance method. The rounding-bound analysis shows that the printed p values are compatible with the printed intervals under the Wald approach, so the check does not require a different estimator to reproduce the printed values. The paper's variance method is therefore not tested beyond this.

The paper states that "a two-tailed p<0.05 was considered statistically significant." The tests above are two-tailed, consistent with that statement.

## Limitations & Scope of Verdict

The audit covers the printed numbers in the JATS XML: Table 1 counts and percentages, Table 2 hazard ratios and intervals, the participant flow counts, and the text values quoted above. It does not reproduce the Cox models, which cannot be recomputed from the printed numbers, and it does not check the continuous characteristics (mean age, mean body mass index, medians and interquartile ranges) because they lack the variance information needed for deterministic recomputation. The figures were not read, so the Kaplan-Meier curves and the forest plot in Figure 3 are outside the verdict.

The verdict is REPRODUCED_CLEAN. It rests on the two substantive checks chk-1 and chk-2, with chk-3 as supporting evidence. Four printed percentages and two column-sum gaps are listed as discrepancies and are not counted as findings. The verdict does not assert that those discrepancies are errors, and it does not characterize the authors' intent. It reports what the printed numbers do and do not reproduce under the denominators that the paper prints.
