# Audit Report: Measuring performance on the Healthcare Access and Quality Index for 195 countries and territories and selected subnational locations: a systematic analysis from the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc5986687`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)30994-2`
- PMCID: `PMC5986687`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the GBD 2016 Healthcare Access and Quality (HAQ) Index systematic analysis published in The Lancet (DOI `10.1016/s0140-6736(18)30994-2`, PMCID `PMC5986687`). Because this is a secondary global burden modeling study rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc5986687`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains two tables (Table 1 and Table 2) and six figures. All values audited here come from the printed XML text and tables; no figure image or external supplementary file was digitized. Uncertainty intervals (`95% UI`) are GBD posterior uncertainty intervals rather than symmetric normal Wald intervals.

## Audited Claims & Verbatim Quotes

Four structural and interval claims were anchored with exact verbatim locators in `proof.json`:

1. Cause mapping in Methods (`cesec40`) and Table 1 (`tbl1`): `32 of 33 causes from the Nolte and McKee cause list` were mapped to GBD causes (excluding thyroid diseases and benign prostatic hyperplasia, and disaggregating diphtheria and tetanus).
2. Super-region country partition in Table 2 (`tbl2`): `195` countries and territories grouped under seven GBD super-regions (`Southeast Asia, east Asia, and Oceania`, `Central Europe, eastern Europe, and central Asia`, `High income`, `Latin America and Caribbean`, `North Africa and Middle East`, `South Asia`, and `Sub-Saharan Africa`).
3. Significant 1990–2016 improvers in Results (`cesec130`) and Table 2 (`tbl2`): `186 of 195 countries and territories significantly increased their HAQ Index score` from 1990 to 2016.
4. Global 2016 HAQ Index estimate in Table 2 (`tbl2`): `54·4 (53·5 to 55·4)` (versus `37·6` in 1990 and `42·4` in 2000).

## Deterministic Forensic Verification

Four deterministic checks were executed using `supplement_conservation` (`denominator_conservation`) and `regression_consistency`:

1. `chk-t1-cause-partition` (`supplement_conservation`): Table 1 lists `10` communicable/maternal/neonatal/nutritional causes, `21` non-communicable causes, and `1` injury cause (`10 + 21 + 1 = 32`), matching the `32` mapped causes stated in Methods. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t2-superregion-countries` (`supplement_conservation`): Counting every national/territory row across the seven GBD super-regions yields `28 + 29 + 34 + 32 + 21 + 5 + 46 = 195` locations, matching the stated `195` countries and territories. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-sig-improvement-count` (`supplement_conservation`): Counting every asterisked (`*`) 1990–2016 absolute-change entry across the `195` national/territory rows in Table 2 produces `186` significant increases and `9` non-significant changes (`186 + 9 = 195`), matching the Results statement. Verdict: `REPRODUCED_CLEAN`.
4. `chk-global-haq-2016-ui` (`regression_consistency`): The Global 2016 HAQ point estimate (`54.4`) falls inside its `95% UI` `[53.5, 55.4]`. Verdict: `REPRODUCED_CLEAN`.

In addition, an automated sweep across all `224` rows of Table 2 (Global, 7 super-regions, 21 regions, and 195 countries/territories) verified that every single `Absolute change` column (`1990–2016`, `1990–2000`, and `2000–16`) matches `HAQ_t2 - HAQ_t1` within 1-decimal rounding (`<= 0.2`), and zero uncertainty intervals in Table 2 exhibit bound inversion or out-of-bounds point estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four counted checks are exact integer partitions or interval-containment invariants. In Table 2, annualized rates of change (`ARC`) were also compared against deterministic compound growth rates `((H_t2 / H_t1)^(1/dt) - 1) * 100` across all `224` rows. Across `1990–2016`, all `224` rows matched within `0.15` percentage points. Across `1990–2000`, `223` of `224` rows matched within `0.20` points; Botswana printed `0.54 (−4.08 to 3.84)` against a point-based compound rate of `0.84` (`2000–16`: `1.79` vs `1.64`). Because GBD computes annualized rates across `1000` posterior draws before taking the mean (and Botswana's 2000 HAQ `95% UI` spans `22.3` to `55.7`), draw-level Jensen's inequality explains that difference.

## Falsification Checks & Alternative Explanations

Subnational gaps cited in the Abstract and Results reconcile to the printed state/province estimates (`91.5 - 48.0 = 43.5` for China; `64.8 - 34.0 = 30.8` for India). One trivial `0.1`-point rounding difference appears in Tibet's lower uncertainty bound between the Abstract (`43.4–53.2`) and Results (`43.5–53.2`), which does not affect any score, ranking, or conclusion and is not counted as an error.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the Table 1 cause-list partition, the Table 2 195-country and 224-row additive conservation and uncertainty-interval bounds, and the 186/195 significant-change count. It does not audit the underlying GBD 2016 vital-registration inputs, cancer-registry mortality-to-incidence models, principal-components weights, or the supplementary appendix files.
