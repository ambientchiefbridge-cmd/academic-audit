# Audit Report: Anticipated emotions and self-control judgments (MAESC)

- Work ID: `psyc-pmc6664080`
- Track: `psychology`
- DOI: `10.3389/fpsyg.2019.01614`
- PMCID: `PMC6664080`
- Journal: Frontiers in Psychology (published 2019-07-23)

## Target Work & Canonical Source Anchors

- `pmc_pmc6664080` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6664080&retmode=xml`

The paper proposes a model of anticipated emotions in self-control (MAESC) and reports three experiments on how pleasure, frustration, guilt and pride are weighted in self-control judgments. The cached JATS XML contains one main-text table (Table 1, regression weights with SEs), five figures, text-reported logistic regression statistics from Study 1, text-reported coefficients and CIs from Studies 2 and 3, and one supplementary file that was not available in the cache. The data deposit is the OSF project 2bqes.

## Audited Claims & Verbatim Quotes

Study 1 reports a repeated-measures logistic regression of vote counts, with Wald chi-square statistics, p values and 95 percent CIs for each emotion. The quotes used are "B = 3.17, Wald χ 2 = 66.40, p < 0.001, 95% CI [2.40, 3.93]" for pleasure, "B = 3.61, Wald χ 2 = 71.71, p < 0.001, 95% CI [2.78, 4.45]" for guilt, "B = -4.42, Wald χ 2 = 54.34, p < 0.001, 95% CI [-5.60, -3.25]" for pride, "B = -2.55, Wald χ 2 = 51.21, p < 0.001, 95% CI [-3.24, -1.85]" for frustration, and "B = -1.16, Wald χ 2 = 5.68, p = 0.017, 95% CI [-2.11, -0.21]" for other negative emotions.

Study 2 reports weights of the anticipated emotions on self-control judgments. The text gives "Anticipated pleasure, β = -0.24, p < 0.001, 95% CI [-0.32, -0.16]", "anticipated guilt, β = 0.39, p < 0.001, 95% CI [0.31, 0.47]" and "anticipated frustration, β = -0.18, p < 0.001, 95% CI [-0.26, -0.10]". Table 1 prints the matching SEs in the row "Study 2 (characteristics)", with SE 0.04 for each of these emotions.

## Deterministic Forensic Verification

Three checks were sealed, and all returned REPRODUCED_CLEAN. All three are Study 2 weight checks.

The five Study 1 Wald statistics were rechecked by hand with a chi-square test on 1 df. The printed values give p below 0.001 for 66.40, 71.71, 54.34 and 51.21, and about 0.017 for 5.68. These rechecks are not sealed. The nhst kernel requires a degrees-of-freedom value as an input binding, and the paper prints no df for these statistics, so no binding could be supplied without inventing one.

Three Study 2 checks used the regression_consistency kernel with the printed beta, the Table 1 SE and the printed 95 percent CI. The implied CIs from beta plus or minus 1.96 times the SE are [-0.32, -0.16] for pleasure, [0.31, 0.47] for guilt and [-0.26, -0.10] for frustration. All three match the printed bounds to rounding.

A regression_consistency run on the pride weight (beta 0.11, SE 0.04) was not sealed as a finding. The printed CI [0.35, 0.19] is inverted and does not contain the point estimate. The expected CI from the table is [0.03, 0.19]. This is a single-cell typo contradicted by the table. It is recorded here and was not counted, under the rule that a single-cell typo contradicted by the text or other cells is not a finding.

Other discrepancies were also recorded and not counted. Two text difference-in-slope estimates print their CIs without the minus sign. The text reports "B = -8.61, p < 0.001, 95% CI [8.02, 9.19]" and "B = -4.51, p < 0.001, 95% CI [3.74, 5.28]". In each case the absolute coefficient lies inside the printed interval, so the omitted sign is treated as a typesetting error. A third estimate, "B = 0.42, p = 0.161, 95% CI [-0.17, 1.02]", implies a Wald p of about 0.167 against a printed 0.161, which does not change the significance decision.

Odds ratios printed with the Study 1 statistics equal exp of the absolute B value, within rounding. This was checked by hand and is not sealed. The check gives 23.69 for pleasure against 23.81 from exp(3.17), with the rounding range 23.69 to 23.93. For pride, frustration and other negative emotions the printed 83.10, 12.81 and 3.19 equal exp(4.42), exp(2.55) and exp(1.16). These OR values are derived and were not sealed as separate checks.

Counting: three checks were sealed, all from Study 2. Five Study 1 Wald statistics were rechecked by hand and not sealed. The pride CI is recorded above and not counted. The Table 1 Study 3 and Study 4 weight pairs were not sealed because no matching text CI was identified for each cell.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The chain of computation runs from the printed coefficient to the printed interval or the printed chi-square. For a Wald test, the statistic is the squared ratio of the coefficient to its SE. For a Study 2 weight, the CI is the coefficient plus or minus 1.96 times the Table 1 SE. The diagram shows the consistency path for the sealed Study 2 checks.

Printed inputs are the coefficients, Wald values, SEs and CI bounds. Derived values are the implied p values, the implied CIs and the exp(|B|) odds ratios. Rounding bounds were derived from the printed decimals, half a unit on each input. No value was read from a figure image.

The reference distribution is normal for the Study 2 intervals and chi-square with 1 df for the Study 1 statistics. The paper does not state the degrees of freedom of the multilevel model, so a t reference was not applied. For Wald statistics, chi-square with 1 df and the squared normal give the same p value.

For the inverted pride CI, the counterfactual is the printed SE of 0.04. With the SE of 0.04, the expected CI is [0.03, 0.19]. Changing the lower bound from 0.35 to 0.03 restores consistency with the table and the text point estimate.

## Falsification Checks & Alternative Explanations

The sealed Study 2 checks were run at the printed decimal precision. A separate perturbation of each printed input by half a unit was not run, so no claim is made about sensitivity beyond the rounding bounds stated in the checks.

The text CIs for the Study 2 weights could in principle come from a different model than the Table 1 SEs. The text and table use the same labels and the same point estimates, and the paper does not describe a second model, but this alternative was not separately tested.

The inverted pride CI and the two sign omissions could reflect typesetting errors in the source file. The paper does not state an alternative value, and the verdict does not depend on which correction applies.

## Limitations & Scope of Verdict

The audit covers only the printed values in the JATS XML. The supplementary file was not available, so the descriptive statistics for Study 2 and 3 and the full data set were not checked. Table 1 rows for Study 3 and Study 4 print beta and SE pairs for which no matching text CI was identified for each cell, so they were not sealed. Figures 2 to 5 were not used for recomputation. The verdict is confined to internal consistency between the printed statistics, and does not address the theoretical model, the choice of emotions or the causal reading of the experiments.
