# Audit Report: Duration of androgen deprivation therapy with postoperative radiotherapy for prostate cancer: a comparison of long-course versus short-course androgen deprivation therapy in the RADICALS-HD randomised trial

- Work ID: `clin-pmc7616389`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)00549-x`
- PMCID: `PMC7616389`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RADICALS-HD randomised comparison of 6-month versus 24-month androgen deprivation therapy (ADT) with postoperative radiotherapy for prostate cancer published in The Lancet (DOI `10.1016/s0140-6736(24)00549-x`), audited under the clinical-trials track. Canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc7616389`) and ClinicalTrials.gov record `NCT00541047` (`ctgov_nct00541047`), with SHA-256 digests recorded in `source_snapshot.json`. Between January 30, 2008, and July 7, 2015, 1523 participants were randomly assigned to short-course ADT (`n=761`) or long-course ADT (`n=762`).

## Audited Claims & Verbatim Quotes

Five claims were anchored verbatim in the canonical XML: (1) Table 1 country breakdown, `"Country UK 515 (68%) 530 (70%) 1045 (69%) Canada 210 (28%) 202 (27%) 412 (27%) Denmark 35 (95%) 29 (4%) 64 (4%) Ireland 1 (<1%) 1 (<1%) 2 (<1%)"`; (2) Table 1 radiotherapy timing, `"Timing of radiotherapy Adjuvant 328 (43%) 325 (43%) 653 (43%) Early salvage 433 (57%) 437 (57%) 870 (57%)"`; (3) Table 2 primary metastasis-free survival hazard ratio, `"Metastasis-free survival Events 174 139 0·773 (0·612–0·975) 0·029 0·078"`; (4) Table 2 freedom from distant metastasis hazard ratio, `"Freedom from distant metastasis Events 117 76 0·634 (0·471–0·853) 0·0024"`; and (5) registration reference `"NCT00541047"` in the Abstract.

## Deterministic Forensic Verification

1. `chk-t1-country-denmark-pct` (`contingency`): In Table 1, the four country counts sum exactly to `761` in the short-course ADT column (`515 + 210 + 35 + 1`), `762` in the long-course ADT column (`530 + 202 + 29 + 1`), and `1523` overall (`1045 + 412 + 64 + 2`). However, the Denmark short-course ADT cell prints `35 (95%)`. The exact percentage is `35 / 761 = 4.60%` (`5%`), and printing `95%` causes the short-course ADT country percentages to sum to `191%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-rt-timing` (`contingency`): Radiotherapy timing counts (`328 + 433 = 761`; `325 + 437 = 762`; total `653 + 870 = 1523`) and all six percentages (`43%`, `57%`) reproduce cleanly. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-mfs-hr` (`table_ratio_and_subgroup`): For metastasis-free survival (`HR 0·773`, 95% CI `0·612–0·975`, `p=0·029`), the geometric midpoint (`0.7725`) reproduces `0.773` and the implied Wald p (`0.0302`) aligns with log-rank `p=0.029`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-ffdm-hr` (`table_ratio_and_subgroup`): For freedom from distant metastasis (`HR 0·634`, 95% CI `0·471–0·853`, `p=0·0024`), the geometric midpoint (`0.6338`) reproduces `0.634`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-registry-nct00541047` (`registry_diff`): `NCT00541047` was submitted on 2007-10-05 before study start in 2007-11 (-27 days, prospective). The Statistical analysis section explicitly discloses both the 2010 split into pairwise comparisons (`1523` of `4236` across RADICALS) and the 2019 change of primary outcome from disease-specific survival to metastasis-free survival. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1's footnote specifies that `"Percentages were calculated using the number of participants with available data as the denominator"`. For the Country block, no participant has missing data (`515 + 210 + 35 + 1 = 761`), so `761` is the unambiguous denominator. Checking all other Table 1 rows across all three columns (`761`, `762`, `1523`) confirmed every remaining percentage matches exact integer rounding. All five Table 2 hazard ratios (MFS `0.773`, OS `0.880`, FFDM `0.634`, CPFS `0.728`, non-protocol ADT `0.733`) also pass log-scale CI midpoint symmetry cleanly.

## Falsification Checks & Alternative Explanations

No integer denominator other than `37` (`35/37 = 94.6%`) would yield `95%`, and `37` does not correspond to any subgroup or Denmark total (`64`). Meanwhile, `29/762 = 3.81%` (`4%`) and `64/1523 = 4.20%` (`4%`) appear in the adjacent columns, confirming `35 (95%)` is a single-cell typographical error for `35 (5%)`. Two additional minor discrepancies were observed in the canonical XML and noted neutrally: Table 2's column header prints `Long-course ADT (n=743)` instead of `n=762` (which appears in Abstract, Table 1, Table 3, and Results), and the Results prose prints `1257 (85%)` for prostate-bed-only radiotherapy target whereas Table 1 reports `1287 (85%)` (`645 + 642 = 1287`, `1287/1521 = 84.6%`).

## Limitations & Scope of Verdict

This audit evaluates printed summary tables, hazard ratios, and ClinicalTrials.gov metadata in the canonical JATS XML without access to individual participant-level survival datasets. The confirmed Table 1 percentage typo (`95%` for `5%`) does not affect any efficacy, toxicity, or survival finding.
