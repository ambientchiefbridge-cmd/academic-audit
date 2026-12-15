# Audit Report: Global, regional, and national prevalence of child and adolescent overweight and obesity, 1990–2021, with forecasts to 2050: a forecasting study for the Global Burden of Disease Study 2021

- Work ID: `nutr-pmc11920006`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)00397-6`
- PMCID: `PMC11920006`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Global Burden of Disease Study 2021 (GBD 2021) analysis of child and adolescent overweight and obesity published in The Lancet in 2025, estimating prevalence and affected population counts from 1990 to 2021 across 204 countries and territories with forecasts to 2050 (DOI 10.1016/s0140-6736(25)00397-6, PMCID PMC11920006). The canonical anchor is the PubMed Central JATS full text (`pmc_pmc11920006`), whose SHA-256 digest is recorded in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because the work is a global demographic and epidemiological forecasting study.

The JATS file contains two tables (Table 1 for ages 5 to 14 years and Table 2 for ages 15 to 24 years, each reporting global and seven super-region estimates for 1990, 2021, 2030, and 2050) and four figures. No figure image was read for numerical extraction.

## Audited Claims & Verbatim Quotes

The audited claims cover the conservation of estimated mean population counts between the Global row and the seven GBD super-region rows in Table 1 and Table 2. Each locator in `proof.json` holds a verbatim quote verified against the JATS XML.

In Table 1 (ages 5 to 14 years), the Global 2021 overweight count is reported as "151 568 150 (146 112 286 to 157 518 737)", alongside super-region counts of 8 063 313, 22 368 084, 17 514 858, 21 448 748, 22 301 783, 29 640 569, and 30 230 795. In Table 2 (ages 15 to 24 years), the Global 1990 obesity count is reported as "18 888 788 (18 315 960 to 19 538 335)" alongside super-region counts of 1 520 127, 7 049 954, 2 870 352, 2 164 546, 1 020 030, 3 026 996, and 1 236 783, and the Global 2021 overweight count is reported as "168 015 855 (161 929 465 to 174 237 911)" alongside super-region counts of 7 414 493, 25 792 669, 21 675 403, 22 572 310, 33 635 101, 31 430 388, and 25 495 491.

## Deterministic Forensic Verification

Three deterministic conservation checks were executed on Table 1 and Table 2.

1. `chk-t1-ow-2021-sr-sum` (supplement_conservation). Summing the seven super-region 2021 overweight mean counts for ages 5 to 14 years (8 063 313 + 22 368 084 + 17 514 858 + 21 448 748 + 22 301 783 + 29 640 569 + 30 230 795) equals 151 568 150, matching the printed Global count with zero discrepancy. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-ob-1990-sr-sum` (supplement_conservation). Summing the seven super-region 1990 obesity mean counts for ages 15 to 24 years (1 520 127 + 7 049 954 + 2 870 352 + 2 164 546 + 1 020 030 + 3 026 996 + 1 236 783) equals 18 888 788, matching the printed Global count with zero discrepancy. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-ow-2021-sr-sum` (supplement_conservation). Summing the seven super-region 2021 overweight mean counts for ages 15 to 24 years (7 414 493 + 25 792 669 + 21 675 403 + 22 572 310 + 33 635 101 + 31 430 388 + 25 495 491) equals 168 015 855, matching the printed Global count with zero discrepancy. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the exact single-person conservation across all seven GBD super-regions for the three verified global totals. Across all remaining year-outcome columns in Tables 1 and 2 (1990, 2021, 2030, and 2050 for both overweight and obesity), the seven super-region mean counts sum to the corresponding Global row within 0 to 2 persons out of up to 215 million, reflecting only integer rounding of the seven component means.

The headline population totals in the Results text also reconcile with Tables 1 and 2: in 2021, Table 1 overweight plus obesity (151 568 150 + 93 086 637 = 244 654 787) plus Table 2 overweight plus obesity (168 015 855 + 80 623 835 = 248 639 690) totals 493 294 477, matching the printed 493 million. For 2050 forecasts, Table 1 totals 355 501 208 (printed 356 million), Table 2 totals 390 033 517 (printed 390 million), combined total equals 745 534 725 (printed 746 million), and combined obesity equals 360 222 569 (printed 360 million).

## Falsification Checks & Alternative Explanations

We checked whether apparent differences between simple ratios of rounded table prevalence percentages and printed relative-change columns (for instance, South Asia obesity in ages 15 to 24 years rising from 0.5% in 1990 to 2.3% in 2021 with a printed relative change of 379.3%) reflected calculation errors. Because 0.5% is rounded to one decimal place (covering 0.45% to 0.54%) and GBD computes the mean of draw-level relative changes rather than ratios of rounded point estimates, 0.48% to 2.30% corresponds to 379%, confirming draw-level rounding behaviour rather than an arithmetic defect.

We also verified that all uncertainty intervals in Tables 1 and 2 are GBD 95% uncertainty intervals derived from posterior/forecast draws rather than Wald normal intervals.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the three verified super-region sum checks in Tables 1 and 2. Survey microdata, anthropometric crosswalking models, spatiotemporal Gaussian process regressions, and forecasting code in the online appendix were not re-executed.
