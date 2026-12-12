# Audit Report: Community-based antiretroviral therapy versus standard clinic-based services for HIV in South Africa and Uganda (DO ART): a randomised trial.

- Work ID: `clin-pmc7527697`
- Track: `clinical-trials`
- DOI: `10.1016/s2214-109x(20)30313-2`
- PMCID: `PMC7527697`
- Journal: The Lancet. Global health
- Registration: ClinicalTrials.gov NCT02929992 (cited in the paper's Methods)

## Target Work & Canonical Source Anchors

The audited paper reports a multicentre, unblinded, household-randomized trial in South Africa and Uganda. People living with HIV with detectable viral load were assigned 1:1:1 to clinic ART, a hybrid approach (ART initiation at the clinic with community monitoring and resupply), or community-based ART (initiation, monitoring, and resupply outside the clinic). The primary endpoint is HIV viral suppression at month 12, analyzed on a modified intention-to-treat population. The canonical source is the PMC JATS XML anchor `pmc_pmc7527697` listed above. All quotes and table values below come from the cached full text of that anchor.

Printed trial-flow values: 9094 identified for testing, 8265 tested, 2479 tested positive, 2393 completed screening, 862 ineligible, and 1531 randomized (514 clinic, 509 hybrid, 508 community). The modified intention-to-treat population contains 1315 participants (446 clinic, 442 hybrid, 427 community). The printed sums of the randomized arms (1531) and of the modified intention-to-treat arms (1315) are derived values, as are the differences between them.

## Audited Claims & Verbatim Quotes

Claim 1 (Table 2, overall rates and relative risks). The table row reads: "Overall for South Africa and Uganda 269/426 (63%) 282/413 (68%) 306/414 (74%) 1·08 (0·98-1·19) 0·12; 0·0049 † 1·18 (1·07-1·29) 0·0005". The printed community-versus-clinic RR is 1.18 (95% CI 1.07 to 1.29), with P = 0.0005. The hybrid-versus-clinic RR is 1.08 (0.98 to 1.19), with a two-sided P = 0.12 and a one-sided non-inferiority P = 0.0049.

Claim 2 (Table 2, sex-specific rows). The table reads: "Men 120/221 (54%) 134/203 (66%) 156/213 (73%) 1·19 (1·02-1·40) .. 1·34 (1·16-1·55) .. Women 149/205 (73%) 148/210 (70%) 150/201 (75%)".

Claim 3 (Table 1, age by arm). The table reads: "Age, years 18-29 150 (34%) 179 (40%) 158 (37%) 487 (37%) 30-49 264 (59%) 230 (52%) 234 (55%) 728 (55%) ≥50 32 (7%) 33".

Claim 4 (estimation method). The Methods read: "Effects of the randomisation groups on viral suppression were estimated as relative risks (RRs) produced with Poisson regression generalised estimating equations with robust variance".

Claim 5 (analysis population). The Methods read: "The primary analyses were by modified intention-to-treat, excluding participants who were virally suppressed at baseline".

## Deterministic Forensic Verification

Check 1 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, community versus clinic, overall). Inputs were the printed RR 1.18, CI 1.07 to 1.29, and two-sided P = 0.0005. The geometric midpoint of the printed CI is 1.1749 (derived). A Wald test on the log scale from the printed values gives P = 0.00052 (derived). Varying each printed value by plus or minus 0.005 gives a derived P range of 0.00019 to 0.00123, which contains 0.0005. The log-scale midpoint difference ranges from -0.0041 to 0.0129 (derived), which contains zero. Verdict: REPRODUCED_CLEAN.

Check 2 (`table_ratio_and_subgroup`, log_ratio_ci_midpoint, hybrid versus clinic, overall). Inputs were the printed RR 1.08, CI 0.98 to 1.19, and two-sided P = 0.12. The geometric midpoint is 1.0799 (derived). The Wald P from the printed values is 0.1202 (derived), with a rounding range of 0.0836 to 0.1635, which contains 0.12. The midpoint difference range contains zero. Verdict: REPRODUCED_CLEAN.

Check 3 (`contingency`, Table 1 age by arm). The printed age rows sum by arm to 446, 442 and 427, matching the printed arm sizes. Row sums are 487, 728 and 100 (derived) and match the printed total column. The grand total of 1315 matches the printed N. All nine printed cell percentages reproduce at zero decimals (derived). Verdict: REPRODUCED_CLEAN.

Check 4 (`contingency`, Table 2 sex split). The men and women viral-suppression counts by arm sum to 269, 282 and 306, which equal the printed overall counts. The corresponding denominators sum to 426, 413 and 414 (derived), which equal the printed overall denominators. All six sex-specific printed percentages reproduce at zero decimals (derived). Verdict: REPRODUCED_CLEAN.

Not counted. (a) The one-sided non-inferiority P for hybrid versus clinic was recomputed from the printed RR and CI with the stated margin of 0.95. The derived P is 0.0048, with a rounding range of 0.0024 to 0.0086, which contains the printed 0.0049. The tool has no mode for one-sided margin tests, so this value is reported as derived only. (b) The Results text says "60% vs 67%%" for South Africa; the double percent sign is a typographical issue and does not change any count. (c) The Results text gives 3957 (47.8%) men among 8265 tested. The derived value is 47.88%, which rounds to 47.9%. The difference of 0.1 percentage points is consistent with truncation and was not counted. (d) The Table 3 line items for the Uganda first year sum to the printed total of $217 (derived). The other Table 3 columns sum to within $2 of their printed totals (derived); with nine rounded line items this is within rounding and was not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed table values and text values each check reads. For the two RR checks, the printed P values are reproduced from the printed CIs under the Wald form stated in the Methods. For the community comparison the derived rounding range of the P value is 0.00019 to 0.00123, which is wide relative to the printed 0.0005, so that check constrains the P value only loosely. The hybrid comparison's P of 0.12 has a derived rounding range of 0.0836 to 0.1635, which also contains the printed value. For the two contingency checks, changing any single printed count by one would break a printed margin, so these checks are sensitive at the unit level. No figure values were read; every number above is printed in a table or the text, or derived as stated.

## Falsification Checks & Alternative Explanations

Alternative 1: the Methods state that the estimates come from Poisson generalised estimating equations with robust variance. Robust-variance intervals are approximately symmetric on the log scale, which is the basis of the midpoint check. If the paper's intervals were produced by a different method, the rounding ranges above could shift, but the printed values still fall inside them.

Alternative 2: the margin checks could match by offsetting errors in two cells. The printed percentages reduce this possibility, because each percentage constrains its count to a narrow range for the printed denominator. The percentages do not fully exclude offsetting errors.

Alternative 3: the Table 2 P values for the sex-interaction terms (0.035 and 0.0067) depend on model terms not printed in the paper. They were not tested and are outside the verdict.

Alternative 4: the 0.0049 non-inferiority value depends on the margin and one-sided Wald form stated in the Methods. The derived check agrees with the printed value under rounding, but it is not a deterministic tool check.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four checks: two overall RR confidence intervals with two-sided P values from Table 2, the Table 1 age-by-arm margins, and the Table 2 sex-split margins. It does not cover the interaction P values, the sensitivity analyses in the appendix, the adverse-event and cost data (Table 3 was only summed, not analyzed), the registry entry NCT02929992, or the supplementary appendix, which was not read. No figure values were read. The verdict is limited to the stated checks and is not a statement about the trial as a whole.
