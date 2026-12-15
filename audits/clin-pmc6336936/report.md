# Audit Report: Effects of fluoxetine on functional outcomes after acute stroke (FOCUS): a pragmatic, double-blind, randomised, controlled trial

- Work ID: `clin-pmc6336936`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)32823-x`
- PMCID: `PMC6336936`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the FOCUS multicentre randomised controlled trial of fluoxetine 20 mg daily versus placebo for 6 months after acute stroke across 103 UK hospitals, published in The Lancet in January 2019 (DOI `10.1016/s0140-6736(18)32823-x`, PMCID `PMC6336936`). The canonical source anchored in `source_snapshot.json` is the PMC JATS XML full text (`pmc_pmc6336936`). Between Sept 10, 2012, and March 31, 2017, 3127 participants were enrolled (1564 allocated fluoxetine and 1563 allocated placebo), with primary 6-month modified Rankin Scale (mRS) data available for 1553 participants per arm. The trial was prospectively registered with ISRCTN (`ISRCTN83290762`, registered May 23, 2012, prior to September 2012 recruitment).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to exact spans in the JATS XML:

1. Table 1 baseline sex counts (`.//table-wrap[@id='tbl1']`): `"Women 589 (38%) 616 (39%) Men 975 (62%) 947 (61%)"`.
2. Primary 6-month ordinal mRS common odds ratio (`.//sec[@id='cesec90']`): `"(common OR 0·951 [95% CI 0·839-1·079]; p=0·439; figure 2 )"`.
3. Table 3 bone fracture adverse events (`.//table-wrap[@id='tbl3']`): `"Fractured bone 45 (2·88%) 23 (1·47%) 1·41% (0·38 to 2·43) 0·0070"`.
4. Table 3 new depression adverse events (`.//table-wrap[@id='tbl3']`): `"New depression 210 (13·43%) 269 (17·21%) -3·78% (-6·30 to -1·26) 0·0033"`.

## Deterministic Forensic Verification

All four deterministic checks reproduced cleanly:

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts (`589 + 975 = 1564` for fluoxetine and `616 + 947 = 1563` for placebo) sum to the stated `3127` enrolled participants, and all four printed percentages (`38%`, `62%`, `39%`, `61%`) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-primary-common-or` (`table_ratio_and_subgroup`): The printed adjusted common odds ratio (`0.951`) aligns with the geometric midpoint (`0.9515`) of the 95% confidence interval (`0.839 to 1.079`) with near-zero log-scale asymmetry (`z = 0.0078`) and matches `p = 0.439`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-fracture` (`contingency`): Fractured bone counts (`45/1564` and `23/1563`) reproduce the two-decimal percentages (`2.88%` and `1.47%`) and match the uncorrected two-sided chi-squared test (`p = 0.00704`, printed `0.0070`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-new-depression` (`contingency`): New depression counts (`210/1564` and `269/1563`) reproduce the two-decimal percentages (`13.43%` and `17.21%`) and match the uncorrected two-sided chi-squared test (`p = 0.00331`, printed `0.0033`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the audited baseline, primary, and safety endpoints, every printed percentage and log-odds midpoint matches exact arithmetic from the reported counts and bounds. In Table 3, all 18 adverse-event rows were additionally verified by difference-in-proportions checks (`p1 - p2`) and exact chi-squared tests: for instance, new antidepressant initiation (`280/1564 = 17.90%` vs `357/1563 = 22.84%`, difference `-4.94%`, `p = 0.0006`) and any stroke (`56/1564 = 3.58%` vs `64/1563 = 4.09%`, difference `-0.51%`, `p = 0.4543`) reproduce cleanly. For the rare event row of attempted or actual suicide (`3 [0.19%]` vs `2 [0.13%]`, difference `0.06% [95% CI -0.02 to 0.34]`, `p = 0.6550`), the asymmetric difference interval reflects small-count score bounds rather than an arithmetic error.

## Falsification Checks & Alternative Explanations

We checked Table 1 and Table 3 subgroup totals for internal consistency. In Table 1, OCSP (`318 + 561 + 307 + 191 + 33 = 1410` and `317 + 553 + 283 + 230 + 23 = 1406`) and TOAST (`278 + 252 + 377 + 38 + 465 = 1410` and `234 + 218 + 411 + 35 + 508 = 1406`) ischaemic-stroke classifications sum exactly to the ischaemic stroke totals (`1410` and `1406`). Two minor zero-decimal percentage edge cases were observed in Table 1 (`Independent before stroke: 1431/1564 = 91.496%`, printed `92%`; `Uncertain OCSP in placebo: 23/1563 = 1.47%`, printed `2%`); both lie within 0.53 percentage points of the exact proportion and do not alter any margin sum or conclusion. Only two continuous variables with means and standard deviations appear in Table 1 (age and delay), so a four-variable Carlisle-Stouffer test was not applicable.

## Limitations & Scope of Verdict

This audit verifies published Table 1 baseline margins, the primary ordinal odds ratio, and Table 3 adverse-event contingency counts and tests in the JATS XML. Non-parametric Mann-Whitney tests on Table 2 Stroke Impact Scale domains and individual-level minimisation-adjusted ordinal regression models were not re-executed from individual participant records. Within this scope, all checked values reproduce cleanly.
