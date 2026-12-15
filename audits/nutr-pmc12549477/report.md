# Audit Report: Prognostic accuracy of clinical markers of postpartum bleeding in predicting maternal mortality or severe morbidity: a WHO individual participant data meta-analysis

- Work ID: `nutr-pmc12549477`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(25)01639-3`
- PMCID: `PMC12549477`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a WHO individual participant data (IPD) meta-analysis evaluating clinical markers of postpartum bleeding for predicting maternal death or severe morbidity, published in The Lancet in 2025 (DOI `10.1016/s0140-6736(25)01639-3`, PMCID `PMC12549477`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc12549477`), verified by SHA-256 in `source_snapshot.json`.

The study synthesises 12 datasets comprising 312 151 women out of 370 954 potentially eligible participants across 33 datasets, using two-level mixed-effects logistic regression (`metandi` in Stata 17). The Methods cite PROSPERO registration `CRD420251034918`. Because this is an observational/IPD prognostic meta-analysis registered on PROSPERO rather than a clinical trial, no ClinicalTrials.gov record applies. The JATS file contains two tables (`tbl1`, `tbl2`) and three figures; no figure images or supplementary PDFs were read.

## Audited Claims & Verbatim Quotes

The audited claims are the participant inclusion proportion (`312 151 (84·1%) of 370 954`), the WHO expert consultation vote split (`22 [85%] of 26` prioritising sensitivity, `1 [4%]` specificity, `3 [12%]` equal), and three diagnostic odds ratios (DORs) with 95% confidence intervals from Tables 1 and 2 (`13·6 (7·2-25·8)` at 500 mL blood loss, `6·3 (3·4-11·9)` at 300 mL blood loss, and `14·4 (6·7-31·2)` for Decision Rule 3 at 300 mL).

## Deterministic Forensic Verification

Five deterministic checks were executed:

1. `chk-results-study-selection` (contingency). `312 151 / 370 954 = 84.148%`, matching the printed `84.1%` at one decimal place. Verdict: REPRODUCED_CLEAN.
2. `chk-methods-who-consultation` (contingency). Expert votes `[22, 1, 3]` sum to `26` and reproduce `85%`, `4%`, and `12%` at zero decimal places. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-bloodloss-500-dor` (table_ratio_and_subgroup). The geometric midpoint of `7.2` and `25.8` is `13.629`, matching `13.6`. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-bloodloss-300-dor` (table_ratio_and_subgroup). The geometric midpoint of `3.4` and `11.9` is `6.361`, within rounding tolerance of `6.3`. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-rule3-300-dor` (table_ratio_and_subgroup). The geometric midpoint of `6.7` and `31.2` is `14.458`, within rounding tolerance of `14.4`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all 36 rows of Table 1 and all 12 rows of Table 2, every positive-valued DOR, LR+, and LR- passes the log-scale CI midpoint check within rounding bounds. Under the bivariate HSROC model (`metandi`), `DOR = (Sensitivity * Specificity) / ((1 - Sensitivity) * (1 - Specificity))` and `LR+ = Sensitivity / (1 - Specificity)`. Checking that internal identity across all 48 rows shows exact consistency on 47 of 48 rows, including Table 1 500 mL (`(0.757 * 0.814) / (0.243 * 0.186) = 13.63` vs `13.6`) and Table 2 Rule 3 at 300 mL (`(0.879 * 0.666) / (0.121 * 0.334) = 14.48` vs `14.4`).

## Falsification Checks & Alternative Explanations

One uncounted internal discrepancy was observed in Table 2 (`tbl2`) at `300 mL` for `Rule 2`: the table prints Sensitivity `63.4% (37.7-79.2)` and Specificity `82.9% (61.5-93.6)` alongside DOR `6.7 (3.4-12.9)`, LR+ `3.4 (1.8-6.3)`, and LR- `0.5 (0.3-0.8)`. The logit-scale midpoint of `37.7%` and `79.2%` is `60.3%` rather than `63.4%`, and substituting `63.4%` and `82.9%` into the bivariate DOR identity gives `8.4` instead of `6.7` (whereas `Spec = 82.9%` with `DOR = 6.7` and `LR+ = 3.4` corresponds to `Sensitivity ~ 58.0%`). Because the underlying 2x2 study-level counts are not printed in the JATS XML and `metandi` estimates are not covered by a dedicated HSROC kernel, this observation is recorded without counting as a kernel defect. In addition, the `300 mL Rule 3` Specificity CI in `tbl2` contains a stray typesetting prefix (`st43·5-83·7`).

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to the five deterministic checks in `proof.json` and the ratio-CI midpoint checks across Tables 1 and 2. It does not re-run `metandi` on the individual participant datasets (which are restricted under WHO data-sharing agreements), verify the PROSPERO protocol text, or inspect the supplementary appendix PDF.
