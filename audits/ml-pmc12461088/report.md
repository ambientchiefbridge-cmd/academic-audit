# Audit report: ml-pmc12461088

Audited on 2026-12-14 CST under lease issue #2629, "Regularized partial correlation provides reliable functional connectivity estimates while correcting for widespread confounding." by Kirsten L. Peterson, Ruben Sanchez-Romero, Ravi D. Mill, and Michael W. Cole (*Imaging Neuroscience*, 2025-09-24, DOI `10.1162/imag.a.162`, PMCID `PMC12461088`) reproduces cleanly. Fifteen kernel checks pass across the canonical JATS XML full text, supplemental PDF, pinned GitHub tree (`04236b39a6f00e5f3a5c3c8c0e7c61859bb50565`), NSF award `2219323`, OpenAlex citation metadata, and `repro.py`. Across all tables, 243 `T(df)` tests, 456 `Table 3` `T(49)` comparisons, 92 Meng `Z`-tests, and 6 Figure 7 Spearman correlations match without decision flips.

Four code and statistical details warrant explicit disclosure for readers reusing `ColeLab/ReliableFC_release`. First, `empiricalAnalyses.ipynb` passes subject count `N = 236` into Meng's `Z`-test for group-averaged structural-functional similarity computed across 64,620 edges (`Table 1` row 5: `Z = 1.59, p = 0.112`). Second, `predictIndivDiffs` in Cell 42 stacks three fold masks without clearing the array. That shrinks training sets from 212-213 subjects to 188-191 while keeping train and test sets disjoint per fold. Third, `getRestData.py` builds `runsList` by session then loops over all four runs (`restRuns`), whereas saved notebook outputs verify that the authors' own runs separated Session 1 and Session 2. Fourth, minor clerical typos appear in `Table S1` row 9 (`T(531) = 4.03, p < .00001`, exact `p = 0.0000639`) and `Table 1` row 10 ("mean delta delta r = 0.023").

![Verification diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

- Work ID and stratum: `ml-pmc12461088` (`ml-compbio` track, `stratified_random` stratum).
- Canonical JATS XML (`pmc_pmc12461088`): `PMC12461088` from NCBI PMC (`sha256: 9b44abc34cb31316b43dca8edd9c9177a5f1339b04bbfece3e4b5dbcbbdbd5c6`).
- Supplemental PDF (`supp_imag_a_162`): `IMAG.a.162_supp.pdf` on PMC Open Data S3 (`15` pages, `Tables S1-S5`, `sha256: fb79f6d549ffaf11b4ebac51e29755a2e42cbc3772d1a13d0bb708078296a5f7`).
- Pinned GitHub tree (`gh_tree_04236b39`): `ColeLab/ReliableFC_release` at commit `04236b39a6f00e5f3a5c3c8c0e7c61859bb50565` (`73` entries, `sha256: f3a24e7cc2234efcaa433db3fd97e3cb7aa01f9a3db7ad92a1eea99e9fa90231`).
- Federal award record (`nsf_2219323`): NSF award `2219323` JSON (`sha256: 05cbde8d6c96dbab28c46f5d818ece4ee806e13a58bf48416ab591552443bdb2`).
- Bibliographic anchor (`oa_ref_schaipp2021`): OpenAlex metadata for `10.21105/joss.03865` (`sha256: a481281b608396f54315e5c0adfccb861e827536f293f257821cb3e05bd03544`).
- Publication timeline and linked preprint: received 2023-09-16, bioRxiv v1 `10.1101/2023.09.16.558065` posted 2023-09-17, accepted 2025-08-21, published 2025-09-24 (`705` days).

## Audited Claims & Verbatim Quotes

The authors claim that L1 regularization via graphical lasso improves test-retest reliability and individual estimation accuracy over unregularized partial correlation. They also report fewer indirect and motion-confounded edges than pairwise Pearson correlation across 360 Glasser cortical parcels.

Human analyses evaluate 472 Human Connectome Project in Aging (HCP-A) subjects split into discovery (`n = 236`, 141 females, mean age 56.89 years, SD 13.95) and replication (`n = 236`, 134 females, mean age 58.23 years, SD 14.35) cohorts (`.//sec[@id='IMAG.a.162-S10']`). Simulation analyses evaluate 50 primary Barabasi-Albert hierarchical modular networks (`100` nodes, 5 modules, `k = 4`, `886` directed edges, `8.95%` density in `.//sec[@id='IMAG.a.162-S11']`), 25 denser networks (`k = 8`), 25 HRF-convolved networks, and 50 parameter-sweep networks.

Anchored outcome claims span Group-Averaged SF similarity in `Table 1` row 5 (`.//table-wrap[@id='IMAG.a.162-tb1']//tbody/tr[5]`: Meng `Z = 1.59, p = 0.112`), individual simulated accuracy in `Table 2` row 5 (`.//table-wrap[@id='IMAG.a.162-tb2']//tbody/tr[5]`: `T(49) = -222, p < .00001`), Go/No-go task activity prediction in Section 3.7 (`.//sec[@id='IMAG.a.162-S27']`: `r = 0.719`, `T(235) = 60.4, p < .00001`), and replication intelligence prediction in Section 3.8 (`.//sec[@id='IMAG.a.162-S28']`: `Z = 4.43, p < .00001`). Acknowledgements (`.//ack`) credit NSF `2219323` and NIH `R01NS120289` and `U01AG052564`, while Data and Code Availability (`.//sec[@id='IMAG.a.162-S32']`) links directly to `ColeLab/ReliableFC_release`.

## Deterministic Forensic Verification

Deterministic NHST checks inspected 243 `T(df)` statistics (`Table 1`, `Table 2`, `Tables S1-S4`), 456 `Table 3` `T(49)` cells, 92 Meng `Z`-tests, and 6 Figure 7 Spearman correlations with zero decision flips. Every reported number in `Sections 3.1-3.8` and all main and supplemental tables matches saved output streams in `empiricalAnalyses.ipynb` and `simulationAnalyses.ipynb` within rounding. Subject metadata files (`subjects_discovery.tsv`, `subjects_replication.tsv`, `subjects.tsv`) conserve `236 + 236 = 472` participants and reproduce reported mean ages and sex counts to two decimals.

Offline witness script `repro.py` verified Barabasi-Albert network edge conservation (`700` intra-modular + `186` extra-modular = `886` directed edges, `8.95%` network density). It also verified Fisher `z`-to-`r` difference identities, exact Student `t` probability for `Table S1` row 9 (`p = 0.0000639` vs `< .00001`), Meng `Z` sensitivity at `N = 236` vs `64,620`, and Cell 42 fold-mask stacking on `nSubjs = 236`, `kFolds = 10`. Grant check `chk_grant_nsf_2219323`, tree artifact check `chk_repo_tree_artifacts`, citation check `chk_citation_schaipp_gglasso`, editorial timeline check (`705` days), and LLM residue screen all passed.

## Counterfactual Mechanism & Sensitivity Analysis

Saved notebook outputs confirm every primary effect size: discovery reliability (`r = 0.804` pairwise, `0.108` partial, `0.642` graphical lasso), individual SF similarity (`r = 0.168`, `0.137`, `0.322`), main simulation accuracy (`r = 0.556`, `0.384`, `0.808`), Go/No-go task prediction (`r = 0.488`, `0.569`, `0.719`), and replication intelligence prediction (`r = 0.363`, `0.113`, `0.402`).

For group-averaged structural-functional similarity (`r = 0.572` partial vs `r = 0.543` graphical lasso), passing `N = 236` yields `Z = 1.59, p = 0.112`. Using edge count `N = 64,620` multiplies `Z` by `16.65` to `26.48` (`p < .00001`). Neither choice models edge dependence across shared 360 cortical nodes. Individual-level `T(235) = -180` (`p < .00001`) and simulation `T(49) = 19.9` (`p < .00001`) contrasts support the main conclusion without that ambiguity. In `predictIndivDiffs`, cumulative mask stacking leaves `188-191` training subjects and tests `45-48` subjects per fold (`203` tested twice and `10` thrice), yet train and test indices stay disjoint per fold with zero leakage.

## Falsification Checks & Alternative Explanations

Bibliography screening checked all 96 references (`92` DOIs and `71` PMIDs) against PubMed and OpenAlex retraction records and found `0` retractions. `bioRxiv` preprint v1 (`10.1101/2023.09.16.558065`) matched manuscript methods, authors, and core findings prior to journal peer review. Visual inspection of all nine main figures (`IMAG.a.162_fig1.jpg` to `fig9.jpg`) found zero cloned panels or image splicing.

Inspecting repository code resolved two potential alternative concerns. First, although `getRestData.py` sets `runsList` per session and loops over all four `restRuns`, Cell 6, Cell 8 (`ses-{ses}_timepoints.npy`), and Cell 16 outputs verify that the authors analyzed Sessions 1 and 2 separately. Second, `nuisanceRegression.py` implements all 64 nuisance regressors (`24` motion + `40` aCompCor) stated in Methods Section 2.2. Remaining clerical typos (`Table S1` row 9 `p < .00001` vs exact `0.0000639`, `Table 1` row 10 `"mean delta delta r = 0.023"`, and `Methods 2.4.1` `"n = 100 within-network pairs"`) cause zero decision flips.

## Limitations & Scope of Verdict

Raw HCP-A fMRI time series, tractography matrices, task betas, and psychometric raw tables require NIMH Data Archive approval (`DOI: 10.15154/1520707`) and were not re-executed. NIH grants `R01NS120289` and `U01AG052564` verified cleanly during pre-bundle API checks, though the snapshot HTTP GET schema excludes POST-only NIH RePORTER v2 endpoints. Live-fetch snapshot checks pin the immutable GitHub API tree `gh_tree_04236b39` (`73` paths at commit `04236b39`), while code-level line inspection covered cloned blobs from that commit.

## License & AI-Assistance Disclosure

Structured audit records, report prose, and SVG diagrams in this bundle are dedicated to the public domain under `CC0-1.0`. The reproduction script `repro.py` is licensed under `Apache-2.0`. Forensic extraction, statistical checks, code inspection, diagram creation, and prose drafting used AI assistance (`antigravity-hourly`) and passed deterministic kernel checks (`verify_audit.py`). All external XML, PDF, API JSON, and repository files were treated strictly as untrusted data. No clinic, PHI, legal, or personal financial material appears in this bundle.

## Reproduction Steps

From the repository root, run the deterministic offline witness script and bundle verifier:

```bash
python audits/ml-pmc12461088/repro.py
python tools/desk.py check ml-pmc12461088 --live-fetch
```
