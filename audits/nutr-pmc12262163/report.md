# Audit Report: Estimating the effect of maternal viral load on perinatal and postnatal HIV transmission

- Work ID: `nutr-pmc12262163`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00765-2`
- PMCID: `PMC12262163`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a systematic review and meta-analysis of 147 studies (82 723 mother-child pairs) quantifying perinatal and postnatal HIV transmission risks across maternal HIV viral load (mHVL) thresholds, registered on PROSPERO (`CRD42019146768`). The canonical anchor is the JATS full-text XML (`pmc_pmc12262163`), hashed in `source_snapshot.json`. No ClinicalTrials.gov identifier is linked. The XML contains four tables (`tbl1` through `tbl4`) and one PRISMA flow diagram (`fig1`). Precheck reference lookups returned HTTP 429, so external DOI checks were not run.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to `pmc_pmc12262163`. First, Table 1 (`tbl1`) reports perinatal transmission for mHVL 50-999 copies per mL as `17` studies, `3610` participants, `44` events (`1·3% [1·0-1·7]`) for all mother-child pairs irrespective of maternal antiretroviral therapy (ART) use, versus `12` studies, `3560` participants, `46` events (`1·4% [1·0-1·8]`) when limited to mother-child pairs with maternal ART use at birth. Second and third, Table 2 (`tbl2`) reports adjusted relative risk `6·3 (3·9-10·3), p<0·0001` for 50-999 copies per mL and unadjusted relative risk `23·6 (14·6-37·9), p<0·0001` for >=1000 copies per mL versus <50 copies per mL. Fourth, Table 3 (`tbl3`) reports caesarean versus vaginal transmission at <50 copies per mL (`10/7062 [0·1%]` vs `10/4870 [0·2%]`). Fifth, Table 4 (`tbl4`) reports monthly postnatal transmission relative risk `6·3 (1·2-34·6), p=0·034` for >=50 versus <50 copies per mL.

## Deterministic Forensic Verification

1. `chk-t1-50-999-art-subset-events` (`supplement_conservation`): In Table 1's 50-999 copies per mL row, the ART-at-birth subset reports 46 transmission events against 44 events in the unrestricted pool, a negative deficit of -2 events (`46 > 44`). Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. `chk-t2-adj-rr-50-999` (`table_ratio_and_subgroup`): The geometric midpoint of 3.9 and 10.3 is 6.338, matching 6.3 and `p<0·0001`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-adj-rr-ge1000` (`table_ratio_and_subgroup`): The geometric midpoint of 14.6 and 37.9 is 23.523, matching 23.6 and `p<0·0001`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-caesarean-lt50-pcts` (`contingency`): Rates `10/7062 = 0.142%` and `10/4870 = 0.205%` reproduce the printed 0.1% and 0.2% at one decimal. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-postnatal-rr-50` (`table_ratio_and_subgroup`): The geometric midpoint of 1.2 and 34.6 is 6.444, whose one-decimal bound-rounding interval overlaps 6.3 and agrees with `p=0·034`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across nine of Table 1's ten mHVL rows, restricting from all mother-child pairs to maternal ART use at birth reduces the study count, participant count, and event count monotonically (for example, <50 copies per mL moves from 56 studies, 20 002 pairs, and 44 events to 48 studies, 18 246 pairs, and 41 events). Only in the 50-999 copies per mL row does the restriction remove 5 studies and 50 pairs (`3610` to `3560`) while increasing events from `44` to `46`. Note also that the adjacent `<50 copies per mL` overall row prints the identical event count `44`, whereas the narrower `50-399 copies per mL` overall row prints `49` events across `3587` pairs (`10` studies), suggesting that `44` in the 50-999 overall row may be lower than the true sum or that study-level inclusion differed between panels.

## Falsification Checks & Alternative Explanations

Methods state that overlapping studies from the same cohort over the same time period were deduplicated by retaining the study with the largest participant count, and Results explicitly describe the right-hand Table 1 panel as `"When limited to women receiving ART at birth"`. Under subset restriction of the same studies, `46` events cannot arise inside a subset of `44` total events. An alternative explanation is that an ART-only publication from a shared cohort reported more events than the broader publication selected for the overall column, though no footnote in `tbl1` documents non-nested cohorts between columns. Separately, all 18 rows of Table 3 percentages and ratios and all Table 2 and Table 4 log-scale midpoints were verified clean; however, Table 2 prints an unusually narrow adjusted confidence interval for `>=400` vs `<400 copies per mL` (`8·0 [7·9-8·1]`, compared with unadjusted `8·1 [6·3-10·5]`), which is recorded as an uncounted observation because its bounds are log-symmetric around 8.0.

## Limitations & Scope of Verdict

This audit evaluates summary counts, percentages, and relative-risk intervals printed in Tables 1 to 4 of `pmc_pmc12262163`. Study-level extraction sheets and the Meta XL double-arcsine pooling inputs in the online appendix were not available in the XML snapshot. The verdict `FINDING_CONFIRMED` applies strictly to the Table 1 `50-999 copies per mL` event-conservation contradiction (`46 > 44`) while the core clinical findings at `<50` and `>=1000` copies per mL remain intact.
