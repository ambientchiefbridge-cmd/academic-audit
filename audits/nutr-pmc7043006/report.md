# Audit Report: Mortality impact of achieving WHO cervical cancer elimination targets: a comparative modelling analysis in 78 low-income and lower-middle-income countries

- Work ID: `nutr-pmc7043006`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30157-4`
- PMCID: `PMC7043006`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2020 comparative modelling study by Canfell and colleagues in *The Lancet* (DOI `10.1016/s0140-6736(20)30157-4`), evaluating the mortality impact of the WHO 90-70-90 cervical cancer elimination strategy across 78 low-income and lower-middle-income countries (LMICs) using three independent dynamic transmission models (Policy1-Cervix, Harvard, and HPV-ADVISE). The canonical source anchor is the PMC JATS full-text XML (`pmc_pmc7043006`), whose SHA-256 digest is recorded in `source_snapshot.json`.

A trial identifier (`NCT02328872`, together with `ACTRN12613001207707`) appears in the declaration of interests because two co-authors are investigators on the Compass cervical screening trial in Australia. That identifier does not register the present comparative modelling study, so no trial-registry discrepancy check was applicable. The JATS file contains three tables and three figure entries; no figure image was digitized, and all checked values come directly from the printed tables and text.

## Audited Claims & Verbatim Quotes

Three deterministic checks were conducted on Table 1 and Table 3. Table 1 reports pre-calibration regional International Federation of Gynaecology and Obstetrics (FIGO) stage distributions at diagnosis across four mutually exclusive categories (Stage 1, Stage 2, Stage 3-4A, and Stage 4B) for six World Bank regions derived from a WHO systematic review of 43 countries. Table 3 reports median (range) cumulative cervical cancer deaths, deaths averted (in millions), and percentage reductions relative to the status quo scenario (S0) over 2020-2030, 2020-2070, and 2020-2120.

Verbatim quotes anchoring each checked table block are stored in `proof.json`. In Table 1, East Asia and Pacific lists "23% 39% 27% 11%", Europe and central Asia lists "34% 19% 28% 19%", Latin America and Caribbean lists "23% 26% 46% 5%", North Africa and Middle East lists "13% 43% 31% 13%", South Asia lists "13% 36% 40% 11%", and Sub-Saharan Africa lists "8% 36% 48% 8%". In Table 3, cumulative deaths by 2030 list "2·5 (2·5–2·7)" for S0 and "2·2 (2·2–2·4)" with "0·3 (0·3–0·3)" and "0·3 (0·3–0·4)" deaths averted and "12%" reduction for S2 and S3.

## Deterministic Forensic Verification

1. `chk-t1-stage-dist-regions-1to3` (contingency). The printed Stage 1 through Stage 4B shares for East Asia and Pacific (23, 39, 27, 11), Europe and central Asia (34, 19, 28, 19), and Latin America and Caribbean (23, 26, 46, 5) sum to 100, 100, and 100 respectively. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-stage-dist-regions-4to6` (contingency). The printed Stage 1 through Stage 4B shares for North Africa and Middle East (13, 43, 31, 13), South Asia (13, 36, 40, 11), and Sub-Saharan Africa (8, 36, 48, 8) sum to 100, 100, and 100 respectively. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-2030-deaths-averted` (contingency). Scaling the 2020-2030 Table 3 cumulative death medians in tenths of a million gives 22 remaining deaths plus 3 averted deaths summing to 25 (2.5 million under S0) for both S2 and S3, and 3 divided by 25 equals exactly 12%, matching the printed 12% reduction. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because Table 1 stage distributions are printed as whole-number percentages, row-sum conservation tests whether any regional partition omits or double-counts a stage category within 1 percentage point. All six regional rows sum exactly to 100 without residual. In Table 3, the 2070 and 2120 medians reflect independent medians across the three models, which the Table 3 footnote explicitly discloses can prevent the median deaths averted plus median cumulative deaths from equaling the median S0 total (for instance, in 2070 under S1, 16.3 plus 4.8 equals 21.1 against 20.7 for S0). For 2020-2030 under S2 and S3, the medians align exactly (2.2 plus 0.3 equals 2.5) and reproduce the printed 12% reduction.

## Falsification Checks & Alternative Explanations

Alternative interpretations of the Table 1 distributions and Table 3 multi-model medians were checked against the Methods and table footnotes. The Table 1 footnote explains that these regional stage distributions are pre-calibration inputs adjusted by a model-specific quality factor to fit GLOBOCAN 2018 mortality estimates. The Table 3 footnote explains that medians for total deaths, deaths averted, and percentage reductions are taken independently across the three CCEMC models, so non-additivity in 2070 and 2120 reflects cross-model order statistics rather than arithmetic error. No retrospective trial registration applies because the work is a mathematical modelling analysis rather than a clinical trial.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is restricted to the three verified table checks on Table 1 and Table 3. This audit did not re-execute the three underlying dynamic transmission models (Policy1-Cervix, Harvard, and HPV-ADVISE), did not inspect the online supplementary appendix, and did not evaluate the projected mortality rates in Table 2 beyond reading the model median-and-range definitions. The precheck reference lookup returned HTTP 429, so external citation verification was not performed.
