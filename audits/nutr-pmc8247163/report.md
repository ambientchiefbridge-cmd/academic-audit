# Audit Report: Race, APOE genotypes, and cognitive decline among middle-aged urban adults.

- Work ID: `nutr-pmc8247163`
- Track: `nutrition-epi`
- DOI: `10.1186/s13195-021-00855-y`
- PMCID: `PMC8247163`
- Journal: Alzheimer's research & therapy

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8247163 (SHA-256 `fc8251f7e35ce156e0b9372be468f8ae206762f1f70daa55f2cc48cb01d4ef5e`). The article reports mixed-effects linear regression models of APOE2 and APOE4 allelic dosage on cognitive test performance and annual change over time in the HANDLS cohort. Table 1 prints an analytic sample of N = 1770, with 794 White and 976 African American participants. The text states that 3720 participants had a complete baseline sample. The text also states that 576 participants were excluded for missing or non-credible cognitive test information, and that the analytic sample averaged k = 1.7 observations per participant.

Values in this report are labeled as printed (copied from the paper), derived (computed by this audit from printed values), or image-read (taken from a figure). No figure-based value was used in the verdict. Figure 1, the participant flow diagram, was not checked.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 2 footnote, printed): the significance key reads "* p < 0.05; ** p < 0.01, test for null hypothesis of γ = 0." This sentence was used as the methods reference for each check.

Claim 2 (Results text, printed): four coefficient-and-p-value pairs are stated in the text. The CVLT-List A pair reads "CVLT-List A: γ12 = − 0.363 ± 0.137, p = 0.008." The BTA pair in African American women reads "0.106 ± 0.035, p = 0.002, Model 2" and "0.114 ± 0.035, p = 0.001, Model 1." The APOE2 BTA pair in White women reads "0.160 ± 0.069, p = 0.020, Model 2." Each locator was produced by the verified quote tool and is stored in the proof file.

Claim 3 (Table 1, printed): APOE genotype percentages and APOE2 and APOE4 allelic dosage percentages for the overall sample, Whites (N = 794), and African Americans (N = 976). Used only in derived consistency checks described below.

Claim 4 (Results text, printed): "Upon adjustment for multiple testing and potential confounders," the CVLT-List A association is reported as passing correction, and the Methods set the interaction-term threshold at 0.10/11 = 0.009.

## Deterministic Forensic Verification

Four `nhst` checks recompute two-sided Wald z p-values from the printed coefficient and standard error, using a normal approximation. The z statistic is the printed γ divided by the printed SE, and the p-value is twice the upper normal tail. Each reproduces the printed p-value at three decimals.

| Row (text) | Printed γ | Printed SE | Derived z | Recomputed p (nominal) | Printed p | Verdict |
|---|---|---|---|---|---|---|
| CVLT-List A, APOE4, Whites | −0.363 | 0.137 | 2.650 | 0.00806 | 0.008 | REPRODUCED_CLEAN |
| BTA, APOE4, African American women, Model 2 | +0.106 | 0.035 | 3.029 | 0.00246 | 0.002 | REPRODUCED_CLEAN |
| BTA, APOE4, African American women, Model 1 | +0.114 | 0.035 | 3.257 | 0.00113 | 0.001 | REPRODUCED_CLEAN |
| BTA, APOE2, White women, Model 2 | +0.160 | 0.069 | 2.319 | 0.02040 | 0.020 | REPRODUCED_CLEAN |

The test is described by the Table 2 footnote only as a test of the null hypothesis that γ = 0. The paper does not name the test statistic or the degrees of freedom, so the two-sided normal approximation is an assumption of this audit. With N = 1770, the normal approximation is unlikely to change the third-decimal result, but the mixed-model degrees of freedom are not printed.

Derived consistency checks (not kernel checks). Table 1 genotype rows sum to 100.0 percent overall (51.1, 0.7, 14.9, 4.0, 25.4, 3.9), 100.1 percent for Whites, and 99.9 percent for African Americans. The printed APOE4 dosage rows agree exactly with genotype sums: dosage 0 equals 0.7 + 14.9 + 51.1 = 66.7, dosage 1 equals 4.0 + 25.4 = 29.4, and dosage 2 equals 3.9. The printed APOE2 dosage rows agree within rounding: dosage 1 is 14.9 + 4.0 = 18.9 against a printed 18.8, and dosage 0 is 51.1 + 25.4 + 3.9 = 80.4 against a printed 80.5. Weighted averages of the stratum values reproduce the overall sex (42.8 percent male), hypertension (46.1 percent), and age (48.496 years) rows to printed precision. The text statement that 15 percent of cognitive outcomes are missing is consistent with k = 1.7 observations on two visits, since (2 − 1.7) / 2 = 0.15.

Discrepancies not counted. (a) Table 2 reports the overall-sample APOE2 Exposure × TIME coefficient for normalized MMSE in Model 1 as "−0.394 ± 0.202*" with a single asterisk, which the footnote defines as p less than 0.05 for a test of γ = 0. The printed ratio gives z = 1.951 and two-sided p = 0.0511 (derived). Across the rounding bounds of γ and SE, the p-value lies between 0.0503 and 0.0520, so no rounding reading reaches p less than 0.05. (b) The sample arithmetic in the text does not close on its face: 3720 minus 1770 is 1950 exclusions, while the text attributes 576 to the cognitive-data exclusion. Other exclusion steps are described only in Figure 1, which was not checked. (c) Table 1 prints no counts for its categorical rows, so the denominators behind each percentage cannot be confirmed. The weighted-average checks above use the printed stratum sizes of 794 and 976 only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the CVLT-List A coefficient, a two-sided p of 0.008 at three decimals requires a p-value between 0.0075 and 0.0085 (derived). Across the rounding bounds of γ (−0.3625 to −0.3635) and SE (0.1365 to 0.1375), the derived p-value ranges from 0.00774 to 0.00838 (derived). The printed value lies inside that range, so the printed coefficient and SE are sufficient to reproduce the printed p.

For the asterisked interaction term, the counterfactual that would reproduce a p-value below 0.05 is a z statistic above 1.960 (derived), which would require a γ above 0.396 with SE 0.202 (1.96 times 0.202 equals 0.396, derived), or an SE below 0.2010 with γ of 0.394 (0.394 divided by 1.96, derived). Both lie outside the printed rounding bounds (γ between 0.3935 and 0.3945, SE between 0.2015 and 0.2025). The asterisk is therefore not reproduced under the stated footnote. No counterfactual is asserted as the cause.

Within the Bonferroni framework described in the Methods, the interaction threshold of 0.10/11 = 0.00909 (derived) and the main-effect threshold of 0.05/11 = 0.00455 (derived) are the relevant comparisons. The CVLT-List A p-value of 0.008 lies below the interaction threshold, and the BTA p-values of 0.002 and 0.001 lie below it as well.

## Falsification Checks & Alternative Explanations

Each of the four clean checks was run with the Table 2 footnote sentence as its methods reference. The reference states the null hypothesis but does not name the test statistic. For this reason the z reproduction is a consistency check on the printed numbers, not a confirmation of the model used.

Alternative explanations considered for the asterisk discrepancy: (a) the asterisk may mark a different test, such as a test of the interaction term or an unadjusted comparison, which the footnote does not describe; (b) the printed γ and SE may be rounded from different model fits, for example a model with different missing-data handling; (c) the asterisk may follow the bolded-value convention for multiple-testing survival, which the footnote does not tie to the single asterisk. None of these was tested beyond the printed values.

The Methods describe multiple imputation with five imputations, and the printed coefficients may pool estimates across imputations with a Rubin-rule variance. A pooled standard error would make the normal-approximation p-values in this audit approximate. This is not tested because the pooling method is not printed.

## Limitations & Scope of Verdict

The verdict covers four text-reported Wald-style p-values, each recomputed from one printed coefficient and SE under a two-sided normal approximation. It does not cover the mixed-model fits themselves, the Figure 1 participant flow, the remaining cognitive-outcome coefficients in Table 2, the race-stratified interaction tests, or the Supplementary Table S2. HANDLS participant-level data were not retrieved, so the denominators and imputation pooling cannot be checked. The asterisk discrepancy and the exclusion arithmetic are recorded as differences between printed values and their stated rules; no conclusion about their cause is drawn. Rounding bounds limit each recomputed value to the printed decimals.
