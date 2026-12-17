# Audit Report: PMC9910268

- Work ID: `byop-pmc9910268`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-023-36289-3`
- PMCID: `PMC9910268`
- Journal: Nature Communications (2023, Vol. 14, Article 727)

## Target Work & Canonical Source Anchors

White et al. (2023), "The unprecedented Pacific Northwest heatwave of June 2021" (received 2022-06-30, accepted 2023-01-24, published 2023-02-09), synthesizes synoptic meteorology, operational and subseasonal forecasts, climate-change context, and multi-sector impacts across British Columbia (BC), Alberta (AB), Washington (WA), and Oregon (OR) during late June 2021. Reported headline observations include a new Canadian national daily maximum temperature record of 49.6 C at Lytton, BC on 29 June 2021, at least 868 heat-attributable deaths across the Pacific Northwest, extensive intertidal mortality, wildfire growth, agricultural yield declines, glacier- and snow-melt-driven river flooding, and post-wildfire debris flows.

All verification checks in this bundle are pinned to public canonical artifacts with exact cryptographic digests:

- `pmc_pmc9910268` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9910268&retmode=xml` (SHA-256 `916a0976f370d15a10f49e539f9f2c4634110c0d196dc6171568c25f27713e4f`).
- `moesm1_pdf` (`oa_pdf`, Supplementary Information Figs. S1–S8): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9910268.2/41467_2023_36289_MOESM1_ESM.pdf` (SHA-256 `1d5ce20875a83a81769be7dacafccf9b71a5a8fad0c6a226eec669cf2117a972`).
- `moesm2_zip` (`public_url_blob`, Source Data archive): `https://pmc-oa-opendata.s3.amazonaws.com/PMC9910268.2/41467_2023_36289_MOESM2_ESM.zip` (SHA-256 `02a44a70f9c1a9a261a4494c102c3421a73fb71291169536d5f01a128b2e9164`), containing `June2021_data/agriculture/bcab_fieldcrops.csv` (SHA-256 `bbf6c55bc2cb64debc1b6befd2ab0be45d52aa98144e684170dde7a9221b4257`), `bc_veg.csv` (SHA-256 `a08030b7da0ffc94b8ca56e947186a890bb4a5636b60e067f6f84334b015852b`), `bc_fruit.csv` (SHA-256 `3403d6dc6e810ff5bdf583cd9772677a38d38c1727e38b9fbb83b6ad4e27ebb1`), `ndvi_yieldanomalies_bcab.R`, `marine_life_mortality.xlsx`, and `Lytton_Tmax.csv`.
- `andersonsam/pacific_northwest_heatwave` pinned at 40-character commit SHA `6bd30b3deede707cdd4e88410edc1a16620ac385`: `main.ipynb` (SHA-256 `556319e5a141bf4d4fac94e10c942259cd0c66c48b92f40e601045468655aed1`), `Data/station_data.csv` (SHA-256 `49044ded8635f18559a2f5cd2015a77718867e6ca910f75bee87b5f5a05d4a72`), `Data/08NK002_hist.csv` (SHA-256 `ea78ade04071b56609ff7a101ccdc154f55fc848dbe0db39d0caa147395bee58`), `Data/08NK002_2021.csv` (SHA-256 `3bceef89bb52057b821bab06f7ba63c025481791596a9e273547fd8ec16324e0`), and `gh_andersonsam_tree` (SHA-256 `e72838db13ef70a422c2b7e35f00a836677a91613024e65a49f2bef7045131fd`).
- `rhwhite/SupportingInformation` pinned at 40-character commit SHA `e503589bb76835173ba8514334d2c301c046d220` (`June2021heatwave/June2021_heatwave_overview_synoptic_plots.ipynb`, SHA-256 `ca356770493886331c62672457646ae58ef0e29033fbbd8e04cc98462346e728`), inspected for ERA5/station plotting logic.

## Audited Claims & Verbatim Quotes

1. **Streamflow August Window Claim (Supplementary Fig. S6b & Code Availability)**:
   - `moesm1_pdf`, page 6: `"b) Total August streamflow in 2021 as a percentage of the 1979-2020 median against basin percentage glacier coverage."`
   - `pmc_pmc9910268`, Code availability (`.//notes`): `"Code to reproduce Fig. 9 and S6 and analysis for the Glacier and Snow Melt section is available on GitHub: https://github.com/andersonsam/pacific_northwest_heatwave"`
2. **Agricultural Yield Trend Window & Reported BC Field Crop Reductions**:
   - `pmc_pmc9910268`, Methods (`.//sec[@id='Sec15']`): `"deviations from the long-term average were determined by first calculating linear annual yield growth rates for each crop (1980-2020 for field crops; 2002-2020 for fruit and vegetables, with the exception of apricots, cranberries, sweet cherries, Brussel sprouts, pumpkins,"`
   - `pmc_pmc9910268`, Results (`.//sec[@id='Sec2']`): `"In British Columbia, estimated field crop yields are substantially lower than predicted for many crops, with spring wheat reduced by 31% (1.9σ), barley by 30% (2σ), and canola by 21% (1.6σ). Oat yields saw smaller declines with 2021 yields only 5%"`
   - `moesm1_pdf`, page 5 (Fig. S4a caption): `"Anomalies are relative to the predicted 2021 value based on a linear trend through all available data (see Methods for more details)."`
   - `pmc_pmc9910268`, Methods (`.//sec[@id='Sec15']`) and Results (`.//sec[@id='Sec2']`) on vegetable yields: `"Vegetable yields are calculated as total production/area planted, and thus, as for fruit, our analysis includes in-field losses."` vs. `"with pumpkins, tomatoes, and radishes declining by greater than 2σ, and Brussel sprouts, lettuce, green peas, squash, and zucchini"`
3. **Human Health Regional Mortality Sum**:
   - `pmc_pmc9910268`, Results (`.//sec[@id='Sec2']`): `"Thus far, the BC Coroners Service has attributed 619 deaths to the extreme heatwave event"` and `"at least 66 attributable deaths in Alberta 50 , 100 heat-related deaths in Washington State 51 , and 83 heat-related deaths in Oregon State 52 , giving a total preliminary estimate of at least 868 deaths across the PNW that have been attributed to this heatwave."`

## Deterministic Forensic Verification

Six deterministic checks in `proof.json` yield three confirmed discrepancies and three clean reproductions:

- **`streamflow_august_window_drift` (`paper_code_drift`, mode `parameter_or_logic_contradiction`)**: In `andersonsam/pacific_northwest_heatwave` `main.ipynb` at commit `6bd30b3deede707cdd4e88410edc1a16620ac385`, `date_inds = np.arange(120,274)` (line 426) maps index `0` to May 1. True August 1–31 spans indices `92:123` (31 days). Cell 14 (lines 606–621) sets `ind_start = 75` and `ind_end = 135`, slicing 60 days from July 15 through September 12 while labeling the resulting variables `flow_median_aug`, `flow_2021_aug`, `aug_ratio`, and `% Normal August Flow`. In addition, plotting `stationPG*100` on a log x-axis omits Salmo River (`08NE074`, `0.0%` glacier cover), leaving 8 of 9 stations plotted in Fig. S6b.
- **`ag_fieldcrops_trend_window_repro` (`reexecution_sandbox` via `repro.py`)**: Re-running the stated `1980–2020` out-of-sample OLS trend on `bcab_fieldcrops.csv` yields BC spring wheat reduction of `32.79%` (`-2.14 SD`), barley `31.56%` (`-2.19 SD`), canola `22.49%` (`-1.80 SD`), and oats `5.81%` (`-0.44 SD`). Re-running with `2021` included inside the OLS regression (`1980–2021`), matching `lmList(VALUE ~ REF_DATE | Type.of.crop, data=bcfield)` in `ndvi_yieldanomalies_bcab.R`, yields `30.70%` (`-1.94 SD`), `29.52%` (`-1.98 SD`), `20.85%` (`-1.63 SD`), and `5.31%` (`-0.40 SD`), matching the printed `31% (1.9 SD)`, `30% (2 SD)`, `21% (1.6 SD)`, and `5% (0.4 SD)`.
- **`ag_trend_window_design_mismatch` (`claim_consistency`, mode `design`)**: Main Methods (`1980-2020`) directly contradicts the Supplementary Fig. S4a caption (`all available data`, i.e., `1980–2021`). Additionally, `repro.py` establishes that `ndvi_yieldanomalies_bcab.R` (lines 109–118) uses `yield2 = Total production / Area harvested` to plot Fig. S4a—where zero vegetables fall below `-2 SD` (`Fresh tomatoes = -1.90 SD`, `Fresh pumpkins = -1.39 SD`, `Fresh radishes = -0.41 SD`, `Fresh Brussels sprouts = -0.04 SD`)—whereas Results and Fig. S4d (`Fresh radishes = 7.35 t/ha`) reflect `yield1 = Total production / Area planted` (`Fresh radishes = -3.25 SD` incl. 2021, `Fresh pumpkins = -2.43 SD`, `Fresh tomatoes = -2.28 SD`).
- **`mortality_pnw_sum` (`claim_consistency`, mode `flow`)**: `619 + 66 + 100 + 83 = 868` reproduces exactly (`REPRODUCED_CLEAN`).
- **`streamflow_repo_artifacts` (`paper_code_drift`, mode `missing_release_artifact`)**: All 9 `Data/*_2021.csv` and `Data/*_hist.csv` pairs, `Data/station_data.csv`, and `main.ipynb` are present in `gh_andersonsam_tree` (`REPRODUCED_CLEAN`).
- **`streamflow_08NK002_spreadsheet` (`spreadsheet_forensics`)**: `Data/08NK002_hist.csv` (1,985 data rows) passes tabular cloning, affine column, and digit-heaping checks (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Counterfactual mechanism diagram](diagrams/mechanism.svg)

For Supplementary Fig. S6b, shifting the summation window from `75:135` (July 15–September 12) to true August `92:123` (August 1–31) changes the 2021-to-median streamflow ratio across all nine gauges: Elk River (`08NK002`, 0.34% glacier cover) increases from `87.56%` to `98.07%` (`-10.50` percentage points in code vs. August); Salmo River (`08NE074`, 0.00% glacier cover, omitted by log scaling) shifts from `51.22%` to `61.74%` (`-10.53` pp); Fraser River (`08KB001`) shifts from `83.19%` to `89.57%` (`-6.38` pp); Bridge River (`08ME023`, 59.13% glacier cover) shifts from `106.41%` to `110.68%` (`-4.27` pp); and Oyster River (`08HD011`, 0.10% glacier cover) changes slightly from `39.36%` to `38.96%` (`+0.40` pp).

For agricultural anomalies, including 2021 in the linear regression pulls the fitted trend slope downward toward the low 2021 yield, dampening every negative anomaly by `0.04` to `0.90` SD in field and fruit crops (for instance, BC sweet cherries shifts from `-3.06 SD` under `2007–2020` to `-2.21 SD` under `2007–2021`). Using `yield1` (`production / area planted`) rather than `yield2` (`production / area harvested`) reconciles the text description of vegetable declines with Methods, whereas Fig. S4a reflects `yield2`.

## Falsification Checks & Alternative Explanations

- **Streamflow window & `PARAM` column filtering**: Because `*_hist.csv` files include both `PARAM=1` (discharge) and `PARAM=2` (water level) rows, `repro.py` verified across all 9 stations (`0/41` or `0/42` misordered years) that `PARAM=1` precedes `PARAM=2`, so `[:n_days_per_month]` without explicit `PARAM==1` filtering does not alter the median. Commented Cell 16 (lines 718–731) in `main.ipynb` uses the same `75:135` slice, ruling out an isolated draft cell.
- **Lytton and marine mortality auxiliary checks**: Auxiliary inspection of `MOESM2_ESM.zip` confirms Lytton's `49.6 C` maximum on 2021-06-29 (`5.2 C` above Lytton's prior `44.4 C` station record on 1941-07-16/17 in `Lytton_Tmax.csv`, and `4.6 C` above the prior Canadian national record of `45.0 C`), and confirms exact mean and standard error arithmetic in `marine_life_mortality.xlsx` (`73.62 +/- 6.20%` mussel mortality; `80.59 +/- 5.70%` barnacle mortality vs `7.92 +/- 1.17%` background; `54.78 +/- 9.41` excess dead per 100 cm2).
- **Alternative crop denominators**: Checked `bcab_fieldcrops.csv` and `bc_veg.csv` across both pre-2021 and 2021-included regressions and both `planted` and `harvested` denominators; only `1980–2021` OLS reproduces the printed field-crop percentages, and only `yield2` reproduces Fig. S4a.

## Limitations & Scope of Verdict

This audit verified public JATS XML, `MOESM1_ESM.pdf`, `MOESM2_ESM.zip` agricultural, marine, and Lytton datasets, and the pinned `andersonsam/pacific_northwest_heatwave` streamflow repository. External multi-gigabyte ERA5 reanalysis, HYSPLIT trajectory, ECMWF S2S forecast, and PAMIP netCDF datasets were not bundled in `MOESM2_ESM.zip` or GitHub and remain unexecuted. Clinical trial registry checks do not apply to this observational climate-impact study. Because the headline temperature record (`49.6 C`), regional mortality sum (`868`), and overall direction of agricultural and glacier-buffered streamflow impacts remain intact under the corrected `1980–2020` and `92:123` specifications, the confirmed code-and-figure discrepancies are classified as structural implementation drift (`does_not_affect_headline`).
