# Audit Report: Plaster cast versus functional brace for non-surgical treatment of Achilles tendon rupture (UKSTAR): a multicentre randomised controlled trial and economic evaluation

- Work ID: `clin-pmc7016510`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)32942-3`
- PMCID: `PMC7016510`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the UKSTAR pragmatic multicentre randomised controlled trial published in The Lancet (DOI 10.1016/s0140-6736(19)32942-3, PMCID PMC7016510). The trial randomised 540 adults with primary non-operatively managed Achilles tendon rupture across 39 UK NHS hospitals to plaster cast (n=266, 264 consenting baseline) or functional brace (n=274), registered with ISRCTN62639639. The canonical source anchored in `source_snapshot.json` is the NCBI PMC JATS XML full text (`pmc_pmc7016510`).

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to Tables 1 and 3 in the JATS XML. In Table 1 (`Plaster cast n=264`, `Functional brace n=274`, `Overall n=538`), gender counts are `Female 51 (19%) 61 (22%) 112 (21%)` and `Male 213 (81%) 213 (78%) 426 (79%)`, and side-of-injury counts are `Right 122 (46%) 138 (50%) 260 (48%)` and `Left 142 (54%) 136 (50%) 278 (52%)`. In Table 3 (`Plaster cast n=266`, `Functional brace n=274`), the main safety outcome reads `Tendon re-rupture 17 (6%) 13 (5%) 0·40` and heel pain reads `Pain under the heel 158 (59%) 180 (66%) 0·13`.

## Deterministic Forensic Verification

1. `chk-t1-gender-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Gender counts sum exactly to `264`, `274`, and `538`, column totals sum to `112` and `426`, and all six printed integer percentages (`19%`, `81%`, `22%`, `78%`, `21%`, `79%`) match exact rounding.
2. `chk-t1-side-of-injury` (`contingency`): **REPRODUCED_CLEAN**. Side-of-injury counts sum exactly to `264`, `274`, and `538` (`260` right, `278` left), and all six percentages (`46%`, `54%`, `50%`, `50%`, `48%`, `52%`) match exact rounding.
3. `chk-t3-rerupture-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Re-rupture rates `17/266 = 6.39%` (`6%`) and `13/274 = 4.74%` (`5%`) and the uncorrected chi-squared p-value (`0.4037`) match Table 3 (`p = 0.40`).
4. `chk-t3-heel-pain-by-arm` (`contingency`): **REPRODUCED_CLEAN**. Heel pain counts `158/266 = 59.40%` (`59%`) and `180/274 = 65.69%` (`66%`) and the uncorrected chi-squared p-value (`0.1307`) match Table 3 (`p = 0.13`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Table 1, all baseline binary percentages and subgroup sums (including smoking, alcohol, medications, and pre-injury diagnoses) reconcile to `n=264` and `n=274` without discrepancy; the slight sample-size shift to `n=266` and `n=274` in Table 3 reflects inclusion of the two immediately withdrawing randomised patients in the intention-to-treat safety denominator (`540` total, as disclosed in the Figure footnote). Across Table 3, all eight complication rows match either Pearson's chi-squared test (for larger cells: `0.40`, `0.36`, `0.72`, `0.13`, `0.11`, `0.22`) or Fisher's exact test (for sparse venous thromboembolism cells: `0.51` and `0.50`).

## Falsification Checks & Alternative Explanations

Baseline continuous variables in Table 1 (`Age, years`: `49·0 [14·0]` vs `48·3 [13·8]`, `z = 0.584, p = 0.559`; `BMI, kg/m2`: `27·5 [4·5]` vs `27·8 [5·0]`, `z = -0.720, p = 0.472`) show normal variation consistent with randomisation, though only two continuous mean-SD variables are reported (below the four-variable minimum for a Carlisle-Stouffer battery). In Table 2 (ATRS mixed-effects repeated-measures results), unadjusted mean differences (`4.98`, `1.23`, `-0.44`, `-1.65`) match raw arm differences and adjusted differences (`5.53`, `1.76`, `0.35`, `-1.38`) sit at the midpoints of their 95% confidence intervals with consistent Wald p-values (`0.0024`, `0.34`, `0.85`, `0.44`).

## Limitations & Scope of Verdict

This verification covers the JATS XML main text and Tables 1–3; the health-economic QALY regression models, supplementary appendix tables, and ISRCTN62639639 registry record were not ingested into the canonical snapshot. Within the verified scope, all checked statistics reproduce cleanly.
