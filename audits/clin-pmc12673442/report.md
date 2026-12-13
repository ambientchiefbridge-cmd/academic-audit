# Audit Report: Survodutide for treatment of obesity: Baseline characteristics of participants in a randomized, double-blind, placebo-controlled, phase 3 trial (SYNCHRONIZE™-1).

- Work ID: `clin-pmc12673442`
- Track: `clinical-trials`
- DOI: `10.1111/dom.70196`
- PMCID: `PMC12673442`
- Journal: Diabetes, obesity & metabolism

## Target Work & Canonical Source Anchors

This audit covers the open-access PMC full text of a baseline characteristics report for the SYNCHRONIZE-1 phase 3 trial of survodutide in adults with obesity and no type 2 diabetes (DOI 10.1111/dom.70196). The canonical source is the PMC JATS XML, recorded in `source_snapshot.json` with SHA-256 `3f52fcb0ce355cc72b9c893c0fd1c3d1f224b484e78b2837dcae5ed5aa3b21ed`. Two ClinicalTrials.gov v2 records were also retrieved: NCT06066515 (the SYNCHRONIZE-1 record, status COMPLETED, actual enrollment 726) and NCT06077864 (the cardiovascular safety trial cited in the Methods, actual enrollment 5530). Only NCT06066515 was used as a registry comparator. The Table 1 and Table 2 headers state a population of randomized and treated participants with n = 725.

## Audited Claims & Verbatim Quotes

Four claims were checked. The first two concern the categorical percentages in Table 1 (race and region) and are computed over the printed total of 725. The third concerns the age mean and standard deviation in Table 1 (47.1 and 13.3). The fourth concerns the primary endpoints stated in the Methods and the analysed population size, compared with the registered primary outcomes of NCT06066515.

The table header reads: "Randomized and treated participants ( n = 725)". The race and region rows read: "Region North America 343 (47.3) Europe 152 (21.0) East Asia 145 (20.0) Other 85 (11.7) Race White 490 (67.6) Asian 162 (22.3) Black 52 (7.2) Other 20 (2.8) Missing 1 (0.1)". The table note reads: "Data are presented as mean ± SD or n (%)." The age row reads: "Age, years 47.1 ± 13.3". The Methods sentence on the primary endpoints reads: "The primary endpoints are percent body weight change and achievement of body weight reduction ≥5% from baseline to Week 76." Each quote was located with `desk.py quote` and is stored as a verified source locator in proof.json.

## Deterministic Forensic Verification

Printed values used: N = 725; race counts 490, 162, 52, 20 and 1 with printed percentages 67.6, 22.3, 7.2, 2.8 and 0.1; region counts 343, 152, 145 and 85 with printed percentages 47.3, 21.0, 20.0 and 11.7; age mean 47.1 and SD 13.3; analysed n 725; registry enrollment 726 for NCT06066515. Derived values: column sums, exact percentages (count divided by 725, times 100), rounding windows (printed value plus or minus 0.05), and the integer-sum window for the age mean. No value was read off a figure image.

Check chk-1 (contingency, race column) found that the five counts sum to 725 and that the printed percentages sum to 100.0. Each exact percentage lies inside its rounding window. The largest absolute gap between an exact value and its printed value is 0.045 points (162 of 725 gives 22.345 against a printed 22.3).

Check chk-2 (contingency, region column) found that the four counts sum to 725 and that each exact percentage lies inside its rounding window. The largest gap is 0.034 points (152 of 725 gives 20.966 against a printed 21.0).

Check chk-3 (GRIMMER, age) used N = 725, mean 47.1 and SD 13.3 with one decimal place for each. A printed mean of 47.1 requires an integer total age between 34112 and 34183, which is a mean window of 47.051 to 47.149. The tool returned REPRODUCED_CLEAN for this pair. The check assumes whole-year ages, which the paper does not state.

Check chk-4 (registry_diff) compared the two Methods primary endpoints with the two registered primary outcomes of NCT06066515 and compared the analysed n of 725 with the registry record. The tool returned REPRODUCED_CLEAN, and the analysed n of 725 was not flagged against the registry enrollment of 726.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed percentages are a deterministic function of the printed counts and one denominator. To test which denominators are compatible with each printed value, I listed every integer N from the count upward that reproduces the printed one-decimal value. For the White row (490, printed 67.6) only N = 725 qualifies in the tested range. For the Asian row (162, printed 22.3) N = 725 to 728 qualify. For the Europe row (152, printed 21.0) N = 723 to 725 qualify. For the eGFR 60 to 90 row (296, printed 40.8) N = 725 or 726 qualify, so the 724 denominator implied by the eGFR footnote is excluded for that row. Taken together, the rows that were tested are compatible only with N = 725, which is the printed total.

The rounding windows are narrow but not empty. The male row (294, printed 40.6) has an exact value of 40.5517, which sits 0.0017 points above the lower bound of its window. This is the tightest margin among the cells checked. For the age mean, a total of 34112 to 34183 is needed, a range of 72 integer totals. The window is therefore a set of 72 integer totals, and a feasible integer dataset must land in it; the tool verdict in proof.json reports whether the SD also fits.

For the HbA1c row, the printed 5.5 percent corresponds to 36.6 mmol/mol under the IFCC relation (NGSP minus 2.15, times 10.929). Across the printed rounding window of 5.45 to 5.55 percent the IFCC value runs from 36.07 to 37.16. The printed 36.5 falls inside this range, so the row is consistent and is not counted as a check.

## Falsification Checks & Alternative Explanations

Discrepancies that were seen but not counted:

1. Enrollment and analysed n. The registry lists 726 actual enrollment for NCT06066515, while the paper analyses 725 randomized and treated participants. The Methods define the analysis set as all randomized participants who received at least one dose, so the one-participant difference is consistent with the stated population. The paper does not state the number randomized, so this is not counted.

2. SYNCHRONIZE-CVOT count. The Methods (section 2.5) give n = 5508 for NCT06077864, while the registry lists 5530 actual enrollment. The paper does not state which population or date the figure refers to, and it is not one of the audited claims. It is listed here and not counted.

3. Registration timing. Both records were first submitted before their study start dates. The precheck lead for NCT06066515 concerns a record update about 100 days after the primary completion date of 2025-12-02. That is a post-completion update, not a retrospective registration, and it is not counted.

Alternative explanations considered for the percentages were a missing-data denominator and a per-row denominator. The eGFR footnote reports n = 724 for that variable, but the printed eGFR categories are consistent with 725 as the denominator and not with 724 for the 296 row. The Table 1 race and region rows were consistent only with 725. The age check does not rely on the paper's population definition beyond N = 725.

## Limitations & Scope of Verdict

The verdict covers four recorded checks: two categorical checks on Table 1, one feasibility check on the Table 1 age mean and SD, and one registry comparison for the primary endpoints and analysed n. The verdict does not evaluate the trial's efficacy or safety results, which this baseline report does not contain. It does not audit the SYNCHRONIZE-2 or SYNCHRONIZE-CVOT trials, the comparator trials in Table 3, or the cited literature. Citation integrity leads were not computed because the reference lookup returned HTTP 429. No supplement files were found by the precheck. The GRIMMER check is informative only under the whole-year age assumption, and its pass is a feasibility result, not evidence that the age values were recorded in that form. Figures were not used for any value.
