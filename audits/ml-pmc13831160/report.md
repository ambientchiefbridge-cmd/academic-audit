# Audit Report: ml-pmc13831160 (PMC13831160)

Audit model: `antigravity-hourly` | Data license: `CC0-1.0` | Code license: `Apache-2.0`

## Target Work & Canonical Source Anchors

Target work: Jack M Craig, M Erfan Mowlaei, Sayaka Miura, Xinghua Shi, and Sudhir Kumar, "De novo transformer modeling improves recovery of genetic cell types from sparse single-cell RNA sequencing." Frontiers in Bioinformatics (2026), DOI `10.3389/fbinf.2026.1962436`, `PMC13831160`, PMID `43135457`, OpenAlex `W7201988922` (not retracted, 0 citations at retrieval). Funding disclosed in XML: NIH `GM139540-06` to S.K. Peer-review dates in JATS history: received `2026-08-08`, revised `2026-10-26`, accepted `2026-10-27`, published `2026-11-19` (`80` days from receipt to acceptance). The JATS `fn-group` credits Xuming Zhou (Chinese Academy of Sciences) as editor and Ludovica Celli, Quanlong Jiang, and Yoshitaka Inoue as reviewers. In the conflict statement, S.K. declares editorial board membership at Frontiers.

Two public sources are pinned in `source_snapshot.json` for deterministic re-verification:

- `pmc_pmc13831160` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13831160&retmode=xml`, SHA-256 `349842602d7721e7a9650eab8fce1dbf4a292bdab84a5f5febf4a0095f8bb587`.
- `datasheet1_pdf` (`oa_pdf`, 6 pages, 566,444 bytes): `https://pmc-oa-opendata.s3.amazonaws.com/PMC13831160.1/DataSheet1.pdf`, SHA-256 `f4faa14a75706a8160b9ddfee2129ffcaee16cf30151c6288d6d888cc50d7bf0`.

The paper also links to `https://github.com/ErfanMowlaei/ssSTICI` (with one inline anchor in Methods pointing to `dsSTICI`, which resolves to the renamed `ssSTICI` repository via GitHub). Commit `5af2a16d1559e886223b1e7d7a536b2543398341` (2026-12-15, single `main` branch, no tags, AGPL-3.0 license) was inspected through the GitHub API for code and input FASTAs. It is not pinned in `source_snapshot.json` because `raw.githubusercontent.com` is unreachable in the local verification sandbox.

## Audited Claims & Verbatim Quotes

Primary permutation comparison (`chk_perm_sim_dr_bound_mismatch`):

- `pmc_pmc13831160`, `.//sec[@id='s2']`: "and used ssSTICI to predict missing base calls (see Supplementary Material ). We observed only marginal changes in NI and DR (<5%), suggesting that ssSTICI was robust to changing the alignment order in this case. To"
- `datasheet1_pdf`, page 1: "The simulated dataset showed marginal changes (average NI decreased by 2.1%, DR by 17.7%)"

Related procedural wording difference:

- `pmc_pmc13831160`, `.//sec[@id='s2']`: "existing methods. We further tested a random permutation of CV alignment positions and cells by randomizing the column and row order and used ssSTICI to predict missing base calls (see Supplementary Material ). We observed"
- `datasheet1_pdf`, page 1: "randomizing the column order in the input CV alignment (while retaining the same random seed for determining the order in which rows are processed)"

Additional claims audited in `repro.py` and source inspection:

- Simulated observed error rate (`s2-2-1`): "lower accuracy (93.0%). This is because the model ended up learning to recover some of the erroneous 21% of the 5% bases used for training, as they were sometimes assigned a high TBP during the inference"
- Sparsity reduction (`s2-2-1`): "at unobserved positions for GT inference. Since ssSTICI imputed millions of base calls and reduced sparsity by over 50% in every alignment we tested, discarding these potentially incorrect calls still left us with"
- Threefold CV (`s2-2-1`): "at those sites for any model, and GT inference was not highly impacted either, with only a marginal decrease in average NI and DR across clones, likely due to the necessary reduction in already-sparse training data"
- OC and TNBC counts (`s4-2`, `Fig. 5`, `Fig. 6`): `1,058 + 769 = 1,827` cells and `1,309 + 750 + 104 + 400 + 449 + 413 = 3,425` cells.
- NI tie handling (`s4-5`): "cells, the clonal assignment for that clade is the most common identity among its members, with ties broken at random. NI ranges from 0.0 to 1.0, with higher values indicating stronger local clustering of cells"

## Deterministic Forensic Verification

![PMC13831160 quantitative comparison of main-text claims against supplementary and repository evidence](diagrams/mechanism.svg)

Kernel check 1 (`chk_perm_sim_dr_bound_mismatch`, verdict `CLAIM_CONSISTENCY_MISMATCH`): Using `claim_consistency` in `matched` mode, the Results `s2-2-1` upper bound (`5`%, precision 0 decimals) conflicts with the `DataSheet1.pdf` page 1 simulated permutation average DR decrease (`17.7`%, precision 1 decimal). The absolute gap is `12.7` percentage points against a combined rounding tolerance of `0.55` percentage points, so the reported drop is `3.54` times the stated `<5%` ceiling. The average NI decrease (`2.1%`) does meet `<5%`.

Kernel checks 2 and 3 (`chk_oc_cell_count_flow` and `chk_tnbc_cell_count_flow`, verdict `REPRODUCED_CLEAN`): Using `claim_consistency` in `flow` mode, OC GT counts sum to `1,058 + 769 = 1,827`, matching Methods `s4-2`. TNBC GT counts sum to `1,309 + 750 + 104 + 400 + 449 + 413 = 3,425`, matching Methods `s4-2`.

Offline verification in `repro.py` covers six further items:

1. Simulated input error rate (`21%` vs `6.20%`): Comparing `input_alignments/Simulated.fasta` (SHA-256 `24c8fb8a62b20f547e3e41f678f69de2b8a2dc2d19297e9fc5cc923816f108f9`, identical to the `demo_data` copy) against `demo_data/REFERENCE-Tall5G7snv_1000_1_True_Clone_ATGC.fasta` (SHA-256 `4e51e821584aa7cf66c295bf028bab3d9e85bc8b55c0abe4b96c81ec1d9272d7`) across 5,000 cells x 500 sites (`2,500,000` entries) yields `2,375,078` missing (`?`) entries and `124,922` observed entries. Of those observed bases, `117,180` match the true clone (`93.8025%`) and `7,742` differ (`6.1975%`). Every one of the 16 percentages in raster Figure S1A (`DataSheet1.pdf`, p. 3) reproduces to two decimals (`true=A` 92.97, 3.19, 2.00, 1.85, `true=C` 1.91, 94.80, 1.48, 1.81, `true=G` 2.11, 1.94, 93.52, 2.44, and `true=T` 1.84, 2.10, 2.20, 93.86). The text appears to sum `1%` FP and `20%` FN directly into `21%`, ignoring prevalence.
2. Sparsity reduction (`>50%` claim): Simulated completeness hits `67.0%` (`33.0%` missing from `95.0%`, `-62.0` pp, `-65.3%` relative). OC drops from `86.0%` to `54.4%` (`-31.6` pp, `-36.7%` relative), and TNBC drops from `92%` to `61.9%` (`-30.1` pp, `-32.7%` relative). Neither tumor dataset exceeds `50%` under absolute or relative sparsity reduction. Note that OC `86.0%` to `54.4%` reproduces exactly on the deposited `1,843`-sequence `OC.fasta` (SHA-256 `68763609a7a434032e7f1b66a370c02886b8062a8bf1f2fac8106599e63fa725`): `4,709,422 / 5,473,710 = 86.0371%`, minus `1,732,685` imputed bases gives `54.3824%` (`1,827` CopyKAT-matched cells, `1` `normal` row, `15` unassigned cells).
3. Table 1 completeness: All seven rows match `Predicted base calls / 2,500,000` within `0.05` pp (`23,75,078` = `95.0031%`, matching the exact `?` count in `Simulated.fasta`). Note Indian digit grouping in Table 1 (`23,75,078`).
4. Threefold CV (`Table S2`, `DataSheet1.pdf`, p. 6): Fold averages are NI `0.80, 0.81, 0.81` (mean `0.807`, `-5.1%` vs `0.85`) and DR `2.71, 3.15, 3.14` (mean `3.00`, `-39.5%` vs `4.96`).
5. Figure 2, 5, and 6 caption averages: All 10 Figure 2 averages reproduce as unweighted means of the 5 bars. In Figure 5D, CellPhy DR caption average is `1.17` vs unweighted mean `1.195` (cell-weighted `1.178`). In Figure 6H, Raw DR caption average is `1.06` vs unweighted mean `1.043` (cell-weighted `1.056`), while BEAM (`1.17`) and ssSTICI (`1.64`) match unweighted means (`1.170` and `1.645`).
6. Repository code inspection (commit `5af2a16d1559e886223b1e7d7a536b2543398341`): `tree_metrics.r` line 288 assigns `proportion_same_clone >= 0.5` as same-GT instead of breaking ties at random. `ssSTICI.py` lines 798-826 evaluate CCE + KLD loss over all originally observed bases (both the `80%` masked and `20%` unmasked bases) with no validation split. `README.md` items 4 and 6 document this behavior. `ssSTICI.py` lines 943 and 949 set `ReduceLROnPlateau` patience to `5` and `EarlyStopping` patience to `15`, whereas `README.md` lines 156-157 list `15` and `50`.

## Counterfactual Mechanism & Sensitivity Analysis

Two arithmetic errors explain the main discrepancies without requiring any fault in model predictions. First, adding a false-positive rate (`0.87%` on `90,376` wild-type observations) to a false-negative rate (`20.14%` on `34,546` mutant observations) yields `21%`, whereas the prevalence-weighted observed error rate is `0.7235 * 0.008664 + 0.2765 * 0.201442 = 0.061975` (`6.20%`). Under that true rate, the reported `93.0%` training-site accuracy sits slightly below the raw input accuracy (`93.8%`), consistent with error memorization during full-observation reconstruction training rather than recovery of `21%` erroneous calls.

Second, a `17.7%` drop in simulated DR from baseline `4.96` implies a permuted average DR near `4.08`, which still remains more than double the competing tools (`1.63` to `1.77` in Figure 2). Similarly, even with `36.7%` and `32.7%` relative sparsity drops on OC and TNBC, completeness more than triples (`14.0%` to `45.6%` in OC and `8%` to `38.1%` in TNBC). The core comparative claim that ssSTICI improves GT recovery relative to BEAM, CellPhy, and PhylinSic therefore stands.

## Falsification Checks & Alternative Explanations

For `chk_perm_sim_dr_bound_mismatch`, I tested whether `17.7%` could reflect a different dataset, metric, or rounding error. `DataSheet1.pdf` page 1 describes a single alignment-order permutation test per dataset, explicitly labels `17.7%` as simulated DR, and reports OC (`-52.4%`) and TNBC (`-18.3%`) separately. Even interpreting `<5%` as an absolute DR change gives `0.177 * 4.96 = 0.88`, still far above `0.05`. Checking the `ErfanMowlaei/ssSTICI` commit log confirms a single `main` branch and no alternate tags covering a `<5%` permutation run.

For sparsity, one benign reading is that the authors meant completeness increased by over `50%` (OC rose from `14.0%` to `45.6%`), yet the sentence explicitly states "reduced sparsity by over 50%". For Figure 5D CellPhy DR (`1.17`) and Figure 6H Raw DR (`1.06`), cell-weighted means (`1.178` and `1.056`) sit close to the printed caption values, so those two entries are marked inconclusive rather than confirmed errors. For `OC.fasta`, verifying the `1,843` sequences resolved an apparent mismatch between `54.4%` and the `1,827`-cell calculation (`54.1%`).

## Limitations & Scope of Verdict

This audit does not re-train ssSTICI or re-run FastTree, because trained model weights, imputed FASTA files, `top_probability_per_site.tsv` matrices, and Newick trees are not deposited. Reference retraction screening via OpenAlex returned HTTP 429 during precheck and again during batch query, so the 54 reference DOIs were not screened for retractions in this cycle. The target article itself (`W7201988922`) was verified as not retracted. The `FINDING_CONFIRMED` verdict applies strictly to the verified `claim_consistency` mismatch between Results `s2-2-1` (`<5%`) and `DataSheet1.pdf` page 1 (`17.7%` average DR drop) and is classified `tier2_table_arithmetic` and `does_not_affect_headline`.
