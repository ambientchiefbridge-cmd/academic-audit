# Audit Report: Digital Intervention (MiVacunaLA 2.0) to Promote COVID-19 Vaccine Acceptance Among Hispanic Children: Community-Based Randomized Controlled Trial.

- Work ID: `appl-pmc13035084`
- Track: `applied-econ`
- DOI: `10.2196/78103`
- PMCID: `PMC13035084`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc13035084` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13035084&retmode=xml` (SHA-256: `21e9694c617db5058b53b46a4d85fae6b0d452014d2075a4c162d2bfc63f6604`)

The target is a randomized trial of a 4-week, 3-message-per-week SMS and web curriculum aimed at parents of Hispanic children. The Results section reports 254 baseline parents, randomized to 128 control and 126 intervention participants. The printed editorial dates are received 2025-05-26, accepted 2025-12-10, and published 2026-03-30; the received-to-accepted interval derived from these dates is 198 days. The text reports 512 invited, 310 consenting (310/512 = 60.5% derived), and 56 excluded for reporting no household minors at baseline (310 - 56 = 254 derived). Retention is reported as 216 of 254 (85.0% derived). The text then states 37 imputed and an analytic sample of 247. Table 2 prints N=247 and Table 3 prints N=243. The Table 2 and Table 3 outcomes are household vaccination status, vaccine knowledge, and trust, each measured at baseline and at a 1-month follow-up.

The canonical source is the cached JATS XML, the only source used for numeric checks. Figure 1 (the CONSORT flow diagram) was not read for values, and no check depends on it. Supplementary Tables S3 to S11 are cited in the text but are not part of the cached canonical source, so the sensitivity (treatment-on-the-treated) estimates and the supplementary demographic comparisons were not verified.

## Audited Claims & Verbatim Quotes

The primary claim is the Results statement, quoted verbatim from the Results text: "We found a statistically significant difference of 13.3% (95% CI 0.3%-26.4%; P =.04) points in self-reported vaccine uptake between intervention and control groups among caregivers of Hispanic children aged 5 to 11 years old." The secondary claim is the trust result, quoted from the Abstract: "We also found a statistically significant point difference of 14.3% (95% CI 0%-23.7%; P =.003) between intervention and control groups in trust of governmental approval processes for the children's COVID-19 vaccine." The Results body gives the same trust effect as "14.3% points (95% CI 5.0%-23.7%; P=.003)", so the Abstract lower bound differs from the body text and from Table 3 (see the falsification section).

The audited claims are: (1) the Table 1 arm counts and percentages for language and for the minors-in-household rows; (2) the chi-square p-values for those rows; (3) the difference-in-differences p-values for selected rows of Tables 2 and 3, recomputed from their printed 95% intervals; and (4) the arithmetic that links the printed baseline and follow-up rates to the printed changes and differences. The methods description used for the Table 1 p-values is quoted from the Table 1 footnote: "P value from χ2 tests (or Fisher exact tests, when appropriate) for categorical variables". The model description is quoted from the Methods: "we used a generalized linear model, using maximum likelihood estimation, with a binomial distribution and an identity link function".

## Deterministic Forensic Verification

Every value below is either printed in the paper, derived from printed values by the arithmetic shown, or a p-value recomputed by this audit. No value was read off a figure image.

Seven checks are counted as substantive and verified.

- chk-1 (language, contingency): counts 102/105 English and 26/21 Spanish by arm, with arm totals 128 and 126. The Pearson chi-square is 0.560 on 1 df, giving p = 0.454 (derived), which reproduces the printed .45. The printed percentages reproduce: 79.69 (printed 79.7), 83.33 (83.3), 20.31 (20.3), 16.67 (16.7), 81.50 (81.5) and 18.50 (18.5), all derived from the counts.
- chk-2 (any minors aged 5 to 11, contingency): counts 87 and 71 "Yes" by arm. The "No" cells of 41 and 55 are derived from footnote j, which states that all other participants answered "no". The Pearson chi-square is 3.646 on 1 df, giving p = 0.0562 (derived), which reproduces the printed .06. The derived percentages are 67.97 (printed 68.0) and 62.20 (printed 62.2), both reproduced. The 71 of 126 cell (56.349 derived, printed 56.4) misses exact one-decimal rounding by 0.051 points. That gap is below the 0.2-point threshold in the audit rules, so it is recorded here as a discrepancy and left out of the entered percentages for this check.
- chk-3 (any minors aged 6 months to 4 years, contingency): counts 51 and 54. The Pearson chi-square is 0.238 on 1 df, p = 0.626 (derived), reproducing the printed .63. Derived percentages are 39.84, 42.86 and 41.34, matching the printed 39.8, 42.9 and 41.3.
- chk-4 (any minors aged 12 to 17, contingency): counts 44 and 48. The Pearson chi-square is 0.380 on 1 df, p = 0.537 (derived), reproducing the printed .54. Derived percentages are 34.375, 38.10 and 36.22, matching the printed 34.4, 38.1 and 36.2.
- chk-5 (Table 2, control, 12 to 17 years): printed estimate 15.9 with 95% CI 5.1 to 26.7. The derived standard error is (26.7 - 5.1)/(2 x 1.96) = 5.510 (derived). The derived z is 2.886 and the two-sided p is 0.0039, with rounding bounds 0.0036 to 0.0042 (derived from each printed value moved by plus or minus 0.05). This reproduces the printed .004.
- chk-6 (Table 3, control, hospitalization or death item): printed estimate 12.2 with 95% CI 3.6 to 20.8. The derived standard error is 4.388, z is 2.780, and p is 0.0054 (bounds 0.0050 to 0.0059), reproducing the printed .005.
- chk-7 (Table 3, difference, trust in government for children): printed estimate 14.3 with 95% CI 5.0 to 23.7. The derived standard error is 4.770, z is 2.998, and p is 0.0027 (bounds 0.0025 to 0.0030), reproducing the printed .003. This is the only trust p-value that was counted.

The difference-in-differences arithmetic was checked but is not counted as a kernel check. For every arm row in Tables 2 and 3, the printed change equals the printed follow-up minus the printed baseline within the rounding bounds derived by the one-decimal values. For each Difference row, the printed difference equals the intervention change minus the control change within those bounds. For the 5 to 11 year Difference, 28.3 minus 14.9 gives 13.4 (derived), while the printed value is 13.3, which lies at the lower edge of the derived bounds 13.3 to 13.5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the design as the paper states it: randomized arms, the baseline and follow-up measurements, and the interaction term that the paper treats as the effect. The difference-in-differences estimate is the arm change difference, so the effect is only as precise as the two arm changes. For the 5 to 11 year group, the printed arm changes are 14.9 (control) and 28.3 (intervention). Their difference is 13.4 (derived), and the bounds from one-decimal rounding give 13.3 to 13.5. The printed 13.3 is therefore reproduced only at the lower edge of those bounds, so a control change of 15.0 instead of 14.9 would move the derived value to 13.3 at its center.

For sensitivity thresholds, a row flags only when the derived and printed values differ by more than twice the half-unit of the printed precision. For one-decimal percentages this threshold is 0.10 points. For two-decimal p-values it is 0.01 (both derived from the printed precision, not asserted). Under these thresholds, the 0.05 gaps in Table 1 percentages do not flag. The 5 to 11 year Difference p-value (printed .04, derived 0.0458 with bounds 0.0441 to 0.0474) differs by 0.0058 and does not flag. Several Table 1 p-values differ by more than 0.01 from the chi-square value, which would flag under this threshold, and those are discussed below without being counted.

## Falsification Checks & Alternative Explanations

Whole-row duplication was checked in Tables 1 to 3. No two rows are identical, so no cloned-tuple concern arises.

Table 1 categorical p-values do not all reproduce. Under the Pearson chi-square, the derived values differ from the printed values as follows (printed, then derived): parent vaccination status .31 vs 0.459; ethnicity .89 vs 0.803; born in the United States .18 vs 0.137; education .99 vs 0.866; employment .10 vs 0.266; household income .64 vs 0.784; health insurance .24 vs 0.805; marital status .40 vs 0.725; household type .61 vs 0.489. Where expected counts are small, Fisher exact tests were also computed. The under-6-months row (printed .72) reproduces under Fisher exact (0.722) but not under chi-square (0.487). The three-row exact test gives 0.450 for parent vaccination status, 0.813 for ethnicity, 0.139 for born in the United States, and 0.261 for employment. None of these alternatives reproduces the printed value. Every mismatched printed p-value is above .05, so no significance decision changes. These are discrepancies that were not counted.

The Results text describes the group comparison as a t test, while the Table 1 footnote states chi-square or Fisher tests for categorical variables and Wilcoxon tests for continuous ones. The two methods descriptions disagree, and the continuous-variable tests cannot be recomputed from means and standard deviations alone.

The imputation rule is described two ways. The Methods say the baseline vaccination status is carried forward to follow-up for missing participants. The Table 2 footnote says that anyone missing a 1-month follow-up is assumed to have unvaccinated minors. This audit could not determine which rule produced the printed estimates.

The text rates for the overall sample (25.7% and 15.7% at baseline, 44.2% and 48.4% at follow-up) differ from the All-ages rows of Table 2 (26.6 and 21.9 at baseline, 43.6 and 46.3 at follow-up). No denominator is printed for these overall rates, and the printed values do not reproduce, so this is listed as a discrepancy and not counted.

The Abstract gives a lower trust bound of 0% (95% CI 0%-23.7%), while Table 3 and the Results body give 5.0. Table 3 is consistent with a symmetric interval (14.3 minus 5.0 is 9.3, and 23.7 minus 14.3 is 9.4), so the Abstract value is contradicted by the table and the body. This is a single-value text discrepancy and is not counted.

The text reports 216 completers and 37 imputed for the primary outcome, which sum to 253 (derived). The analytic sample is printed as 247, and 254 minus 247 is 7 (derived). The text does not reconcile these figures, so the denominator for Table 2 is not established.

Several text percentages differ from the Table 1 and Table 2 values by 0.05 to 0.1 points: 56.4 vs 56.349 (derived), 31.8 vs 31.746, 3.2 vs 3.150, 90.5 vs 90.551, and the text values 22.5, 5.6 and 13.7 vs printed 22.4, 5.5 and 13.8. These fall within the tolerance and are not counted.

## Limitations & Scope of Verdict

The verdict covers seven deterministic checks on printed values in Tables 1 to 3 and the arithmetic of the printed Results text. It does not test the randomization, the outcome measurement, the trial design, or the causal interpretation. The supplementary tables (S3 to S11, including the treatment-on-the-treated estimates and the weighted estimates) were not in the canonical source and were not verified. Figure 1 was not used for any value. The continuous-variable p-values in Table 1 cannot be recomputed from the printed summary statistics. The paper's own imputation descriptions disagree, and the denominator for the analytic sample is not reconciled, so the confidence in the Table 2 estimates is limited to the arithmetic that could be checked. The discrepancies listed above were not counted as findings under the audit rules, and they are reported here so that a reader can weigh them directly.
