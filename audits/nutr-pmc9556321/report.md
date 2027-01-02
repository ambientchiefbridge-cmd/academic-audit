# Audit Report: Health effects associated with vegetable consumption: a Burden of Proof study.

- Work ID: `nutr-pmc9556321`
- Track: `nutrition-epi`
- DOI: `10.1038/s41591-022-01970-5`
- PMCID: `PMC9556321`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9556321` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9556321&retmode=xml` (SHA-256: `2e7c1028d9090c27559b6db3ffb2ada04857c8f5018c1f7e1adf8a95e412d3ab`)

The paper is a systematic review and Bayesian meta-regression (Burden of Proof) of vegetable intake against five outcomes: ischemic stroke, ischemic heart disease (IHD), hemorrhagic stroke, type 2 diabetes and esophageal cancer. The canonical source is the PMC JATS full text above. The JATS text prints one table (Table 1, a policy summary), the Results and Discussion figures quoted below, and a reference list. The data (Burden of Proof download pages), the supplementary tables and figures, the Extended Data flow diagrams and the GitHub code were not retrieved and were not run. Figures 1 to 5 are images and were not read.

Printed scale of the evidence: 50 included studies (references 19 to 68), 247 risk estimates, and 4,609,296 participants across 34 countries and territories, as printed in the Results overview.

## Audited Claims & Verbatim Quotes

Five Discussion statements were audited, each sealed as a separate check:

1. Rated pairs (chk-1): "of the 180 risk-outcome pairs assessed with this method to date, 46 (25.6%) received a three-star rating; 112 (62.2%) received a rating of one or two stars; and only 22 (12.2%) received a rating of four or five stars"
2. IHD at 400 g (chk-2) and 200 g (chk-3): "the RR estimates from Gan et al. 1 and the present study are 0.82 (95% CI: 0.73-0.92) and 0.76 (0.68-0.86), respectively; and comparing 200 g to no vegetable consumption, the RR estimates from Aune et al. 2 and the present study are 0.84 (95% CI: 0.79-0.90) and 0.80 (0.72-0.88)" (hyphens here stand for the en dashes printed in the source)
3. Esophageal cancer at 100 g (chk-4): "whereas we estimated a corresponding RR of 0.91 (0.84-1.00)"
4. Type 2 diabetes (chk-5): "we estimated an RR of 0.73 (0.52-1.04)"

The ratio checks use the interval midpoint on the log scale, as the Methods describe for the mean RR curve ("We modeled a mean RR (a measure of effect size) curve across the range of exposure").

## Deterministic Forensic Verification

Rows run: 5. Rows passed: 5. Rows sealed: 5. These counts were taken from the sealed proof.json.

Contingency check (chk-1). The three printed counts sum to 180, the printed total. Recomputed percentages: 46/180 = 25.56, printed 25.6; 112/180 = 62.22, printed 62.2; 22/180 = 12.22, printed 12.2. All three agree at one decimal, and the three percentages sum to 100.0. The counts are printed; the percentages and their sum are derived.

Ratio checks (chk-2 to chk-5). Each ratio with its interval was tested with the log-scale midpoint (square root of lower times upper). Printed values are the ratio and both limits; the midpoints are derived.

| Check | Printed RR (lower, upper) | Log-scale midpoint | Difference from printed RR | Half-unit at printed precision |
|---|---|---|---|---|
| chk-2 | 0.76 (0.68, 0.86), IHD 400 g | 0.7647 | 0.0047 | 0.005 |
| chk-3 | 0.80 (0.72, 0.88), IHD 200 g | 0.7960 | 0.0040 | 0.005 |
| chk-4 | 0.91 (0.84, 1.00), esophageal 100 g | 0.9165 | 0.0065 | 0.005 |
| chk-5 | 0.73 (0.52, 1.04), type 2 diabetes | 0.7354 | 0.0054 | 0.005 |

For chk-4 and chk-5 the difference is slightly above the half-unit when the printed values are taken as exact. Allowing each printed value its own half-unit, the midpoint can reach 0.9125 to 0.9215 for chk-4 and 0.7301 to 0.7407 for chk-5, and the printed ratio range (0.905 to 0.915 and 0.725 to 0.735) overlaps both, so the printed values are consistent with a log-symmetric interval within rounding. For chk-4 this holds only at the corner where the upper limit is near 0.995 and the ratio near 0.912.

Counterfactual values (computed). For chk-2, holding the upper limit at 0.86 and the ratio at 0.76, an exact log-midpoint lower limit would be 0.76 squared over 0.86, which is 0.672, printed 0.67; the printed 0.68 sits within the rounding band. For chk-4, holding the upper limit at 1.00 and the ratio at 0.91, the exact lower limit would be 0.828, printed 0.83; the printed 0.84 is reached only at the corner described above.

Derived cross-checks that agree (not sealed). Compounding the Results' stepwise IHD percentages from 0 g gives a relative risk of 0.807 at 100 g, 0.795 at 200 g, 0.777 at 300 g and 0.764 at 400 g. The 400 g value agrees with the printed 0.76. The 200 g value is 0.794 to 0.796 across the rounding ranges of the printed steps, so it rounds to the printed 0.80 only at the top of that range; this is a near-threshold case. Compounding the ischemic stroke steps gives 0.7710 at 300 g and 0.7656 at 400 g, and the printed 23.2% decline from 0 g to the TMREL (306 to 372 g) lies between those two values (decline 22.9% to 23.4%).

Star ratings (derived). The ROS values convert to percentage declines as one minus exp(minus ROS): 0.15 gives 13.9% (printed average-exposure figure 14.2%, which gives ROS 0.153), 0.13 gives 12.2% (printed 12.1%, which gives ROS 0.129), 0.016 gives 1.6% and 0.001 gives 0.1%. Each ROS rounds to the printed value, and the 12.1% and 14.2% sit inside the printed star ranges (two-star 0 to 13%, three-star over 13 to 34%).

TMREL servings (derived). 306 g at 77 g per serving is 3.97 servings and 372 g is 4.83 servings, consistent with the printed 'approximately 4-5 servings'.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the method as the Methods describe it: extracted risk ratios feed a mean risk curve, whose conservative curve gives a score, and the score gives a star rating. Only the last tabulated values and the four ratio intervals were checked. The Results percentages were not re-fitted.

Relative to the TMREL, the excess risk of no intake depends on the reference used. A decline of d from 0 g to the TMREL means the zero-intake risk is 1/(1 - d) times the TMREL risk. On that basis the printed 'greater mean risk' values would be 30.2% (ischemic stroke, printed 23.2%), 29.7% (IHD, printed 22.9%), 18.9% (hemorrhagic stroke, printed 15.9%), 39.9% (esophageal cancer, printed 28.5%) and 35.3% (type 2 diabetes, printed 26.1%). The printed figures are the same as the declines, so the paper appears to use the zero-intake scale; the paper does not state this. This point is listed below and not sealed.

## Falsification Checks & Alternative Explanations

Which reading of the ratio. The four ratio checks assume that each printed interval is a symmetric interval on the log scale. The Methods state that 95% uncertainty intervals were calculated for each mean risk curve, but they do not say whether the limits were computed on the log scale. The midpoint test passes within rounding for all four, so the assumption was not needed to reach a clean result.

Citation counts that do not match their lists (not sealed). Several counts in the Results do not agree with the reference numbers printed beside them, and no kernel tests a citation list. (a) Ischemic stroke: 'ten studies either adjusted for ... alcohol intake' is followed by nine numbers (19, 21, 23-25, 27-29, 68). (b) IHD: 'smoking (n = 16)' is followed by nine numbers (23-27, 29-31, 69), none of which appears among the 17 IHD studies listed in that paragraph; the identical string is printed for hemorrhagic stroke with n = 9. (c) Esophageal cancer: 'two cohorts ... RRs 56, 66' cites reference 66, which is not among the six esophageal cohorts listed in that paragraph (35, 36, 55, 56, 59, 62). Each of these is reported with its printed values. None is treated as a finding, because the correct reference is not determinable from the text.

Regional cohort counts (not sealed). The type 2 diabetes paragraph prints six Europe cohorts (30, 44, 47, 48, 63, 64), five North America (31, 43-45, 51), four Asia and two Australia: 17 in total for the 16 studies the paragraph reports (15 cohort studies and one case-cohort study). Reference 44 appears in both the Europe and the North America lists. The paper does not state that the regions are disjoint or exhaustive, so this is not treated as a partition check.

Reference point of the 'greater risk' wording (not sealed). Results state that compared with the TMREL, 'consuming no vegetables was associated with a 23.2% (16.4-29.4) greater mean risk' of ischemic stroke; the same values are printed for the decline from 0 g to the TMREL in Table 1. The arithmetic in the Counterfactual section gives 30.2% on the TMREL scale. The paper does not name the scale, so the sentence could not be tested as a finding.

Interval and significance wording (not sealed). For esophageal cancer the mean-risk interval at the TMREL is printed as -0.02 to 51.4, which includes zero. The Results also state that statistically significant evidence was found 'both with and without between-study heterogeneity' for hemorrhagic stroke and esophageal cancer. The paper's star rule uses the ROS (0.001 for esophageal cancer, which is positive), so the rating is consistent with its own rule; the mean-risk interval is not the decision quantity.

Dose not stated (not sealed). The type 2 diabetes estimate of 0.73 (0.52-1.04) is introduced without a stated comparison dose. Its interval passes the midpoint test, but the comparison it answers could not be identified.

Other printed values (not tested). Egger regression P values of 0.044 (IHD) and 0.031 (esophageal cancer) need the residuals, which are not printed. The funnel plots, the risk curves and the percentage declines at the individual grams of intake are images or modelled outputs and were not recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers five printed statements: the rated-pair distribution (chk-1) and four present-study relative risks with intervals (chk-2 to chk-5). Each sealed check is a recomputation from printed values; none depends on the study data. The verdict does not test the meta-regression, the heterogeneity estimates, the Bayesian uncertainty intervals, the risk curves, the funnel plots, the Egger tests or the supplementary data. It makes no statement about causation, about residual confounding, or about the recommendations in the policy summary. The citation-count mismatches and the reference-point wording are reported above without a finding because the correct values cannot be determined from the printed text. No figure was read from an image, and every number above was either printed in the paper or computed from printed values in this audit.

