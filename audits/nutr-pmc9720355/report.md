# Audit Report: Smokeless tobacco use and dental care utilization, using a National dataset

- Work ID: `nutr-pmc9720355`
- Track: `nutrition-epi`
- DOI: `10.1016/j.abrep.2022.100472`
- PMCID: `PMC9720355`
- Journal: Addictive Behaviors Reports

## Target Work & Canonical Source Anchors

- `pmc_pmc9720355` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9720355&retmode=xml` (SHA-256: `c67a97496176168dfb98c2283a2f12e81d0614dcdb76e6c8b118abe22879b2ea`)

The target is a short cross-sectional study using the 2020 Behavioral Risk Factor Surveillance System (BRFSS), with 94,821 participants. The exposure is current use of chewing tobacco, snuff, or snus, and the outcome is a dental visit within the previous year. The analysis reports a Rao-Scott chi-square comparison (Table 1) and an unadjusted and adjusted logistic regression of no dental visit on smokeless tobacco use (Table 2). The record is open access. The BRFSS microdata were not part of the cached canonical record, so the audit relies on the printed tables and text only.

## Audited Claims & Verbatim Quotes

- Table 2, current smoking row: "Smoking Current 1.98 1.77, 1.44 <0.0001".
- Table 1, race row for non-Hispanic white: "Non-Hispanic white 59,944 64.1 49,632 70.1 20,312 29.9".
- Table 1, smokeless tobacco row: "Yes 2929 2.6 1487 51.0 63,640 49.0 No 91,892 97.4 1422 65.5 28,252 34.5".
- Results, adjusted association: "The adjusted odds ratio was 1.42 (95 %CI: 1.17, 1.69; p = 0.0002)."
- Table 1 caption: "Bivariate description of dental visit within the year with variables of interest, 2020 BRFSS (n = 94,821)."
- Methods, analysis: "Data frequencies, bivariate analyses with Rao Scott Chi square, and logistic regression analyses were conducted."

## Deterministic Forensic Verification

Three checks returned defects and one returned clean. The first applies the log-ratio midpoint mode of the table-ratio kernel to the printed current-smoking odds ratio. The printed interval runs from 1.77 down to 1.44, so its lower bound exceeds its upper bound, and the point estimate of 1.98 lies outside it. The kernel returned RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY with the anomalies inverted_ci_bounds and point_outside_ci.

The second and third checks apply the contingency kernel to the printed rows of Table 1. For non-Hispanic white adults, the printed total is 59,944, but the printed dental-visit and no-visit counts (49,632 and 20,312) sum to 69,944. The kernel returned a row total mismatch. For the smokeless-tobacco "Yes" row, the printed total is 2,929, but the printed cells (1,487 and 63,640) sum to 65,127. The "No" row shows the same pattern, with cells summing to 29,674 against a printed total of 91,892. Both returned CONTINGENCY_MARGIN_IMPOSSIBILITY.

The fourth check applies the same log-ratio kernel to the adjusted odds ratio of 1.42 (1.17 to 1.69, p = 0.0002). It passed. Outside the kernel, the audit computed the geometric midpoint of the interval as 1.406, and the Wald p-value implied by the interval as 0.00019. The kernel's asymmetry statistic is 0.10 against a threshold of 0.35, so the difference is not flagged by the kernel, but the printed 1.42 sits about 0.014 above the interval's log-scale midpoint.

Several further discrepancies were found by hand and are not counted as kernel checks. The printed Table 1 race percentages (64.1, 11.1, 21.4, and 13.4) sum to 110.0, which is impossible for an exhaustive partition. The Results text gives 54.1 percent for non-Hispanic white participants and 51.2 percent for women, while Table 1 prints 64.1 and 52.1 percent. The age counts sum to 93,157 and the income counts sum to 79,588, both short of 94,821 with no missing-data category printed. The region counts sum to 94,831, ten above the stated total. For the Hispanic row in Table 2, the printed odds ratio of 1.17 with interval 1.02 to 1.34 implies a Wald p-value of about 0.017 to 0.033, while the printed p-value is 0.0027. Finally, the unadjusted odds ratio of 1.81 does not match the weighted crude odds ratio implied by the printed weighted percentages (49.0 and 34.5 percent), which is between about 1.817 and 1.832 after rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the current-smoking row, the printed bounds have a geometric mean of sqrt(1.77 x 1.44) = 1.596, which is not the printed point estimate of 1.98. The upper bound that would make 1.98 the log-scale midpoint is computed as 1.98 squared divided by 1.77, or 2.21. The printed former-smoking row has an upper bound of 1.44, which matches the value printed in the current-smoking row. The audit does not determine which value was intended, and the counterfactual is stated only to show the size of the arithmetic gap.

For the race row, the printed total of 59,944 would become 69,944 if the printed counts are correct. That value makes the four race rows sum to 94,821, which matches the stated sample. Under this reading the printed race row total is off by exactly 10,000, and the text figure of 54.1 percent for non-Hispanic white participants would make the printed weighted percentages sum to 100.0. These are observations about internal consistency and do not establish which printed value is correct.

For the smokeless row, the printed values reconcile only if 63,640 is the "No" row dental-visit count and 1,442 is the "Yes" row no-visit count. The printed 1,422 differs from 1,442 by 20. Under that reconciliation every printed column total is matched. The reconciliation is an inference from arithmetic and is not confirmed by the source data.

The rounding sensitivity of the odds-ratio checks is small. Each printed value is rounded to two decimals, so a 0.005 half-step applies to each bound. The current-smoking inversion of 0.33 units far exceeds any rounding allowance.

## Falsification Checks & Alternative Explanations

Alternative explanation one is that the interval for current smoking was transcribed from a different row. This is consistent with the printed 1.44 matching the former-smoking upper bound, but the audit cannot test it, because the source microdata were not available.

Alternative explanation two is that the odds ratio of 1.98 is correct and the interval is wrong, or the reverse. The kernel's test does not distinguish these, since it finds the printed set internally impossible. Either value could be the error.

Alternative explanation three is that the race and smokeless row defects are layout or extraction artifacts of the source file. The extraction preserves the cell order shown, and the printed values reconcile under the alternative reading described above, so a typesetting origin is plausible. The audit does not treat that as established.

Alternative explanation four is that the missing-data totals in Table 1 are explained by weighting or by excluded respondents. For the counts, the paper does not disclose any missing-data category. Both checks therefore record that no missing-data footnote is printed for Table 1. The table caption is supplied as the missing-data quote field because the table contains no separate footnote.

Alternative explanation five is that the adjusted odds ratio of 1.42 was computed from a different estimator, such as a design-based estimate that does not produce a symmetric log-scale interval. The kernel's asymmetry test did not flag the printed value, and the paper's Methods describe Rao-Scott chi-square tests and logistic regression, with no alternative estimator named.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on three deterministic checks, and it is provisional. It is limited to the internal arithmetic of the printed tables. The BRFSS microdata, the weighting scheme, and the regression model specification were not available, so none of the printed estimates were recomputed from raw data. The Table 2 layout also makes it unclear whether the single set of odds ratios printed for most variables is unadjusted or adjusted, and the audit applied the checks to each printed row as it appears.

The findings concern only the printed values and make no claim about intent, data quality at the source, or the substantive conclusion of the paper. The paper's conclusion that smokeless tobacco use is associated with a lower probability of a recent dental visit is not tested beyond the printed adjusted estimate. The fourth check and the hand-computed items are reported for transparency and are not counted toward the verdict.
