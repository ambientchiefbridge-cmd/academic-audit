# Audit Report: Rapid urine-based screening for tuberculosis in HIV-positive patients admitted to hospital in Africa (STAMP): a pragmatic, multicentre, parallel-group, double-blind, randomised controlled trial

- Work ID: `clin-pmc6078909`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31267-4`
- PMCID: `PMC6078909`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the STAMP pragmatic, multicentre, double-blind randomised controlled trial of rapid urine-based tuberculosis screening in HIV-positive hospital inpatients in Malawi and South Africa (DOI 10.1016/s0140-6736(18)31267-4), registered at ISRCTN (ISRCTN71603869). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc6078909`), recorded with its SHA-256 hash in `source_snapshot.json`.

Of 4788 screened admissions, 2600 were randomly assigned (1300 per arm) and 2574 remained in the final intention-to-treat population (1287 standard-of-care, 1287 intervention; 1316 in Malawi, 1258 in South Africa). No figures were digitized and no supplementary appendix files were retrieved.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the baseline Table sex distribution (`734` women / `553` men vs `727` women / `560` men), the primary 56-day mortality endpoint (`272/1287 [21%]` vs `235/1287 [18%]`; `p=0.074`), the adjusted mortality odds ratio (`aOR 0.83, 95% CI 0.69-1.01; p=0.068`), the time-to-mortality adjusted hazard ratio (`aHR 0.86, 95% CI 0.72-1.02; p=0.086`), and tuberculosis treatment initiation during admission (`268` vs `182`, total `450`; `aHR 1.56, 95% CI 1.29-1.88; p<0.0001`). Verbatim quotes and XPath locators are stored in `proof.json`.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Sex counts sum exactly to `1287` per group (`2574` total), and all four percentages (`57%`, `43%`, `56%`, `44%`) reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-primary-mortality-56d` (`contingency`): 56-day deaths (`272` vs `235`, total `507`) yield `21.13%` (`21%`), `18.26%` (`18%`), and `19.70%` (`20%`). Exact Fisher two-sided p is `0.0743` and Yates chi-squared p is `0.0744`, matching the printed `p=0.074`. Verdict: REPRODUCED_CLEAN.
3. `chk-primary-aor` (`table_ratio_and_subgroup`): Primary `aOR 0.83` (`0.69-1.01`) has geometric midpoint `0.835` and implied Wald p `0.055` (printed `0.068`). Verdict: REPRODUCED_CLEAN.
4. `chk-time-to-mortality-ahr` (`table_ratio_and_subgroup`): Time-to-mortality `aHR 0.86` (`0.72-1.02`) has geometric midpoint `0.857` and implied Wald p `0.090` (printed `0.086`). Verdict: REPRODUCED_CLEAN.
5. `chk-tb-treatment-ahr` (`table_ratio_and_subgroup`): Treatment initiation `aHR 1.56` (`1.29-1.88`) has geometric midpoint `1.557` and implied Wald p `3.7e-6` (`<0.0001`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All screening and retention margins in the Results narrative also conserve cleanly: `1928 + 260 + 2600 = 4788` screened, and ART status denominators in the baseline Table (`1075` in standard-of-care, `1093` in intervention, `1108` in Malawi, `1060` in South Africa) equal total arm/site sizes minus new HIV diagnoses (`1287 - 212 = 1075`, `1287 - 194 = 1093`, `1316 - 208 = 1108`, `1258 - 198 = 1060`), explaining all ART status percentages cleanly.

## Falsification Checks & Alternative Explanations

Discrepancy seen and not counted: in the baseline Table, the row `Haemoglobin Median (g/dL)` for South Africa prints `113 (8.8-13.1)` rather than `11.3 (8.8-13.1)`. The missing middle dot places the printed median above its IQR upper bound (`13.1 g/dL`), whereas the overall trial arms (`10.4` and `10.8 g/dL`) and Malawi (`10.4 g/dL`) include the decimal dot. Because this is a single-cell typographical omission of a decimal separator on a non-parametric median/IQR rather than an arithmetic or inferential inconsistency, it is documented here and not counted as a finding.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies to the five checked contingencies and ratios in the main text and baseline Table. Forest-plot subgroup risk differences in Figure 2 and supplementary appendix tables were not extracted or independently recomputed.
