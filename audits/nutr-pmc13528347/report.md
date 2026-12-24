# Audit Report: Reverse total shoulder arthroplasty versus open reduction internal fixation for proximal humerus fractures in elderly patients: an age-stratified propensity score-matched analysis.

- Work ID: `nutr-pmc13528347`
- Track: `nutrition-epi`
- DOI: `10.1016/j.jsea.2026.100064`
- PMCID: `PMC13528347`
- Journal: Journal of shoulder and elbow arthroplasty

## Target Work & Canonical Source Anchors

- `pmc_pmc13528347` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13528347&retmode=xml` (SHA-256: `a023a6b39ed00bd1b244ad985bba8f0e0dcd7ef687a41ec5df8e04ffcea10a10`)

The target is a retrospective cohort study of adults aged 65 to 84 years with a proximal humerus fracture who underwent reverse total shoulder arthroplasty (rTSA) or open reduction and internal fixation (ORIF). Patients were drawn from the TriNetX research network and matched 1:1 by propensity score within two age strata. The matched cohorts contain 374 patients per arm (748 in total) for ages 65 to 74 and 441 per arm (882 in total) for ages 75 to 84. The primary outcome is coded shoulder-related return to surgery at 1 and 2 years. The cached metadata records a published date of 2026-07-17. The paper discloses no funding. The precheck found six tables, six figures, no supplement files, no retraction or expression of concern, and no prior public scrutiny. The reference-integrity lookup returned HTTP 400, so no citation check was performed.

The audit used the cached JATS full text. Figures 1 to 6 were not read as images, so no value in this report was taken from a figure. Hazard ratios, log-rank p-values and Kaplan-Meier curves could not be recomputed, because the paper does not publish event times.

## Audited Claims & Verbatim Quotes

The primary claim is that coded reoperation did not differ significantly between arms at 1 or 2 years in either age stratum. The 2-year result for ages 65 to 74 is reported as 21 rTSA patients (5.62%) and 13 ORIF patients (3.48%), with P = .160. The 2-year result for ages 75 to 84 is reported as 20 rTSA patients (4.54%) and 25 ORIF patients (5.67%), with P = .444. The ED-use result for ages 65 to 74 is reported as 58 rTSA patients (15.5%) and 69 ORIF patients (18.4%), with P = .284. The methods section names the test as the chi-square test or Fisher exact test, as appropriate. The four source locators recorded in proof.json are verified quotes from the JATS text, generated with the desk quote tool, and each contains the printed counts it is checked against.

## Deterministic Forensic Verification

Four contingency checks were run and sealed (chk-1 to chk-4). Each uses the printed event counts for one 2 x 2 comparison: ages 65 to 74 at 1 year (18 of 374 versus 12 of 374), ages 65 to 74 at 2 years (21 of 374 versus 13 of 374), ages 75 to 84 at 2 years (20 of 441 versus 25 of 441), and ED visits at ages 65 to 74 (58 of 374 versus 69 of 374). Each printed p-value reproduces under the uncorrected Pearson chi-square test. The Yates-corrected values for the same four tables are 0.352, 0.219, 0.541 and 0.330, so the printed values match only the uncorrected test. Four rows were run and four were sealed.

The following were recomputed by hand and were not sealed as checks. Printed percentages: 102 were recomputed from their counts and stated denominators (Table I, 26 cells; Table II, 26; Table III, 24; Tables IV to VI, 18; eight percentages quoted in the text). 94 agree with the printed value within half a unit of the last printed digit. The eight that do not are listed under Falsification Checks. Rate ratios and 95% confidence intervals: nine pairs from Tables IV to VI were recomputed with a Wald log-scale interval, which the paper does not name. All printed RR and interval bounds reproduce at printed precision, except the upper ED bound for ages 75 to 84, which is printed as 1.05 and computes to 1.0553 at 441 per arm. At 422 per arm it computes to 1.0538, which rounds to the printed 1.05. Risk differences: +1.60 (computed +1.604) and +2.14 (computed +2.139) at ages 65 to 74, and -1.13 (computed -1.134) at ages 75 to 84 at 2 years, all reproduce. The 1-year risk difference for ages 75 to 84 is printed as +1.19 and computes to +1.1848 at a denominator of 422; this is within tolerance.

No conservation or sum check was counted. Table III row sums are not printed totals. The race and ethnicity rows of Table I are multi-select categories, not a partition, so their sums are not a finding. No sibling-split check was needed because no conservation check was counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity question concerns the denominator of the one-year block for ages 75 to 84. The matched cohort is stated as 441 per arm, and the 2-year block for the same cohort reproduces with 441. The one-year percentages reproduce only with 422 per arm. With 422, the printed values are 19 (4.50%) and 14 (3.32%) for reoperation, 67 (15.9%) and 85 (20.1%) for ED visits, and 14 (3.32%) and 18 (4.27%) for dislocation. Each of these falls within two half-units of its printed digit at 422 (derived differences of 0.002 to 0.04 points). With 441 as the denominator, the same counts give 4.31%, 3.17%, 15.19%, 19.27%, 3.17% and 4.08%. Under the kernel tolerance, a value flags when the derived and printed values differ by more than two half-units of the last printed digit, which is 0.1 points for one-decimal values and 0.01 points for two-decimal values. At 441, all six cells exceed that tolerance. The two ED cells miss the printed values by 0.71 and 0.83 points.

The common denominator cancels in the one-year risk ratios, so those are the same at 422 and 441 (for reoperation, 1.36). The p-values and interval bounds move slightly. The reoperation p-value rounds to .375 at both sizes (0.3746 and 0.3750) and the dislocation p-value rounds to .471 at both (0.4710 and 0.4713). The ED p-value is 0.1069 at 422, which matches the printed .107, and 0.1085 at 441, which does not. The ED p-value and the ED upper interval bound therefore also point to 422. No significance decision changes under either size. At 422 the derived risk difference is +1.1848 points, which is within tolerance of the printed +1.19. At 441 it is +1.1338, which is outside tolerance.

For the subgroup Table VI, the printed percentages reproduce with its own denominators of 352 and 517, but not with the matched arm sizes. The Table IV 2-year event counts reproduce with the matched arm sizes of 374 and 441, the same denominators Table IV uses; Table VI does not state a reason for its different denominators. The printed Table VI risk ratios, intervals and p-values were recomputed and reproduce from its own counts (1.24, 0.66-2.30, 0.505 for 352 per age group; 0.67, 0.37-1.20, 0.170 for 517 per age group).

## Falsification Checks & Alternative Explanations

First alternative: the one-year block for ages 75 to 84 uses an undisclosed exclusion, such as patients without one-year follow-up. The paper states 441 per arm and does not disclose any exclusion, and its 2-year block for the same cohort uses 441. The mismatch was therefore not counted. It is listed here as a discrepancy.

Second alternative: the chi-square p-values could reflect a continuity correction or an exact test. The Yates-corrected values differ (0.352, 0.219, 0.541 and 0.330 for the four checked tables). The printed values match the uncorrected Pearson test, which the methods paragraph names as one of its tests.

Discrepancies recorded but not counted, because their mismatch disappears under a denominator the paper does not disclose or falls inside the rounding tolerance:

1. Ages 75 to 84, one year, at 441 per arm: reoperation 4.50% (computes to 4.31%), 3.32% (3.17%); dislocation 3.32% (3.17%) and 4.27% (4.08%); ED visits 15.9% (15.19%) and 20.1% (19.27%). All reproduce at 422 per arm.
2. Table VI subgroup denominators and counts. Table VI prints 352 per rTSA cell and 517 per ORIF cell. These do not match the matched arm sizes of 374 and 441. Its 2-year event counts differ from Table IV in three of four cells: rTSA ages 75 to 84 has 17 in Table VI and 20 in Table IV; ORIF ages 65 to 74 has 18 and 13; ORIF ages 75 to 84 has 27 and 25. The rTSA ages 65 to 74 count of 21 agrees in both tables. The ORIF ages 65 to 74 percentage of 3.48% reproduces under both 13 of 374 and 18 of 517, so the percentage alone does not settle the count. Neither denominator is explained in the text. Table VI compares age groups within one treatment, and its two age groups have equal sizes within each treatment (352 and 352; 517 and 517). That pattern is what a separate 1:1 match of younger to older patients would produce, and 517 is larger than either matched ORIF arm, so the Table VI ORIF groups cannot be the Table IV arms. If the cohorts are different, their event counts need not agree. This is an inference from the printed sizes, not a statement in the paper, and the difference is not counted as a contradiction.
3. Rounding-tolerance items: rTSA 2-year ages 65 to 74 prints 5.62% (computes to 5.615%); ORIF two-part fractures at ages 65 to 74 prints 32.3% (32.35%); the ED upper bound at 441 per arm noted above; and the 1-year risk difference at ages 75 to 84 (noted above). Each is within two half-units of its printed digit.

Other alternatives were not tested. The paper states that multiple comparisons were not corrected. The fracture-pattern imbalance in Table III (for example, 4-part fractures at 19.8% versus 3.7% in the rTSA and ORIF arms) is a confounding concern that the paper discusses. It is not a computational discrepancy and was not checked against the matching model, which is not reproducible from the printed output.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four sealed contingency checks: the chi-square p-values for four 2 x 2 comparisons, reproduced from printed counts under the uncorrected Pearson test. It does not cover hazard ratios, log-rank tests, Kaplan-Meier curves, Figures 1 to 6, the Table III p-values, the propensity model, or citation integrity, which failed to run. The verdict concerns the printed numbers only. It does not assess the causal design, confounding by fracture pattern, or the validity of coded outcomes, which the paper itself discusses at length. The one-year denominator and the Table VI cohort sizes listed above are not explained within the paper. They are reported here for the reader and for any author query, and no headline finding is claimed.
