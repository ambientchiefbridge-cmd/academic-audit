# Audit Report: Guided graded exercise self-help plus specialist medical care versus specialist medical care alone for chronic fatigue syndrome (GETSET): a pragmatic randomised controlled trial

- Work ID: `clin-pmc5522576`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)32589-2`
- PMCID: `PMC5522576`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the GETSET open-label pragmatic randomised controlled trial by Clark and colleagues published in The Lancet in July 2017 (`10.1016/s0140-6736(16)32589-2`, `PMC5522576`). The trial randomly allocated 211 adults meeting NICE criteria for chronic fatigue syndrome across two UK NHS clinics to guided graded exercise self-help plus specialist medical care (GES group, n=107) or specialist medical care alone (control group, n=104), with 12-week outcome data analysed for 97 and 102 participants respectively. The canonical source anchored in `source_snapshot.json` is the PMC JATS full-text XML (`pmc_pmc5522576`). The trial is registered at ISRCTN (`ISRCTN22975026`); no ClinicalTrials.gov NCT record is associated with this trial.

## Audited Claims & Verbatim Quotes

Four claims across Table 3 primary responder outcomes, Table 1 baseline characteristics, and Table 6 secondary CGI outcomes were anchored verbatim:

1. **Table 3 SF-36 PF responder chi-square test**: At 12 weeks (`n 97 102`), Table 3 reports "Number improved from baseline † ... 44 (45%) 22 (22%) Pearson χ 2 ... 12·7 .. p value ... <0·0001", with footnote `† By ≥3 points on the CFQ and ≥8 points on SF-36 PF.`
2. **Table 3 CFQ responder chi-square test**: Reports "62 (64%) 45 (44%)" with "Pearson χ 2 7·8" and "p value 0·005".
3. **Table 1 baseline characteristics**: Reports Age `38·1 (11·1)` vs `38·7 (12·7)`, Female `88 (82%)` vs `79 (76%)`, White `94 (88%)` vs `94 (90%)`, CDC criteria `73 (68%)` vs `77 (74%)`, Oxford criteria `83 (78%)` vs `87 (84%)`, and current major depressive disorder `10 (9%)` vs `11 (11%)`.
4. **Table 6 CGI overall health**: Reports "Odds ratio * (95% CI) 4·8 (1·9-12·4)" and "p value 0·001".

## Deterministic Forensic Verification

Three checks returned clean results, while the Table 3 SF-36 PF responder p-value inequality failed exact recomputation:

1. `chk-t3-sf36-responder-p` (`contingency`): On the 2x2 table [[44, 53], [22, 80]] (totals 97 and 102), percentages 45.36% (45%) and 21.57% (22%) and uncorrected Pearson chi2 = 12.6969 (printed 12.7) reproduce exactly. However, the recomputed two-sided p-value is 0.00036626 (Yates-corrected p = 0.00064332; Fisher exact two-sided p = 0.00049452). All three exceed 0.0001 (3.66 times the `<0.0001` threshold), contradicting the printed `p < 0.0001` without flipping statistical significance at `alpha = 0.025`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-cfq-responder` (`contingency`): On [[62, 35], [45, 57]], percentages 63.92% (64%) and 44.12% (44%), chi2 = 7.8411 (printed 7.8), and uncorrected p = 0.00511 (printed 0.005) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across 6 baseline variables, correlation-adjusted Carlisle-Stouffer p = 0.962 (rho=0.5), consistent with balanced randomisation. Verdict: REPRODUCED_CLEAN.
4. `chk-t6-cgi-or` (`table_ratio_and_subgroup`): Table 6 overall health OR 4.8 (95% CI 1.9-12.4, p=0.001) has geometric midpoint 4.854, compatible with 4.8 under rounding bounds. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Methods state that analyses used Stata version 13 and SPSS version 22. In SPSS, chi-square output displays `p = .000` for any p-value below `0.0005`. Because `0.000366 < 0.0005`, SPSS displays `.000`, which is frequently misread as `<0.0001` rather than `<0.001`. By contrast, the co-primary continuous CFQ mean difference (`-4.2`, 95% CI `-6.1 to -2.3`) has `z = 4.33` and true `p = 0.000015 < 0.0001`, and the Table 7 IPAQ odds ratio (`3.2`, 95% CI `1.8 to 5.8`) has `z = 3.90` and true `p = 0.000096 < 0.0001`.

## Falsification Checks & Alternative Explanations

All Table 3 footnotes were examined. Footnote `†` defines the responder thresholds (`>=3` points on CFQ and `>=8` points on SF-36 PF) and confirms that the test is an unadjusted 2x2 Pearson chi-square test (confirmed by `chi2 = 12.6969` matching `12.7`). One-sided testing (`p = 0.000183`) still exceeds `0.0001`, and both Yates-corrected and Fisher exact tests yield larger p-values (`0.00064` and `0.00049`).

## Limitations & Scope of Verdict

What still stands: the co-primary continuous linear regression findings (`-4.2` points on CFQ, `p<0.0001`; `+6.3` points on SF-36 PF, `p=0.006`), the CFQ responder test (`p=0.005`), baseline randomization balance, and the statistical significance of the SF-36 PF responder comparison (`p=0.00037 < 0.025`) stand intact. Only the printed `<0.0001` inequality for the SF-36 PF responder test overstates precision.
