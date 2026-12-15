# Audit Report: Study of mirtazapine for agitated behaviours in dementia (SYMBAD): a randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc8546216`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01210-1`
- PMCID: `PMC8546216`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the SYMBAD randomised, double-blind, placebo-controlled trial of mirtazapine for agitated behaviours in dementia published in The Lancet (DOI `10.1016/s0140-6736(21)01210-1`), audited under the clinical-trials track. Canonical source anchors are the Europe PMC JATS full-text XML (`pmc_pmc8546216`) and ClinicalTrials.gov record `NCT03031184` (`ctgov_nct03031184`), with SHA-256 digests recorded in `source_snapshot.json`. Between January 26, 2017, and March 6, 2020, 204 participants were randomly assigned to mirtazapine (`n=102`) or placebo (`n=102`) after discontinuation of a third carbamazepine arm (`n=40`), which is explicitly disclosed in Protocol changes.

## Audited Claims & Verbatim Quotes

Six claims were anchored verbatim in the canonical XML: (1) Table 3 6-week Zarit Carer Burden Inventory, `"Zarit Carer Burden Inventory 46 34·7 (16·3) 49 29·4 (13·9) 5·35 (0·82 to 11·53) 3·76 (−0·30 to 7·83) 0·069"`; (2) Table 3 6-week NPI carer distress subscore, `"NPI carer distress subscore 78 11·5 (1·1) 84 10·2 (8·8) 1·37 (−1·45 to 4·19) 1·48 (−0·78 to 3·73) 0·199"`; (3) Table 2 primary 12-week CMAI outcome, `"12-week primary outcome Agitation: CMAI 79 61·4 (22·6) 87 60·8 (21·8) 0·59 (−6·22 to 7·40)"`; (4) 16-week mortality Fisher exact test (`7` vs `1` deaths, `p=0·065`); (5) Table 1 baseline characteristics; and (6) registration alignment with `"NCT03031184"`.

## Deterministic Forensic Verification

1. `chk-t3-6w-zarit-ci` (`regression_consistency`): For the 6-week unadjusted Zarit Carer Burden Inventory difference (`n=46`, mean `34.7`, SD `16.3` vs `n=49`, mean `29.4`, SD `13.9`), the pooled-SD standard error is `3.1018` (`df=93`), yielding a 95% confidence interval of `(-0.81 to 11.51)` around `5.35` (or `-0.83 to 11.53` with unrounded inputs). The printed CI `(0·82 to 11·53)` omits the negative sign on `-0·82`, causing the interval to exclude zero (`reported_crosses_zero = False` vs `expected_crosses_zero = True`). Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
2. `chk-t3-6w-npi-sd` (`regression_consistency`): For the 6-week NPI carer distress subscore (`n=78`, mean `11.5`, SD `1.1` vs `n=84`, mean `10.2`, SD `8.8`), the pooled-SD standard error under `SD=1.1` is `1.0038` (`df=160`), yielding an expected 95% CI of `(-0.61 to 3.35)` versus the printed `(-1.45 to 4.19)`. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
3. `chk-t2-12w-cmai-unadj` (`regression_consistency`): For the primary 12-week CMAI outcome (`79` vs `87`), the pooled-SD standard error (`3.4487`, `df=164`) reproduces the printed unadjusted CI `(-6.22 to 7.40)` to two decimal places. Verdict: `REPRODUCED_CLEAN`.
4. `chk-mortality-fisher` (`contingency`): Exact two-sided Fisher test for `7/102` vs `1/102` deaths yields `p=0.06497`, matching printed `0·065`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Across nine Table 1 baseline variables, the correlation-adjusted Carlisle-Stouffer test yields `Z=0.6212` (`p=0.5345`), consistent with proper randomisation. Verdict: `REPRODUCED_CLEAN`.
6. `chk-registry-nct03031184` (`registry_diff`): Submission (`2017-01-03`) aligned with study start (`2017-01`), primary CMAI outcome matches, analyzed `204` aligns with `207` (`ratio 0.9855`), and carbamazepine arm closure is disclosed. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all other 18 unadjusted mean-difference rows in Table 2 and Table 3 (`12-week CMAI`, `6-week CMAI`, `6-week MMSE`, `12-week Zarit`, and all remaining secondary outcomes), the pooled-SD two-sample t-interval (`md +/- t_{0.975, n1+n2-2} * se_pool`) matches every printed CI to within `0.02`. Only the two 6-week Table 3 rows diverge: in Zarit Carer Burden Inventory, restoring the negative sign (`-0.82 to 11.53`) gives exact symmetry (`5.35 - (-0.82) = 6.17`, `11.53 - 5.35 = 6.18`) and reconciles with `p=0.069`; in NPI carer distress, the printed half-width `2.82` (`se=1.428`) implies an SD near `9.3` for the mirtazapine group rather than `1.1`, consistent with baseline (`8.6`) and 12-week (`8.6`) SDs and suggesting a dropped digit (`1.1` vs e.g. `9.1` or `10.1`).

## Falsification Checks & Alternative Explanations

Using unequal-variance Welch SEs (`sqrt(s1^2/n1 + s2^2/n2) = 3.117` for Zarit and `0.968` for NPI distress) yields almost identical expected CIs (`[-0.84, 11.54]` and `[-0.55, 3.29]`), confirming the mismatches are independent of equal-variance assumptions. Additionally, in Table 2 (`6-week secondary outcomes`, `Cognition: standardised MMSE`), the adjusted mean difference prints `−0·14 (−1·17 to 1·45)`, whose midpoint is `+0.14` rather than `-0.14` (a sign discrepancy relative to its bounds); because the model-adjusted SE is not printed, this observation is noted neutrally rather than counted as a check.

## Limitations & Scope of Verdict

This audit checks printed summary tables and registry metadata in the canonical JATS XML without access to individual participant-level trial data or the NIHR monograph. The two Table 3 6-week typographical errors do not affect the primary 12-week CMAI null result, the 16-week mortality comparison, or the 12-week carer outcomes.
