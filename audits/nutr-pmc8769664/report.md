# Audit Report: Early assessment of the clinical severity of the SARS-CoV-2 omicron variant in South Africa: a data linkage study

- Work ID: `nutr-pmc8769664`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)00017-4`
- PMCID: `PMC8769664`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the South African national SARS-CoV-2 omicron data-linkage study published in The Lancet in January 2022 (DOI `10.1016/S0140-6736(22)00017-4`, PMCID `PMC8769664`). The canonical source anchor is the NCBI PMC JATS XML full text (`pmc_pmc8769664`), recorded with its SHA-256 digest in `source_snapshot.json`.

The study links national COVID-19 case, TaqPath PCR S-gene target failure (SGTF), genome sequencing, and DATCOV hospital admission datasets across South Africa. Between Oct 1 and Nov 30, 2021, 10 547 individuals had SGTF infections and 948 had non-SGTF infections (`N=11 495` total; `n=11 255` in complete-case multivariable models). No supplementary appendix file or figure image was digitized; all checks use printed XML tables and Results prose.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact XML XPaths in `proof.json`. In Table 2 (`tbl2`), the `SARS-CoV-2 variant (n=11 495)` block prints `SGTF 256/10 547 (2·4%)` and `Non-SGTF 121/948 (12·8%)`, whereas `Health-care sector (n=11 495)` prints `Public 159/3026 (5·3%)` and `Private 223/8469 (2·6%)`. In Table 1 (`tbl1`), `Hospital admission -> Yes` prints `121/948 (12·8%)` for non-SGTF and `261/10 547 (2·5%)` for SGTF. In Results (`cesec70`), the text states `Among the 382 hospitalised individuals diagnosed with COVID-19 between Oct 1 and Nov 30, 2021, 317 (83%) had accumulated an in-hospital outcome by Dec 21, 2021`. Four control checks anchor Table 1 age strata, Table 2 SGTF aOR `0·2 (0·1–0·3)`, Table 4 SGTF-versus-Delta aOR `0·3 (0·2–0·5)`, and Table 4 sex counts.

## Deterministic Forensic Verification

1. `chk-t2-variant-admissions-margin` (`contingency`): Testing `[[256, 10291], [121, 827]]` against row totals `[10547, 948]` and the cohort hospital-admission column total `382` reported in Table 1 (`121+261`), Results (`382`), and three other `n=11 495` blocks of Table 2 (`Age group`: `28+10+13+25+161+77+68=382`; `Health-care sector`: `159+223=382`; `Reinfection`: `351+31=382`) yields an actual column sum of `256 + 121 = 377`, a 5-admission discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`).
2. `chk-t1-age-counts` (`contingency`): Table 1 age groups sum to `948` and `10 547` (`N=11 495`) with all checked percentages matching at one decimal. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-aor-sgtf` (`table_ratio_and_subgroup`): Table 2 SGTF hospitalization `aOR 0.2 (0.1–0.3)` has geometric midpoint `0.173`, inside `[0.15, 0.25]`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-aor-sgtf-delta` (`table_ratio_and_subgroup`): Table 4 SGTF vs Delta severe disease `aOR 0.3 (0.2–0.5)` has geometric midpoint `0.316`, inside `[0.25, 0.35]`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-sex-counts` (`contingency`): Table 4 sex counts (`248/425 [58.4%]` and `305/611 [49.9%]`) sum to `1036` and `553` severe cases cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under Table 1 (`261 + 121 = 382`) and three of the four `n=11 495` blocks in Table 2, there are `382` hospital admissions. Additionally, `317 / 382 = 82.98%`, which rounds to the printed `83%` in Results (`317 [83%]`), whereas `317 / 377 = 84.08%` would round to `84%`. Reconciling `SARS-CoV-2 variant (n=11 495)` in Table 2 with the `382` admissions total in the rest of Table 2 requires `261` SGTF admissions (`2.5%`) instead of `256` (`2.4%`).

## Falsification Checks & Alternative Explanations

We checked whether Table 2 footnote `†` (`Admission to hospital from 7 days before to 21 days following diagnosis`) explains the difference between `256` in Table 2 and `261` in Table 1 (which follows admissions until Dec 21, 2021, without the `-7 to +21` day restriction). However, footnote `†` is attached to the shared column header `Hospital admission†` for all blocks in Table 2. Because `Age group (n=11 495)`, `Health-care sector (n=11 495)`, and `Reinfection (n=11 495)` in the very same `Hospital admission†` column all sum to `382`, the `-7 to +21` day window was not applied uniformly across rows of Table 2, leaving the `377` vs `382` discrepancy within Table 2 unresolved.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic consistency of the printed JATS tables and Results text in `PMC8769664`. It does not access the underlying NICD NMCSS or DATCOV linkage datasets or inspect supplementary appendix tables. Because `256/10 547 (2.4%)` vs `261/10 547 (2.5%)` differs by only 0.1 percentage point, the study's adjusted severity estimates (`aOR 0.2` and `aOR 0.3`) and qualitative conclusions are unaffected.
