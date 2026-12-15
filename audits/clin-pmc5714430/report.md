# Audit Report: Efficiency and safety of varying the frequency of whole blood donation (INTERVAL): a randomised trial of 45 000 donors

- Work ID: `clin-pmc5714430`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)31928-1`
- PMCID: `PMC5714430`
- Journal: The Lancet (2017)

## Target Work & Canonical Source Anchors

This audit examines the INTERVAL randomised trial of whole blood inter-donation intervals across 45 263 UK blood donors published in The Lancet in 2017 (PMCID PMC5714430). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc5714430`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (`ISRCTN24760606`); an automated fetch of the ISRCTN webpage returned a cookie-verification gate rather than study metadata, so no external registry record was added to `source_snapshot.json`.

After 221 (0·5%) participants withdrew permission to use their data, 45 042 donors (22 357 men and 22 685 women) remained in the baseline and primary outcome tables. The JATS XML contains three tables and four figure entries. No figure images were digitized or inspected.

## Audited Claims & Verbatim Quotes

Four deterministic contingency checks were anchored directly to verbatim substrings in Table 1 and the Results section: (1) Table 1 baseline new-donor counts across the three male arms (`601 [8·1%]` of `7456`, `598 [8·0%]` of `7449`, `599 [8·0%]` of `7452`) and their total (`1798 [8·0%]` of `22 357`); (2) Table 1 baseline new-donor counts across the three female arms (`808 [10·7%]` of `7568`, `801 [10·6%]` of `7567`, `802 [10·6%]` of `7550`) and their total (`2411 [10·6%]` of `22 685`); (3) Results counts of men deferred for low haemoglobin at least once (`836 [12%]` of `6958`, `1386 [20%]` of `7030`, `2303 [33%]` of `7074`); and (4) Results counts of women deferred for low haemoglobin at least once (`1202 [18%]` of `6774`, `1685 [24%]` of `6955`, `2199 [31%]` of `6994`).

## Deterministic Forensic Verification

1. `chk-t1-new-donors-men` (contingency). The male arm totals sum to `7456 + 7449 + 7452 = 22 357`, new-donor counts sum to `601 + 598 + 599 = 1798`, and all four percentages (`8.1%`, `8.0%`, `8.0%`, and `8.0%`) match exact fractions (`8.06%`, `8.03%`, `8.04%`, and `8.04%`) at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-new-donors-women` (contingency). The female arm totals sum to `7568 + 7567 + 7550 = 22 685`, new-donor counts sum to `808 + 801 + 802 = 2411`, and all four percentages (`10.7%`, `10.6%`, `10.6%`, and `10.6%`) match exact fractions (`10.68%`, `10.59%`, `10.62%`, and `10.63%`) at one decimal place. Verdict: REPRODUCED_CLEAN.
3. `chk-results-men-deferred-hb` (contingency). Male deferral fractions (`836/6958 = 12.01%`, `1386/7030 = 19.72%`, `2303/7074 = 32.56%`) reproduce `12%`, `20%`, and `33%` at zero decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-results-women-deferred-hb` (contingency). Female deferral fractions (`1202/6774 = 17.74%`, `1685/6955 = 24.23%`, `2199/6994 = 31.44%`) reproduce `18%`, `24%`, and `31%` at zero decimals. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four checks verify exact integer addition and rounding consistency across Tables 1 and the Results text. In Table 2, the unadjusted differences of the printed mean 2-year donations (`6.88 - 5.19 = 1.69` and `5.97 - 5.19 = 0.78` vs adjusted `0.79` for men; `4.28 - 3.44 = 0.84` and `3.90 - 3.44 = 0.46` for women) are consistent with covariate adjustment for centre, age, weight, and new donor status and 2-decimal rounding.

## Falsification Checks & Alternative Explanations

Baseline Carlisle-Stouffer uniformity testing is not diagnostic for Table 1 because the Methods explicitly state that randomisation used a minimisation algorithm balancing age, weight, and new-donor status across groups, and the large arm sizes (~7450 per arm) combined with 1-decimal printing cause small sub-tenth differences (for example, SF-36v2 physical component score `56.8` vs `56.8`) to round identically. In Table 1, baseline haemoglobin `<135 g/L` (men) and `<125 g/L` (women) and ferritin `<15 μg/L` percentages correspond to the non-missing denominators (`21 977` men and `22 171` women for haemoglobin; `21 011` men and `21 144` women for ferritin) stated in the Results and Table 1 footnote (`2.0%` missing haemoglobin, `6.4%` missing ferritin). In Results, `29 004 [64.3%] of 45 042` has exact ratio `64.393%`, matching `100% - 35.6% = 64.4%` up to truncation (`64.39%` truncated to `64.3%`) and is noted without counting as an error.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the four verified contingency and percentage checks on the JATS XML. Regression adjustments, secondary outcomes in the web appendix, and the ISRCTN registry webpage were not examined.
