# Audit Report: Novel lateral flow assay for point-of-care detection of Neisseria gonorrhoeae infection in syndromic management settings: a cross-sectional performance evaluation

- Work ID: `nutr-pmc11246789`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)02240-7`
- PMCID: `PMC11246789`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a cross-sectional diagnostic performance evaluation of a novel Neisseria gonorrhoeae lateral flow assay (NG-LFA) compared against Xpert CT/NG PCR in South African primary health-care clinics, published in The Lancet in 2024 (DOI `10.1016/s0140-6736(23)02240-7`, PMCID `PMC11246789`). The canonical source anchor is the NCBI PMC JATS full-text XML (`pmc_pmc11246789`), verified by SHA-256 in `source_snapshot.json`.

The study enrolled 200 symptomatic male patients with urethral discharge (first-void urine) and 200 symptomatic female patients with vaginal discharge (nurse-collected vaginal swabs), alongside 35 partner-notification participants evaluated separately. The JATS XML contains four tables (`T1`-`T4`) and one figure. No figure image or supplementary appendix PDF was examined. Because this is a cross-sectional diagnostic evaluation rather than an interventional trial, no ClinicalTrials.gov record applies.

## Audited Claims & Verbatim Quotes

The audited claims span the Table 1 baseline characteristics, Table 2 2x2 diagnostic contingency tables, Table 3 performance percentages, and the Table 4 and Results (`S12`) discordant-specimen reconciliation. In Table 2 (`T2`), male urine results read `LFA positive 123 2 125 LFA negative 5 70 75 Total 128 72 200` and female vaginal swab results read `LFA positive 33 6 39 LFA negative 3 158 161 Total 36 164 200`. In Results (`S12`), the discordant-specimen summary states: `Altogether, the results of microbiological investigation suggest that NG-LFA could be classified as true-positive in three discordant cases, false-positive in five, true-negative in one, and false-negative in six of the participants`. In Table 4 (`T4`), discordant participants are enumerated individually across `n=7` males and `n=9` females (16 total), with two rows labelled `True-negative LFA`: male `Participant 5` (`NS detected`, `NG PCR Negative`) and female `Participant 1` (`Not detected`, `NG PCR Negative`).

## Deterministic Forensic Verification

Four deterministic `contingency` kernel checks were executed:

1. `chk-t4-discordant-tally` (contingency). Encoding the 16 discordant specimens from Table 4 by sex (rows: male n=7, female n=9) and resolution category (columns: true-positive LFA `[1, 2]`, false-positive LFA `[1, 4]`, true-negative LFA `[1, 1]`, false-negative LFA `[4, 2]`) produces column totals `[3, 5, 2, 6]` and grand total 16. Testing against the Results prose column totals `[3, 5, 1, 6]` confirms a column-total mismatch (`reported: 1`, `actual: 2` for true-negative LFA; narrative sum `3 + 5 + 1 + 6 = 15`). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-male-urine` (contingency). Table 2 male urine counts `[[123, 2], [5, 70]]` reproduce row totals `[125, 75]`, column totals `[128, 72]`, total N=200, and all four Table 3 metrics (sensitivity 96.1%, specificity 97.2%, PPV 98.4%, NPV 93.3%). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-female-swab` (contingency). Table 2 female swab counts `[[33, 6], [3, 158]]` reproduce row totals `[39, 161]`, column totals `[36, 164]`, total N=200, and all four Table 3 metrics (sensitivity 91.7%, specificity 96.3%, PPV 84.6%, NPV 98.1%). Verdict: REPRODUCED_CLEAN.
4. `chk-t1-employment` (contingency). Table 1 employment counts `[[90, 79, 31], [59, 76, 65]]` sum to 200 per sex (400 total) and reproduce all six printed integer percentages. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Results text (`S12`), the sentence preceding the discordant tally discusses the single participant with a positive PCR for Neisseria polysacchareae and negative N gonorrhoeae PCR (`Participant 5` in males). In Table 4, female `Participant 1` also had a negative NG PCR (`Not detected` for Neisseria species PCR) and is classified in the Comment column as `True-negative LFA`. Omitting that second true-negative case reduces the narrative tally from 16 (`3 + 5 + 2 + 6`) to 15 (`3 + 5 + 1 + 6`). Adding the second true-negative LFA case restores exact margin conservation across Table 4 without altering any count in Table 2 or any diagnostic performance estimate in Table 3.

## Falsification Checks & Alternative Explanations

We checked Table 4 footnotes and missing-data notes to test whether one of the two `True-negative LFA` rows was excluded from the summary sentence due to missing PCR, culture, or NG-MAST results. Table 4 reports complete NG PCR and Neisseria species PCR results for all 16 discordant specimens, and the preceding sentence in `S12` explicitly enumerates `seven in male patients and nine in female patients` (7 + 9 = 16). Notably, the JATS XML also prints `1G` in place of `16` twice (`observed in 1G participants` in `S12` and `three out of 1G cases` in `S13`), consistent with a character-substitution typesetting artifact, whereas `true-negative in one` is an explicit numeric word that makes the four-category sum equal 15. Separately, independent recomputation of all ten Table 3 Wilson 95% confidence intervals matches the printed bounds within 0.1 percentage points (`191/200` accuracy upper bound 97.61% vs printed 97.7%).

## Limitations & Scope of Verdict

This audit evaluates the printed tables and counts in the canonical JATS XML (`pmc_pmc11246789`) and does not re-analyse raw fluorescence reader data, NG-MAST sequencing files, or supplementary appendix tables. The confirmed margin discrepancy is confined to a one-case narrative undercount of true-negative discordant specimens in `S12` and does not affect the headline sensitivity, specificity, PPV, NPV, or accuracy findings reported in Tables 2 and 3.
