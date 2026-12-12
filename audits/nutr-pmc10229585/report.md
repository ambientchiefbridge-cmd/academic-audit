# Audit Report: Newborn metabolomic signatures of maternal per- and polyfluoroalkyl substance exposure and reduced length of gestation.

- Work ID: `nutr-pmc10229585`
- Track: `nutrition-epi`
- DOI: `10.1038/s41467-023-38710-3`
- PMCID: `PMC10229585`
- Journal: Nature Communications (2023)

## Target Work & Canonical Source Anchors

The audited paper analyzes 267 pregnant African American people and their newborns from the Atlanta African American Maternal-Child Cohort, with delivery between 2016 and 2020. It relates prenatal serum per- and polyfluoroalkyl substance (PFAS) concentrations to gestational age at birth and labor course, and reports newborn dried-blood-spot metabolomic associations. The canonical source is the PMC JATS XML anchor `pmc_pmc10229585` listed above. All quotes and table values below come from the cached full text of that anchor. The metabolome-wide association results and the supplementary tables (S3 to S10) were not in the cached source and were not audited.

Printed cohort values (Table 1): 267 participants, with 113 early births (31 preterm and 82 early term, as printed) and 154 full-term births in the table. The Results text describes 118 healthy full-term births as the reference group. The sums of the printed Table 1 categories to 267 are derived values.

## Audited Claims & Verbatim Quotes

Claim 1 (Results, odds ratio for early term birth per log2-unit PFOA). The text reads: "the odds of ETB were 1.59 (95% CI: 1.15, 2.21) compared to healthy full-term birth." The printed values are OR 1.59, 95% CI 1.15 to 2.21.

Claim 2 (Results, PFOA quartiles). The text reads: "The odds ratio (OR) of ETB was also significantly increased among those in the 2nd quartile (OR = 2.85; 95% CI 1.16, 7.02) and 4th quartile (OR = 4.59; 95% CI 1.78, 11.89) of PFOA concentration versus the referent." The printed values are OR 2.85 (1.16 to 7.02) and OR 4.59 (1.78 to 11.89).

Claim 3 (Table 1, parity). The table reads: "Parity 1.1 ± 1.2 Nulliparous 112 (42) Primiparous 72 (27) Multiparous 83 (31)".

Claim 4 (Results, labor and delivery). The text reads: "a total of 118 (51%) healthy and full-term, 31 (12%) preterm, and 82 (31%) early term. Among the early births (PTB or ETB) prior to full-term, 82 (69%) followed spontaneous labor and 31 (26%) followed medically indicated induction or C-section."

Claim 5 (Methods, models). The Methods read: "logistic regressions were fitted to the binary birth outcomes (PTB, ETB, spontaneous or medically indicated delivery)".

## Deterministic Forensic Verification

Check 1 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, ETB, OR 1.59). The geometric midpoint of the printed CI is 1.5942 (derived). The log-scale difference between ln(OR) and the log-CI midpoint is -0.0026 (derived). Varying each printed value by plus or minus 0.005 gives a range of -0.0091 to 0.0038, which contains zero. Verdict: REPRODUCED_CLEAN.

Check 2 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, second quartile, OR 2.85). The geometric midpoint is 2.8536 (derived). The log-scale difference is -0.0013 (derived), with a rounding range of -0.0055 to 0.0030, which contains zero. Verdict: REPRODUCED_CLEAN.

Check 3 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, fourth quartile, OR 4.59). The geometric midpoint is 4.6005 (derived). The log-scale difference is -0.0023 (derived), with a rounding range of -0.0050 to 0.0004, which contains zero. Verdict: REPRODUCED_CLEAN.

Check 4 (`grimmer`, parity mean 1.1 and SD 1.2, N = 267). An integer witness reproduces both printed values. It has 112 zeros, 72 ones, and 83 integers of at least 2 (52 threes and 31 twos, with ten pairs changed to a 4 and a 2). The witness has sum 290, sum of squares 684, mean 1.0861 and sample SD 1.1778 (all derived), which round to 1.1 and 1.2. The printed parity summary is therefore arithmetically feasible for integer counts. This is a constructed example, not the authors' data. Verdict: REPRODUCED_CLEAN.

Table 1 margin context (derived, not a tool check). Every categorical block in Table 1 sums to 267. The printed percentages reproduce at zero decimals for 13 of the 14 categorical blocks. The exception is full-term births, 154 of 267, or 57.68 percent, printed as 57 percent. The printed block percentages (12, 31 and 57) sum to 100, which is consistent with rounding adjustment, so this was not counted.

Not counted. (a) The labor-course percentages are described in the text as shares of early births, but footnote f defines them as composition ratios against 118 healthy full-term births. The printed percentages 69 and 26 reproduce with a denominator of 118 (82 of 118 is 69.49 percent; 31 of 118 is 26.27 percent). If the denominator is the 113 early births in Table 1, the shares would be 72.57 and 27.43 percent (derived). The footnote explains the denominator, so this is a definitional ambiguity and not counted. (b) The 118 healthy full-term births are consistent with the regression sample sizes printed in the Figure 1 legend: 118 plus 31 gives 149, and 118 plus 82 gives 200 (derived). (c) The text gives 118 (51%) for healthy full-term births. The 51 percent corresponds to a denominator of 231 (derived), which is not stated. (d) The Table 1 full-term count of 154 and the text count of 118 are different categories; the difference of 36 is not explained in the cached text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed odds ratios and the printed Table 1 parity summary that feed the four checks. For each odds ratio, the printed CI midpoint on the log scale is within rounding of the printed estimate, so no alternative point estimate is needed to reproduce the printed values. For the parity summary, the witness above shows that the printed mean and SD are achievable with integer counts; it does not show that the authors' data have this distribution. Under the labor-percentage alternative in Not counted (a), the printed shares would change from 69 and 26 percent to 73 and 27 percent. No figure values were read; every number above is printed in the text or table, or derived as stated.

## Falsification Checks & Alternative Explanations

Alternative 1: the odds-ratio intervals might come from a method other than Wald. The Methods name logistic regression but not the interval method. The check uses the log-scale midpoint, which is exact for Wald intervals; other interval methods would shift the midpoint, and the printed values are close to the midpoint, so this alternative is not favored by the printed numbers.

Alternative 2: the odds ratios might be adjusted for different covariates in the text than in Table S3. The Methods list the adjustment set, but the supplement was not read, so the adjustment cannot be confirmed here.

Alternative 3: the parity summary may describe a subset with missing data. The printed counts sum to 267, so no missing category is printed for parity; the check does not test a subset.

Falsification of the parity check: a mean and SD pair could be feasible for integers but still differ from the authors' data. The check tests only arithmetic feasibility. With N = 267 the granularity of an integer mean is 1/267, or about 0.0037 (derived), which is far finer than the one-decimal printing, so this test has little power to detect an error. Parity has no fixed scale maximum, and none is needed, because the test uses only the integer constraint. The witness also respects the printed nulliparous, primiparous and multiparous counts. The verdict rests mainly on the three odds-ratio checks.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four checks: three odds-ratio intervals from the Results text (early term birth and two PFOA quartiles) and one arithmetic feasibility test on the Table 1 parity summary. It does not cover the metabolome-wide association results, the PFAS pathway enrichment, the supplementary tables S3 to S10, the Figure 1 or Figure 2 images, or the P values and FDR values, which were not printed in the cached text. The labor-percentage definition and the full-term category differences in Not counted (a) to (d) are reported as observed but not counted. The verdict does not address the biological interpretation of the metabolite findings.
