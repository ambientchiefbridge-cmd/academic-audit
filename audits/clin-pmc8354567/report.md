# Audit Report: Inhaled budesonide for COVID-19 in people at high risk of complications in the community in the UK (PRINCIPLE): a randomised, controlled, open-label, adaptive platform trial

- Work ID: `clin-pmc8354567`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01744-x`
- PMCID: `PMC8354567`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the PRINCIPLE inhaled budesonide trial report published in The Lancet in 2021 (DOI `10.1016/s0140-6736(21)01744-x`, PMCID `PMC8354567`, cited 306 times). The canonical anchor is the JATS full-text XML (`pmc_pmc8354567`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial is registered at ISRCTN (`ISRCTN86534580`). Enrolment into the platform began on April 2, 2020, and randomisation to the inhaled budesonide group ran from Nov 27, 2020, to March 31, 2021.

Values in this section are printed unless labelled otherwise. Across the platform, 38 520 patients were screened and 4700 were randomly assigned to budesonide (n=1073), usual care alone (n=1988), or other treatments (n=1639). Among SARS-CoV-2-positive participants in the primary analysis population, 833 were assigned to budesonide and 1126 to usual care; in the concurrent randomisation population, 833 were assigned to budesonide and 886 to usual care. The JATS file contains three tables and three figures. No figure image was read, and no supplementary appendix file was parsed.

## Audited Claims & Verbatim Quotes

Six quantitative claims from Table 1 and Table 3 were audited against verbatim JATS locators stored in `proof.json`. In Table 1, the primary-population sex row reads `"Sex Female 429 (52%) 586 (52%) 429 (51%) 455 (51%) Male 404 (48%) 540 (48%) 404 (48%) 431 (49%)"`. In Table 3, the WHO ordinal scale reads `"Not admitted to hospital 715/787 (91%) 701/799 (88%) 0·73 (0·53 to 1·01)"`, and the intensive care unit row reads `"Intensive care unit admission 10/771 (1%) 21/779 (3%) 0·48 (0·23 to 1·01) § 0·068"`. Three adjusted treatment-effect ratios in Table 3 were audited: early sustained recovery `"251/781 (32%) 173/794 (22%) 1·48 (1·26 to 1·75) * <0·0001"`, time to sustained recovery `"1·39 (1·21 to 1·59) † <0·0001"`, and oxygen administration `"50/774 (7%) 73/785 (9%) 0·69 (0·49 to 0·98) * 0·039"`.

## Deterministic Forensic Verification

Six deterministic checks were run and all six returned `REPRODUCED_CLEAN`.

1. `chk-t1-sex-by-arm` (`contingency`). Primary-population sex counts sum to 833 (429 + 404) and 1126 (586 + 540), totalling 1959, and all four primary-population percentages (52%, 48%, 52%, 48%) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-who-ordinal` (`contingency`). The six mutually exclusive WHO ordinal scale rows sum to 787 (715 + 17 + 36 + 0 + 13 + 6) for budesonide and 799 (701 + 21 + 56 + 1 + 10 + 10) for usual care, matching the concurrent secondary-outcome denominators. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-icu-admission` (`contingency`). Intensive care unit admissions (10/771 vs 21/779) yield a derived two-sided Fisher exact p value of 0.0679, matching the printed unadjusted p = 0.068 at three decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-rr-early-recovery` (`table_ratio_and_subgroup`). The geometric midpoint of 1.26 and 1.75 is 1.4849, consistent with the printed adjusted RR of 1.48, and the implied Wald p < 0.0001 agrees with the printed p < 0.0001. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-hr-sustained-recovery` (`table_ratio_and_subgroup`). The geometric midpoint of 1.21 and 1.59 is 1.3870, consistent with the printed adjusted HR of 1.39, and the implied Wald p < 0.0001 agrees with the printed p < 0.0001. Verdict: `REPRODUCED_CLEAN`.
6. `chk-t3-rr-oxygen` (`table_ratio_and_subgroup`). The geometric midpoint of 0.49 and 0.98 is 0.6930, matching the printed adjusted RR of 0.69, and the implied Wald p = 0.0359 agrees in direction and significance with the printed p = 0.039. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the verified contingency counts, ratio-interval midpoints, and exact Fisher test alongside the non-counted Bayesian primary models and minor rounding differences. Sensitivity to 2-decimal rounding in the three Table 3 ratios is small: the derived bound-rounding interval around the geometric midpoint covers each printed ratio, and all three Wald p values agree with the printed adjusted p values on the alpha = 0.05 decision boundary.

## Falsification Checks & Alternative Explanations

Two minor percentage formatting differences appear in the printed tables and were evaluated for alternative explanations before deciding they do not represent substantive errors. First, in Table 1, column 1 (`Primary analysis population`, n=833) and column 3 (`Concurrent randomisation analysis population`, n=833) describe the exact same 833 budesonide participants with identical integer counts, yet column 1 rounds four `.5x%` values up (`429/833 = 51.50% -> 52%`, `138/833 = 16.57% -> 17%`, `121/833 = 14.53% -> 15%`, `246/833 = 29.53% -> 30%`) while column 3 truncates the same four values (`51%`, `16%`, `14%`, `29%`). Second, in Table 3, `416/778` is printed as `54%` (exact 53.4704%) and `50/774` is printed as `7%` (exact 6.4599%); both correspond to double-rounding through one decimal place (`53.47% -> 53.5% -> 54%` and `6.46% -> 6.5% -> 7%`). Neither affects any numerator, denominator, relative risk, or p value.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers only the six verified Table 1 and Table 3 checks. The coprimary endpoints in Table 2 (time to first self-reported recovery and 28-day COVID-19-related hospital admission or death) report Bayesian piecewise exponential and logistic model posterior medians with 95% Bayesian credible intervals (`95% BCI`), which are intentionally asymmetric and depend on patient-level covariates not present in the JATS XML, so they were not subjected to frequentist log-symmetry checks. Prospective registration at ISRCTN (`ISRCTN86534580`) is noted without a cached registry JSON file.
