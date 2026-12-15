# Audit Report: Heterologous versus homologous COVID-19 booster vaccination in previous recipients of two doses of CoronaVac COVID-19 vaccine in Brazil (RHH-001): a phase 4, non-inferiority, single blind, randomised study

- Work ID: `clin-pmc8782575`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00094-0`
- PMCID: `PMC8782575`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the RHH-001 phase 4, single-blind, randomised non-inferiority trial comparing three heterologous booster vaccines (Ad26.COV2-S, BNT162b2, ChAdOx1 nCoV-19) against a homologous CoronaVac third dose in Brazil, published in The Lancet in 2022 (`10.1016/s0140-6736(22)00094-0`, `PMC8782575`, OpenAlex `W4206906464`, cited 433 times in the catalog snapshot). The canonical source anchor in `source_snapshot.json` is the Europe PMC / NCBI JATS full-text XML (`pmc_pmc8782575`), verified by SHA-256 hash.

The trial is registered with Registro Brasileiro de Ensaios Clínicos (`RBR-9nn3scw`) with no ClinicalTrials.gov `NCT` identifier. The JATS file includes two tables (Table 1 baseline characteristics for `n=1205` participants; Table 2 day-28 anti-spike IgG and pseudovirus neutralisation geometric mean ratios) and five figure entries. No figure images were read.

## Audited Claims & Verbatim Quotes

Four quantitative claims from Tables 1 and 2 were anchored to exact XML elements:

1. Table 1 baseline sex across all four booster arms (`tbl1`): `Overall (n=1205) Ad26.COV2-S (n=295) BNT162b2 (n=333) ChAdOx1 nCoV-19 (n=296) CoronaVac (n=281) Sex Male 476 (39·5%) 114 (38·6%) 129 (38·7%) 117 (39·5%) 116 (41·3%) Female 729 (60·5%) 181 (61·4%) 204 (61·3%) 179 (60·5%) 165 (58·7%)`.
2. Table 2 anti-spike IgG GMR for Ad26.COV2-S (`tbl2`): `6·7 (5·8-7·7)`.
3. Table 2 anti-spike IgG GMR for BNT162b2 (`tbl2`): `13·4 (11·6-15·3)`.
4. Table 2 pseudovirus neutralisation GMR for BNT162b2 (`tbl2`): `21·5 (14·5-31·9)`.

## Deterministic Forensic Verification

All four deterministic kernel checks returned clean results:

1. `chk-t1-sex-by-arm` (`contingency`): Arm sex counts sum exactly to `295`, `333`, `296`, and `281`, column sums equal `476` male and `729` female (`1205` total), and all eight one-decimal percentages (`38.6%`, `61.4%`, `38.7%`, `61.3%`, `39.5%`, `60.5%`, `41.3%`, `58.7%`) match exact rounding. Verdict: clean.
2. `chk-t2-gmr-igg-ad26` (`table_ratio_and_subgroup`): For Ad26.COV2-S IgG GMR `6.7 (5.8-7.7)`, the geometric midpoint is `6.683`, inside `6.65` to `6.75`. Verdict: clean.
3. `chk-t2-gmr-igg-bnt` (`table_ratio_and_subgroup`): For BNT162b2 IgG GMR `13.4 (11.6-15.3)`, the geometric midpoint is `13.322`, and its bound-rounding interval (`13.272` to `13.373`) overlaps `13.35` to `13.45`. Verdict: clean.
4. `chk-t2-gmr-neut-bnt` (`table_ratio_and_subgroup`): For BNT162b2 pseudovirus neutralisation GMR `21.5 (14.5-31.9)`, the geometric midpoint is `21.507`, inside `21.45` to `21.55`. Verdict: clean.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four checks use printed integers, one-decimal percentages, and 95% confidence bounds. Supplemental manual checks across all remaining rows of Table 1 (`Age`, `Race`, `Medical history`) and all remaining Table 2 GMR rows (`7.0 [6.1-8.1]`, `6.1 [5.1-7.2]`, `12.1 [10.3-14.2]`, `6.4 [5.5-7.6]`, `7.3 [5.8-9.2]`, `15.0 [12.0-18.6]`, `7.6 [6.1-9.5]`, `8.7 [5.9-12.9]`, `10.6 [7.2-15.6]`, `7.2 [4.5-11.4]`, `15.6 [9.8-24.7]`, `8.2 [5.2-12.9]`, `10.5 [5.6-19.5]`, `30.7 [16.5-57.1]`, `14.2 [7.6-26.5]`) confirmed exact consistency across all age strata.

## Falsification Checks & Alternative Explanations

In Table 2, the Ad26.COV2-S participant count is `294` compared with `295` in Table 1 (`152 + 142 = 294`), reflecting one missing primary immunogenicity sample while age subgroups (`152 + 142 = 294`, `165 + 168 = 333`, `150 + 146 = 296`, `148 + 133 = 281`) sum exactly to each Table 2 total. In Table 1, median age rows (`60 [21-98]`, etc.) represent medians and full ranges rather than confidence intervals.

## Limitations & Scope of Verdict

This audit is limited to the published JATS XML tables and Methods text. Individual serology titres, the online appendix, and the five figure bitmaps were not inspected, and the automated reference-retraction lookup returned HTTP 429 during precheck. Within this scope, all checked values reproduce cleanly.
