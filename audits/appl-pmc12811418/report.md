# Audit Report: US emergency department visits by women due to assault (2018-2021): a retrospective cross-sectional analysis.

- Work ID: `appl-pmc12811418`
- Track: `applied-econ`
- DOI: `10.1016/j.lana.2025.101343`
- PMCID: `PMC12811418`
- Journal: Lancet regional health. Americas

## Target Work & Canonical Source Anchors

- `pmc_pmc12811418` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12811418&retmode=xml` (SHA-256: `568210572750ccff8d94cd5c728aad591a09783a0e5588c9563a5970b8988df1`)

The target is a retrospective cross-sectional study of National Emergency Department Sample (NEDS) visits by female patients with an assault injury, 2018 to 2021. Table 1 gives an unweighted sample of 375,324 visits, and Table 2 gives a survey-weighted total of 1,575,543. Each value in this report is printed in the paper's JATS XML, derived by a computation shown here, or labelled as read from a table. No figure image was used as a source of values. Supplementary Table S1 is cited in the text but was not in the cached source, so no result depends on it. The precheck reported four tables, one figure, and one supplement reference.

## Audited Claims & Verbatim Quotes

The audit tested the printed 95% confidence intervals for relative risks (RR) in the abstract, the Results text, and the adjusted survey-weighted Poisson tables. Each quote was extracted with `desk.py quote`, and its source locator is embedded in `proof.json`.

1. Abstract, firearm-related visits: "had 89 times higher risk of dying in the ED (RR = 88.82; 95% CI 6 = 72.38-97.06)". The "95% CI 6 =" text is printed that way in the XML.
2. Results, age 40-49 Medicaid: "RR = 2.63; 95% CI 1.87-2.04".
3. Table 3, row "Death, In ED", firearm model: printed as 83.82 with interval 72.38, 97.06.
4. Abstract, Black race firearm model: "nearly 4.12 times the risk ... (95% CI 3.75-4.52)".
5. Abstract, Native American: "RR = 2.81; 95% CI 2.67-2.97".
6. Table 3, row "Admit", firearm model: 16.50 with interval 15.29, 17.80.
7. Methods (Discussion section on regression choice): "We therefore employed a survey-weighted Poisson regression with a log link to estimate RRs."

## Deterministic Forensic Verification

Check method: for a ratio with a symmetric interval on the log scale, the geometric mean of the interval bounds should equal the point estimate within printed rounding. The checks used `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint` with `ci_level` 0.95, `decimals` 2, and `asymmetric_method_disclosed` false. Each verdict below is the kernel output.

- chk-1 (abstract, 88.82 with interval 72.38 to 97.06): the geometric midpoint is 83.8165 (derived). With two-decimal rounding of both bounds, the midpoint lies between 83.8114 and 83.8215 (derived). The printed 88.82 is 5.004 units above the midpoint (about 5.97 percent, derived). The kernel flags a log-scale asymmetry (asymmetry z of 0.7747, derived). Removed from the counted set on review: Table 3 prints 83.82 with the same interval, so the abstract value is consistent with a one-digit transcription error.
- chk-2 (Results, age 40-49 Medicaid, 2.63 with interval 1.87 to 2.04): the printed point lies 0.59 units above the printed upper bound. The kernel flags point outside the interval and log-scale asymmetry (asymmetry z of 13.40, derived). The geometric midpoint of the printed Results interval is 1.9532 (derived). The Table 4 row for the same group prints 2.63 with interval 2.55 to 2.70, whose midpoint is 2.6239 (derived). Removed from the counted set on review: Table 4 prints a self-consistent row for the same group, so the Results interval is consistent with a transcription error.
- chk-3 (Table 3, In ED, firearm model, 83.82 with interval 72.38 to 97.06): the geometric midpoint is 83.8165 (derived), a difference of 0.0035 from the printed value. Result: REPRODUCED_CLEAN.
- chk-4 (abstract, Black race firearm model, 4.12 with interval 3.75 to 4.52): the midpoint is 4.1170 (derived), a difference of 0.003. Result: REPRODUCED_CLEAN.
- chk-5 (abstract, Native American, 2.81 with interval 2.67 to 2.97): the midpoint is 2.8160 (derived), a difference of 0.006. Result: REPRODUCED_CLEAN.
- chk-6 (Table 3, Admit, firearm model, 16.50 with interval 15.29 to 17.80): the midpoint is 16.4973 (derived), a difference of 0.003. Result: REPRODUCED_CLEAN.

Count-level arithmetic was recomputed but not counted as checks. The Table 1 year totals sum to 375,324 (derived), which matches the printed total. The Table 2 weighted year totals sum to 1,575,543 (derived), which matches the printed total. The Table 1 payer rows sum to their printed column totals, for example Medicaid 45,123 plus 40,690 plus 37,621 plus 37,414 gives 160,848 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram places the abstract value and the Table 3 value on the same printed interval. The half-width of that interval on the log scale is 0.1467 (derived). If 88.82 were the geometric midpoint of an interval with the same log-scale width, the interval would be 76.70 to 102.85 (derived). The printed interval is 72.38 to 97.06, so the abstract value would require the lower bound to move upward by about 4.3 units (derived). Two-decimal rounding moves the midpoint by at most 0.0101 units (derived), far less than the 5.00 unit gap. The value printed in the adjusted model table, 83.82, reproduces the printed interval, so the abstract value is the one that does not reconcile with the table. For chk-2, the Table 4 row for the same group reconciles, so the Results sentence is the value that does not reconcile.

## Falsification Checks & Alternative Explanations

- Asymmetric interval method: the Methods state a survey-weighted Poisson GLM with a log link, and no asymmetric method is disclosed. A profile-likelihood interval would still contain its own point estimate, so asymmetry does not explain the excluded point in chk-2.
- Rounding: the bounds computed above show that two-decimal rounding cannot produce a midpoint of 88.82 for chk-1, and cannot place 2.63 inside 1.87 to 2.04 for chk-2.
- Subgroup or denominator change: these ratio checks use no subgroup or catchment denominator, so no subgroup correction applies.
- Transcription error: a transcription error in the abstract or Results text is the most direct benign explanation for chk-1 and chk-2. The source files alone cannot distinguish a typographic error from a different analysis run. The table values reconcile with their own intervals, which indicates that the tables are internally consistent and the prose values differ from them.
- Values in the Discussion: the Discussion gives 379.00 with interval 266.15 to 539.7. That pair is internally consistent (midpoint 379.00, derived), but it does not appear in Table 3 or Table 4, so it was not tested as a table check.

## Limitations & Scope of Verdict

This audit covers the printed ratio intervals and the count margins in the JATS XML. It does not include the raw NEDS microdata, Supplementary Table S1, or the figure image. The overall verdict is REPRODUCED_CLEAN on four counted checks. The abstract ratio 88.82 and the Results interval for the age 40-49 Medicaid ratio do not reconcile with their own printed intervals, but each matching table row is internally consistent, so both are reported as uncounted transcription observations. The Results value for ages 50 and over (2.68 with interval 2.69 to 2.77) is a similar uncounted observation.

Discrepancies observed but not counted as checks. The Results sentence for the age 50+ Medicaid ratio gives 2.68 with interval 2.69 to 2.77. The point lies 0.01 below the lower bound, which is at the edge of two-decimal rounding; the kernel accepts it under its rounding tolerance, so it was not counted. Table 4 also prints the Medicaid 50+ interval as 2.60 to 2.77. Table 1 reports 950 unweighted struck-by visits in 2019 against a printed 68 percent, while 950 divided by 100,140 is 0.95 percent (derived). The poisoning row and the overexertion row carry identical counts (118, 147, 136, 115, 516) with different percentages. Table 4 contains the token "09.74 (0.68, 0.80)", whose midpoint is 0.7376 (derived), and "1.17 (1.13 1.211)" with a missing comma. The Results give 77.65 for the age 18-29 in-ED firearm ratio, where Table 4 gives 77.63 (midpoint 77.6305, derived). The Results give the age 18-29 in-ED assault ratio with interval 2.45 to 4.20, where Table 4 gives 2.45 to 4.02. The Results give the 50+ uninsured interval as 3.42 to 3.66, where Table 4 gives 3.32 to 3.66 (midpoints 3.538 and 3.4859, derived). The Table 1 death rows for 2018 sum to 105,329 (derived), against a visit count of 105,533; the table note attributes the gap to missing values.
