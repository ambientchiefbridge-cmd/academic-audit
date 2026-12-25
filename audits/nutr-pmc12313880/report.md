# Audit Report: Health risks and genetic architecture of objectively measured multidimensional sleep health.

- Work ID: `nutr-pmc12313880`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-025-62338-0`
- PMCID: `PMC12313880`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a Nature Communications article (2025) on an accelerometer-derived Unfavorable Sleep Profile (USP) in the UK Biobank. The canonical source is the publisher JATS XML for PMC12313880, anchored as `pmc_pmc12313880`. The analysed sample is 85,233 participants with valid accelerometer data (48,174 female and 37,059 male). The article reports a phenome-wide association study over 526 outcomes with mean follow-up of 7.9 years, upstream factor and genetic analyses, and an external check in MESA. The Results text, Table 1 (participant characteristics), Table 2 (population attributable fractions) and the Methods paragraphs were checked. Figures were not used as a source of numbers except where the text prints them. Supplementary Data files were not retrieved, so every value below is either a printed value in the article or a value derived from printed values.

## Audited Claims & Verbatim Quotes

Four groups of printed claims were checked.

First, the share of participants classified with the unfavorable profile. The text states that "18.9% of the participants exhibited USP", and the profile counts are printed as n = 69,225 (favorable) and n = 16,008 (unfavorable) out of the 85,233 participants. This claim is sealed as a discrepancy.

Second, the female share. The text states "with 56.5% being female", and Table 1 prints the female count as 48,174 out of 85,233. This claim is sealed as a passing check.

Third, two Cox hazard ratios with 95% confidence intervals printed in the text: all-cause mortality (HR 1.32, 95% CI 1.22-1.42) and CVD mortality (HR 1.55, 95% CI 1.32-1.83), together with sleep apnea (HR 1.70, 95% CI 1.45-1.99). Each is sealed as a passing check on the log scale.

Fourth, the remaining numbers in Table 1, Table 2 and the surrounding text, which were recomputed by hand and are reported below without separate sealed checks.

## Deterministic Forensic Verification

Five checks were sealed. One is a discrepancy: the 18.9% share against the printed counts, which fails the contingency kernel with a computed value of 18.78%. Four pass: the female share (56.5%) and three log-scale hazard-ratio intervals (all-cause mortality, CVD mortality and sleep apnea). The discrepancy is a percentage check whose count and denominator are both printed. The two profile counts sum exactly to 85,233, so the denominator is the full classified sample.

Rows recomputed by hand, not sealed. The categorical blocks of Table 1 (Overall, Female and Male columns) were recomputed row by row. Each column's counts sum to its printed N (85,233; 48,174; 37,059), and every printed percentage reproduces within the half-unit rounding of its printed precision. Table 2 has 22 rows. For each row the printed attributable-case value equals incidence per 100,000 times the printed PAF, within the rounding of both printed values. Table 2 prints PAFs of 5.66% for all-cause mortality and 9.25% for CVD mortality. The text gives only the range of 2.3% to 12.3% across the 76 associated diseases. The PAF formula inputs are not printed, so the PAF itself was not recomputed.

Hazard ratios with P values. For coronary atherosclerosis (HR 1.20, CI 1.09-1.32), type 2 diabetes (HR 1.31, CI 1.19-1.43), lower-limb fracture (HR 1.37, CI 1.17-1.59), injury (HR 1.45, CI 1.22-1.71) and incident obesity (HR 1.10, CI 1.02-1.19), the printed P values lie inside the range implied by the printed HR and CI under the two-sided Wald test that the figure legend states, once the rounding of each printed value is taken into account. The kernel for log-scale ratios tests the midpoint and the decision, not the size of P, so these rows are not sealed.

Count-only sums. The domain counts of the 76 significant associations (17, 11, 9, 7, 7, 5, 4, 3, 3, 3, 4, 1, 1, 1) sum to 76. This is a count-only sum and is not substantive. The 0.05/526 Bonferroni threshold reproduces as 9.51e-5. The statement that 76 of 526 outcomes (14%) were associated checks as 76/526 = 14.4%, printed to integer percent.

Rows not sealed, with reasons. The MESA result prints 470 participants (21.8%) classified as USP. The analysed MESA total is not printed, so 21.8% cannot be recomputed. The covariate-source percentages 90.53%, 7.94% and 1.53% sum to 100.00%, but their denominator is not printed. The genetic P values (TTC1 1.47e-6 and the second rare-variant association at 3.19e-6) have no printed sample size per variant set and no kernel mode. The text gives 81 significant PheWAS associations in one paragraph and 76 elsewhere. The 47-phenotype overlap that it also prints depends on a supplementary table that was not retrieved, so the two counts are not reconciled here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed discrepancy, 16,008 divided by 85,233 is 18.78%, which prints as 18.8%. The printed text value of 18.9% would require a count between 16,067 and 16,151 at the same denominator, so the count and the percentage do not agree. The profile counts close exactly to 85,233 (16,008 plus 69,225), so a count of about 16,108 (18.90%) would break that total by 100 and is not the reproducing value. The printed percentage is the figure that differs. Reproducing it would require 18.8% in the text, and that is the value the counts give.

The denominator sensitivity was run as well. A percentage of 18.9% would need a denominator between roughly 84,460 and 84,920 for count 16,008. The paper states that missing covariates were handled by multiple imputation (quoted in the checks), so no participants are dropped from the classification, and the printed profile counts cover all 85,233. Under that reading the reproducing value is 18.8%.

A one-digit change in the count was considered and rejected on the printed totals, since any count near 16,108 breaks the 85,233 sum. Changing the percentage from 18.8% to 18.9% is the smaller correction that reconciles the printed values.

The impact on the headline is limited. The 18.9% share is used only as descriptive prevalence, and the printed hazard ratios and association counts do not depend on it. The mortality and sleep apnea hazard ratios reproduce on the log scale, which indicates that the Cox outputs are internally consistent for the outcomes checked.

## Falsification Checks & Alternative Explanations

Table footnotes. The Table 1 footnote says only that values are medians with interquartile ranges or n (%), and the Results text quoted for this audit describes no reclassification of participants or change to the profile counts. The contingency check therefore uses the printed counts without adjustment.

Missing data. The article states that the highest proportion of missing covariates does not exceed 1% and that multiple imputation was used. Imputation keeps the classified sample at 85,233, so the denominator is not reduced. A complete-case denominator would be needed to explain 18.9%, and the paper does not report one.

Benign alternative denominators. A denominator from roughly 84,460 to 84,920 would reproduce 18.9%. The paper's own profile counts, which sum to 85,233, rule that out for the classified sample.

Benign alternative counts. A count of 16,067 to 16,151 would reproduce 18.9% at 85,233. Such a count would break the printed profile sum, so it is not consistent with the printed n = 69,225.

Test choice. The Cox hazard ratios use a two-sided Wald test, as stated in the figure legend and Methods, and the log-scale midpoint check uses that same reading. The sealed hazard-ratio checks do not depend on which P value is printed.

## Limitations & Scope of Verdict

The verdict covers the printed Results text, Table 1 and Table 2. Supplementary Data and the figure values were not retrieved, so no phenome-wide per-outcome value, PAF input or MESA count was recomputed. Passing hazard-ratio checks test internal consistency of the printed ratio and interval only; they do not test the model or the cohort. P values were compared with the printed HR and CI by hand because the kernel does not test P magnitude for ratios.

The sealed discrepancy is a single percentage printed differently in the Results text from the profile counts printed in the Results. Its effect on the reported findings is descriptive, and the article's associations do not depend on it. The reported prevalence should be read as 18.8% on the printed counts until the authors confirm the count or the percentage.
