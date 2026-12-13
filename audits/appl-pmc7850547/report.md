# Audit Report: appl-pmc7850547

- Work ID: `appl-pmc7850547`
- Track: `applied-econ`
- Stratum: `stratified_random`
- DOI: `10.1093/jnci/djaa103`
- PMCID: `PMC7850547`
- Journal: Journal of the National Cancer Institute (JNCI, ePub August 6, 2020; Vol. 113, No. 2, pp. 122-130, 2021)
- Authors: Elisabeth F P Peterse, Reinier G S Meester, Lucie de Jonge, Amir-Houshang Omidvari, Fernando Alarid-Escudero, Amy B Knudsen, Ann G Zauber, and Iris Lansdorp-Vogelaar

## Target Work & Canonical Source Anchors

This audit examines Peterse et al. (2021), "Comparing the Cost-Effectiveness of Innovative Colorectal Cancer Screening Tests," funded by National Cancer Institute Grant U01-CA199335 (Cancer Intervention and Surveillance Modeling Network, CISNET). All inspected claims, scenario outputs, and summary tables anchor to two canonical open-access files recorded in `source_snapshot.json`:

- `pmc_pmc7850547` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7850547&retmode=xml` (108,382 bytes, SHA-256 `1249345e982058e1b69396543d8172581b92dc76fb8aea70af91c4d3d0590f6d`).
- `supp_djaa103` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC7850547.1/djaa103_supplementary_material.pdf` (13 pages, 266,812 bytes, SHA-256 `d5bc616eb6d6a40e10961da46c41ead819efe48f9b5f9722f99fd285cabbe454`).

Using the validated MISCAN-Colon microsimulation model from Erasmus University Medical Center, the authors compare five screening modalities across 10 strategies per 1,000 average-risk 50-year-olds (screened through age 75 with surveillance through age 85, 3% annual discounting, and a willingness-to-pay threshold of $100,000 per quality-adjusted life-year gained): annual FIT, colonoscopy every 10 years, computed tomographic colonography (CTC) every 5 years, PillCam COLON 2 every 5 or 10 years, multitarget stool DNA (mtSDNA) every 1 or 3 years, and methylated SEPT9 plasma DNA (`mSEPT9`) every 1 or 2 years. Four sensitivity scenarios in Supplementary Table 9 vary starting age (45 to 75), underlying CRC incidence (2016 USPSTF model version), longitudinal adherence (90% repeat participation, 15% crossover, 80% follow-up colonoscopy adherence), and systematic false-negativity (`mSEPT9` missing 12% of advanced adenomas and 18% of CRCs).

All eight contributors listed in `<contrib-group>` of the JATS XML carry `contrib-type="author"`, with zero handling editors listed (`editors = []`). Priority metadata linked nine previously confirmed findings in the catalog solely by shared funder (`NCI NIH HHS`, including five `CONTINGENCY_MARGIN_IMPOSSIBILITY` findings: `clin-pmc11405272`, `clin-pmc12988192`, `clin-pmc13768157`, `clin-pmc8338555`, and `prec-pmc9018425`, plus `appl-pmc5358512`, `nutr-pmc12343919`, `nutr-pmc13558311`, and `prec-pmc10954546`). Cross-checking all nine linked audit bundles showed zero overlapping authors (`shared_authors = []`) and distinct study teams. External PubMed and NIH RePORTER verification outside `source_snapshot.json` confirmed zero retracted works among all 44 cited PMIDs, aligned sensitivity/specificity inputs with cited trials (`Imperiale et al. 2014`, `Johnson et al. 2008`, `Potter et al. 2014` / FDA SSED P130001B, `Rex et al. 2015`, and `van Rijn et al. 2006`), matched grant `5U01CA199335-01` through `-05` to co-authors Iris Lansdorp-Vogelaar and Ann G Zauber at Memorial Sloan Kettering Cancer Center, and showed no undisclosed industry competing interests for the target authors across their related or self-cited CISNET PMC articles.

## Audited Claims & Verbatim Quotes

Nine deterministic kernel checks in `proof.json` anchor verbatim to the JATS XML and Supplementary PDF:

1. Supplementary Table 9 Scenario 1, Colonoscopy every 10 years (`chk_supp_t9_sc1_colonoscopy_total`, `supp_djaa103` page 11):
   > `Colonoscopy 10 2,497 13 2,992 5,002 162 195 7.697 78,669 -`
   Footnote `a` on page 12 (`supp_djaa103`) and in main Table 3 (`djaa103-T3`):
   > `a. Includes both diagnostic follow-up colonoscopies and colonoscopies for clinical detection of colorectal cancer.`
2. Main Table 3, Base case strategy counts (`chk_main_t3_colonoscopy_total`, `chk_main_t3_msept9_1y_colonoscopies`, `chk_main_t3_mtsdna_1y_colonoscopies`, `.//table-wrap[@id='djaa103-T3']`):
   > `Colonoscopy 10 1995 15 2725 4735 174 209 7.751 48 155`
   > `m SEPT9 1 7159 1548 2279 3827 165 194 8.574 D 63 253`
   > `mtSDNA 1 10 185 1233 2101 3334 173 205 10.798 D 214 974`
3. Supplementary Table 9 Scenarios 2 through 4, Colonoscopy every 10 years (`chk_supp_t9_sc2_colonoscopy_total`, `chk_supp_t9_sc3_colonoscopy_total`, `chk_supp_t9_sc4_colonoscopy_total`, `supp_djaa103` pages 11-12):
   > `Colonoscopy 10 2,278 10 1,753 4,041 108 130 6.004 99,296 -`
   > `Colonoscopy 10 1,869 18 2,634 4,521 169 203 7.707 20,495 -`
   > `Colonoscopy 10 1,995 15 2,725 4,735 174 209 7.751 48,155 -`
4. JATS publication history and model anchor (`chk_review_timeline`, `chk_llm_prompt_residue`):
   > `10 10 2019 18 5 2020 21 7 2020`
   > `The MISCAN-Colon model was developed by the Department of Public Health within Erasmus University Medical Center`

## Deterministic Forensic Verification

Running `tools/verify_audit.py` across the nine anchored checks establishes one arithmetic conservation defect (`FINDING_CONFIRMED`) and eight clean checks (`REPRODUCED_CLEAN`), alongside secondary rounding and table-formatting observations:

- Confirmed colonoscopy margin impossibility in Supplementary Table 9, Scenario 1 (`chk_supp_t9_sc1_colonoscopy_total`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): For Colonoscopy every 10 years starting at age 45, the table prints `2,497` screening tests (each a screening colonoscopy), `13` diagnostic colonoscopies, and `2,992` surveillance colonoscopies per 1,000 45-year-olds. Those three mutually exclusive procedure counts sum to `5,502`, yet the printed `Total no. of colonoscopies` column reports `5,002`, omitting `500` colonoscopies (`row_total_mismatch`).
- Clean colonoscopy conservation in all 49 remaining strategy rows (six representative checks in `proof.json` plus exhaustive verification across all 50 rows of Table 3 and Supplementary Table 9): Main Table 3 (`1,995 + 15 + 2,725 = 4,735`), Scenario 2 (`2,278 + 10 + 1,753 = 4,041`), Scenario 3 (`1,869 + 18 + 2,634 = 4,521`), and Scenario 4 (`1,995 + 15 + 2,725 = 4,735`), together with all 45 non-colonoscopy rows (`Diagnostic + Surveillance = Total`), conserve procedure counts identically.
- Clean review chronology and text integrity (`chk_review_timeline`, `chk_llm_prompt_residue`): Submission (`2019-10-10`), revision (`2020-05-18`), acceptance (`2020-07-21`), and online publication (`2020-08-06`) span a monotonic 285-day review interval, and the full JATS text shows zero LLM prompt or refusal artifacts.
- Exhaustive ICER, cost, and Figure checks outside the formal checks array: All 21 printed ICERs across Table 3 (`$1,092`, `$63,253`, `$214,974`, `$48,155`) and Supplementary Table 9 Scenarios 1 through 4 lie within feasible intervals implied by 3-decimal cost rounding (`+/- $500` per 1,000 persons) and integer QALYG rounding (`+/- 0.5`). Main Table 2 rounded total costs (`$1,656`, `$1,352`, `$531`) match unrounded component sums in Supplementary Table 3 (`$1,656.38`, `$1,352.44`, `$530.55`), and Figures 1 through 3 (`djaa103f1.jpg`, `djaa103f2.jpg`, `djaa103f3.jpg`) show zero duplicated panels. Results prose mislabels the `+63%` total colonoscopy ratio (`3,827` vs `2,349`) as `"diagnostic colonoscopies"`, and Supplementary Table 8 omits `mSEPT9` from the test-parameter subtable while printing an inverted confidence interval (`[0.0003, 0.000013]`) around `FIT` negative-test disutility `0.00006` and transposed digits in two other interval bounds (`CTC` positive disutility `0.00321` vs `0.00312`; `Serious GI` low cost `6,271` vs `6,217`).

## Counterfactual Mechanism & Sensitivity Analysis

![Forensic mechanism diagram](diagrams/mechanism.svg)

Comparing Scenario 1 (age 45 start) against the Base Case (age 50 start) identifies the exact counterfactual error behind `5,002`. Lowering the screening start age by 5 years adds one earlier screening window and longer post-polypectomy follow-up per 1,000 persons: screening colonoscopies rise from `1,995` to `2,497` (`+502`), diagnostic colonoscopies move from `15` to `13` (`-2`), and surveillance colonoscopies rise from `2,725` to `2,992` (`+267`). Adding those shifts to the Base Case total (`4,735 + 502 - 2 + 267`) yields `5,502`, identical to `2,497 + 13 + 2,992`. In fact, summing only the screening (`2,497`) and surveillance (`2,992`) columns already produces `5,489`, exceeding `5,002` by `487`. Substituting `0` for `5` in the hundreds position accounts for the entire `500`-procedure deficit (`5,502 - 500 = 5,002`). This transcription error in the colonoscopy total column does not alter Scenario 1's reported cost (`$7.697` million), QALYG (`195`), or ICER (`$78,669` per QALYG versus FIT), which use discounted lifetime societal costs and QALYs rather than total procedure counts.

## Falsification Checks & Alternative Explanations

We tested two alternative explanations for why `2,497 + 13 + 2,992` differs from `5,002` under `catalog/taxonomy.json`:

1. Alternative column definition or exclusion of a subset (`table_footnotes_checked = true`, `missing_data_footnote_quote`): Could `Total no. of colonoscopies` in Scenario 1 exclude diagnostic colonoscopies, partial surveillance colonoscopies, or initial screening exams? Excluding diagnostic colonoscopies (`13`) still gives `2,497 + 2,992 = 5,489 != 5,002`. Excluding screening colonoscopies gives `13 + 2,992 = 3,005 != 5,002`. Moreover, Footnote `a` applies identically across Main Table 3 and all four scenarios of Supplementary Table 9 (`"Includes both diagnostic follow-up colonoscopies and colonoscopies for clinical detection of colorectal cancer"`), and in all four comparison Colonoscopy 10y rows (`Base Case`, `Scenario 2`, `Scenario 3`, and `Scenario 4`), all three colonoscopy columns sum exactly to `Total no. of colonoscopies` (`4,735`, `4,041`, `4,521`, and `4,735`).
2. Rounding discrepancy: All four counts (`2,497`, `13`, `2,992`, `5,002`) are exact integers per 1,000 45-year-olds, and fractional rounding across `1,000` simulated cohorts cannot produce a `500`-colonoscopy shortfall.

## Limitations & Scope of Verdict

This audit verifies internal arithmetic conservation, citation metadata, and text integrity from the canonical PMC JATS XML and the 13-page online supplementary PDF (`djaa103_supplementary_material.pdf`). Neither the MISCAN-Colon simulation executable nor the R BCEA script for probabilistic sensitivity analysis was archived, preventing independent re-execution of lifetime disease trajectories, discounted costs, QALYGs, and cost-effectiveness acceptability curves. The OpenAlex reference API returned HTTP 429 during pre-screening and direct probe queries, so all 44 cited PMIDs were screened via NCBI PubMed `esummary` instead, and cross-document plagiarism checks were out of scope for this bundle. The `consigliere` MCP server was inactive in the runtime environment during this cycle, so automated authority gating and evidence logging could not be called. Within verified scope, the paper's cost-effectiveness ranking and ICER conclusions remain intact, while Supplementary Table 9 Scenario 1 contains a single `-500` colonoscopy-total transcription defect (`5,002` printed instead of `5,502`).

## License & AI-Assistance Disclosure

Audit structured records (`proof.json`, `source_snapshot.json`, `manifest.json`), report prose (`report.md`), and local diagrams (`diagrams/mechanism.svg`) are released under `CC0-1.0`; repository verification and kernel scripts under `tools/` remain licensed under `Apache-2.0`. This audit bundle was drafted and verified using AI model `antigravity-hourly` with deterministic Python verification via `tools/verify_audit.py`.
