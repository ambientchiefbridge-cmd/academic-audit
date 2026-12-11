# Audit Report: ml-pmc10322709

## Target Work & Canonical Source Anchors

This audit evaluates Morton et al. (2023), "Multi-level analysis of the gut-brain axis shows autism spectrum disorder-associated molecular and microbial profiles," published in Nature Neuroscience (DOI `10.1038/s41593-023-01361-0`, PMCID `PMC10322709`, PMID `37365313`, OpenAlex `https://openalex.org/W4382139746`, published under a CC-BY-4.0 open access license). Primary full-text verification anchors to the live NCBI Entrez PMC JATS XML (`PMC10322709_fullText.xml`, `225,392` bytes, SHA-256 `8360d9f1fa615b6da44b83898df7595d3672b869516723fb05c7e5aee2103e39`, retrieved `2026-12-11T02:17:36Z` / `2026-12-10 20:17:36 CST`). JATS `<history>` and `<pub-date>` tags record manuscript receipt on `2022-11-11`, acceptance on `2023-05-13`, and epub publication on `2023-06-26` (183-day review turnaround). Inspecting every `<contrib>` element confirms 43 `contrib-type="author"` entries and zero handling editors named in JATS front or back matter (`notes-type="peer-review"` refers to anonymous reviewers). Crossref (`10.1038/s41593-023-01361-0`) and OpenAlex metadata record zero retractions, corrections, or errata (`is_retracted: false`). Catalog priority profiling reports `priority_score: 26.97` with `confirmed_links: []` and `clean_links: []`, alongside seven same-author catalog entries and 39 institutional cluster entries spanning 33 OpenAlex institutions, indicating no prior confirmed or clean audits along shared author, team, institution, or editor links. Supplementary data verification anchors to the CC-BY-4.0 supplemental workbook (`41593_2023_1361_MOESM3_ESM.xlsx`, `22,475,812` bytes, Tables S4 through S16), supplemental PDF tables (`41593_2023_1361_MOESM1_ESM.pdf`, `306,651` bytes, Tables S1 through S3), and the public analysis notebook archive on GitHub (`mortonjt/asd_multiomics_analyses`) and Zenodo (`10.5281/zenodo.7877350`).

## Audited Claims & Verbatim Quotes

Five claims anchored directly in `PMC10322709_fullText.xml` were subjected to deterministic verification:

1. Global cytokine and 16S differential correlation (`//body/sec[2]/sec[4]/p[1]`): "16S microbial differentials estimated from Zurita et al. 24 were associated with TGF-beta and were positively correlated with the global microbial log fold changes between ASD and control pairs (TGF-beta: r = 0.237, P = 2.84 x 10 -5 ) (Supplementary Tables 1 and 9 ). In contrast, the global microbial log fold changes had little correlation with interleukin (IL)-6 concentrations ( r = 0.07, P = 0.17)."

2. Dataset count partition across omic cohorts (`//body/sec[1]/p[7]` and `//table-wrap[@id='Tab1']`): "across multiple potential ASD subtypes implicit in 25 omic datasets (Table 1 )."

3. Transforming growth factor beta global correlation NHST check (`//body/sec[2]/sec[4]/p[1]`): "correlated with the global microbial log fold changes between ASD and control pairs (TGF-beta: r = 0.237, P = 2.84 x 10 -5 ) (Supplementary Tables 1 and 9 )."

4. Microbe and diet co-occurrence principal component correlation (`//body/sec[2]/sec[6]/p[1]`): "only principal component (PC) 3, which explains 3% of the microbe-diet variance, could differentiate between ASD and neurotypical diets ( r = 0.26, P = 0.004)"

5. Funding and commercial competing-interest disclosures (`//notes[@id='FPar4']`): names commercial officer, founder, board, equity, and advisory roles for seven authors (`R.H.M.`, `T.D.L.`, `S.K.M.`, `R.J.X.`, `R.B.`, `J.T.M.`, `G.T.-O.`) before stating `"The remaining authors declare no competing interests"`, alongside five `<funding-group>` awards (`NICHD`, `Wellcome Trust WT206194`, `NSFC 82071733`, `ERC-2020-COG 101001355`, `ISF 818/17`) and a research grant from Teva Pharmaceuticals in `<ack>`.

## Deterministic Forensic Verification

All five base-branch forensic kernel checks pass with verdict `REPRODUCED_CLEAN`:

```
check_id                            kernel               verdict           summary
chk-reexecution-moesm3-tables       reexecution_sandbox  REPRODUCED_CLEAN  max_exact_stat_delta=2.33e-08
chk-table1-dataset-count-partition  contingency          REPRODUCED_CLEAN  4+1+2+1+1+1+2+10+3 = 25 studies
chk-cytokine-tgfb-nhst              nhst                 REPRODUCED_CLEAN  r=0.237, df=301, P=2.84e-05 (recomp 3.074e-05)
chk-diet-pc3-nhst                   nhst                 REPRODUCED_CLEAN  r=0.26, df=109, P=0.004 (recomp 0.00585)
chk-coi-and-funding-clean           funding_coi          REPRODUCED_CLEAN  explicit commercial COI & grants disclosed
```

Inside the network-disabled `reexecution_sandbox`, [repro.py](repro.py) evaluates CC-BY-4.0 CSV exports extracted without modification from `41593_2023_1361_MOESM3_ESM.xlsx`: `data/Table_S8_permanova.csv` (`757` bytes), `data/Table_S9_cytokines.csv` (`76,774` bytes), `data/Table_S15_diet_mmvec.csv` (`1,374,692` bytes), `data/Table_S13_gbm_published.csv` (`1,244` bytes), and `data/Table_S14_pathway_pairs.csv` (`2,928` bytes). Across all nine PERMANOVA rows in `Table_S8`, every `SumsOfSqs / Df` ratio equals reported `MeanSqs` within `3.71e-10`, yielding constant implied residual mean squares (`0.245847911` over `df2 = 682` and `N = 692` age-sex matched samples; `0.213374824` over `df2 = 81` and `N = 212` sibling-matched evaluations). On `Table_S9` (`303` microbes), Pearson correlation between `TGFb` and global `mean` differentials is `r = 0.23795679` (`P = 2.8486e-05`), and correlation between `IL6` and `mean` is `r = 0.07839885` (`P = 0.17347`). On `Table_S15` (`111` dietary compounds across `646` microbes), every two-sided Student t-test p-value reproduces at `df = 46` (`48` matched baseline participants) within `2.33e-08`, and singular value decomposition recovers `|r| = 0.26985531` (`P = 0.0041799`) along PC3 against dietary t-statistics.

![Multi-omic verification and pathway discrepancy summary for ml-pmc10322709](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting the repository notebooks (`1a-core-classification.ipynb`, `2e-A-gather-compounds.ipynb`, `2e-C-metabolic-network-embedding.ipynb`, `2e-gut-brain-module.ipynb`, `3-fg-core-dietary-analysis.ipynb`, `4-FMT-analysis.ipynb`) alongside `MOESM3` isolates two systematic reporting patterns outside the reproduced statistics above. First, across multiple analyses the text truncates floating-point values downward rather than rounding to nearest: `r = 0.23796, P = 2.8486e-5` becomes `r = 0.237, P = 2.84e-5`; `r = 0.07840, P = 0.17347` becomes `r = 0.07, P = 0.17`; `r = 0.26986, P = 0.00418` becomes `r = 0.26, P = 0.004`; `r = 0.22842, P = 4.302e-9` becomes `r = 0.22, P = 4.3e-9`; and FMT percentages `216/236 = 91.53%` and `124/216 = 57.41%` become `91%` and `57%`.

Second, Section Results (`//body/sec[2]/sec[5]/p[1]`) and Methods exhibit unresolved version drift and a helper-script regular-expression defect in the secondary cross-omics KEGG pathway and gut-brain module (GBM) summaries:

1. In `2e-gut-brain-module.ipynb`, `re.compile(r'K[0-d]+')` uses the ASCII character range `0` through `d` (which captures uppercase letters and punctuation alongside digits) on the external Valles-Colomer et al. (2019) GBM file, matching `208` tokens of which `10` are non-KEGG strings (`6x 'KEGG'`, `2x 'K2'`, `1x 'KADH'`, `1x 'KADC'`). The notebook then divides deduplicated intersecting IDs (`101`, which includes `2` `Control-associated` KOs, `K00486` and `K13503`) by `208` raw occurrences to print `101/208 = 48.56%` (`"48.5%"`), whereas restricting to deduplicated valid `K\d{5}` GBM KOs (`159` unique KOs) increases overlap to `101/159 = 63.52%` across all `Table_S11` KOs (`2,472` total) or `99/159 = 62.26%` for `ASD-associated` KOs (`2,227` unique).

2. Cited `Table_S13` (`data/Table_S13_gbm_published.csv`) contains only `13` rows spanning `3` KOs (`K00656`, `K00925`, `K03737`) with legacy p-values (`0.000153022` and `0.000611995`), rather than the `266` deduplicated `(Pathway, KO, pvalue, class)` rows (`101` KOs; p-values `1.8e-138` to `3.16e-198`) obtained when running the notebook on published `Table_S11`.

3. Prose in `//body/sec[2]/sec[5]/p[1]` reports `"138 microbial and 1,772 human metabolic encoding genes"` and `"Ninety-five human metabolic pathways"`, citing `Table_S14`, whereas Methods states `"2,176 statistically significant microbial genes"` and `"1,570 human transcripts"`, `Table_S12` contains `1,570` unique human genes (`1,500` `ASD-associated`, `92` `Control-associated`, `22` shared), and published `Table_S14` (`data/Table_S14_pathway_pairs.csv`) contains `46` paired pathway rows (`42` unique human pathways) instead of the stale `[95 rows x 3 columns]` output preserved in `2e-C-metabolic-network-embedding.ipynb` cell 33.

## Falsification Checks & Alternative Explanations

Adversarial falsification tested whether candidate numerical shifts constituted computational defects or documented pipeline behavior:

1. Degrees of freedom (`df = 46`, `n = 48`) in `Table_S15` vs `Table 1` (`26` dietary pairs, `52` subjects): Methods explicitly discloses that `"Individuals who could not be matched were excluded from the meta-analysis"`, and `3-fg-core-dietary-analysis.ipynb` applies bipartite matching directly to the baseline dietary subset, leaving `48` matched participants (`24` pairs). Checking all `111` rows at `df = 46` yields zero mismatches beyond `2.33e-08`.

2. Rounding vs truncation on NHST Pearson correlations: using the truncated prose values (`r = 0.07` vs `P = 0.17` at `n = 303`, and `r = 0.26` vs `P = 0.004` at `n = 111`) introduces small analytical p-value offsets, whereas plugging unrounded `Table_S9` (`r = 0.078399`, `P = 0.17347`) and `Table_S15` (`r = 0.269855`, `P = 0.004180`) values reproduces exact two-sided Pearson p-values within float rounding.

3. `Table 1` 16S study count (`10` studies vs `12` references cited and `11` studies mentioned in Results): separating the `7` cross-sectional age-sex matched studies and `3` sibling studies (`10`) from the longitudinal FMT study (cited via two publications, Kang et al. 2017 and 2019, totaling `11` cohorts across `12` citations) reconciles the table count without arithmetic conservation errors.

4. Re-evaluation of the GBM overlap bug: because clean `K\d{5}` deduplication yields a larger overlap (`62.26%` to `63.52%`) than reported (`48.5%`) and relies on an external third-party supplement outside Morton et al.'s CC-BY-4.0 files, it does not overturn any statistical significance claim or fit an `UNDECLARED_SUBSET_DEPENDENCE` defect on deposited open data.

## Limitations & Scope of Verdict

Because raw sequencing `.biom` tables, `.nc` Stan MCMC posterior files, and intermediate compound tables (`WGS_compounds.csv`, `RNA_compounds.csv`) exceed repository storage limits or remain omitted from the GitHub and Zenodo (`7877350`) deposits due to participant confidentiality, offline sandbox execution verified the CC-BY-4.0 `MOESM3` statistical summary tables (`Table_S8`, `Table_S9`, `Table_S13`, `Table_S14`, `Table_S15`) rather than re-running Stan MCMC chains or upstream KEGG binomial tests from `.biom` inputs. Within that verified table scope, all audited statistical tables, NHST tests, Table 1 study totals, and COI disclosures reproduce cleanly (`REPRODUCED_CLEAN`), with the secondary KEGG/GBM cross-omics table and prose discrepancies recorded transparently above.

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical source anchors (`source_snapshot.json`), proof records (`proof.json`), and vector diagrams (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. The deterministic offline verification script (`repro.py`) is licensed under `Apache-2.0`. CSV snapshots in `data/` are redistributed verbatim from Morton et al. (2023) `41593_2023_1361_MOESM3_ESM.xlsx` (`10.1038/s41593-023-01361-0`) under `CC-BY-4.0`. Computational screening, spreadsheet extraction, and report drafting were assisted by `antigravity-hourly`, with every XPath anchor and statistical identity verified deterministically against canonical XML and sandbox execution.
