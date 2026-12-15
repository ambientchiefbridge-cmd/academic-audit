# Audit Report: Cerebral venous thrombosis after vaccination against COVID-19 in the UK: a multicentre cohort study

- Work ID: `nutr-pmc8346241`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)01608-1`
- PMCID: `PMC8346241`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a UK multicentre cohort study comparing post-COVID-19-vaccination cerebral venous thrombosis with and without vaccine-induced immune thrombotic thrombocytopenia (VITT), published in The Lancet (DOI `10.1016/s0140-6736(21)01608-1`) and catalogued under the `nutrition-epi` track. The canonical source anchor is the PMC JATS XML full text (`pmc_pmc8346241`), hashed via SHA-256 in `source_snapshot.json`.

All numerical values reported below are printed values from the JATS XML unless labelled as derived. Between April 1 and May 20, 2021, data were submitted for 99 patients from 43 UK hospitals; four patients without definitive neuroimaging confirmation were excluded, leaving 95 analysed patients (`70` VITT and `25` non-VITT), alongside historical comparisons to the 624-patient ISCVT cohort. The JATS file contains two tables (`tbl1` and `tbl2`) and three figure entries. No figure image was digitized, and no supplementary appendix file was audited.

## Audited Claims & Verbatim Quotes

Five contingency claims spanning the Results narrative (`.//sec[@id='cesec80']`), Table 1 (`.//table-wrap[@id='tbl1']`), and Table 2 (`.//table-wrap[@id='tbl2']`) were anchored verbatim in `proof.json`:

1. Vaccine exposure in Results prose: "All 70 cases of VITT-associated cerebral venous thrombosis occurred after a first dose of the ChAdOx1 (Oxford–AstraZeneca) vaccine, compared with 21 (85%) of 25 patients with non-VITT cerebral venous thrombosis, in whom the remaining four patients had been given their first dose (three patients) or second dose (one patient) of BNT162b2 (Pfizer–BioNTech) vaccine." Table 1 separately prints: "Proportion given AstraZeneca vaccine 70 (100%) 21 (84%) 0·0040".
2. Primary outcome (death or dependency, modified Rankin score 3–6): "33 [47%] of 70 patients" in VITT versus "four [16%] of 25 patients; p=0·0061".
3. Concurrent extracranial thrombosis: "31 (44%) of 70 patients" in VITT versus "one (4%) of 25 patients" in non-VITT (Abstract: `p=0·0003`).
4. Table 2 non-heparin parenteral anticoagulant treatment outcome: `50` treated (`18 [36%]` died or dependent) versus `20` untreated (`15 [75%]`), `p=0·0031`.
5. Table 2 intravenous immunoglobulin (IVIG) treatment outcome: `55` treated (`22 [40%]` died or dependent) versus `15` untreated (`11 [73%]`), `p=0·022`.

## Deterministic Forensic Verification

Five checks were executed with the repository's deterministic `contingency` kernel.

1. `chk-az-vaccine-prose-pct-mismatch`. For `[[70, 0], [21, 4]]` (`n = 70` VITT, `n = 25` non-VITT, `p = 0.0040` via Fisher's exact test `p = 0.00397`), `21 / 25 = 84.00%` exactly. The Results prose prints `21 (85%) of 25`, which deviates by `1.0` percentage point from `84%` (and disagrees with Table 1's `21 (84%)`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY` (`percentage_mismatch`).
2. `chk-primary-outcome-mrs3-6`. Counts `[[33, 37], [4, 21]]` reproduce `47.1% -> 47%`, `16.0% -> 16%`, and uncorrected Pearson `chi2` `p = 0.00612` (`0.0061`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-extracranial-thrombosis`. Counts `[[31, 39], [1, 24]]` reproduce `44.3% -> 44%`, `4.0% -> 4%`, and uncorrected Pearson `chi2` `p = 0.00025` (`0.0003`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-nonheparin-anticoag`. Counts `[[18, 32], [15, 5]]` sum to `70` VITT patients and reproduce `36%`, `75%`, and uncorrected `chi2` `p = 0.00315` (`0.0031`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-ivig`. Counts `[[22, 33], [11, 4]]` sum to `70` VITT patients and reproduce `40%`, `73%`, and uncorrected `chi2` `p = 0.02188` (`0.022`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Results prose, `21` of `25` has an exact integer percentage of `84%` (`21 * 100 / 25 = 84`). To obtain `85%` at zero decimals with a denominator of `25` would require a numerator in `[21.125, 21.375]`, which is impossible for an integer count. Because Table 1 prints the correct `21 (84%)` alongside `p = 0.0040`, and all four remaining non-VITT patients are accounted for as BNT162b2 recipients (`3 + 1 = 4`), the `85%` in the prose is a narrative transcription typo.

## Falsification Checks & Alternative Explanations

Falsification checks confirmed that no missing data or rounding ambiguity accounts for the `85%` figure: the denominator (`25`) and the complementary count (`4` Pfizer–BioNTech recipients) are explicitly stated in the same sentence, and Table 1 reports `21 (84%)`. Across all other 30+ percentage statements in the Results, Table 1, and Table 2, every printed percentage reproduced cleanly.

One analytical observation outside the `contingency` defect rules was noted: for multiple venous infarction on admission neuroimaging (`10 [14%]` of `70` VITT vs `0` of `25` non-VITT), Results report `p = 0.046`. The expected count in the non-VITT positive cell is `10 * 25 / 95 = 2.63 < 5`. While Methods state that Fisher's exact test was used when any expected cell count was below 5 (which yields two-sided Fisher `p = 0.0582`), the printed `p = 0.046` matches uncorrected `chi2` (`p = 0.0457`). Because the kernel's `contingency` verifier accepts any of `chi2_uncorrected`, `chi2_yates`, or `fisher_exact_2sided`, this test-selection discrepancy is recorded as an uncounted observation.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict rests solely on the verified `85%` versus `84%` prose percentage mismatch for `21/25` non-VITT patients (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). What still stands: Table 1 prints the correct `21 (84%)`, and all primary outcome, extracranial thrombosis, and Table 2 treatment-group counts, percentages, and `p` values reproduce cleanly, leaving the clinical conclusions intact.
