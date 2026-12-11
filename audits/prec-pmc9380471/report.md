# Audit Report: prec-pmc9380471

## Target Work & Canonical Source Anchors

This audit evaluates Replogle et al. (2022), "Mapping information-rich genotype-phenotype landscapes with genome-scale Perturb-seq," published in Cell (DOI `10.1016/j.cell.2022.05.013`, PMCID `PMC9380471`, PMID `35688146`, OpenAlex `https://openalex.org/W4281716291`, published under a `CC BY 4.0` open access license). Primary full-text verification anchors directly to the live NCBI Entrez PMC JATS XML (`PMC9380471_fullText.xml`, `294,765` bytes, SHA-256 `184bd23ffab5fffc82375a77e8a8ce9846f115ab6b308a31cf2ae5f33682ec68`, retrieved `2026-12-11T06:01:22Z` / `2026-12-11 00:01:22 CST`). JATS `<pub-date>` metadata record epub publication on `2022-06-09` and print publication on `2022-07-07`. Inspecting every `<contrib>` entry verifies 17 `contrib-type="author"` entries led by co-first authors `Joseph M. Replogle` and `Reuben A. Saunders` and corresponding authors `Thomas M. Norman` and `Jonathan S. Weissman`, with zero handling editors listed in JATS front matter.

OpenAlex (`is_retracted: false`, `1,066` live citations, `0` erratum records among citing works), Crossref (`update-to: null`, `updated-by: null`), and PubMed (`CommentsCorrections` containing only a benign `Nature Reviews Genetics` research highlight `PMID 35760907`) show zero retractions, corrections, or expressions of concern. Priority profiling reports `priority_score: 42.23` (`cited_by_count: 855`) with `confirmed_links: []`, `clean_links: []`, `same_author: 7`, `same_team: 4` (`cluster:team(4)`), and `same_institution: 17` (`cluster:inst(17)`); none of the eight catalog-linked records (`appl-pmc4861601`, `ml-pmc7065968`, `ml-pmc7416462`, `ml-pmc9829409`, `ml-pmc11875203`, `ml-pmc12324982`, `ml-pmc9332140`, `appl-pmc5101156`) have prior audits in `audits/`. Secondary open-data re-execution draws on the authors' `CC0` Figshare summary deposit (`10.25452/figshare.plus.21632564.v1`) and `CC BY 4.0` SRA/GEO lane manifests (`10.25452/figshare.plus.20022944.v2`).

## Audited Claims & Verbatim Quotes

Five primary claims anchored verbatim in `PMC9380471_fullText.xml` were checked deterministically:

1. Strong perturbation cohort filtering and variable gene matrix (`//p[contains(.,'The analysis presented covers 1973 perturbations')]`): `"The analysis presented covers 1973 perturbations that met three criteria: (i) at least 50 differentially expressed genes at a significance of p < 0.05 by Anderson-Darling test following Benjamini-Hochberg correction; (ii) at least 25 cells that passed our quality filters; and (iii) an on-target knockdown, if measured, of at least 30%"` paired with `"across these 2319 highly variable genes."`
2. K562 genome-scale energy distance screening rate (`//p[contains(.,'permuted energy distance test')]`): `"By this metric, 2,987 of 9,608 genetic perturbations targeting a primary transcript (31.1%) compared with 11 of 585 controls (1.9%) caused a significant transcriptional phenotype in K562 cells."`
3. K562 genome-scale Anderson-Darling DEG screening rate (`//p[contains(.,'2,935 of 9,608 genetic perturbations')]`): `"By the AD test, 2,935 of 9,608 genetic perturbations targeting a primary transcript (30.5%) compared with 12 of 585 controls (2.1%) caused >10 DEGs in K562 cells."`
4. Growth screen biological replicate reproducibility (`//p[contains(.,'11,056 dual-sgRNA constructs')]`): `"Replicates are strongly correlated (n = 11,056 dual-sgRNA constructs; r = 0.94)."`
5. Competing interests and grant support (`//fn-group/fn[@id='FN3']` and `//ack[@id='S60']`): `"DECLARATION OF INTERESTS J.M.R. consults for Maze Therapeutics and is a consultant for and equity holder in Waypoint Bio. ... G.L.-Y., N.I., F.O., and D.L. are employees and shareholders of Ultima Genomics. ... J.S.W. declares outside interest in 5AM Ventures, Amgen, Chroma Medicine, KSQ Therapeutics, Maze Therapeutics, Tenaya Therapeutics, Tessera Therapeutics, and Third Rock Ventures."` alongside 14 listed DARPA, NIH, HHMI, Chan Zuckerberg, Ludwig Center, Hertz, NSF, and NHGRI SBIR awards.

## Deterministic Forensic Verification

All five base-branch verification checks pass cleanly with verdict `REPRODUCED_CLEAN`:

```
check_id                             kernel              verdict           summary
chk-reexecution-figshare-perturbseq  reexecution_sandbox REPRODUCED_CLEAN  max_exact_stat_delta=0.0 across 6 CSVs
chk-k562-energy-distance-contingency contingency         REPRODUCED_CLEAN  2987/9608=31.1%, 11/585=1.9%, p<1e-60
chk-k562-anderson-darling-contingency contingency        REPRODUCED_CLEAN  2935/9608=30.5%, 12/585=2.1%, p<1e-60
chk-figS1a-growth-replicates-nhst    nhst                REPRODUCED_CLEAN  r=0.94, df=11054, t=289.64, p<1e-300
chk-coi-and-funding-clean            funding_coi         REPRODUCED_CLEAN  all 14 grants & company roles declared
```

In the offline `reexecution_sandbox`, [repro.py](repro.py) verifies four verbatim Figshare manifests/tables (`data/annotated_embedding_coordinates.csv`, `data/KD6_raw_files.csv`, `data/KD8_raw_files.csv`, `data/RD7_raw_files.csv`) plus two structural CSV slices (`data/cluster_assignments.csv`, `data/integrator_hvgs_slice.csv`) extracted unmodified from the `CC0` Figshare matrix `clustered_mean_gene_expression_figs2-4.csv.gz`:

- Sequencing lane counts match STAR Methods identically (`KD8`: `273` GEM groups vs `273` stated; `KD6`: `48` vs `48`; `RD7`: `56` vs `56`).
- Every row of `annotated_embedding_coordinates.csv` (`N = 1,973` perturbations, giving `1,973 * 1,972 / 2 = 1,945,378` unordered pairwise comparisons as stated in Methods) satisfies the inclusion bounds (`min num_cells = 26 > 25`, median `163`; `min AD DEGs = 51 > 50`, median `263`; and across all `1,825` entries with measured `fold_expr`, `min knockdown = 30.53% >= 30%`, median `82.72%`).
- Non-noise HDBSCAN/curated cluster counts equal `64` perturbation clusters (`0` through `63`) and `38` gene expression clusters (`0` through `37`) across `2,319` highly variable genes (`max_exact_stat_delta = 0.0`).
- Within the `Integrator` complex slice (`Cluster 36`, `Cluster 22`, `Cluster 31`), `C7orf26` (`INTS15`) co-clusters directly in `Cluster 36` with `INTS10`, `INTS13`, and `INTS14` and exhibits pairwise HVG expression correlations of `r = 0.7728` (`INTS10`), `r = 0.7135` (`INTS13`), and `r = 0.7364` (`INTS14`; module mean `r = 0.7409`), compared with `mean r = 0.0658` across the cleavage module (`INTS3`, `INTS4`, `INTS9`, `INTS11`) and `mean r = 0.2079` across the shoulder/backbone module (`INTS1`, `INTS2`, `INTS5`, `INTS7`, `INTS8`).

![Perturb-seq Deposit and Integrator Module Verification for prec-pmc9380471](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Inspecting the full `38 MB` `CC0` expression matrix (`clustered_mean_gene_expression_figs2-4.csv.gz`) in cache tests three internal pipeline assumptions:

1. Direct-target masking: Counting empty entries in the `2,319 x 1,973` matrix identifies `682` missing cells out of `4,575,387` (`0.015%`), every single one occurring where row gene equals perturbed target (`CD99` vs `CD99`, `KDM1A` vs `KDM1A`, `RPS20` vs `RPS20`). Treating those `682` masked cells as control mean `0.0` (per `P117`) reproduces the stated all-pairs background distribution (`median r = 0.1023`, matching `"median r = 0.10"` across `1,945,378` pairs) and within-cluster separation (`10,397` within-cluster pairs, `median r = 0.7675`).
2. Cluster count reconciliation (`63` vs `64`): Results states `64` discrete clusters while STAR Methods states `63` HDBSCAN clusters and notes in `P122` that the cytochrome c-ubiquinol cluster was missed by HDBSCAN and added manually (`63 + 1 = 64`), matching the `64` distinct non-noise cluster labels (`0` to `63`) in `cluster_assignments.csv`.
3. Cross-screen correlation and western blot verification: Evaluating supplemental correlations (`Fig S1B` `n = 9,386, r = 0.85`; `Fig S1C` `n = 2,203, r = 0.87`; `Fig S1D` `n = 1,951, r = 0.53`; `Fig S2A` `n = 2,276, rho = 0.78`; `Fig S2B` `n = 2,636, rho = 0.53`) yields exact `p < 1e-100`, `Fig S7C` cell fractions (`290,432 + 11,100 + 5,852 + 4,541 = 311,925`) sum consistently, and visual inspection of `Figure 3C` through `3E` (`nihms-1812939-f0004.jpg`, `840,737` bytes) shows distinct blot lanes, molecular weights, and Revert 700 total protein stains.

## Falsification Checks & Alternative Explanations

Adversarial review examined two minor arithmetic or clerical discrepancies in the manuscript text:

1. Control-sgRNA pairwise formula typo (`P106`): STAR Methods states `"there are 585 possible control sgRNAs and therefore 585^2 = 170280 pairwise comparisons."` Exact unordered pairs among `585` control guides equal `C(585, 2) = 585 * 584 / 2 = 170,820`, whereas `585^2 = 342,225` and `170,280` reflects a binomial-superscript formatting error paired with digit transposition (`82` to `28`). Because the Benjamini-Hochberg adjustment ran in `scipy`/`statsmodels` over unique non-targeting pairs and all summary hit counts (`11/585` and `12/585`) reconcile independently, this is a clerical text typo rather than a calculation error.
2. `INTS11` and `INTS6` placement in HDBSCAN: Unlike `INTS1-2-5-7-8` (`Cluster 22`), `INTS3-4-9` (`Cluster 31`), and `INTS10-13-14-C7orf26` (`Cluster 36`), HDBSCAN leaves `INTS11` and `INTS6` in noise (`-1`) due to `min_cluster_size=4` and conservative `eom` selection; HVG correlation still shows `C7orf26` separates sharply from `INTS11` (`r = 0.1316`) and `INTS6` (`r = 0.1045`) relative to `INTS10-13-14` (`r = 0.7135` to `0.7728`).

## Limitations & Scope of Verdict

Full single-cell `.h5ad` expression objects (`8.7 GB` to `65.8 GB`), raw FASTQ sequencing reads (`PRJNA831566`), and `488.7 MB` Anderson-Darling p-value tables exceed lightweight CI sandbox bounds and were not re-executed from raw sequencing alignments. Within the verified scope of canonical XML (`PMC9380471_fullText.xml`), Figshare `CC0` and `CC BY 4.0` processed datasets (`21632564` and `20022944`), Figure 3 imagery, and full funding/COI disclosures, all audited calculations and cluster results pass cleanly with verdict `REPRODUCED_CLEAN`.

## License & AI-Assistance Disclosure

Audit prose (`report.md`), canonical source snapshots (`source_snapshot.json`), proof records (`proof.json`), and vector diagrams (`diagrams/mechanism.svg`) are dedicated to the public domain under `CC0-1.0`. The offline verification script (`repro.py`) is licensed under `Apache-2.0`. CSV files in `data/` are redistributed verbatim (`annotated_embedding_coordinates.csv` under `CC0-1.0` from Figshare `21632564`; `KD6_raw_files.csv`, `KD8_raw_files.csv`, `RD7_raw_files.csv` under `CC-BY-4.0` from Figshare `20022944`; `cluster_assignments.csv` and `integrator_hvgs_slice.csv` under `CC0-1.0` from Figshare `21632564`). Computational verification and report drafting were assisted by `antigravity-hourly`, with every XML quote anchor and statistical check verified deterministically.
