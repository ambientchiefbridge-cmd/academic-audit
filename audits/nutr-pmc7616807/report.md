# Audit Report: The 2021 report of the Lancet Countdown on health and climate change: code red for a healthy future

- Work ID: `nutr-pmc7616807`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01787-6`
- PMCID: `PMC7616807`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the sixth annual Lancet Countdown report tracking global health and climate change indicators in 2021 (DOI 10.1016/s0140-6736(21)01787-6, PMCID PMC7616807, 1884 citations in the catalog). The sole canonical source anchor in `source_snapshot.json` is the full-text JATS XML file (`pmc_pmc7616807`) retrieved from NCBI PMC and verified by SHA-256 hash. No ClinicalTrials.gov identifier applies because this work is a global multi-indicator observational monitoring report rather than a clinical trial. The JATS XML contains 74 sections, 6 boxed panels, 24 figure captions, and 0 XML `<table-wrap>` elements, so all audited numeric claims come directly from indicator text paragraphs.

## Audited Claims & Verbatim Quotes

Five quantitative claims across four indicator sections were audited against exact arithmetic conservation and analytical p-value formulas:

1. Indicator 2.1.2 (`.//sec[@id='S29']`): "Although 45 (49%) of 91 countries disclosed they had done a climate change and health vulnerability and adaptation assessment, only 8 (19%) of these countries reported that the findings strongly influenced the allocation of human and financial resources. In comparison, 17 (56%) of 43 countries reported that the findings strongly informed the development of health policies and programmes."
2. Indicator 5.3 (`.//sec[@id='S66']`): "The large majority of reports refer to health (1742 [84%] of 2029 reports in 2020) and climate change (1547 [75%] reports in 2020) as separate topics. Only a minority of reports referred to the health dimensions of climate change (791 [38%] in 2020)."
3. Indicator 1.2.1 (`.//sec[@id='S15']`): "Overall, 134 (72·4%) of 185 countries had an increase in wildfire exposure in 2017–20 compared with 2001–04. But this increase was unequal—27 (83%) of 32 low HDI countries had an increase in wildfire exposure compared with 40 (62·5%) of 64 very high HDI countries."
4. Indicator 1.3.1 (`.//sec[@id='S19']`): "However, the high HDI country group had the greatest increase in suitable coastline area during this period, at a rate of almost an additional 1% of their coastline area becoming suitable each year (coefficient of determination=0·78; df=15; p<0·01)."

## Deterministic Forensic Verification

Five deterministic kernel checks were executed:

1. `chk-ind212-policy-17-of-43` (`contingency`): Evaluating `17 / 43` yields `39.5349%`, which rounds to `40%` at zero decimals rather than the printed `56%` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
2. `chk-ind53-gccop-1742-of-2029` (`contingency`): Evaluating the three 2020 UN Global Compact Communication on Progress (GCCOP) counts against the stated denominator of `2029` reports yields `1742 / 2029 = 85.86%` (rounds to `86%` vs printed `84%`), `1547 / 2029 = 76.24%` (rounds to `76%` vs printed `75%`), and `791 / 2029 = 38.98%` (rounds to `39%` vs printed `38%`) (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
3. `chk-ind121-wildfire-27-of-32` (`contingency`): In the 2x2 HDI comparison (`[[27, 5], [40, 24]]`), `40 / 64 = 62.50%` matches the printed `62.5%`, whereas `27 / 32 = 84.375%` rounds to `84%` rather than the printed `83%` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
4. `chk-ind121-wildfire-global-134-of-185` (`contingency`): `134 / 185 = 72.4324%`, which rounds to the printed `72.4%` (`REPRODUCED_CLEAN`).
5. `chk-ind131-vibrio-r2-078` (`nhst`): From `R^2 = 0.78` (`|r| = 0.88318`) and `df = 15` (17 annual points from 2003 to 2019 minus 2 parameters), `t = 7.2926` and two-sided `p = 2.64e-6`, consistent with `p < 0.01` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `17 (56%) of 43`, the gap is 16.47 percentage points. Exhaustive integer-denominator search shows that no integer denominator produces `56%` for a numerator of `17` (`17/30 = 56.67%` rounds to `57%`; `17/31 = 54.84%` rounds to `55%`). Reproducing `56%` out of `43` requires `24` countries (`24/43 = 55.81%`). For the GCCOP counts in Indicator 5.3, all three printed percentages (`84%`, `75%`, `38%`) are lower than the ratios over `2029` (`85.86%`, `76.24%`, `38.98%`). Solving `1742 / N = 0.84`, `1547 / N = 0.75`, and `791 / N = 0.38` points to a shared unprinted denominator between `2067` and `2076` (for example `N = 2074`, where `1742/2074 = 83.99%`, `1547/2074 = 74.59%`, and `791/2074 = 38.14%`), suggesting a 45-report gap between the printed `2029` total and the denominator used to compute the three percentages. For `27 (83%) of 32`, `27/32 = 84.38%` rounds to `84%`, and no integer denominator yields `83%` for count `27` (`27/33 = 81.82%` rounds to `82%`).

## Falsification Checks & Alternative Explanations

In Indicator 2.1.2, `8 (19%) of these countries` precedes `17 (56%) of 43 countries`. Because `8 / 43 = 18.60%` rounds to `19%` (whereas `8 / 45 = 17.78%` rounds to `18%`), `43` appears to be the subquestion respondent denominator out of the `45` countries that completed an assessment, leaving `17` vs `56%` unexplained by denominator choice. In Indicator 5.3, no alternative subgroup denominator is mentioned in the text, and the error affects all three reported proportions simultaneously. In Indicator 1.2.1, even replacing `32` with `33` (the low-HDI count cited in Indicator 2.3.1) yields `27 / 33 = 81.8%`, which still does not match `83%`.

One minor formatting reversal was observed but not counted as an error: in Indicator 1.1.5, the 2020 negative sentiment change is printed as `0·20 (95% CI 0·31–0·08)`, which places the upper bound before the lower bound while the midpoint `(0.08 + 0.31) / 2 = 0.195` rounds to `0.20`.

## Limitations & Scope of Verdict

This audit covers only the JATS XML full text and does not inspect Appendix 5 or the external WHO/GCCOP/Copernicus input datasets. The `FINDING_CONFIRMED` verdict applies strictly to the three arithmetic mismatches in Indicators 1.2.1, 2.1.2, and 5.3; the remaining checked indicators and regression statistics in the report reproduced cleanly.
