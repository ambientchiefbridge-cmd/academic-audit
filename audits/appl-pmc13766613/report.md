# Audit report: appl-pmc13766613

Audited on 2026-12-14 CST under lease issue #2663, "Spatio-temporal clustering of dengue in Valle del Cauca, Colombia." by Hendrik Sy, Deninson A. Vargas-Gonzalez, Freddy Córdoba-Rentaría, Albert I. Ko, Johanna P. Daily, and Neal D. Alexander (*PLOS Neglected Tropical Diseases*, 2026-11-10, DOI `10.1371/journal.pntd.0014855`, PMCID `PMC13766613`) reproduces cleanly. Twelve kernel checks pass across the JATS XML full text, published PDF, supplemental DOCX tables, peer-review history, Zenodo R and Stata code archive, four NIH training grants, and 39 bibliographic references. Zero contingency impossibility, odds-ratio midpoint asymmetry, phantom citation, or timeline anomaly appears across any table or model.

## Target Work & Canonical Source Anchors

- Work ID and stratum: `appl-pmc13766613` (`applied-econ` track, `stratified_random` stratum).
- Canonical JATS XML (`pmc_pmc13766613`): `PMC13766613` from NCBI PMC (`181,853` bytes, `sha256: 3b9d7c6c3292cce92b287f8936806cbf857de7ac887dc9a26df26835f0ecf1bc`).
- Published Open-Access PDF (`s3_pdf_pmc13766613`): `PMC13766613.1.pdf` on PMC Open Data S3 (`2,131,065` bytes, `sha256: ac118b064057da222f77d3e507bcecd26e769c9041bae212b1a351cda2df99df`). Supplemental files `pntd.0014855.s001.docx`, `s002.docx`, and `s003.docx` (`S1-S3 Tables`) were downloaded from PMC S3 and verified offline.
- Zenodo Code Archive (`zenodo_code`): `GitHub_Dengue_cluster-v1.0.0.zip` (`DOI: 10.5281/zenodo.23383328`, `11,520` bytes, `sha256: 767ac9ac0dace320aec8fb78fb800dd8f5191e8ad63b8058cd1508782fcd3707`), containing `Aim1_spatial_analysis.R` (`268` lines) and `Aim2_hospitalization.do` (`191` lines).
- OpenAlex Canonical Reference Snapshots: `oa_ref031_carabali` (`10.1097/EDE.0000000000001353`, `sha256: ddb6c59322155c84ece7fb89a08133d60124c7fa52f25128b83ee017eae5a4a7`) and `oa_ref033_ocampo` (`10.1016/j.actatropica.2013.12.019`, `sha256: b19d60da36c858bf2c34dd40913ef280c42e650043a392d1c877645fd01d6343`).
- Peer Review and Editorial Chronology: received 2026-01-18, accepted 2026-10-25, published 2026-11-10 (`280` days across PLOS sub-articles `r001-r006`). JATS `<front>` names `Helton C. Santiago` (`contrib-type="editor"`), while `<sub-article>` lists `Helton Santiago` (`Academic Editor`), `Mabel Carabali` (`Section Editor` in `r001`), and `Michael Holbrook` (`Section Editor` in `r003-r006`). All six manuscript authors are verified distinct from editors.

## Audited Claims & Verbatim Quotes

In Results Section 3.1 (`.//sec[@id='sec012']`), the authors report `3,964` notified dengue cases in Valle del Cauca in 2022, `2,232` laboratory-confirmed cases (`56%`), and `1,973` cases (`50%`) inside the nine spatial scan municipalities after excluding `259` cases. They detect `28` clusters (`23` in Cali plus `1` each in Palmira, Yumbo, Jamundi, Florida, and Tulua) holding `632` of `1,973` cases (`32%`), with `20` clusters (`71.4%`) reaching 6 months and `26` (`92.9%`) spanning both seasons.

In Results Section 3.2 (`.//sec[@id='sec013']`) and `Table 2`, `2,104` laboratory-confirmed cases have non-missing socioeconomic stratum (`1,248` low SES 1-2 vs `856` medium-high SES 3-6 after `128` missing exclusions). `Table 3` (`.//table-wrap[@id='pntd.0014855.t003']`) reports higher hospitalization odds for low SES (`OR 1.30 [1.07 - 1.57], p = 0.009`), uninsured (`OR 3.41 [1.61 - 7.23], p = 0.001`), state-subsidized insurance (`OR 1.74 [1.41 - 2.15], p < 0.001`), and age 70 or older (`OR 2.47 [1.51 - 4.04], p < 0.001`). Methods Section 2.5 (`.//sec[@id='sec010']`) calculates a retrospective required sample size of `n = 1,947` at `80%` power and `alpha = 0.05`.

## Deterministic Forensic Verification

Twelve deterministic kernel checks in `proof.json` verify every quantitative layer:

- Sample conservation (`chk_case_flow_conservation`, `chk_ses_missing_conservation`): `1,973 + 259 = 2,232` for Aim 1 spatial scans, `2,104 + 128 = 2,232` for Aim 2 regression, and `3,964 - 385 = 3,579` for `S1 Table`.
- Contingency tables (`chk_t2_sex_contingency`, `chk_t2_severity_contingency`, `chk_t2_hospitalization_contingency` plus offline sweep of all `13` panels and `42` cell percentages in `Table 2` and `S2 Table`): every column sum equals `[1248, 856]` or `[1732, 2232]` (`[1475, 2104]` for SES rows), every percentage rounds within `0.1%`, and uncorrected Pearson chi-square (`Sex = 0.32150` vs `0.321`, `Severity = 0.00918` vs `0.009`, `S2 Sex = 0.34160` vs `0.342`) and Fisher exact tests (`S2 Ethnicity = 0.05537` vs `0.055`) reproduce verbatim.
- Multivariable odds ratios (`chk_t3_low_ses_or`, `chk_t3_subsidized_or`, `chk_t3_age70_or` plus offline sweep of all `27` ORs across `Table 3`, `S1 Table`, and the severity-adjusted model): every log-scale confidence interval passes midpoint symmetry with consistent Wald `Z` p-values.
- Spatial cluster arithmetic and Stata power (`chk_repro_sandbox_offline`, `repro.py`): summing the `23` Cali cluster counts printed in Figure 3 yields `567` (`32.0%` of `1,771`), `R` type-7 median `15.0` (IQR `12.5-23.5`), total cluster count `28`, and total cluster cases `632` (`32.0%` of `1,973`). Exact two-proportion integer ceiling calculation (`n0 = ceil(791.22) = 792`, `n1 = ceil(792 * 1248 / 856) = 1,155`) reproduces `n = 1,947` to the exact integer.
- Citations, timeline, and text (`chk_citation_carabali_2021`, `chk_editorial_timeline_clean`, `chk_llm_prompt_residue`): OpenAlex citation match passes (`10.1097/EDE.0000000000001353`), `280`-day timeline reproduces cleanly, and LLM residue scanning finds `0` hits.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Cohort hospitalization counts across text sections and tables reconcile completely under close accounting. In the Abstract, `"960 patients were hospitalized"` refers to the `Table 2` regression denominator (`627 + 333 = 960` of `2,104` non-missing SES cases, `45.6%`). Across all `2,232` laboratory-confirmed cases (`S2 Table`), `1,028` patients were hospitalized (`46.1%`), implying `68` hospitalized patients (`53.1%`) among the `128` excluded missing-SES cases. Including all `3,964` notified cases (`S2 Table`) yields `351 + 1,028 = 1,379` hospitalizations (`34.8%`), matching Results text cleanly.

Spatial cluster parameter sensitivity in `S3 Table` (`1,973` cases across `6`, `3`, and `1` month maxima yielding `28`, `18`, and `13` clusters) aligns with `Aim1_spatial_analysis.R`. Figure 4 bars accurately reflect the half-open monthly intervals from Figure 3 (`20` six-month, `2` five-month, `1` four-month, `3` three-month, `1` two-month, `1` one-month clusters).

## Falsification Checks & Alternative Explanations

Priority-profile association checking flagged shared NIH funders (`NCATS`, `FIC`, `NIAID`) with prior catalog audits showing contingency, ratio-CI, arithmetic, decision-p, and grant defects, alongside two unaudited catalog works (`appl-pmc7725931`, `appl-pmc8930970`) sharing co-author Albert I. Ko. Testing all contingency panels, all 27 odds ratios, NIH RePORTER project IDs (`10622099`, `9981048`, `9253346`, plus `5D43TW006589-20`), and ORCID employment records verified legitimate training-grant mentorship (`1UM1TR004400`, `5D43TW010540`, `5T32AI070117`, `D43TW006589`) with zero recurring defect.

Published decision letter `pntd.0014855.r003` documents that Reviewer 3 identified a typographic discrepancy (`OR 1.19` with `95% CI 0.94-1.34`, `p = 0.21`) during Revision 1, which the authors corrected to `OR 1.12 [0.94 - 1.34]` before acceptance. Batch PubMed (`26/26` PMIDs), Crossref (DOIs without PMIDs), DataCite (`10.5258/soton/wp00660`), and visual inspection of Figures 1-4 found `0` retractions and `0` image cloning defects. In `Aim2_hospitalization.do` lines 159-165, covariate-removal confounding deltas run on `severity_sample` rather than the severity-unadjusted primary model, a documented script detail leaving every published Table 3 and S1 Table estimate unchanged.

## Limitations & Scope of Verdict

Patient-level SIVIGILA surveillance line lists and residential coordinates are confidential under Colombian privacy regulations and Secretaría de Salud del Valle del Cauca governance, so individual regression fits and SaTScan Monte Carlo runs were not re-executed from raw case coordinates. Statistical checks verified exact arithmetic, contingency chi-square and Fisher tests, log-OR CI symmetry, Stata integer power arithmetic, public R and Stata scripts, Supplemental `S1-S3 Tables`, federal training grants, and published review history within those public-data bounds.

## License & AI-Assistance Disclosure

Structured audit records, report prose, and SVG diagrams in this bundle are dedicated to the public domain under `CC0-1.0`. The reproduction script `repro.py` is licensed under `Apache-2.0`. Forensic checks, metadata extraction, SVG rendering, and report drafting used AI assistance (`antigravity-hourly`) and passed deterministic kernel verification. All external XML, PDF, DOCX, API JSON, and code archive contents were treated strictly as untrusted data. No clinic, PHI, legal, or personal financial material appears in this bundle.

## Reproduction Steps

From the repository root, run the deterministic offline witness script and bundle verifier:

```bash
python audits/appl-pmc13766613/repro.py
python tools/desk.py check appl-pmc13766613 --live-fetch
```
