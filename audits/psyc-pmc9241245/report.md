# Audit Report: Development and validation of a trans-ancestry polygenic risk score for type 2 diabetes in diverse populations.

- Work ID: `psyc-pmc9241245`
- Track: `psych-behavior`
- DOI: `10.1186/s13073-022-01074-2`
- PMCID: `PMC9241245`
- Journal: Genome medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9241245` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9241245&retmode=xml` (SHA-256: `92337773561bb47990340b332e758e132bf6fd36dfba564c2d857b1254463cb1`)

The target is a 2022 Genome Medicine paper that builds a trans-ancestry type 2 diabetes polygenic risk score with PRS-CSx and evaluates it in eMERGE European, African and Hispanic/Latino samples, four UAB Black cohorts, and three Taiwan Biobank batches. The audit used the JATS full text in the cached source. Four tables carry the performance statistics: Table 2 (eMERGE), Table 3 (four Black cohorts), Table 4 (Taiwan Biobank), and Table 1 (sample sizes). Each performance row prints a liability R-squared, a covariate-adjusted AUC, an odds ratio per standard deviation with a 95% CI, a top 2% odds ratio with a CI and a p-value, sensitivity, specificity, prevalence-adjusted PPV and NPV. The printed sample sizes in Table 1 match the cohort counts given in the Results text (REGARDS 1659 cases and 5086 controls, GenHAT 2776 and 2722, HyperGEN 402 and 1494, WPC 300 and 355).

The printed table values were used exactly as typeset. Sampled rounding bounds were computed for each derived quantity.

## Audited Claims & Verbatim Quotes

Four claims were audited. Each is an odds ratio with a confidence interval, and in three of the four a printed p-value.

1. Hispanic/Latino top 2% contrast, Results: "with an OR of 6.87 (95% CI: 3.11-15.15; P value = 1.81E-06) when contrasting the top 2% of the PRS with the remaining 98% of the distribution."
2. European per-SD odds ratio, Results: "OR/SD of 1.96 (95% confidence interval [CI] 1.91-2.02)".
3. Warfarin cohort top 2%, Table 3: "Warfarin 1.5% 0.57 1.37 (1.13, 1.65) 2.70 (0.80, 9.09) 1.09E-01 0.01 0.98 0.07 0.87".
4. Taiwan Biobank Batch 3 top 2%, Table 4: "Batch 3 15.3% 0.70 2.16 (1.96, 2.38) 4.35 (2.89, 6.53) 1.43E-12 0.06 0.98 0.36 0.87".

The methods section (Sec2) states that the authors calculated "the proportion of variation in the T2D case-control status explained by the PRS on the liability scale". That sentence is used as the methods quote for each check.

## Deterministic Forensic Verification

Four odds ratios were tested with the table_ratio_and_subgroup mode log_ratio_ci_midpoint. Each test computes the log-scale midpoint of the printed CI and compares it with the printed ratio, flags any CI that excludes the ratio under rounding, and computes an implied Wald p-value from the printed CI. Where the paper prints a p-value, the implied value is compared with it.

chk_hispanic_top2_ci_p: the printed ratio of 6.87 and CI 3.11 to 15.15 give a log-scale midpoint of 6.864 (derived) and an implied Wald p of 1.833e-06 (derived). Sampled rounding bounds over 4,000 draws, each printed ratio and endpoint shifted by up to 0.005, give p between 1.78e-06 and 1.89e-06. The printed 1.81E-06 lies inside that range. Verdict: REPRODUCED_CLEAN.

chk_eur_per_sd_midpoint: the printed ratio 1.96 and CI 1.91 to 2.02 give a log-scale midpoint of 1.964 (derived), 0.004 from the printed ratio, inside the 0.005 rounding half-step. No asymmetry flag was raised. Verdict: REPRODUCED_CLEAN.

chk_warfarin_top2_ci_decision: the printed ratio 2.70 with CI 0.80 to 9.09 gives a midpoint of 2.697 (derived) and an implied Wald p of 0.1091 (derived), with sampled rounding range 0.108 to 0.111. The printed 1.09E-01 agrees. The CI includes 1 and the printed p exceeds 0.05, so the reported decision is consistent. Verdict: REPRODUCED_CLEAN.

chk_twb_batch3_top2_ci_p: the printed ratio 4.35 with CI 2.89 to 6.53 gives a midpoint of 4.344 (derived) and an implied Wald p of 1.551e-12 (derived), with sampled rounding range 1.32e-12 to 1.81e-12. The printed 1.43E-12 lies inside. Verdict: REPRODUCED_CLEAN.

The other top 2% rows were run as well and also reproduce within sampled rounding: European 4.21 (3.66 to 4.84) with printed P 1.82E-89, African 1.98 (1.43 to 2.74) with printed P 4.34E-05, REGARDS 3.04 (2.15 to 4.31) with P 3.87E-10, GenHAT 2.70 (1.74 to 4.18) with P 8.44E-06, HyperGEN 3.37 (1.69 to 6.69) with P 5.37E-04, TWB Batch 1 4.62 (3.56 to 5.99) with P 7.47E-31, and TWB Batch 2 4.60 (3.88 to 5.45) with P 1.80E-69. The tool floors implied p-values at 1e-15, so for the three smallest printed p-values (1.82E-89, 1.80E-69 and 7.47E-31) the implied value is reported from the sampled bounds rather than from the tool.

Table 2 prevalence-adjusted values were examined for the European row. With a printed sensitivity of 0.05, specificity of 0.99 and prevalence of 0.10, the point PPV is 0.357 (derived). Because sensitivity and specificity are printed to two decimals, the derived PPV bounds are 0.25 to 0.55, which contain the printed 0.26. The NPV point value is 0.904 (derived), within bounds 0.903 to 0.905, which contain the printed 0.90. Neither is counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The top 2% odds ratio is a contrast between the top 2% of the PRS distribution and the remaining 98%. The diagram shows the path used by the checks: printed ratio and CI, a log-scale midpoint check, and a comparison of the implied Wald p-value with the printed p-value. Because each odds ratio is recovered from its printed CI, the rounding of the CI endpoints to two decimals sets the precision of the implied p-values. For the smallest printed p-values, the implied p-value moves by a factor of several across the rounding range, which is why sampled bounds rather than point values are reported.

The European PPV illustrates how rounding of sensitivity and specificity limits what can be recomputed. A printed sensitivity of 0.05 can represent any value from 0.045 to 0.055, so the PPV can be anywhere from 0.25 to 0.55 under the printed prevalence of 0.10. The printed 0.26 falls inside this range, but only near its lower end, so it is reproduced only by sensitivity and specificity values at the low end of their rounding intervals. No adjustment is claimed.

## Falsification Checks & Alternative Explanations

Alternative explanation 1 is that the printed p-values reflect a different test than the Wald test from the CI. The paper's odds ratios for the top 2% contrast are recovered from their CIs by the Wald approximation, and the printed p-values fall inside the bounds of that approximation for every row tested. The Wald test was therefore not contradicted.

Alternative explanation 2 is that the printed ORs are not on the same scale as the CIs. For all four rows the printed ratio lies inside the CI and the log-scale midpoint matches it within rounding, so this was not contradicted.

Alternative explanation 3 is a CI-versus-p decision reversal. None was found. The Warfarin CI includes 1 and its printed p is 0.109, which is consistent.

Discrepancy not counted: the Discussion states that the top 2% of the PRS identifies individuals with "a roughly 2.5-4.5-fold of increase in T2D risk" across European, African, Hispanic/Latino and East Asian ancestry. The printed top 2% ratios in Tables 2 to 4 range from 1.98 (African eMERGE) to 6.87 (Hispanic/Latino), and the Taiwan Biobank batches are 4.35 to 4.62. The word "roughly" makes this a summary statement, so it is reported here and not counted as a finding.

Discrepancy not counted: the European PPV of 0.26 is not the point value from the printed sensitivity, specificity and prevalence (0.357), but it lies within the two-decimal rounding bounds (0.25 to 0.55). The adjustment method is not described in the methods, so it is not counted.

Not recomputed: the liability R-squared values, the covariate-adjusted AUCs, the sensitivity and specificity values in isolation, and the regression-based ancestry adjustment. Those require the individual-level data or the adjustment coefficients, which are not printed.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four verified checks. Each check covers one printed odds ratio, its confidence interval, and where printed, its p-value. The audit did not recompute the liability R-squared values, the AUCs, the ancestry adjustment, or the full set of PPV and NPV values, because the individual-level data and adjustment parameters are not printed. The verdict therefore describes the internal consistency of the odds ratios, CIs and p-values as typeset in the tables and the Results text, and does not describe the predictive validity of the score.

The rounding bounds are sampled rather than analytic. The implied p-values come from a Wald approximation on the log scale, which is the approximation the printed CIs imply. The tool floors implied p-values at 1e-15, so the three smallest printed p-values (1.82E-89, 1.80E-69 and 7.47E-31) were checked against the sampled bounds rather than the tool output.

One discrepancy between the Discussion's "roughly 2.5-4.5-fold" summary and the printed ratios was observed. It is reported and not counted. No intent is inferred from any of the observations, and the verdict describes only the printed numbers and what they reproduce.
