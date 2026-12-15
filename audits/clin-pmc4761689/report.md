# Audit Report: Effects of evidence-based strategies to reduce the socioeconomic gradient of uptake in the English NHS Bowel Cancer Screening Programme (ASCEND): four cluster-randomised controlled trials

- Work ID: `clin-pmc4761689`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(15)01154-x`
- PMCID: `PMC4761689`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the 2016 Lancet report of the ASCEND project (ISRCTN74121020), which evaluated four cluster-randomised interventions embedded in the English NHS Bowel Cancer Screening Programme: a gist leaflet (Trial 1, n=163 525), a narrative leaflet (Trial 2, n=150 417), general practice endorsement on the invitation letter (Trial 3, n=265 434), and an enhanced reminder letter (Trial 4, n=168 480). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4761689`), whose SHA-256 digest is recorded in `source_snapshot.json`. All values analyzed here are taken directly from the JATS XML text and Tables 1 to 3; no figure images were digitized, and the supplementary appendix was not part of the snapshot.

## Audited Claims & Verbatim Quotes

Four sets of printed claims were audited against the canonical XML:

1. In Results (`cesec120`), regarding the overlap sensitivity analysis between Trials 3 and 4, the text states: "the unadjusted OR for participation within 4 weeks associated with general practice endorsement (before the reminder could have been received) was 1·06 (95% CI 0·99-1·04), which was higher than that for overall uptake (1·03, 0·95-1·11; appendix )."
2. In Table 1 (`tbl1`), the Trial 1 control arm column header prints "Standard information (n=78 791)", while the five Index of Multiple Deprivation (IMD) quintile rows in that column print 18 554 (23·5%), 18 295 (23·2%), 15 993 (20·3%), 13 469 (17·1%), and 12 660 (16·0%), with 133 missing IMD scores.
3. In Table 3 (`tbl3`), Trial 4 overall uptake reports adjusted OR 1·07 (95% CI 1·03-1·11), p=0·001.
4. In Table 3 (`tbl3`), Trial 2 most-deprived quintile uptake reports adjusted OR 0·92 (95% CI 0·86-0·98).

## Deterministic Forensic Verification

Four deterministic kernel checks were executed:

1. `chk-or-4wk-outside-ci` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`): For the printed 4-week unadjusted OR of 1.06 (95% CI 0.99-1.04), the point estimate 1.06 lies strictly above the upper bound 1.04. Even under two-decimal rounding (+/-0.005), the lower bound of the rounded point estimate (1.055) exceeds the upper bound of the rounded CI limit (1.045). The implied geometric midpoint of [0.99, 1.04] is 1.015 (asymmetry z = 3.4754). Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-t1-trial1-imd-header` (`contingency`): Summing the five non-missing IMD quintile counts in Trial 1 control yields 18 554 + 18 295 + 15 993 + 13 469 + 12 660 = 78 971, which contradicts the printed column header n=78 791 by 180 participants. Additionally, 12 660 / 78 791 = 16.068%, which rounds to 16.1% rather than the printed 16.0%. Using 78 971 yields 12 660 / 78 971 = 16.031% (16.0%). Adding the 133 missing IMD scores to 78 971 gives 79 104, matching the exact sums for Sex (40 671 + 38 433 = 79 104), Screening episode (12 410 + 24 551 + 42 143 = 79 104), and Administrative hub, as well as the Abstract total for Trial 1 (84 421 + 79 104 = 163 525). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t3-trial4-overall` (`table_ratio_and_subgroup`): Trial 4 overall adjusted OR 1.07 (1.03-1.11) reproduces cleanly with log-scale midpoint 1.069 and implied Wald p = 0.00039 against printed p=0.001. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-trial2-q5` (`table_ratio_and_subgroup`): Trial 2 quintile 5 adjusted OR 0.92 (0.86-0.98) reproduces cleanly with log-scale midpoint 0.918. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies have direct arithmetic explanations. For the 4-week unadjusted OR, if the upper CI bound 1.04 was printed with a single-digit error for 1.14, the geometric midpoint sqrt(0.99 * 1.14) = 1.062 rounds to 1.06 and preserves the prose statement that 1.06 exceeds the overall OR of 1.03. Alternatively, if 1.06 was printed instead of 1.01 or 1.02 (near the 1.015 midpoint of 0.99-1.04), the prose comparison against 1.03 would invert. For the Trial 1 control header, the printed value 78 791 is an exact two-digit transposition of the true non-missing IMD sum 78 971, and the same transposed header n=78 791 appears in both Table 1 and Table 2. All printed percentages in Table 1 for Sex, Screening episode, and Hub use 79 104 as the denominator, and all IMD percentages in that column use 78 971.

## Falsification Checks & Alternative Explanations

Before confirming either anomaly, alternative explanations were tested. For the 4-week unadjusted OR, asymmetric interval methods (such as exact or profile-likelihood CIs) cannot place an OR point estimate outside its own 95% CI, and the Methods explicitly state logistic regression with Huber-White sandwich variance estimation. For the Trial 1 control header, missing IMD scores (n=133) were checked: all other seven columns in Tables 1 and 2 set the header n equal to total N minus missing IMD scores (for example, 84 421 - 138 = 84 283 in Trial 1 intervention; 73 722 - 272 = 73 450 in Trial 2 intervention). Only Trial 1 control deviates from this identity by 180 (79 104 - 133 = 78 971 vs printed 78 791).

## Limitations & Scope of Verdict

This audit checks arithmetic consistency in the published text and Tables 1 to 3 against the JATS XML snapshot. The supplementary appendix cited in the text and the ISRCTN74121020 registry record were not included in the source snapshot. The two confirmed errors are localized reporting mistakes: neither alters the primary adjusted trial analyses in Table 3, which show no effect of the gist or narrative leaflets, higher overall uptake with GP endorsement, and reduced socioeconomic gradient with the enhanced reminder letter.
