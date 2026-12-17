# Audit Report: An Online Survey for Pharmacoepidemiological Investigation (Survey of Non-Medical Use of Prescription Drugs Program): Validation Study.

- Work ID: `appl-pmc6914238`
- Track: `applied-econ`
- DOI: `10.2196/15830`
- PMCID: `PMC6914238`
- Journal: `Journal of medical Internet research`

## Target Work & Canonical Source Anchors

Black et al. (2019) validate the Survey of Non-Medical Use of Prescription Drugs (NMURx) Program using a nonprobability US adult online panel fielded in Q3 2018 (September 28 to November 21, 2018). From `148,274` invitations, `40,021` panelists initiated the survey, `29,998` eligible completed surveys remained (`30,001` complete less `3` data-collection errors shown in Figure 3), `157` respondents (`0.52%`) failed four careless-response criteria, and `29,841` final respondents were calibrated by generalized raking against American Community Survey (ACS) and National Health Interview Survey (NHIS) marginal targets (`N = 252,063,800`), then compared with `26` national benchmarks from ACS, NHIS, and NSDUH.

This audit anchors deterministically to the canonical NCBI JATS XML (`pmc_pmc6914238`):

- `pmc_pmc6914238` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6914238&retmode=xml` (SHA-256: `1af9a1a28b61d6fdcb0449ee1e8cb695cc0d3eeaf7a5ad80684ac90e2a4d3615`)

JATS `<contrib>` verification confirms `Gunther Eysenbach` holds `contrib-type="editor"`, `Xiaoyi Chen` and `Alexandru Dregan` hold `contrib-type="reviewer"`, and all eight named investigators (`Joshua Curtis Black` through `Richard C Dart`) carry `contrib-type="author"` with verified ORCIDs (`0` misattributed editors). In `priority_profile.json`, `confirmed_links` is empty, the six same-journal JMIR audits (`appl-pmc10131812`, `appl-pmc12123236`, `appl-pmc13035084`, `appl-pmc6315225`, `clin-pmc10474513`, `clin-pmc11997523`) all closed `REPRODUCED_CLEAN`, and five same-author or same-institution catalog entries (`appl-pmc13120540`, `nutr-pmc11812259`, `prec-pmc5462860`, `clin-pmc13032664`, `psyc-pmc6400437`) remain unaudited.

## Audited Claims & Verbatim Quotes

Primary survey flow proportions, inclusion-exclusion overlap conservation, opioid endorsement reduction divisions, Spearman volume correlation, and Table 4 demographic sums all match canonical JATS text:

> "There were 148,274 invitations sent to panelists, and 40,021 (26.99%) people initiated the survey. After eligibility assessment, 74.96% (29,998/40,021) of the completed questionnaires were available for analysis ( Figure 3 ). After careless responses were removed, the final participation rate was 20.13% (29,841/148,274)." (`pmc_pmc6914238`, Results section 3.1)

> "There were 157 respondents (0.52% of the sample) excluded based on careless or improbable responses ( Multimedia Appendix 1 , Section E)." (`pmc_pmc6914238`, Results section 3.2)

> "The relative percentage decrease in responses endorsing NMU of opioid ingredients was negatively correlated to dispensing volume (Spearman ρ=–.88, P <.001), confirming our hypothesis that misclassification due to careless response would have a greater impact on low-volume products." (`pmc_pmc6914238`, Results section 3.2)

> "After weighting, NMU of any pain reliever decreased from 7.8% to 6.2%, sedatives decreased from 4.5% to 3.4%, and stimulants decreased from 2.4% to 2.0%." (`pmc_pmc6914238`, Results section 3.4)

## Deterministic Forensic Verification

All seven registered deterministic checks (`chk_01_reexecution_tables_spearman` through `chk_07_llm_prompt_residue_clean`) passed with `REPRODUCED_CLEAN`:

1. `chk_01_reexecution_tables_spearman`: Inside the network-isolated sandbox, `repro.py` verifies `27 + 33 + 17 + 96 - 6 - 10 = 157` excluded respondents by inclusion-exclusion (`0` cell-percentage mismatches across Table 1), verifies all `10` Table 2 opioid endorsement reductions (`5.52%` hydrocodone to `39.74%` dihydrocodeine, `max_err < 0.005` pp) and exact Spearman correlation `-0.8788` (printed `-0.88`, exact two-sided `p = 0.000814 < 0.001`), verifies all `16/16` Nonhealth relative differences in Table 3 (`avg |RD| = 23.37%` unweighted, `18.79%` weighted, matching Figure 4A), and finds `0` CI containment or symmetry errors in Table 4.
2. `chk_02_contingency_flowchart_completion`: Verifies `40,021 / 148,274 = 26.99%`, `29,998 / 40,021 = 74.96%`, and `29,841 / 148,274 = 20.13%` within exact two-decimal rounding.
3. `chk_03_contingency_table4_sex`: Verifies `16,065` male (`53.84%`) plus `13,776` female (`46.16%`) equals `29,841` unweighted final respondents.
4. `chk_04_claim_consistency_table3_pain_nmu`: Confirms Results section 3.4 pain-reliever unweighted prevalence (`7.8%`) matches Table 3 row 38 (`7.75%`) within stated one-decimal rounding.
5. `chk_05_claim_consistency_included_n`: Confirms `n = 29,841` identically between Table 1 and Table 4 headers.
6. `chk_06_editorial_timeline_clean`: Confirms `2019-08-13` receipt to `2019-09-18` acceptance (`36` days, online `2019-10-25`) without anomalies.
7. `chk_07_llm_prompt_residue_clean`: Confirms `0` unedited AI prompt or refusal hits across the full article XML.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We tested sensitivity across Table 3's `26` relative-difference benchmarks and `Supplementary Figure 4A` (`Unweighted = 36.10%`, `Weighted = 24.76%`). Across all `16` Nonhealth benchmarks (race/ethnicity, marital status, education, employment, insurance) and the first `2` Health benchmarks (NHIS hospital stay `8.45%` and alcohol use `54.23%`), printed unweighted and weighted `Relative difference (%)` cells equal `100 * (p - b) / b` to within `0.01` percentage points (`23.37%` unweighted and `18.79%` weighted, matching Figure 4A verbatim).

For the remaining `8` NSDUH health rows (Table 3 rows 35 to 43), inverting both printed relative-difference columns via `p / (1 + RD/100)` yields virtually identical benchmark values across unweighted and weighted formulas (`64.88%`, `35.58%`, `10.61%`, `4.39%`, `1.29%`, `25.07%`, `3.80%`, `1.54%`), whereas the adjacent `National survey benchmark` column prints `[64.90, 34.88, 10.45, 4.06, 1.21, 25.45, 4.08, 1.68]`. Under the printed benchmark column, recomputed relative differences shift for `Past year NMU` (`90.89%` and `52.22%` vs. printed `76.58%` and `40.78%`), `Past month NMU` (`238.84%` and `144.63%` vs. printed `218.82%` and `130.22%`), and `Last year illicit use` (`44.12%` and `16.18%` vs. printed `54.63%` and `24.61%`). Recomputing the `26`-row weighted mean `|RD|` from the printed benchmarks shifts `24.76%` (printed in Figure 4B/Supplementary Figure 4A via `34.31%` health average) to `24.94%` (`34.81%` health average), and the implied NSDUH values (`4.39%`, `3.80%`) fall outside the printed 95% CIs (`[3.82, 4.30]`, `[3.85, 4.31]`), likely reflecting an undisclosed 2016 vs. 2017 NSDUH vintage swap noted in `Multimedia Appendix 1` Section H (`NSDUH 2016`) vs. Methods (`2017 NSDUH`). We record this benchmark-vintage observation in `examination_inventory` without issuing a kernel finding because no base-branch kernel validates relative-difference ratio formulas across unprinted historical benchmark tables.

## Falsification Checks & Alternative Explanations

Four alternative explanations and external checks were evaluated:

1. Cross-paper figure sweep and visual inspection: `lab-sweep` on senior author `Richard C. Dart` (`OpenAlex A5057826545`) across `35` PMC papers (`15` with S3 figures, `56` figures, `135` subpanels, `85` plots) returned `0` confirmed duplications (`confirmed_matches_count = 0`). Visual review of all five S3 figures (`jmir_v21i10e15830_fig1.jpg` to `fig5.jpg`) plus Supplemental Figures 1 and 4 confirms Figures 1-2 depict weighting formulas, Figure 3 conserves `40,021 - 10,020 = 30,001` and `30,001 - 157 - 3 = 29,841`, and Figures 4-5 depict raking and survey comparisons cleanly.
2. Reference resolution: All `32/32` extracted bibliography DOIs resolved individually in OpenAlex (`W2981471416` target `is_retracted = false`; `0/32` retracted references), and Crossref reported `update-to: None`.
3. Editorial cartel check: Reference-list checks confirm `0/43` bibliography entries cite handling editor `Gunther Eysenbach` or reviewers `Xiaoyi Chen` or `Alexandru Dregan`.
4. Appendix CHERRIES completion check: `Multimedia Appendix 1` (`jmir_v21i10e15830_app1.pdf`, 18 pages) reports `40,034` started and `30,002` completed (`74.9%`, page 9) before the `3` data-collection error removals documented in Figure 3 (`40,021`, `30,001`), representing `0.03%` pre-cleaning difference rather than an analytic conflict. In Table 4, ACS `Annual household income` sums to `96.87%` rather than `100%` because non-household group quarters are excluded from ACS household income denominators.

## Limitations & Scope of Verdict

Because respondent-level NMURx survey microdata and raking weight files are not deposited, individual raking weights, `31.2%` vs. `31.41%` unrounded bias-reduction digits, and the NSDUH benchmark vintage driving Table 3 rows 35-43 could not be re-executed directly; verification bounds to canonical JATS XML, `Multimedia Appendix 1`, Figure rasters, Crossref, and OpenAlex records. Consigliere MCP governance was inactive in this runtime and could not execute evidence logging through that server.

## License & AI-Assistance Disclosure

Audit prose, structured evidence JSON (`proof.json`, `source_snapshot.json`), and SVG diagrams are released under `CC0-1.0`; verification scripts (`repro.py`) are released under `Apache-2.0`. An AI auditing agent (`antigravity-hourly`) authored the deterministic verification checks, counterfactual script, diagram, and report.
