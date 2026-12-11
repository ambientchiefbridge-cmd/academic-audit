# Audit Report: HIV prevalence and behavioral and psychosocial factors among transgender women and cisgender men who have sex with men in 8 African countries

- Work ID: `psyc-pmc5675306`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1002422`
- PMCID: `PMC5675306`
- Journal: PLoS Medicine

## Target Work & Canonical Source Anchors

The target is a cross-sectional analysis of data from respondent-driven sampling studies of men who have sex with men (MSM) at 14 sites in eight sub-Saharan African countries. It compares 937 transgender women with 3,649 cisgender MSM on HIV status, stigma, mental health, sexual behavior and HIV testing. The only canonical source anchored for this audit is the JATS XML full text of PubMed Central record PMC5675306, cached by the desk and identified by the anchor below.

- `pmc_pmc5675306` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5675306&retmode=xml` (SHA-256: `f7d386479ab302f5087b8c7e1a39f585bff86848b85abde3ab03835332171a7e`)

The abstract reports 4,586 participants, and 937 plus 3,649 sums to that total (derived). The JATS metadata gives a publication year of 2017. The data are described as confidential, so the individual-level data were not available to the audit, and every check below uses only the printed tables and text.

## Audited Claims & Verbatim Quotes

Six printed comparisons were recomputed; three were scored as kernel checks and three are reported as observations. Quotes were extracted with `desk.py quote` from the cached full text.

1. Country-level HIV prevalence in Senegal, as printed in Table 5: "Senegal 39 (74/199) 28 (147/528) 1.53 (1.08. 2.16) 0.015". The table footnote states: "Percentages based on all available HIV test results, excluding missing values."
2. Sexual-behavior items in Table 4, where the footnote states: "Denominator is the entire dataset, including both those who reported insertive and those who reported receptive anal sex." The insertive row reads "180 (22.2) 1,184 (37.7)".
3. Lesotho, as printed in Table 5: "Lesotho 59 (42/71) 29 (130/455) 3.63 (2.17-6.17) <0.001".
4. Condom use at last sex with a regular partner, as printed in Table 4: "582 (70.1) 2,419 (75.2) 0.80 (0.67-0.96) 0.016".
5. The adjusted gender odds ratio in Table 6: "Gender (transgender women versus cis-MSM) 2.17 (1.65-2.87) <0.001".

The methods sentence in the abstract is "Data were merged, and mixed effects logistic regression models were used to estimate relationships between gender identity and HIV infection."

## Deterministic Forensic Verification

Three checks were scored through `desk.py seal`, and all three returned REPRODUCED_CLEAN. Three further comparisons are reported as observations. An earlier draft scored those three as defects; on review they were removed from the scored checks for the reasons given under Falsification Checks. All figures below are derived from the printed counts, with the printed percentage rounding bounds applied.

Observation 1 concerns Senegal. The printed count of 74 out of 199 gives 37.19% (derived), while the printed value is 39%. A denominator near 190 would reproduce 39%, and the interval of denominators consistent with the printed rounding is 188 to 192 (derived). The stated denominator of 199 is printed in the same cell, so the printed percentage does not reproduce from the printed cell.

Observations 2 and 3 concern the paired insertive and receptive rows, which the Table 4 footnote assigns to one denominator. For transgender women, the insertive value 180 (22.2%) is reproduced only by denominators 809 to 812, and the receptive value 331 (40.4%) is reproduced only by 819 or 820 (derived). These two sets do not overlap. Using 819, the insertive value recomputes to 21.98% (derived). For cisgender MSM, 1,184 (37.7%) is reproduced only by denominators 3,137 to 3,144, and 757 (24.3%) only by 3,109 to 3,121 (derived). These sets also do not overlap, and 3,115 gives 38.01% for the insertive row (derived). No integer denominator from 809 to 820 reproduces both transgender-woman values.

Checks chk-4, chk-5 and chk-6 returned REPRODUCED_CLEAN. Lesotho gives 42/71 = 59.15%, printed as 59, and 130/455 = 28.57%, printed as 29 (derived). The condom ratio 0.80 has a log-scale midpoint of 0.802 within its interval (derived), and its Wald p from the printed interval is 0.015, consistent with the printed 0.016. The gender ratio 2.17 has a midpoint of 2.174 within its interval 1.65 to 2.87 (derived).

Several printed values were not checked beyond these. Most rows in Tables 2 and 4 do not print a denominator, so their percentages cannot be recomputed. The printed odds ratios are adjusted for site within country, and the site inputs are not printed, so the adjusted ratios were compared only with their own printed intervals.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the canonical source through the kernel checks to the verdict and contains no values beyond its labels.

For the Senegal percentage, the sensitivity question is which denominator would reproduce 39%. The answer is about 190 (derived), which differs from the printed 199 by about 5%. The printed count is unchanged under that alternative, so the discrepancy sits in the percentage and not in the count.

For the paired Table 4 rows, the counterfactual is whether any single shared denominator reproduces both printed percentages in each group. None does across the range checked (derived), so no single denominator value can explain both printed rows. Dropping the footnote's shared-denominator assumption would allow each row its own denominator, which the footnote wording does not describe but which item-level nonresponse would produce.

The printed odds ratios are sensitive to the adjustment. Côte d'Ivoire's unadjusted odds ratio from Table 5 counts is 3.96 (derived), against the printed site-adjusted 2.96, and Togo's unadjusted value is 2.32 (derived), against the printed 1.21. Because the site inputs are not printed, these differences are recorded as expected for an adjusted estimate and were not counted as defects.

## Falsification Checks & Alternative Explanations

The required falsification fields were completed for each scored check, and each REPRODUCED_CLEAN check carries the methods quote from the abstract.

Alternative explanations were considered for the paired-row mismatch. One is a rounding or transcription error in one printed value. Two mismatches in two separate groups make a single transcription error less likely, and the shared denominator is stated in the footnote. A second is that the two items were computed on different respondent subsets despite the footnote. The paper does not describe such subsets, so that reading cannot be confirmed from the printed text. A third is that the printed percentages were computed from unrounded underlying counts. Because item-level nonresponse would give each row its own denominator, and the footnote does not state the respondent count, a benign explanation for the paired-row differences of about one percentage point cannot be excluded, so they are not scored as defects. For Senegal, the printed count, denominator and odds ratio agree with one another (74/125 against 147/381 gives 1.53, derived), and only the rounded percentage differs; this is consistent with a typographical error in one printed value and is likewise reported as an observation.

Several text-level inconsistencies were also recorded without being counted as computational defects. The Results text lists Togo among four countries with significantly higher prevalence, but Table 5 prints p = 0.630 for Togo and p = 0.025 for The Gambia, which the text omits. The text gives "p = 0.16" for the regular-partner condom item, while Table 4 prints 0.016. The text gives the gender odds ratio's upper limit as 2.97, while Table 6 and the abstract give 2.87. The text gives 47% depressive symptoms for cisgender MSM, while Table 2 prints 44.7%, and 1,624 of 3,649 is 44.5% (derived). The Table 6 depression p = 0.001 is not reproduced by its printed interval, whose Wald p is about 0.0001 (derived).

## Limitations & Scope of Verdict

This verdict was reviewed by a second reviewer, who reclassified the three percentage mismatches as unscored observations. The individual-level data are confidential and were not available, so the checks depend on the printed tables and text alone. The supplementary material was not in the cached source, and the site-level adjustments cannot be reproduced.

The checks and observations concern internal consistency of the printed percentages and denominators. They do not assess the choice of sampling, the merging of datasets with non-identical survey instruments (which the abstract names as a limitation), the mixed-effects specification, or the causal reading of the associations. Nothing here is a statement about the intent of the authors.

The verdict is REPRODUCED_CLEAN on the three scored checks. The three percentage mismatches, the text-level inconsistencies and the depression p-value are reported as uncounted discrepancies for the reader.
