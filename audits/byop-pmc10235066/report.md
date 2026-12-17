# Audit Report: PMC10235066

- Work ID: `byop-pmc10235066`
- Track: `applied-econ`
- DOI: `10.1038/s41467-023-38073-9`
- PMCID: `PMC10235066`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

Duncanson et al. (2023), *"The effectiveness of global protected areas for climate change mitigation"* (*Nature Communications*, 14, 2908; received 2022-12-06, accepted 2023-04-14, published 2023-06-01), evaluates aboveground woody carbon (AGC) in terrestrial protected areas (PAs) between roughly 52°N and 52°S using 412,100,767 quality-filtered NASA GEDI lidar shots (April 2019 to September 2020) matched at 1 km resolution against unprotected counterfactual pixels outside 10 km PA buffers using September 2020 World Database on Protected Areas (WDPA) boundaries and year-2000 covariates. All canonical source records audited here were pinned by SHA-256:

- `pmc_pmc10235066` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10235066&retmode=xml` (SHA-256: `ef9ad3792cc605bf3e9c54281c791c2e3e63b6a2e73ade57348d6cfbc2fc2e63`).
- `si_moesm1` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC10235066.1/41467_2023_38073_MOESM1_ESM.pdf` (SHA-256: `d543898fbc130afd30921ec28d20a213223f24b263a0695ff6e405624847dcef`).
- Pinned GitHub repository `lauraduncanson/GEDI_PA` at commit `ce9d8b0277d8ff0fa39b339cd873d92349428b4b`:
  - `gh_pa_attribution_r` (`Forest_cover_analysis/PA_Attribution.R`): SHA-256 `102e6d3f7338928b2638024acc22fc71b3749a8f32eb3f60ac3680108402cf49`.
  - `gh_pa_csv` (`Forest_cover_analysis/all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv`, 2,656,430 bytes): SHA-256 `7f68e801006ef6bc40573eda3eacbb9f273743fd5961bd6ea1597d57ca8c4b19`.
- Reference aggregation scripts inspected at the same commit: `Forest_cover_analysis/ForestLoss_analysis_PApaper_updated_2022APR07_v2.R` (SHA-256: `f73764c4ba340211950651939a5d3108b613844e4dc1091343fecb75022e126d`) and `l4a_l4b_results_country_level_compare.R` (SHA-256: `e7e825e6d2c07e9ca03948b67fbd842e13d7e46e6a0ff3e6b11dfd93656f599d`).

## Audited Claims & Verbatim Quotes

Every quote below was extracted via `desk.py quote` from the JATS XML source:

1. **Abstract (`Total PA C` and `Additional PA C`)**:
   > "stock maps. Here we used ~412 million lidar samples from NASA’s GEDI mission to estimate a total PA aboveground carbon (C) stock of 61.43 Gt (+/- 0.31), 26% of all mapped terrestrial woody C. Of this total, 9.65 + /- 0.88 Gt of additional"
2. **Results (`Sec2`)**:
   > "Results We estimate the GEDI-domain (N/S of 52° latitude) total protected area woody AGC is 61.4 Gt (+/- 0.31 Gt). While PAs represent ~11% of the measured forested area (16.2 Mkm 2 , Fig. 1"
   > "status have, on average, 28% more AGC than their matched unprotected sites, for a total of 9.65 Gt (+/- 0.9 Gt) of additionally preserved PA AGC. Why is there more biomass in protected areas"
3. **Table 1 (`Tab1`)**:
   > "counterfactuals Additional PA C (Gt) Total aboveground C in PAs (Gt) Total PA area (Mkm²) Globe Globe 9.64 + /- 0.9 61.41 + /- 0.3 16.15 Continent South America (SA) 4.94 + /- 0.47 29.12 + /- 0.16"
   > "0.61 + /- 0.13 5.37 + /- 0.05 1.32 Biome Tropical and subtropical moist broadleaf forests 5.93 + /- 1.59 37.53 + /- 0.48 4.46 Temperate broadleaf and mixed forests 1.39 + /- 0.64 7.8 +"
   > "0.10 Mangroves 0.01 + /- 0.08 0.22 + /- 0.03 0.09 Tundra -0.01 + /- 0.02 0.09 + /- 0.01 0.74 Montane grasslands and shrublands -0.01 + /- 0.15 1.19 + /- 0.04 0.55 This AGC is aggregated at a biome, continental, and global"
4. **Methods (`Sec7`, PA Forest-Loss Attribution)**:
   > "there is a higher rate of observed 2000-2000 forest cover loss in counterfactuals than PAs, 30.3% of PAs), or to enhanced stocks (either avoided degradation or enhanced growth, 18.4%) when there"
   > "rate. Finally, where PAs had lower AGBD than counterfactuals, this is explained either by encroachment into PAs that is visible as forest cover loss within PAs (8.3%) or degradation in PAs when there is"

## Deterministic Forensic Verification

Deterministic checks across `proof.json`, `repro.py`, and the pinned GitHub artifacts establish four specific discrepancies alongside five clean verifications:

1. **PA Attribution Re-execution (`chk_pa_attribution_reexec`, `reexecution_sandbox` -> `UNDECLARED_SUBSET_DEPENDENCE`)**:
   Re-running the attribution logic in `repro.py` against `all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv` (28,506 PA rows) shows that 3,946 rows have missing (`NA`) values for `absolute_diff_AGBD`, leaving 24,560 complete-case PAs. Computing `mean_area_loss_diff = 100 * (mean_area_loss_ctrl - mean_area_loss_pa)` per `ForestLoss_analysis_PApaper_updated_2022APR07_v2.R` (line 378) and applying the literal Methods definition over the 24,560 non-NA PAs yields **28.3510%** (`6,963 / 24,560`) for avoided deforestation (`loss_diff > 0` and `absolute_diff_AGBD > 5.0` Mg/ha), versus **30.3%** reported in Methods (delta `1.949` pp). Conversely, the literal Methods definition for enhanced stocks (`loss_diff <= 0` and `absolute_diff_AGBD > 5.0`) yields **20.4560%** (`5,024 / 24,560`), versus **18.4%** reported.

2. **Paper-Code Drift in `PA_Attribution.R` (`chk_pa_attribution_code_drift`, `paper_code_drift` -> `PAPER_CODE_IMPLEMENTATION_DRIFT`)**:
   At commit `ce9d8b0277d8ff0fa39b339cd873d92349428b4b`, `Forest_cover_analysis/PA_Attribution.R` (lines 23–56) differs materially from the paper's Methods text in three ways: (a) line 23 sets `nPAs <- nrow(all_pa_data)` (`28,506`) without removing the 3,946 NA rows; (b) lines 48 and 54 filter `mean_area_loss_diff < -5.0` and `mean_area_loss_diff > 5.0` rather than `< 0` and `>= 0`, returning `685 / 28,506 = 2.40%` (`2.79%` of 24,560) and `1,409 / 28,506 = 4.94%` (`5.74%` of 24,560) instead of **8.3%** (`2,039 / 24,560 = 8.30%`) and **17%** (`4,192 / 24,560 = 17.07%`); and (c) the script does not compute `mean_area_loss_diff` from `mean_area_loss_ctrl` and `mean_area_loss_pa`.

3. **Table 1 Biome Conservation & SE Anomaly (`chk_table1_biome_mean_conservation`, `table_ratio_and_subgroup` -> `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`)**:
   In Table 1, the 6 continental rows sum to `61.40 Gt` total PA C (within `0.01 Gt` of `61.41 Gt`) and `9.64 Gt` additional PA C (quadrature SE `0.9089 Gt`, matching `9.64 +/- 0.9 Gt`). However, the 14 WWF biome rows sum to **`61.05 Gt`** total PA C over `16.18 Mkm²` (`3.773 Gt/Mkm²`), a **`0.36 Gt` shortfall** relative to the Globe row (`61.41 Gt` over `16.15 Mkm²`, `3.802 Gt/Mkm²`), exceeding 4.8 times the maximum 15-value two-decimal rounding bound (`0.075 Gt`). In addition, `Tropical and subtropical moist broadleaf forests` reports an Additional PA C standard error of `1.59 Gt`, exceeding the reported global standard error of `0.9 Gt` (quadrature biome SE sum `1.7905 Gt`).

4. **Abstract vs. Table 1 Total Carbon Mismatch (`chk_abstract_table1_total_c_mismatch`, `claim_consistency` -> `CLAIM_CONSISTENCY_MISMATCH`)**:
   The Abstract states `61.43 Gt (+/- 0.31)` total PA aboveground carbon, whereas the Table 1 Globe row states `61.41 +/- 0.3 Gt`. The `0.02 Gt` gap exceeds the combined two-decimal rounding tolerance (`0.005 + 0.005 = 0.01 Gt`). By contrast, the Table 1 Globe additional PA carbon (`9.64 Gt`) and Results/Abstract (`9.65 Gt`) differ by `0.01 Gt` (`chk_table1_results_extra_c_rounding`, `REPRODUCED_CLEAN`), inside the `0.01 Gt` rounding bound.

5. **Clean Verification Controls**:
   `spreadsheet_forensics` on `all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv` (`chk_csv_microdata_clean`) finds zero cloned rows, zero affine transforms, and zero verbatim duplicate columns (`absolute_diff_AGBD` equals `meanAGBD_PA - meanAGBD_control` within `0.02 Mg/ha` across all 24,560 non-NA rows). Review chronology (`129` days, `chk_editorial_timeline`), funding/COI declarations (`chk_coi_intra_xml`), and JATS XML prompt-residue screening (`chk_llm_residue`) also pass cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

`repro.py` identifies the exact classification boundary separating the literal Methods wording from the published `30.3%` and `18.4%` attribution figures. In `all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv`, `502` PAs (`2.04%` of `24,560`) have `absolute_diff_AGBD > 5.0` Mg/ha and exact zero forest-cover-loss difference (`487` PAs with `0` loss in both PA and matched controls; `15` PAs with equal non-zero loss). Methods explicitly assigns `"no difference in forest cover loss between PAs and counterfactuals"` to the enhanced-stocks category (`18.4%`). Under that stated rule (`loss_diff <= 0`), enhanced stocks equal `20.46%` (`5,024 / 24,560`) and avoided deforestation (`loss_diff > 0`) equals `28.35%` (`6,963 / 24,560`). Reassigning the `502` zero-difference PAs to `loss_diff >= 0` and converting the `2.5 Mg/ha` AGCD cutoff in Methods (`2.5 / 0.49 = 5.102 Mg/ha` AGBD) yields `30.285%` (`30.3%`) and `18.363%` (`18.4%`). Because this shift affects only the secondary forest-cover attribution breakdown (and Table 1's biome gap is `0.59%` of total PA stock), the headline `9.64–9.65 Gt` additional PA C finding remains intact.

## Falsification Checks & Alternative Explanations

We tested alternative denominators and biome filters to rule out benign explanations for the attribution divergence: (a) keeping all `28,506` CSV rows yields `24.43%` Q2 and `15.86%` Q1 (never `30.3%` or `18.4%`); (b) restricting to the 9 forest biomes (`wwfbiome` in `{1,2,3,4,5,6,7,12,14}`, `n = 19,482` non-NA of `23,127`) yields `32.40%` (`> 0`) and `19.16%` (`< 0`), ruling out a forest-only subset; and (c) checking `abs(absolute_diff_AGBD) < 2.5` Mg/ha yields `15.95%` instead of `26%`, confirming `26%` (`25.79%` at `|AGBD| < 5.0`) used the `5.0 Mg/ha` AGBD threshold (`~2.45 Mg/ha` AGCD) from `PA_Attribution.R` line 39. For Table 1, checking the 6 continental rows (`61.40 Gt`) rules out a missing continent and isolates the `0.36 Gt` shortfall and `1.59 Gt` biome SE to the 14-biome aggregation pipeline (`l4a_l4b_results_country_level_compare.R`).

## Limitations & Scope of Verdict

This audit verified the JATS XML article, Supplementary Information PDF (`MOESM1_ESM.pdf`), pinned R scripts, and the deposited 28,506-row PA summary CSV (`all_PAs_forest_loss_VS_agbd_diff_2022APR07.csv`). Raw GEDI L2A/L2B/L4A/L4B footprint files and country-by-biome intermediate `.rds`/`.csv` files referenced on UMD GPFS (`/gpfs/data1/duncansongp/...`) are not publicly hosted in `lauraduncanson/GEDI_PA`, so L4B hybrid-inference variance propagation for Table 1 and global shot-level means (`n = 412,100,767`, `28%` average AGC gain) could not be re-executed from raw shots. Clinical trial registries do not apply to this observational satellite-lidar study.
