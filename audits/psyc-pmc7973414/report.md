# Audit Report: The hidden burden of eating disorders: an extension of estimates from the Global Burden of Disease Study 2019.

- Work ID: `psyc-pmc7973414`
- Track: `psych-behavior`
- DOI: `10.1016/s2215-0366(21)00040-7`
- PMCID: `PMC7973414`
- Journal: The lancet. Psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc7973414` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7973414&retmode=xml` (SHA-256: `739076af1ffc9b820828bf169dbe3b05f2fad42592e3397f666f7538affd566e`)

The target is a 2021 research article that extends Global Burden of Disease (GBD) 2019 estimates to binge-eating disorder and other specified feeding or eating disorder (OSFED). The canonical source is the PMC JATS XML above. The body text was read in full. The body holds one table (`tbl1`, a network meta-regression of prevalence ratios with coefficients, ratios and proportions) and three figures. The figure images and the supplementary appendix were not retrieved, so figure-based values and appendix values were not checked. The table prints no p values, test statistics, standard errors or group means. Precheck found no recomputable test statistics, so the table was examined row by row before any check was written. The text reports 156 studies sourced, 54 included, 1000 Markov chain Monte Carlo samples, and 55.5 million prevalent cases with 6.6 million DALYs for eating disorders in 2019.

## Audited Claims & Verbatim Quotes

The table cells used as inputs are quoted as printed in the JATS XML, with middle-dot decimals:

- Anorexia nervosa intercept, ratio and interval: "2·12 (1·61 to 2·82)".
- Binge-eating disorder intercept, ratio and interval: "0·63 (0·47 to 0·82)".
- OSFED intercept, ratio and interval: "0·46 (0·30 to 0·68)".
- Text share of studies: "36 (67%) of the 54 studies informing the model coming from high-income countries".
- Methods statement on the ratio model: "This analysis produced pooled ratios between bulimia nervosa prevalence and the prevalence of anorexia nervosa, binge-eating disorder, and OSFED by age and sex."

The table footnote states that the coefficients (beta) are the negative log of the prevalence ratio between bulimia nervosa and the other disorders. Negative coefficients are printed with a hyphen-minus in the XML.

## Deterministic Forensic Verification

Four checks were written and sealed: three `log_ratio_ci_midpoint` checks on the intercept ratio rows and one `contingency` check on the 36 of 54 share. Rows run: three ratio rows and one percentage row. Rows passed: four of four, and all four are sealed. Each log-ratio check compares the printed ratio with the geometric midpoint of its printed interval. The computed geometric midpoints are 2.1308 (anorexia nervosa, printed 2.12), 0.6208 (binge-eating disorder, printed 0.63) and 0.4517 (OSFED, printed 0.46). The log-scale differences are -0.0051, +0.0147 and +0.0183. The implied asymmetry z values are 0.035, 0.104 and 0.088, against a kernel threshold of 0.35. The share check computes 36/54 = 66.67%, which rounds to the printed 67% at zero decimals.

Coefficient-to-ratio consistency was computed by hand, because no kernel converts a coefficient interval to a ratio interval. Using ratio = exp(-beta) from the table footnote, the nine printed values were tested for whether some point in the rounding box of the coefficient reproduces the printed ratio. Eight of nine are reachable. The exception is the OSFED lower bound: exp(-1.18) = 0.3073, and over the rounding range of the coefficient (1.175 to 1.185) the value lies between 0.3057 and 0.3088, which rounds to 0.31 in every case. The printed bound is 0.30. The other OSFED values are reachable (point 0.4538 needs a coefficient between 0.785 and 0.7875; the upper bound gives 0.6771, printed 0.68).

Proportions were checked with the formula in the text. In the paper's notation, P_BN = R_AN x R_BED x R_OSFED / [(R_AN + 1)(R_BED x R_OSFED) + (R_OSFED + R_BED) x R_AN], and each other proportion is P_BN divided by its ratio. From the printed point ratios, the computed values are P_BN 0.1911, P_AN 0.0901, P_BED 0.3033 and P_OSFED 0.4154, which sum to 1.0000. The printed values are 0.19, 0.09, 0.30 and 0.41. The OSFED plug-in value rounds to 0.42. Across the rounding box of the three ratio points, the OSFED value spans 0.4117 to 0.4192, and a grid search of that box found points at which all four printed proportions round correctly. The text says the proportions were computed from 1000 samples but does not state the summary statistic, so the plug-in value is not a deterministic test. The printed proportions sum to 0.99, and with half-unit rounding on each the sum can reach 1.01, so the sum is inside rounding.

Text against table: the coefficients quoted in the text (-0.56 with interval -0.97 to -0.14 for percentage female in the anorexia row; 0.03 with interval 0.03 to 0.04 for binge-eating disorder mid age; 0.02 with interval 0.01 to 0.03 for OSFED mid age) match the table cells as printed. They were not sealed as matched claims, because the table decimals use middle dots and cannot be bound to a number for that check type.

Sums in the text: 13.6 + 41.9 = 55.5 million; 17.3 + 24.6 = 41.9 million; 176.2 + 541.1 = 717.3 per 100,000; 2.9 + 3.7 = 6.6 million; 37.6 + 48.3 = 85.9 per 100,000; 9.8 + 38.5 = 48.3 per 100,000. All are exact. Three sums fall within rounding and are not findings. Binge-eating disorder (0.8) plus OSFED (3.0) is 3.8 million against a printed additional total of 3.7 million, and the parts can reach 3.70 (0.75 + 2.95). Females (4.7) plus males (2.0) is 6.7 million against a printed total of 6.6 million, and the ranges overlap at 6.60 to 6.65. Binge-eating disorder (223.4) plus OSFED (317.8) is 541.2 per 100,000 against 541.1, and the ranges overlap at 541.10 to 541.15.

Study counts: the sources listed (115 + 99 + 42 + 4 = 260) exceed the 156 studies stated as sourced. The methods say duplicates were removed after the sources were combined, which explains the gap. The three diagnosis groups (20 + 27 + 7 = 54) sum exactly to the included count, but that is a count-only sum and was not used as a substantive check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the OSFED lower bound, a printed ratio of 0.30 requires exp(-beta) of at least 0.295 and below 0.305, which means an upper coefficient bound between 1.1872 and 1.2207. The printed upper coefficient bound is 1.18. A printed upper coefficient of 1.19 would reproduce 0.30 (exp(-1.19) = 0.3042). The implied value of 0.3073 lies above the 0.305 edge of the printed value's rounding range. Rounding of the coefficient moves the implied value only between 0.3057 and 0.3088, all of which are above that edge. This is the only coefficient-to-ratio value among the nine that falls outside its rounding box.

The proportions are sensitive to the summary statistic. At the printed ratio points the OSFED proportion is 0.4154, and 0.41 is reached only at the lower part of the ratio rounding box. No single counterfactual value was derived, because the summary statistic is not stated.

## Falsification Checks & Alternative Explanations

The three log-ratio checks were tested against the kernel's asymmetry rule, which flags a ratio only when its rounding-adjusted intervals do not overlap and its asymmetry is at least 0.35 standard errors. None of the three flags. Each asymmetry z is well below 0.35, so none of the three is flagged.

The share check tests the denominator of 54 studies, which the limitations paragraph states as the number informing the model. The alternative denominator of 156 sourced studies would give 23% and is not the printed figure, so it does not explain the printed 67%.

For the OSFED lower bound, the alternatives the paper does not rule out are: the ratio interval and the coefficient interval were computed from different draw sets or with different quantile conventions; or the printed value is a transcription difference. Rounding cannot explain the gap. The paper does not state the quantile convention for the ratio interval, so the gap is not treated as a finding here. The canonical source is the JATS XML, and the printed journal table was not retrieved to compare against it.

For the proportions, the alternatives are a posterior mean, a posterior median, or a plug-in value from sample-level ratios. Each gives a different OSFED value, and the text names none of them, so the check is not sealed.

## Limitations & Scope of Verdict

The verdict covers four sealed checks on the one table and the one share sentence. It does not cover figures, the supplementary appendix (not retrieved), the underlying data (stated as available on request and not obtained), the MCMC model itself, disability weights, or the GBD comorbidity correction. The prevalence and DALY figures were checked only for arithmetic consistency and for consistency with an implied population of about 7.7 billion, which holds within rounding.

Unsealed discrepancies listed here: the OSFED lower ratio bound (0.30 printed against 0.31 implied by the coefficient bound); the OSFED proportion (0.41 printed, plug-in 0.4154, which rounds to 0.42); and the region counts in the text. The text gives 36 high-income, 7 from north Africa and the Middle East, and 5 from southeast Asia, east Asia and Oceania, which sum to 48 of 54. The paper prints no remaining count and does not say that the three groups are exhaustive, so the six studies are unaccounted for in the text. Text-to-table coefficient matches are listed above and were not sealed. High-income covariate coefficients appear only in the text (intervals all include zero); they are not printed in the table and were not checked against it.
