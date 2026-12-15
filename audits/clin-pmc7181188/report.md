# Audit Report: Rifampicin and clarithromycin (extended release) versus rifampicin and streptomycin for limited Buruli ulcer lesions: a randomised, open-label, non-inferiority phase 3 trial

- Work ID: `clin-pmc7181188`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30047-7`
- PMCID: `PMC7181188`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited work is the open-label, randomised, multicentre, non-inferiority phase 3 trial comparing oral rifampicin plus extended-release clarithromycin (RC8) against oral rifampicin plus intramuscular streptomycin (RS8) in limited Buruli ulcer lesions across four hospitals in Ghana and one in Benin, reported by Phillips and colleagues in The Lancet (DOI `10.1016/s0140-6736(20)30047-7`, 2020). Canonical verification uses the PMC JATS full-text XML (`pmc_pmc7181188`) and the ClinicalTrials.gov APIv2 record `NCT01659437` (`ctgov_nct01659437`), both hashed in `source_snapshot.json`.

Between Jan 1, 2013, and Dec 31, 2017, 310 participants were enrolled and 297 had PCR-confirmed *Mycobacterium ulcerans* disease (151 RS8, 146 RC8).

## Audited Claims & Verbatim Quotes

Four claims spanning adverse drug reactions, primary healing efficacy, baseline lesion distribution, and trial registration were anchored:

1. Table 2 summary adverse event rows (`tbl2`): "Any adverse event 20 (13%) 9 (6%) 29 (10%) Serious adverse event * 1 (1%) 0 1 (<1%) Adverse event, not serious 19 (13%) 9 (6%) 29 (10%)".
2. Primary 52-week healing endpoint (`cesec90`): "Lesions had healed without relapse at week 52 after start of treatment in 144 (95%, 95% CI 91 to 98) of 151 patients receiving RS8 compared with 140 (96%, 91 to 99) of 146 patients receiving RC8."
3. Table 1 baseline lesion types (`tbl1`): "Lesion type Nodule 28 (19%) 34 (23%) 62 (21%) Plaque 39 (26%) 36 (25%) 75 (25%) Oedema 1 (1%) 3 (2%) 4 (1%) Ulcer 83 (55%) 73 (50%) 156 (53%)".
4. Trial registration in the Abstract (`ceab10`): "This study was registered with ClinicalTrials.gov , NCT01659437 ."

## Deterministic Forensic Verification

Four deterministic checks were executed:

1. `chk-tbl2-nonserious-ae` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In Table 2, the `Adverse event, not serious` row prints `19 (13%)` in RS8 (`n = 151`) and `9 (6%)` in RC8 (`n = 146`), which sum across arms to `19 + 9 = 28`, not the printed Total of `29`. Moreover, `28 / 297 = 9.428%` rounds to `9%`, not the printed `10%`.
2. `chk-primary-healing-52w` (`contingency`) returned `REPRODUCED_CLEAN`. `144 / 151 = 95.36%` (`95%`) and `140 / 146 = 95.89%` (`96%`).
3. `chk-tbl1-lesion-type` (`contingency`) returned `REPRODUCED_CLEAN`. All eight arm cells sum to `[151, 146]` and `[62, 75, 4, 156]`, and all printed percentages reproduce at zero decimals.
4. `chk-registry-nct01659437` (`registry_diff`) returned `REPRODUCED_CLEAN`. `NCT01659437` was submitted Aug 2, 2012, before the Dec 2012 start date (prospective, 121 days prior). The registered 12-month healing outcome matches week 52, and the `310` enrolled vs `297` PCR-confirmed analyzed sample is disclosed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2, the top row `Any adverse event` correctly sums `20 + 9 = 29` (`29 / 297 = 9.76%`, rounding to `10%`), and the second row `Serious adverse event` sums `1 + 0 = 1` (`1 / 297 = 0.34%`, printed `<1%`). Subtracting the single serious adverse event from `20` in RS8 leaves `19` non-serious events (`19 / 151 = 12.58%` -> `13%`) and `9` in RC8 (`9 / 146 = 6.16%` -> `6%`), so the combined Total must be `19 + 9 = 28` (`28 / 297 = 9.43%` -> `9%`). The Total entry `29 (10%)` from the `Any adverse event` row was carried into the `Adverse event, not serious` row.

## Falsification Checks & Alternative Explanations

All individual adverse event subcategories below the summary block in Table 2 sum cleanly (`8 + 1 = 9` otovestibular, `3 + 0 = 3` mucocutaneous, `1 + 0 = 1` constitutional, `1 + 2 = 3` headache, `0 + 1 = 1` malaise, `1 + 1 = 2` lymphadenopathy, `0 + 1 = 1` cough, `2 + 0 = 2` gastrointestinal, `4 + 3 = 7` ECG changes), confirming that no hidden extra event exists in the `Total` column and that `19 + 9 = 28` is exact. Note that in Table 1 `Sex`, `144 / 297 = 48.48%` is printed as `49%` (`153 / 297 = 51.52%` printed as `52%`), which was noted as a minor zero-decimal rounding observation and not counted.

## Limitations & Scope of Verdict

This audit inspected only the canonical JATS XML and ClinicalTrials.gov metadata; supplementary appendix tables (pp 1–8) were not inspected. What still stands: the primary 52-week healing non-inferiority result (`95%` vs `96%`, difference `-0.5%`, 95% CI `-5.2 to 4.2`), all individual adverse event rows in Table 2, Table 1 lesion distributions, and prospective `NCT01659437` registration all stand unaffected.
