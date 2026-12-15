# Audit Report: Effect of early tranexamic acid administration on mortality, hysterectomy, and other morbidities in women with post-partum haemorrhage (WOMAN): an international, randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc5446563`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30638-4`
- PMCID: `PMC5446563`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the WOMAN randomised controlled trial published in The Lancet in 2017 (DOI `10.1016/s0140-6736(17)30638-4`), classified under the clinical-trials track. The canonical sources are the PubMed Central JATS full-text XML (`pmc_pmc5446563`) and the ClinicalTrials.gov study record NCT00872469 (`ctgov_nct00872469`), both hashed with SHA-256 in `source_snapshot.json`.

The trial enrolled 20 060 women with a clinical diagnosis of post-partum haemorrhage across 193 hospitals in 21 countries and randomly assigned them to receive tranexamic acid (n=10 051) or placebo (n=10 009). Primary outcome data were analysed for 20 021 women (10 036 in the tranexamic acid group and 9985 in the placebo group in Table 2; 10 032 and 9985 in Tables 3 and 4). The trial is registered under ISRCTN76912190 (registered Dec 8, 2008), ClinicalTrials.gov NCT00872469 (submitted March 30, 2009), and PACTR201007000192283.

## Audited Claims & Verbatim Quotes

Eight deterministic checks were conducted across the Abstract, Results prose, Tables 1 to 3, and the NCT00872469 registry record. Every verbatim locator is anchored in `proof.json`.

For hysterectomy, both the Summary and Results prose state: "358 [3·6%] done in the tranexamic acid group vs 351 [3·5%] in the placebo group, RR 1·02, 95% CI 0·88-1·07; p=0·84". For the composite primary endpoint of death from all causes or hysterectomy within 42 days, Table 3 prints "All patients 534/10 032 (5·3%) 546/9985 (5·5%) 0·97 (0·87-1·09) Two-sided p=0·65", whereas the Results text prints "534 [5·3%] tranexamic acid group vs 546 [5·6%] placebo group, RR 0·97, 95% CI 0·87-1·09; p=0·65". For the key secondary endpoint of death due to bleeding, Table 2 prints "Bleeding 155 (1·5%) 191 (1·9 %) 0·81 (0·65-1·00) 0·045".

## Deterministic Forensic Verification

1. `chk-rr-hysterectomy-ci` (table ratio midpoint). Evaluating the printed hysterectomy risk ratio and confidence interval (`RR 1.02, 95% CI 0.88-1.07; p=0.84`) yields a geometric midpoint of 0.970 (asymmetry z = 1.0004). Under standard log-scale interval construction, the rounding intervals for 0.88-1.07 do not overlap the rounding interval for 1.02. Verdict: `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`.
2. `chk-hysterectomy-2x2` (contingency). Using the printed 2x2 counts (358 of 10 032 vs 351 of 9985), the proportions are 3.57% (3.6%) and 3.52% (3.5%), and the uncorrected chi-square p value is 0.838 (0.84). Verdict: `REPRODUCED_CLEAN`.
3. `chk-primary-composite-table3` (contingency). In Table 3, 534/10 032 is 5.32% (5.3%), 546/9985 is 5.47% (5.5%), and the uncorrected chi-square p value is 0.649 (0.65). Verdict: `REPRODUCED_CLEAN`.
4. `chk-primary-prose-pct` (contingency). In Results prose, the placebo composite count 546 out of 9985 is printed as 5.6% rather than 5.5% (exact 5.4682%). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
5. `chk-bleeding-death-table2` (contingency). In Table 2, 155/10 036 is 1.54% (1.5%), 191/9985 is 1.91% (1.9%), and the uncorrected chi-square p value is 0.0453 (0.045). Verdict: `REPRODUCED_CLEAN`.
6. `chk-rr-bleeding-death` (table ratio midpoint). For death due to bleeding (`RR 0.81, 95% CI 0.65-1.00; p=0.045`), the geometric midpoint is 0.806 (asymmetry z = 0.0425), consistent with 0.81. Verdict: `REPRODUCED_CLEAN`.
7. `chk-baseline-carlisle-t1` (baseline Carlisle). Across six categorical baseline variables in Table 1 (delivery in hospital, type of delivery, time since delivery, placenta delivered, systolic blood pressure >=90 mm Hg, haemodynamic instability), the correlation-adjusted Stouffer p value is 0.6905. Verdict: `REPRODUCED_CLEAN`.
8. `chk-registry-nct00872469` (registry diff). ClinicalTrials.gov record NCT00872469 was submitted on 2009-03-30, before the 2009-05 study start date, and ISRCTN76912190 was registered on 2008-12-08. Registered enrollment (20 060, ACTUAL) matches 20 060 randomised and 20 021 analysed (ratio 0.9981), and the sample-size increase from 15 000 to 20 000 is disclosed in the Methods and Summary. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Recomputing the unadjusted Wald risk ratio and 95% CI directly from the printed hysterectomy 2x2 counts (`358/10 032` vs `351/9985`) yields `RR = 1.0152` (1.02) and `SE(ln RR) = 0.0738`, giving a 95% CI of `0.8785 to 1.1731` (0.88-1.17). Using `n1 = 10 036` yields `RR = 1.0148` and `95% CI 0.8781 to 1.1726` (0.88-1.17). The printed upper bound `1.07` therefore differs from the exact Wald upper bound `1.17` by a single digit (`0` for `1`), producing an interval whose log-scale midpoint (`0.97`) sits below the point estimate (`1.02`).

For the placebo composite primary endpoint (`546/9985`), the exact percentage is `5.4682%`, which rounds to `5.5%` under both half-up and half-even rounding at one decimal place. The `5.5%` figure is printed in both the Summary and Table 3, whereas the Results paragraph prints `5.6%`.

## Falsification Checks & Alternative Explanations

An asymmetric CI construction (such as profile likelihood or exact conditional bounds) could in principle shift a CI midpoint away from the point estimate, but the Statistical analysis section specifies standard risk ratios and 95% CIs without asymmetric bounds, and every other risk ratio in Tables 2, 3, and 4 is log-symmetric (for instance, `RR 0.97 [0.87-1.09]` has midpoint `0.974`). Moreover, the raw 2x2 Wald CI is `0.88-1.17` and `p=0.84` matches `chi2 p=0.838`, directly confirming that `1.07` is a typographical error for `1.17`.

For the `5.6%` prose figure, no denominator from 9742 to 9985 produces `5.6%` for count `546`; the Table 3 denominator `9985` is confirmed by the Summary and Table 3 (`5.5%`).

## Limitations & Scope of Verdict

This audit examines the JATS XML full text and NCT00872469 registry JSON; supplementary appendix files and figure images were not analysed. The overall verdict `FINDING_CONFIRMED` reflects two confirmed reporting errors: the printed upper CI bound `1.07` (instead of `1.17`) for hysterectomy in the Summary and Results, and the `5.6%` prose rounding discrepancy for `546/9985` placebo primary events. Neither error alters any significance conclusion or the trial's primary and secondary clinical findings, which all reproduce cleanly.
