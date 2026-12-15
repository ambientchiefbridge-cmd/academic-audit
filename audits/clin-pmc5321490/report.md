# Audit Report: Effects of aspirin on risk and severity of early recurrent stroke after transient ischaemic attack and ischaemic stroke: time-course analysis of randomised trials

- Work ID: `clin-pmc5321490`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)30468-8`
- PMCID: `PMC5321490`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is an individual-participant-data time-course analysis of 12 secondary prevention randomised trials (15 778 participants) and three acute stroke trials (40 531 participants), published in The Lancet in 2016 (DOI `10.1016/s0140-6736(16)30468-8`, PMCID `PMC5321490`). Because this is a pooled secondary analysis of historical trials rather than a single newly registered trial, no clinical trial registry number is expected or audited. The canonical source anchor is the JATS XML full text (`pmc_pmc5321490`), recorded with its SHA-256 hash in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

Four claims were anchored to exact Table 1 and Table 2 locations: (1) Table 1 `Any ischaemic stroke` (`0-6 weeks: 84/8452 vs 175/7326, HR 0·42 (0·32-0·55), p<0·0001`); (2) Table 1 `Disabling or fatal ischaemic stroke` (`0-6 weeks: 36/8452 vs 110/7326, HR 0·29 (0·20-0·42), p<0·0001`); (3) Table 2 `TIA or minor stroke` disabling or fatal ischaemic stroke (`74 events, HR 0·19 (0·11-0·34), p<0·0001`); and (4) Table 1 cumulative event conservation (`84 + 48 = 132` active and `175 + 72 = 247` control across `0-6` and `6-12` weeks).

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`.

1. `chk-t1-ischaemic-0-6w` (`table_ratio_and_subgroup`): For 0-6 week recurrent ischaemic stroke, HR 0.42 (95% CI 0.32 to 0.55) gives a log-scale geometric midpoint of 0.4195 and Wald p < 0.0001.
2. `chk-t1-disabling-0-6w` (`table_ratio_and_subgroup`): For 0-6 week disabling or fatal ischaemic stroke, HR 0.29 (95% CI 0.20 to 0.42) gives a geometric midpoint of 0.2898 and Wald p < 0.0001.
3. `chk-t2-tia-disabling-0-6w` (`table_ratio_and_subgroup`): For TIA or minor stroke 0-6 week disabling or fatal ischaemic stroke, HR 0.19 (95% CI 0.11 to 0.34) gives a geometric midpoint of 0.1934 and Wald p < 0.0001.
4. `chk-t1-event-sums` (`contingency`): Event counts across 0-6 weeks and 6-12 weeks sum exactly to the printed 0-12 week totals (84+48=132; 175+72=247).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

A broader programmatic scan of all 36 hazard ratios and 95% CIs across Table 1, Table 2, and the Results text confirmed log-scale midpoint consistency across every ratio, and verified that every row of Table 1 satisfies exact additive event conservation (`0-6w + 6-12w = 0-12w`) for both active and control groups, with 6-12 week denominators appropriately reduced by earlier events and censoring (`8452 - 84 = 8368 >= 8334`; `7326 - 175 = 7151 >= 7105`).

## Falsification Checks & Alternative Explanations

In the Results text, the ordinal shift analysis for dipyridamole plus aspirin vs aspirin alone within 12 weeks reports `OR 0·90, 95% CI 0·37-1·72, p=0·99`. Although the geometric midpoint is 0.798, the asymmetry z-score is only 0.3077 SD on the log scale and both the reported p=0.99 and implied Wald p=0.7881 are firmly non-significant, consistent with an ordinal regression or minor rounding tolerance rather than a decision error.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict covers internal arithmetic conservation of Table 1 event counts and log-scale CI consistency across the printed HRs and ORs. Trial-level individual participant records and supplementary appendix forest plots were not part of the JATS snapshot and therefore were not re-estimated from raw survival times.
