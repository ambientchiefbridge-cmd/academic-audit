# Audit Report: PMC9249918

- Work ID: `byop-pmc9249918`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-022-31558-z`
- PMCID: `PMC9249918`
- Journal: Nature Communications (2022)

## Target Work & Canonical Source Anchors

Ouyang et al. (2022), "Albedo changes caused by future urbanization contribute to global warming" (*Nature Communications*, received 2021-03-20, accepted 2022-06-22, published 2022-07-01, 459-day turnaround), estimate top-of-atmosphere radiative forcing (RF), 100-year global warming potential (GWP in Gt CO2-eq), and 100-year global mean surface temperature response from historical (2001-2018) and projected (2030-2100) urban expansion. The study combines 500-m and 1-km land-cover products (MODIS MCD12Q1v006 and Chen-2020 SSP projections) with 1-degree MODIS albedo look-up maps, NCEP diffuse/direct solar radiation ratios, and CMIP5 snow-cover and shortwave radiation projections across 17,726 global land grid cells.

All audit checks anchor to canonical open-access artifacts pinned by cryptographic SHA-256 digests:

- `pmc_pmc9249918` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9249918&retmode=xml` (SHA-256: `60da47be0c6e08f3b5ce7171ba52c9b8cdf43febb272e8913fa0c02e8cb143b3`)
- `si_moesm1` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9249918.1/41467_2022_31558_MOESM1_ESM.pdf` (SHA-256: `578ee32513b1458194e96c470c786b4f1e24b8125d62060221b9fd78d059613b`)
- `gh_tree_f7491d4` (`repo_tree_json`): `https://api.github.com/repos/ouyangzt/Urban_Albedo_RF/git/trees/f7491d4ca570cdb98f9a7481a6d2c21231223c7b?recursive=1` (64 blobs, pinned commit `f7491d4ca570cdb98f9a7481a6d2c21231223c7b`, SHA-256: `c24557e40d4a29ee03c47f2c3e95a9023db8cf03101046d084e069f9ef91a2ea`)
- `gh_batch_trf` (`repo_code_file`, `batch_trf.R`): SHA-256 `b810645cd3b02d96df0e989f22458b3b8ec8e5f984b851a275604627d51a89a9`
- `gh_source_data_xlsx` (`public_url_blob`, `Source_Data_of_Figures.xlsx`): SHA-256 `112224b0266b0806086d98f01017d82b0f7e67fde71c8df6a81451daf58c831b`
- `gh_kernel_26_50` (`public_url_blob`, `Kernel/Kernal_26_50.csv`): SHA-256 `5b8f3530ace727e40ca6b0edd9683c66c7dfe42415141e2834ae4ff1900a456b`
- `gh_lulc_ssp1_2050` (`public_url_blob`, `LULC/ssp1_2050_mosaic_m.csv`): SHA-256 `82c2e4a726d35af8f25684d0ec4f0fe159aafb363b04f5f87e94974a71acb077`

Additional repository files verified at commit `f7491d4ca570cdb98f9a7481a6d2c21231223c7b` include `README.md` (`124cc8a0a86394fa3f2700338cf0b032e90ae090fff797d0d2640b42a45d32f7`), `Kernel/Kernal_26_100.csv` (`656e026d0b612d1c92f370c173701bf1ab58ca9ead9441c5f4391dcda659fcd0`), `LULC/ssp2_2050_mosaic_m.csv` (`8a8188b5a67fc6a4073778ae8411ec94d01490c787a58c408c60ce1cc38fe88c`), `LULC/ssp2_2100_mosaic_m.csv` (`cc72dbfa6f1de5df7ab1ed0416f14b018871841945d91fa7ec99ea71a3c98fa`), `LULC/ssp5_2070_mosaic_m.csv` (`20046c222c7b70904a94268e0b8d2fe199ce23d9c95bade9f9006c2f2459ab37`), `LULC/ssp5_2080_mosaic_m.csv` (`7d492989815ed183516c061ded721a98869dd1558ead829f131f6d175e2cda57`), `LULC/ff.` (`01ba4719c80b6fe911b091a7c05124b64eeece964e09c058ef8f9805daca546b`), and `Radiation/dswrf.csv` (`2351a5790da4ed67d4db71f236d4c4a609610906e7db555c63595a7920e2a7ff`).

## Audited Claims & Verbatim Quotes

The paper anchors its primary climate-impact estimates and code availability through the following verbatim passages:

- **Abstract (`Par1`)**: `intermediate emission scenario (SSP2-4.5) would yield a 100-year average warming effect of 0.00107 [0.00057,0.00179] °C and 0.00152 [0.00078,0.00259] °C, respectively, through altering the`
- **Results (`Par11`)**: `project more urban expansion and a higher temperature increase. The estimated global RF is 0.00128 [0.00102,0.00206] W/m 2 (~1.37 [1.09, 2.20] Gt CO 2 -eq) under SSP1-2.6, and it increases` and `also increase with longer projections. In 2100 relative to 2018, the estimated global RF is 0.00157 [0.00119,0.00255] W/m 2 (~1.68 [1.28, 2.73] Gt CO 2 -eq) under SSP1-2.6, and it increases`
- **Results (`Par12`)**: `equivalent to 0.00104 [0.00053,0.00177] °C of warming under the low emission scenario SSP1-2.6, 0.00107 [0.00057,0.00179] °C under the intermediate emission scenario SSP2-4.5, and 0.00128 [0.00068,0.00215]`
- **Methods (`Sec7`, Eq. 1 and Eq. 8)**: `shortwave radiation; dividing by -100 is for matching the CESM1.1.2 kernel definition of a 0.01 change in surface albedo.` and `atmosphere (W/m 2 /kg) at a constant background concentration of 389 ppmv, which is taken as 1.76 × 10 15 W/m 2 /kg 62 , and RF ∆ α , global is the global RF caused by albedo changes (W/m`
- **Code availability (`notes`)**: `Code availability Example codes written in R for computing RF were provided on GitHub https://github.com/ouyangzt/Urban_Albedo_RF and ref. 66 , and more detailed codes will be`

## Deterministic Forensic Verification

Three deterministic `paper_code_drift` checks confirm implementation and release-artifact gaps in `ouyangzt/Urban_Albedo_RF` at commit `f7491d4ca570cdb98f9a7481a6d2c21231223c7b`:

1. **`chk_missing_release_artifacts` (`PAPER_CODE_IMPLEMENTATION_DRIFT`)**: Scanning all 64 blobs of the pinned git tree confirms zero matches for the inputs read by `batch_trf.R`, including `./LULC/LULC2018_3.csv` (line 41), `./Snow/Snowcover_2018.rds` and `./Snow/rcp*_snow*.rds` (lines 68 and 76; `Snow/` contains only `RCP26_snc.csv`, `RCP45_snc.csv`, and `RCP85_snc.csv`), `Kernal_45_*.csv` and `Kernal_85_*.csv` (only `Kernel/Kernal_26_30.csv` through `Kernel/Kernal_26_100.csv` exist), `./Radiation/kernel.csv` (line 145), and directory-name mismatches `Albedo/` versus `Albedo_LUM/` and `SW_Kernal/` versus `Kernel/`.
2. **`chk_batch_trf_loop_bounds` (`PAPER_CODE_IMPLEMENTATION_DRIFT`)**: Lines 7-10 of `batch_trf.R` build `trf` via `expand.grid` across 5 SSPs, 8 periods, and 3 RCPs (`120` rows), whereas line 38 executes `for(k in 1:160)`. Iterations `k = 121` through `160` evaluate `trf[k, 1]` and `trf[k, 2]` to `NA`, consistent with `"No_Change"` (still referenced on lines 70 and 143) having been removed from `RCPs` on line 9 without updating the loop bound.
3. **`chk_kernel_scaling_and_annual_mean` (`PAPER_CODE_IMPLEMENTATION_DRIFT`)**: Lines 165-167 compute `forcings[,i+1] = forcings[,i+1] + deltap*deltaa*(kernal[,j+3]*(-1))` followed by `forcings[,i+1] = forcings[,i+1]/12`. Direct inspection of `Kernel/Kernal_26_50.csv` shows positive unscaled kernel values (`0.0` to `332.271` W/m^2, mean `138.690` W/m^2) rather than the `/(-100)` scaling defined in printed Equation (1), and printed Equation (6) sums over 12 months without the `/12` divisor applied in `batch_trf.R`.

Six additional deterministic checks verify internal spreadsheet, tabular, and cross-document consistency:

- **`chk_source_data_xlsx_forensics` (`REPRODUCED_CLEAN`)**: `Source_Data_of_Figures.xlsx` (`Figure3`, `Figure4`, `Figure5`) passes all XML formula-override, `calcChain` ordering, precision-mixture, and row-cloning diagnostics.
- **`chk_kernel_26_50_csv_forensics` and `chk_lulc_ssp1_2050_csv_forensics` (`REPRODUCED_CLEAN`)**: Both `Kernel/Kernal_26_50.csv` and `LULC/ssp1_2050_mosaic_m.csv` contain 17,726 rows and pass microdata/source-array checks cleanly.
- **`chk_reexec_source_data_and_gwp` (`REPRODUCED_CLEAN`)**: Offline sandbox execution of `repro.py` over the pinned workbook and CSV files reproduces `SSP2-4.5` 2050 mean RF (`0.001325714` vs reported `0.00133` W/m^2, delta `4e-6`), verifies an exact 17,726-cell ID set match between `Kernel/Kernal_26_50.csv` and `LULC/ssp1_2050_mosaic_m.csv` (`1,180,127.0 km^2` urban land), and computes Supplementary Table 5 lognormal ECS product mean warmings (`0.001078 °C` in 2050 and `0.001516 °C` in 2100 for SSP2-4.5 vs reported `0.00107 °C` and `0.00152 °C`).
- **`chk_abstract_results_ssp2_consistency` and `chk_results_supp_ssp1_2050_consistency` (`REPRODUCED_CLEAN`)**: Abstract (`0.00107 [0.00057, 0.00179] °C`) matches Results `Par12` exactly, and Results `Par11` (`0.00128 W/m^2`) matches Supplementary Table 3 (`0.001281 W/m^2`).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Two quantitative offsets were identified when executing Equation (8) and rounding checks inside `repro.py`:

1. **Equation (8) CO2-eq conversion offset and exponent typo**: `Par30` prints `k_CO2` as `1.76 × 10^15 W/m^2/kg` (omitting the negative sign on `10^-15`) and specifies `y_CO2 = 0.52`. With `k_CO2 = 1.76 × 10^-15 W/m^2/kg` and `y_CO2 = 0.52`, Equation (8) yields `1,092.6573 Gt CO2-eq` per `W/m^2`. Applied to the `Source_Data_of_Figures.xlsx` RF values, Equation (8) produces `1.4486 Gt CO2-eq` for 2050 SSP2-4.5 (vs printed `1.42`) and `3.3524 Gt CO2-eq` for 2100 SSP5-8.5 (vs printed `3.28`). Across all six illustrative scenario-periods and all three bounds (18 numbers), printed CO2-eq values are ~2.1% lower, corresponding to an empirical multiplier near `1,069-1,075 Gt CO2-eq` per `W/m^2` (equivalent to `y_CO2 ≈ 0.531` or `k_CO2 ≈ 1.797 × 10^-15`).
2. **SSP1-2.6 (2100) lower-bound rounding**: In `Source_Data_of_Figures.xlsx` (`Figure3` row 8 and `Figure5` row 17), the 90% CI lower bound is `1.19775 × 10^-3` (`0.00119775 W/m^2`), which rounds to `0.00120` at five decimal places rather than `0.00119` as printed in `Par11` and Supplementary Table 5.
3. **LULC formatting variant**: `LULC/ssp5_2080_mosaic_m.csv` (`1,711,120` bytes) is smaller than sibling LULC CSVs (~`6.53` MB) because values are formatted as integer square meters without `.000000000000000` trailing zeroes; row count (`17,726`) and total land area (`158,019,262.0 km^2`) match `LULC/ssp5_2070_mosaic_m.csv` exactly.

## Falsification Checks & Alternative Explanations

All required falsification predicates were checked against the canonical sources. For `paper_code_drift`, the repository has a single branch (`main`) and single R script (`batch_trf.R`), ruling out alternative branch configurations; `Code availability` explicitly labels the GitHub upload as example code and notes that more detailed codes are available on request, which explains why baseline and intermediate preprocessing scripts are omitted while confirming that the released artifact cannot execute SSP2-4.5 or SSP5-8.5 calculations as published. For the Equation (1) and Equation (6) kernel/averaging discrepancy, inspecting `Kernel/Kernal_26_50.csv` and `Kernel/Kernal_26_100.csv` confirms that `batch_trf.R` compensates for both printed equation typos (unscaled positive kernels multiplied by `-1`, summed over 12 months and divided by `12`), so the physical units in the R script are internally consistent with `W/m^2`. No clinical trial registry checks apply to this climate-modeling study.

## Limitations & Scope of Verdict

This audit establishes deterministic findings on the published JATS XML, Supplementary Information PDF (`MOESM1_ESM.pdf`), and the pinned GitHub repository (`ouyangzt/Urban_Albedo_RF` at `f7491d4ca570cdb98f9a7481a6d2c21231223c7b`). Because the repository omits `LULC2018_3.csv`, snow `.rds` layers, `Kernal_45_*.csv`, `Kernal_85_*.csv`, and the CO2-eq/ECS Monte Carlo scripts, the spatial radiative forcing calculation from raw 1-km urban maps to global RF cannot be executed end-to-end from public artifacts alone (`headline_finding_impact = unclear`). Meanwhile, the published figure workbook (`Source_Data_of_Figures.xlsx`), `Kernel/Kernal_26_50.csv`, `LULC/ssp1_2050_mosaic_m.csv`, Abstract-to-Results warming numbers, and Supplementary Table 5 lognormal temperature propagation are internally consistent.
