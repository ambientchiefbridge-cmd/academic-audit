# Audit Report: Mortality due to low-quality health systems in the universal health coverage era: a systematic analysis of amenable deaths in 137 countries

- Work ID: `nutr-pmc6238021`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31668-4`
- PMCID: `PMC6238021`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a systematic analysis of amenable mortality across 137 low-income and middle-income countries (LMICs) using 2016 Global Burden of Disease data and household utilisation surveys, published in The Lancet in November 2018 (DOI 10.1016/s0140-6736(18)31668-4; online version corrected September 20, 2018). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc6238021`), whose SHA-256 hash is recorded in `source_snapshot.json`. No ClinicalTrials.gov trial registration applies.

The JATS XML contains two tables (`tbl1` listing 61 amenable conditions and age ranges, and `tbl2` partitioning avertable and amenable deaths across 17 GBD regions and the LMIC total), a Research in context panel (`cetextbox10`), and two figures. No figure image was digitized.

## Audited Claims & Verbatim Quotes

Four contingency claims were anchored verbatim in the JATS XML:

1. Table 2 Total row (`tbl2`): 7 001 198 preventable deaths, 8 647 323 amenable deaths, 5 047 330 (58.3%) poor-quality service deaths, and 3 599 993 (41.6%) non-utilisation deaths.
2. Research in context panel (`cetextbox10`): statement that 56% of avertable deaths are amenable to good health care, juxtaposed with Table 2 totals (8 647 323 of 15 648 521) and the subsequent paragraph's 55% figure.
3. Table 2 regional rows (`tbl2`): Central Asia (74 880 [63.1%] and 43 715 [36.9%] of 118 595) and Central Europe (41 779 [78.8%] and 11 235 [21.2%] of 53 014).
4. Results cardiovascular disease share (`cesec80`): 2 358 000 of 2 817 000 amenable cardiovascular deaths (84%) attributed to poor-quality services.

## Deterministic Forensic Verification

Two checks confirmed minor percentage-rounding discrepancies (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and two checks returned `REPRODUCED_CLEAN`:

1. `chk-t2-total-poor-quality-pct` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`). In Table 2's Total row, 5 047 330 poor-quality deaths plus 3 599 993 non-utilisation deaths equals 8 647 323 amenable deaths. However, 5 047 330 / 8 647 323 equals 58.3687% (derived), which rounds to 58.4% at one decimal place rather than the printed 58.3%. Combined with 41.6% (3 599 993 / 8 647 323 = 41.6313%), the printed Total percentages sum to 99.9% rather than 100.0%.
2. `chk-panel-amenable-share-56-vs-55` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`). In Research in context ("Implications of all the available evidence"), paragraph 3 prints 56% for amenable deaths divided by avertable deaths, whereas the following paragraph and Discussion both print 55%. Using Table 2 totals, 8 647 323 / (7 001 198 + 8 647 323) = 55.2597% (derived), which rounds to 55%.
3. `chk-t2-regions-clean` (`contingency` -> `REPRODUCED_CLEAN`). Central Asia and Central Europe row counts sum exactly to their amenable totals and reproduce all four percentages (63.1%, 36.9%, 78.8%, 21.2%).
4. `chk-res-cvd-amenable-pct` (`contingency` -> `REPRODUCED_CLEAN`). Cardiovascular poor-quality deaths (2 358 000 / 2 817 000 = 83.71%, derived) round cleanly to the printed 84%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 17 regional rows in Table 2, every printed percentage matches standard half-up rounding to one decimal place and every regional pair sums to 100.0%. Five regional rows (Central sub-Saharan Africa, Oceania, South Asia, Southeast Asia, and Southern Latin America) show a 1-death difference between `poor_quality + non_utilisation` and `amenable` (and regional non-utilisation deaths sum to 3 599 992 vs Total 3 599 993), reflecting integer rounding of continuous country-level modeled death totals. Testing whether underlying unrounded country values could shift 5 047 330 / 8 647 323 below 58.35% shows that at least 1600 deaths of net downward shift would be required, whereas rounding 137 countries to the nearest integer induces at most 68.5 deaths of worst-case boundary uncertainty (yielding a minimum possible ratio of 58.3674%, still rounding to 58.4%).

## Falsification Checks & Alternative Explanations

Uniform truncation instead of rounding cannot explain Table 2, because multiple regional rows round upward (for example, Central Asia non-utilisation 36.861% prints as 36.9%, Caribbean poor-quality 68.266% prints as 68.3%, and South Asia non-utilisation 35.557% prints as 35.6%). Similarly, in Research in context, the 56% value cannot arise from the rounded Results figures (8.6 / 15.6 = 55.13%, derived) and directly conflicts with 55% in the adjacent paragraph and Discussion. Neither discrepancy affects the paper's headline findings or death counts.

## Limitations & Scope of Verdict

This audit is limited to deterministic arithmetic checks on printed counts and percentages in the corrected JATS XML. It does not re-estimate GBD 2016 case-fatality rates or survey-imputed health-care utilisation models, and both confirmed findings represent minor rounding or panel-text inconsistencies (`does_not_affect_headline`) rather than errors in the underlying mortality estimates.
