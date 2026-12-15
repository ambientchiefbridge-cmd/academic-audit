# Audit Report: Caesarean section surgical techniques: 3 year follow-up of the CORONIS fractional, factorial, unmasked, randomised controlled trial

- Work ID: `clin-pmc4930950`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)00204-x`
- PMCID: `PMC4930950`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the 3-year follow-up of the CORONIS fractional factorial trial (ISRCTN31089967), which evaluated five pairs of caesarean section surgical techniques across 19 sites in seven countries (13 153 of 15 633 eligible women followed up). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4930950`), recorded with its SHA-256 digest in `source_snapshot.json`. All checks use the printed XML text and Tables 1 to 5; Figures 1 to 5 and the supplementary appendix were not part of the snapshot.

## Audited Claims & Verbatim Quotes

Five claims were verified from Tables 1, 2, and 4:

1. Table 1 (`tbl1`) reports abdominal hernias for blunt vs sharp abdominal entry as "23/3878 (<1%) 35/3873 (<1%) 0·66 (0·39-1·11)".
2. Table 1 (`tbl1`) reports known deaths or serious morbidity of CORONIS children as "244/4725 (5%) 249/4772 (5%) 0·99 (0·83-1·17)".
3. Table 2 (`tbl2`) reports involuntary infertility for exterior vs intra-abdominal uterine repair as "109/4092 (3%) 121/4136 (3%) 0·91 (0·71-1·18)".
4. Table 4 (`tbl4`) reports pelvic pain for closure vs non-closure of the peritoneum as "205/4036 (5%) 231/4087 (6%) 0·90 (0·75-1·08)".
5. Table 4 (`tbl4`) reports involuntary infertility for closure vs non-closure of the peritoneum as "85/4036 (2%) 107/4087 (3%) 0·80 (0·61-1·06)".

## Deterministic Forensic Verification

Five deterministic checks were executed:

1. `chk-t1-hernia-rr` (`table_ratio_and_subgroup`): Adjusted RR 0.66 (95% CI 0.39-1.11) yields a log-scale midpoint of 0.658 (asymmetry z = 0.0117). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-child-rr` (`table_ratio_and_subgroup`): Adjusted RR 0.99 (95% CI 0.83-1.17) yields a log-scale midpoint of 0.985 (asymmetry z = 0.0527). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-infertility-pct` (`contingency`): Involuntary infertility proportions 109/4092 (2.66%) and 121/4136 (2.93%) both round to 3% at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-pelvic-pain-pct` (`contingency`): Pelvic pain proportions 205/4036 (5.08%) and 231/4087 (5.65%) round to 5% and 6% at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-infertility-rr` (`table_ratio_and_subgroup`): Adjusted RR 0.80 (95% CI 0.61-1.06) yields a log-scale midpoint of 0.804 (asymmetry z = 0.0363). Verdict: `REPRODUCED_CLEAN`.

In addition, all remaining printed adjusted risk ratios and 95% CIs across Tables 1 to 5 were verified by script for log-midpoint symmetry and bound containment; none showed any impossibility.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five counted checks depend solely on printed counts, denominators, and adjusted risk ratio intervals. For every adjusted risk ratio checked across Tables 1 to 5, the log-scale midpoint falls within 0.026 units (and 0.06 standard errors) of the printed point estimate, consistent with log-binomial regression confidence intervals rounded to two decimal places.

## Falsification Checks & Alternative Explanations

Four minor discrepancies in the text and Table 3 were checked and retained as uncounted observations rather than defect findings:

1. In Table 3 (`tbl3`), double-closure non-instrumental vaginal delivery prints 288/1646 (18%), where exact 288/1646 = 17.497% (0.003 percentage points below the 17.5% half-integer threshold, possibly adjusted so the four delivery categories sum to 100%: 18% + <1% + 65% + 17%).
2. In Table 3 (`tbl3`), single-closure all caesarean sections prints 1312/1630 (81%), where exact 1312/1630 = 80.491% (0.009 percentage points below 80.5%, matching the sum of the rounded pre-labour 63% and in-labour 18% components).
3. In Results (`cesec80`), "3328 (66%) had a repeat caesarean section" out of 4992 equals 66.67%, consistent with truncation rather than rounding.
4. In Results (`cesec80`), 13 153 followed up plus 90 opted out plus 2391 unassessed sums to 15 634 against 15 633 eligible women (+1).

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the five checked claims and the log-CI symmetry scan across Tables 1 to 5. Individual participant records, subgroup forest plots (Figures 2 to 5), registry record ISRCTN31089967, and the supplementary appendix were not verified. The four minor rounding, truncation, and +1 flow-count differences noted above are documented transparently and not counted as errors.
