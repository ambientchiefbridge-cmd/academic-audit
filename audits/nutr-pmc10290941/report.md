# Audit Report: Burden of disease attributable to unsafe drinking water, sanitation, and hygiene in domestic settings: a global analysis for selected adverse health outcomes

- Work ID: `nutr-pmc10290941`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00458-0`
- PMCID: `PMC10290941`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the 2019 global burden of disease assessment attributable to unsafe drinking water, sanitation, and hygiene (WASH) published in The Lancet (DOI `10.1016/s0140-6736(23)00458-0`, PMCID `PMC10290941`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc10290941`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is a global comparative risk assessment modelling 183 WHO member states.

The JATS document contains three tables (`tbl1`, `tbl2`, and `tbl3`) and four figures. All audited estimates were taken directly from `tbl1`, `tbl3`, and the Results section.

## Audited Claims & Verbatim Quotes

Four claims from Table 1 (`tbl1`), Table 3 (`tbl3`), and the Results text were extracted and verified against the JATS XML:

1. Table 1 safely managed drinking water and diarrhoea: `0·48 (0·26–0·87), p=0·017`.
2. Table 1 basic sanitation connected to sewer and diarrhoea: `0·53 (0·30–0·93), p=0·030`.
3. Table 1 handwashing with soap and acute respiratory infections: `0·83 (0·76–0·90), p<0·0001`.
4. Table 3 and Results total burden across the four outcomes: `1 401 000 deaths` (`1 035 000 + 356 000 + 8000 + 2000`) and `73 935 000 DALYs` (`54 590 000 + 16 578 000 + 825 000 + 1 942 000`).

## Deterministic Forensic Verification

Four checks were executed using `table_ratio_and_subgroup` and `contingency`:

1. `chk-rr-safe-water-diarrhoea`: Recomputes the geometric midpoint of `[0.26, 0.87]` as `0.4756` (printed `0.48`) and implied two-sided Wald `p = 0.0172` (printed `0.017`). Verdict: `REPRODUCED_CLEAN`.
2. `chk-rr-sanitation-diarrhoea`: Recomputes the geometric midpoint of `[0.30, 0.93]` as `0.5282` (printed `0.53`) and implied two-sided Wald `p = 0.0278` (consistent with `0.030`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-handwashing-ari`: Recomputes the geometric midpoint of `[0.76, 0.90]` as `0.8270` (printed `0.83`) and implied two-sided Wald `p = 0.000016` (consistent with `p < 0.0001`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-deaths-dalys`: Verifies that Table 3 outcome deaths sum to `1 401 000` and outcome DALYs sum to `73 935 000`, matching both Results totals exactly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four Table 1 relative risks (`0.48`, `0.53`, `0.70`, `0.83`) lie within `0.005` of the log-scale geometric midpoints of their 95% confidence bounds, and the income-group death counts reported in the Results (`270 000` LICs, `975 000` LMICs, `112 000` UMICs, `44 000` HICs) also sum to `1 401 000` exactly. Note that in the JATS XML, superscript citation tags (`4` and `7`) immediately follow the Table 1 p values (`p=0·017` and `p<0·0001`), which are reference numbers rather than extra decimal digits.

## Falsification Checks & Alternative Explanations

One non-counted prose discrepancy was observed: the opening sentence of the Results section reports safely managed drinking water prevalence in LMICs as `37·9% (95% CI 29·1–49·9)`, whereas Table 1 reports `37·9% (27·1–49·9)`. On the logit scale, `logit(0.271) = -0.9895` and `logit(0.499) = -0.0040` have a midpoint whose inverse-logit is `37.83%` (matching `37.9%`), whereas `29.1–49.9%` corresponds to `39.0%`. Thus `27.1%` in Table 1 is consistent with the `37.9%` point estimate, and `29.1%` in the prose is a minor transcription typo in a secondary exposure bound.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 relative-risk inputs and the Table 3 global death and DALY totals. Country-level exposure tables and regional disaggregations in `appendix 1` and `appendix 2` were outside the JATS XML source snapshot and were not audited.
