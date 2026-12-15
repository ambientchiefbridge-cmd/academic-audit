# Audit Report: Burden of disease in Brazil, 1990–2016: a systematic subnational analysis for the Global Burden of Disease Study 2016

- Work ID: `nutr-pmc6123514`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31221-2`
- PMCID: `PMC6123514`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the subnational Global Burden of Disease Study 2016 (GBD 2016) analysis for Brazil, its 26 states, and the Federal District published in The Lancet (DOI `10.1016/s0140-6736(18)31221-2`, PMCID `PMC6123514`). Because this is a secondary global burden modeling study rather than a clinical trial, no trial registry record applies. The canonical anchor is the PMC JATS XML full text (`pmc_pmc6123514`), whose SHA-256 hash is recorded in `source_snapshot.json`.

The JATS XML contains three tables (Tables 1–3) and five figures. All audited values come from the printed XML text and tables. Methods explicitly defines the additive identity tested here: `"Disability-adjusted life-years (DALYs), a combined measure of health lost to fatal and non-fatal causes (appendix p 70), are calculated as the sum of YLLs and YLDs for each age-sex-location-year."`

## Audited Claims & Verbatim Quotes

Four DALY = YLL + YLD identity claims across Table 2 (`tbl2`) and Table 3 (`tbl3`) were anchored in `proof.json` (converted to integer tenths per 100,000 to preserve the printed 1-decimal precision with `declared_missing_or_excluded = 1` for `0.1` rounding tolerance):

1. Table 2 (`tbl2`), China 2016: age-standardised YLL rate `14 809·1`, YLD rate `9200·9`, and printed DALY rate `41 694·2 (39 004·9–44 612·3)` (identical to China's 1990 DALY cell).
2. Table 3 (`tbl3`), Paraíba 1990: age-standardised YLL rate `26 678·9`, YLD rate `11 148·4`, and printed DALY rate `36 263·2 (32 894·3–40 016·1)` (identical to Pará's 1990 DALY cell).
3. Table 2 (`tbl2`), Brazil 1990: age-standardised YLL rate `29 348·3`, YLD rate `11 354·9`, and printed DALY rate `40 703·2 (37 686·9–44 088·9)`.
4. Table 3 (`tbl3`), Brazil 2016: age-standardised YLL rate `17 412·9`, YLD rate `11 011·7`, and printed DALY rate `28 424·7 (25 411·7–31 646·7)`.

## Deterministic Forensic Verification

Four checks were executed using `supplement_conservation` (`denominator_conservation`):

1. `chk-t2-china-2016-daly`: China's 2016 YLL (`14 809·1`) plus YLD (`9200·9`) equals `24 010·0` per 100,000 (`240 100` tenths), whereas Table 2 prints `41 694·2 (39 004·9–44 612·3)` (`416 942` tenths), leaving an unexplained gap of `17 684·2` per 100,000 (`176 841` tenths after `0.1` rounding tolerance). The printed cell is a verbatim copy of China's 1990 DALY cell. Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
2. `chk-t3-paraiba-1990-daly`: Paraíba's 1990 YLL (`26 678·9`) plus YLD (`11 148·4`) equals `37 827·3` per 100,000 (`378 273` tenths), whereas Table 3 prints `36 263·2 (32 894·3–40 016·1)` (`362 632` tenths), leaving an unexplained gap of `-1 564·1` per 100,000 (`15 640` tenths after tolerance). The printed cell is a verbatim copy of Pará's 1990 DALY cell (`36 263·2 [32 894·3–40 016·1]`), nine rows above in Table 3. Verdict: `SUPPLEMENT_CONSERVATION_OR_SUPPRESSION_ANOMALY`.
3. `chk-t2-brazil-1990-daly`: `293 483 + 113 549 = 407 032`, matching Brazil's 1990 DALY rate (`40 703·2`) exactly. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-brazil-2016-daly`: `174 129 + 110 117 = 284 246` versus printed `284 247` (`28 424·7`), matching within `0.1` rounding tolerance. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across all `27` Brazilian state rows in Table 3, `26` of `27` states satisfy `YLL + YLD = DALY` within `0.1` per 100,000 in both `1990` and `2016`; only Paraíba 1990 diverges, and its printed value (`36 263·2 [32 894·3–40 016·1]`) is character-for-character identical to Pará's 1990 cell. Across all `11` rows of Table 2 (Brazil plus `10` comparator countries), `9` of `11` rows satisfy `YLL + YLD = DALY` within `0.1` in both years. China 2016 duplicates China 1990 (`41 694·2 [39 004·9–44 612·3]`), inflating China's apparent 2016 burden by `+73.7%` relative to `24 010·0`.

## Falsification Checks & Alternative Explanations

We checked whether Table 2 or Table 3 footnotes specify any comorbidity or age-standardisation adjustment that could decouple printed DALYs from `YLL + YLD`. Neither table includes any footnote modifying `DALY = YLL + YLD`, and `35` of `38` location-years across Tables 2 and 3 add exactly to within `0.1`. One additional country in Table 2, Australia, shows smaller uncounted positive differences between printed DALYs and `YLL + YLD` (`25 262·8` vs `13 832·8 + 11 106·6 = 24 939·4` in `1990`, `+323.4`; `18 948·7` vs `7879·6 + 10 901·2 = 18 780·8` in `2016`, `+167.9`), which do not match any adjacent row and are noted without counting. In Table 1, the `27` state populations sum to `209 813 838`, within `2` of Brazil's `209 813 840` (`0.000001%` rounding).

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is strictly scoped to the two confirmed copy-paste cell substitutions in Table 2 (China 2016) and Table 3 (Paraíba 1990). As stated in `what_still_stands`, Brazil's national estimates, `26` of `27` subnational state series, and `9` of `10` comparator countries satisfy the `DALY = YLL + YLD` identity cleanly.
