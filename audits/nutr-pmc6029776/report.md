# Audit Report: Factors associated with wasting among children under five years old in South Asia: Implications for action.

- Work ID: `nutr-pmc6029776`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0198749`
- PMCID: `PMC6029776`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc6029776` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6029776&retmode=xml` (SHA-256: `e1d165bb03d411393f34dd35bdc094058a94fb6bae07ba66273c28472351bd43`)

The paper (Harding, Aguayo and Webb, 2018) reports a cross-sectional analysis of child wasting (weight-for-height z-score below -2) in six South Asian countries. The pooled sample is 252,797 children aged 0 to 59 months, drawn from national and demographic surveys for Afghanistan, Bangladesh, India, the Maldives, Nepal and Pakistan. Country-level sample sizes in Table 1 are 13,037, 6,965, 225,002, 2,353, 2,369 and 3,071. Their sum is 252,797, which matches the Table 2 South Asia column and the abstract. The analysis uses multivariate logistic regression with stepwise selection, fitted separately for each country.

## Audited Claims & Verbatim Quotes

The audit targeted the adjusted odds ratios that the Results text reports with 95% confidence intervals. Two passages were used, both extracted with `desk.py quote` from the cached JATS XML. The Afghanistan passage reads "the likelihood of wasting was significantly higher in Wardak (AOR(95%CI): 3.41 [1.49, 7.82]), Nangarhar (4.83 [2.17, 10.78]), Laghman (3.07 [1.41, 6.67]), Paktia (4.57 [2.16, 9.89]), Khost (7.21 [3.25, 16.00]), Kunar (8.13 [3.72, 17.76]), Nuristan (14.58 [4.73, 44.93]), Urozgan (7.20 [3.04, 17.07]), Zabul (3.49 [1.49, 8.15]), and Helmand (3.29 [1.38, 7.82])." The Bangladesh passage reads "Children in Barisal (1.36 [1.02, 1.81]) and Rajshahi (1.42 [1.07, 1.88]) were more likely to be wasted compared with children in Dhaka." The methods statement used for the falsification field is from the Table 3 footnote: "AORs from final multivariate logistic regression models accounting for cluster design of surveys."

Table 2 prints country prevalences of wasting with 95% intervals in parentheses. Table 3 prints adjusted odds ratios with significance stars, and Table 4 repeats the models by rural and urban residence. The text also states that the prevalence of wasting ranged from 9% in Afghanistan to 21% in India. The Table 2 values are 9.48 and 21.04, which agree with that statement.

## Deterministic Forensic Verification

Rows run: 12. Rows sealed as clean checks: 11 (chk-1 to chk-11). Rows recorded as a discrepancy and not counted: 1 (Paktia).

Each row was tested with the log-scale midpoint rule. For a symmetric Wald-type interval on the log-odds scale, the geometric mean of the two printed bounds should equal the printed odds ratio. The printed values are the ratio and the two bounds. Derived values are the geometric midpoint and the rounding bounds. Each printed value is treated as correct to plus or minus 0.005. A row is consistent when the interval of possible geometric midpoints overlaps the interval of possible printed ratios.

Results by row, with the geometric midpoint and its rounding bounds:

- Wardak 3.41 [1.49, 7.82]: midpoint 3.4135, bounds 3.4067 to 3.4203, consistent.
- Nangarhar 4.83 [2.17, 10.78]: midpoint 4.8366, bounds 4.8299 to 4.8433, consistent.
- Laghman 3.07 [1.41, 6.67]: midpoint 3.0667, bounds 3.0601 to 3.0733, consistent.
- Khost 7.21 [3.25, 16.00]: midpoint 7.2111, bounds 7.2044 to 7.2178, consistent.
- Kunar 8.13 [3.72, 17.76]: midpoint 8.1282, bounds 8.1216 to 8.1348, consistent.
- Nuristan 14.58 [4.73, 44.93]: midpoint 14.5780, bounds 14.5695 to 14.5865, consistent.
- Urozgan 7.20 [3.04, 17.07]: midpoint 7.2037, bounds 7.1967 to 7.2106, consistent.
- Zabul 3.49 [1.49, 8.15]: midpoint 3.4848, bounds 3.4778 to 3.4917, consistent. Near threshold: the midpoint sits at the lower edge of the printed-ratio interval (3.485).
- Helmand 3.29 [1.38, 7.82]: midpoint 3.2851, bounds 3.2781 to 3.2921, consistent. Near threshold: the midpoint sits at the lower edge of the printed-ratio interval (3.285).
- Barisal 1.36 [1.02, 1.81]: midpoint 1.3587, bounds 1.3535 to 1.3640, consistent.
- Rajshahi 1.42 [1.07, 1.88]: midpoint 1.4183, bounds 1.4131 to 1.4235, consistent.
- Paktia 4.57 [2.16, 9.89]: midpoint 4.6219, bounds 4.6154 to 4.6285, not consistent with the printed 4.57. The miss is 0.045 odds-ratio units, which is below the 0.2-point threshold. It is recorded here and not counted.

Discrepancies recorded and not counted, with the reason for each:

- Paktia, described above. The printed interval implies a midpoint of 4.62, and the printed ratio is 4.57. The miss is below the 0.2-point threshold.
- India, improved water: the text gives an AOR of 1.03, while Table 3 prints 1.05. The difference is 0.02 and is below the 0.2-point threshold.
- Table 2, Afghanistan: the printed wasted prevalence is 9.48, while the component sum (wasted and not stunted 6.12 plus wasted and stunted 3.29) is 9.41. The difference is 0.07 and is below the 0.2-point threshold. The printed "stunted among wasted" value of 34.91 is consistent with a wasted denominator of 9.41 (ratio 34.96 at the printed values) and not with 9.48 (ratio 34.70). The printed total is the likely single discrepant cell.
- Table 2, Nepal: the printed wasted prevalence is 9.78, while the component sum is 9.72. The difference is 0.06 and is below the 0.2-point threshold.
- Table 2, South Asia unweighted column: the printed pooled prevalence of 19.44 differs from the sample-weighted average of the country values (about 19.93). The country values are survey-weighted, so this is not a valid recomputation and is not counted.
- Table 4 rural and urban n values do not sum to the Table 3 model n for any country. Afghanistan gives 9,423 against 9,693, Bangladesh 6,207 against 6,046, India 206,463 against 193,639, the Maldives 2,135 against 2,116, Nepal 2,218 against 2,215, and Pakistan 2,545 against 2,609. The paper does not state the exclusions for the stratified models, so no exclusion is assumed and the rows are not counted.
- Table 4 rural and urban prevalences are not reconciled with Table 1 and Table 2. For Afghanistan, the printed rural share of 77.01% combined with the rural and urban rates of 11.21% and 7.20% gives about 10.29%, against 9.48% printed. Table 1 and Table 4 are survey-weighted, so this is recorded only.

Counts for this section: 12 rows run and 11 sealed as clean checks. Table partitions and survey-weighted quantities were not used as counted checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested here is the symmetry of a log-scale interval. A printed ratio and its two bounds are enough to compute a geometric midpoint, so the check does not require the underlying data. Under the rounding model above, the eleven consistent rows lie within their bounds, and two of them (Zabul and Helmand) are close to the edge. Their midpoints of 3.4848 and 3.2851 are within the rounding window but are the closest rows to a miss.

For Paktia, the printed values imply different alternatives. If the printed ratio of 4.57 and the lower bound of 2.16 are correct, the upper bound implied by symmetry is 9.67 (4.57 squared, divided by 2.16, is 9.669). If the printed ratio and the upper bound of 9.89 are correct, the lower bound implied is 2.11 (4.57 squared, divided by 9.89, is 2.112). If both bounds are correct, the implied ratio is 4.62 (4.6219). None of these values is printed in the paper. The printed values therefore cannot be reconciled from the text alone.

The eleven counted rows pass under the stated plus or minus 0.005 bound on every printed value. Zabul and Helmand pass only at that bound, so they are the rows to recheck if the printed precision were different.

## Falsification Checks & Alternative Explanations

The first benign alternative for the Paktia discrepancy is an interval method that is not symmetric on the log scale. Profile-likelihood or Firth intervals are asymmetric in this way. The Methods text states only that multivariate logistic regression models were fitted with a cluster design, and it does not name the interval method. This alternative therefore remains open, and it is one reason the Paktia row is not counted.

The second benign alternative is a transcription discrepancy in the text. Paktia does not appear in any printed table, so the Results text is the only source for its ratio and bounds. A transcription discrepancy in the ratio or in one bound cannot be resolved from the printed material, and the discrepancy stays open.

The Table 2 partition discrepancies are small. The components of a single weighted estimate should add to the total, so a gap of 0.06 or 0.07 points points to a printed value rather than a weighting choice, but the gap is below the 0.2-point threshold and is recorded only. Afghanistan's conditional value of 34.91 supports the component-sum reading, as noted above.

For the Table 4 sample-size differences, the alternative explanation is that the stratified models include covariates with different missing-data patterns than the national models. The paper does not describe these exclusions, so the explanation is plausible but not verified.

## Limitations & Scope of Verdict

The verdict covers the twelve odds ratios with intervals printed in the Results text and nothing else. Table 3 and Table 4 print odds ratios with stars and no intervals or standard errors, so they cannot be tested by the midpoint rule. The supplementary file listed for the article was not present in the cached source, and no value from it is used. Survey weights, design effects and the model's cluster adjustment cannot be reconstructed from the printed values, so the weighted prevalences in Table 2 are not treated as counted checks. Figure images were not read, and no value was taken from a figure. The audit does not assess whether the regression specification, the stepwise procedure or the choice of covariates is appropriate. It also does not assess causal interpretation. The verdict is limited to the internal arithmetic of the printed intervals and the discrepancies listed above.
