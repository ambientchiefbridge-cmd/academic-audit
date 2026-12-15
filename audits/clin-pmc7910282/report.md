# Audit Report: Impact and cost-effectiveness of a lethal house lure against malaria transmission in central Côte d'Ivoire

- Work ID: `clin-pmc7910282`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00250-6`
- PMCID: `PMC7910282`
- Journal: The Lancet (2021)

## Target Work & Canonical Source Anchors

The target is a two-arm, cluster-randomised controlled trial evaluating house screening plus In2Care Eave Tubes (SET) across 40 village clusters in central Côte d'Ivoire, published in The Lancet (DOI `10.1016/s0140-6736(21)00250-6`, PMCID `PMC7910282`, OpenAlex cited-by count 56). The canonical anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc7910282`), verified by SHA-256. The trial was registered with ISRCTN (`ISRCTN18145556`), so no ClinicalTrials.gov JSON source is present. Four tables and five figure entries appear in the XML; no values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Four claims across the Results narrative (`cesec90`) and primary outcome tables (`tbl2`, `tbl3`) were tested:

1. Exploratory coverage-response Cox hazard ratio (`cesec90`): `"There was a strong association between incidence and SET coverage, with a 10% decrease in incidence for every 10% increase in SET coverage, controlling for baseline prevalence (0·90, 0·52-0·94; p<0·0001; figure 5 )."`.
2. Community-effect non-SET subgroup sentence (`cesec90`): `"214 (17%) of 2160 children in the intervention group were living in houses without SET, which enabled us to examine whether those children benefitted from a community effect."`.
3. Primary clinical malaria incidence HR (`tbl2`): `"Overall 3635 1597·7 2·29 (1·97-2·61) 2355 1655·6 1·43 (1·21-1·65) 0·62 (0·51-0·76) <0·0001"`.
4. Secondary overall anaemia odds ratio (`tbl3`): `"Overall 1171 16·2% (13·9-18·6) 1162 12·1% (9·2-15·0) 0·69 (0·49-0·99) 0·046"`.

## Deterministic Forensic Verification

Two checks confirmed arithmetic and reporting errors, and two checks on the primary and secondary trial outcomes reproduced cleanly:

1. `chk-coverage-cox-hr` (`table_ratio_and_subgroup`, `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): For the reported Cox hazard ratio `0·90 (0·52–0·94; p<0·0001)`, the geometric midpoint of the printed bounds is `sqrt(0.52 * 0.94) = 0.699` (asymmetry z=1.6721). Furthermore, the CI width implies a log-scale standard error of 0.151 and a Wald test statistic of z = -0.698 (p=0.4854), which contradicts the printed `p<0·0001`.
2. `chk-nonset-subgroup-2160` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Dividing 214 by the printed denominator 2160 yields `9.91%` (10% at 0 decimals) rather than the printed `17%`.
3. `chk-t2-primary-hr` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): The primary malaria incidence HR `0.62 (95% CI 0.51–0.76; p<0.0001)` has log-scale midpoint 0.6226 (asymmetry z=0.041) and implied Wald p=2.63e-06, matching `<0.0001`.
4. `chk-t3-anaemia-or` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): The overall anaemia OR `0.69 (95% CI 0.49–0.99; p=0.046)` has log-scale midpoint 0.6965 (asymmetry z=0.053) and implied Wald p=0.0398, consistent with clustered mixed-effects logistic regression.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies occur in secondary prose sentences rather than the primary intention-to-treat tables. For the coverage-response HR `0.90 (0.52–0.94; p<0.0001)`, if the point estimate (`0.90`, corresponding to a 10% decrease per 10% increase in coverage) and significance (`p<0.0001`) are accurate, a symmetric 95% CI on the log scale with upper bound `0.94` would require a lower bound near `0.86` (`sqrt(0.86 * 0.94) = 0.899`, Wald p<0.0001). Printing `0.52` instead of ~`0.86` creates an impossible asymmetry and implies p=0.485. For `214 (17%) of 2160`, an earlier sentence in the same section states `"We recruited 1300 children in the control group and 1260 in the intervention group"`, and `214 / 1260 = 16.98%` (rounds to `17%`). Thus `2160` is a digit transposition of `1260`.

## Falsification Checks & Alternative Explanations

We checked whether an asymmetric confidence interval method (such as bootstrap or profile likelihood) was disclosed for the coverage-response analysis. The Statistical analysis section (`cesec20`) explicitly states: `"We used the same Cox regression model described above to model the relationship between SET coverage and incidence in the intervention clusters, whilst controlling for baseline cluster prevalence."` Every other Cox HR in the paper (`0.62`, `0.70`, `0.60`, `0.53`, `0.79`, `0.59`, `0.73`, `0.96`, `1.00`) is symmetric on the log scale within rounding tolerances, ruling out an asymmetric CI estimator. For `214 (17%) of 2160`, no subgroup or follow-up count in the paper equals 2160; total children across both arms was 2560 (1300 + 1260), leaving `1260` as the exact matching denominator. Additionally, a minor cross-location discrepancy was noted but not counted as a separate finding: the indoor entomological inoculation rate RR is printed as `0.28 (0.16–0.50)` in prose and `0.28 (0.15–0.50)` in Table 4, both feasible within bound rounding.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict is strictly limited to the exploratory coverage-response CI/p contradiction and the `214/2160` denominator typo in `cesec90`. It does not examine individual cluster-level data, Figure 5 coordinates, cost-effectiveness Monte Carlo simulation inputs (`@Risk`), or the supplementary appendix (pp 1–34). As noted in `what_still_stands`, the primary ITT malaria outcome (`HR 0.62, p<0.0001`), Year 1/Year 2 HRs, anaemia OR (`0.69, p=0.046`), and entomological reductions all reproduce cleanly.
