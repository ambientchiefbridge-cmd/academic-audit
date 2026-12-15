# Audit Report: Human monkeypox virus infection in women and non-binary individuals during the 2022 outbreaks: a global case series

- Work ID: `nutr-pmc9671743`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(22)02187-0`
- PMCID: `PMC9671743`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the 2022 international convenience case series of human monkeypox virus infection in cisgender women, transgender women, and non-binary individuals assigned female sex at birth published in The Lancet (DOI `10.1016/s0140-6736(22)02187-0`, PMCID `PMC9671743`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc9671743`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov record applies because this is a retrospective observational clinical case series (`n=136` across 15 countries).

The JATS XML contains two descriptive tables (`tbl1` and `tbl2`) and three clinical photograph figures. No image was digitized; all audited counts and percentages come directly from `tbl1`, `tbl2`, and the Results prose.

## Audited Claims & Verbatim Quotes

Four contingency claims across Table 1, Table 2, and Results were extracted and anchored verbatim:

1. Table 2 (`tbl2`) `Number of health-care visits before diagnosis` for trans women (`n=62`), cis women and non-binary people (`n=74`), and overall (`n=136`), specifically `"Not known or missing data 2/62 (3%) 7/74 (5%) 9/136 (7%)"`.
2. Results (`cesec80`) clinic presentation summary for cis women and non-binary individuals (`n=74`): `"with 21 (24%) presenting to sexual health or HIV clinics"`.
3. Table 1 (`tbl1`) WHO region distribution across trans women (`n=62`), cis women and non-binary individuals (`n=74`), and overall (`n=136`).
4. Table 1 (`tbl1`) HIV co-infection status across both gender groups (`31/62` and `6/74`).

## Deterministic Forensic Verification

Four contingency checks were run through the repository's forensic kernel:

1. `chk-t2-visits-cis-pct` (`contingency`). In Table 2 under `Number of health-care visits before diagnosis`, counts for cis women and non-binary individuals across the six categories (`43`, `19`, `4`, `0`, `1`, and `7`) sum to `74`, and `2 + 7 = 9` matches the overall missing count (`9/136 = 6.62%`, rounded to `7%`). However, the missing-data cell prints `7/74 (5%)`, whereas `7 / 74 = 9.46%` (rounds to `9%`), a `4.46` percentage-point discrepancy. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-results-clinic-pct` (`contingency`). In Table 2 (`Department presented to`), `18/74 (24%)` cis women and non-binary individuals presented to a sexual health clinic and `3/74 (4%)` presented to an HIV clinic, totaling `21` of `74` (`21 / 74 = 28.38%`, which rounds to `28%`). Results nevertheless prints `"21 (24%)"`, a `4.38` percentage-point discrepancy. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-who-region-clean` (`contingency`). Region of the Americas (`29`, `36`), European region (`33`, `35`), and African region (`0`, `3`) sum exactly to `62`, `74`, and `136`, and all percentages reproduce at 0 decimals. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-hiv-status-clean` (`contingency`). HIV status counts (`31/62` vs `31/62`, and `6/74` vs `68/74`) sum to `62`, `74`, and `136`, and all percentages reproduce cleanly at 0 decimals. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies have direct internal fingerprints in Table 2 and the Discussion. For missing health-care visits (`7/74 [5%]`), the preceding row (`3` visits) prints `4/74 (5%)`, where `4 / 74 = 5.41%` rounds to `5%`. Repeating `5%` on the `7/74` missing-data row shifts the reported missing proportion down by `4.46` percentage points relative to `9%` (`7/74 = 9.46%`).

For clinic presentations (`21 [24%]`), Table 2 prints `18/74 (24%)` for sexual health clinics (`18 / 74 = 24.32%`) and `3/74 (4%)` for HIV clinics (`3 / 74 = 4.05%`). When summing `18 + 3 = 21` in Results, the percentage from the sexual-health-only row (`24%`) was retained instead of `21 / 74 = 28%`. By contrast, the Discussion prints the correct `28%` (`"this proportion was much lower for cis women and non-binary individuals (28%)"`).

## Falsification Checks & Alternative Explanations

Alternative denominators. Table 2 footnotes state `"Data are n/N (%), median (IQR), or range; N signifies the number of individuals with available data."` Because the cell explicitly prints `7/74` (`N=74`), no alternative denominator can apply to `7/74 (5%)` unless the numerator `7` were wrong, which is falsified by `43 + 19 + 4 + 0 + 1 + 7 = 74` and `2 + 7 = 9` (`9/136 = 7%`). Similarly, `21` of `74` (`18 + 3`) is fixed by Table 2, and Discussion confirms `28%`.

Other non-counted discrepancies observed during full-text screening: (a) Results prints `"one (2%) of 68"` for PrEP use in cis women and non-binary individuals without HIV (`1/68 = 1.47%`, which rounds to `1%` as printed in Table 1 `1/68 [1%]`); (b) Results states `"people with suspected non-sexual routes of transmission less commonly had anogenital lesions (21 [53%] of 40) or mucosal lesions (28 [65%] of 43) than people with suspected sexual transmission did (anogenital lesions 13 [15%] of 89; mucosal lesions 26 [34%] of 76)"`, where `21 + 13 = 34` and `28 + 26 = 54` match the `No` anogenital (`34/129`) and `No` mucosal (`54/119`) lesion rows in Table 2 rather than the `Yes` rows.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the two verified percentage discrepancies in Table 2 (`7/74 [5%]`) and Results (`21 [24%]` of `74`). Every other cell percentage in Table 1 and Table 2 reproduced cleanly at 0 decimals. Online appendix tables (pp 6-10) and deidentified case-report spreadsheets were not part of the JATS XML snapshot and were not audited.
