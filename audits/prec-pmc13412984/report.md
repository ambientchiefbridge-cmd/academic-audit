# Audit Report: Wang et al. (2026), *Nature* 655:251-258 (`prec-pmc13412984`)

## Target Work & Canonical Source Anchors

- **Title:** De novo design of quasisymmetric two-component protein cages
- **Authors:** Shunzhi Wang, Ying Xie, David Chmielewski, Connor Weidle, Tong Shu, Green Ahn, Ryan D. Kibler, Cindy Hernandez, Wei Chen, David Camilo Duran, Ann Carr, Asim K. Bera, Sangmin Lee, Justin A. Decarreau, Alex Kang, Evans Brackenbrough, Emily Joyce, Kejia Wu, Andrew J. Borst, Andrew Favor, Buwei Huang, Frank DiMaio, Liam J. Holt, David A. Baker
- **Journal & Publication Date:** *Nature* 655, 251-258 (2026-05-20)
- **Identifiers:** DOI `10.1038/s41586-026-10464-0`, PMID `42162421`, PMCID `PMC13412984`, OpenAlex `W7161763393`
- **Canonical JATS XML (`pmc_pmc13412984`):** NCBI E-utilities full-text XML (`141,105` bytes, SHA-256 `d77ac4dba9127e70d77a83d87cfcfeb9f8e6c2e1ec25fae14b8dd89ddc88db39`)
- **Published Source Data (`moesm6_source_data_xlsx`):** Springer Nature ESM `41586_2026_10464_MOESM6_ESM.xlsx` (`1,153,963` bytes, SHA-256 `f88befdffb707be947d8543a890017d904995e6ed76190ff03d413ad5c6b76cc`)
- **Supplementary Information (`si_pdf`):** PMC Open Data `NIHMS2194045-supplement-SI.pdf` (`13,468,571` bytes, SHA-256 `6bccd025f03398e2e5a2e7640aa8a405e0eabaefd2383f4fc6ce585b12658df8`)

## Audited Claims & Verbatim Quotes

Two primary empirical figures in Wang et al. (2026) report physical measurements derived from electron microscopy and confocal fluorescence imaging without any disclosure of synthetic data generation or deterministic rescaling:

1. **Figure 2d (cage diameter vs. cone angle):**

> "d ) Particle size distributions were measured by nsEM and plotted as a function of cone angles (8° to 40°), shown as letter-value box plots. The center line indicates the median; Successive boxes outward represent the middle 50%, 75%, 87.5%, and 93.75% of the data, respectively (n=254/272/476/317/270 particles for 40/20/13/10/8"

2. **Figure 4g and 4h (intracellular probe brightness and diffusivity):**

> "g ) Normalized probe intensity in fixed U2OS cells (Data are presented as mean ± standard deviation from N=3 independent experiments, 40nm-GEMs: n=329; C2-B-α13 cages: n=358; C2-B-α10 cages: n=235; One-way ANOVA with Dunnett’s multiple comparisons test was used)."

> "(40nm-GEMs: n=3358 particles; C2-B-α13 cages: n=769 particles; C2-B-α10 cages: n=3157 particles, Median ± 95%"

## Deterministic Forensic Verification

### 1. Figure 2d seeded PRNG sequences (`MOESM6_ESM.xlsx`, sheet `Fig2d_cone-angle_size`)

Inspecting the raw workbook cells reveals a structural break mid-column in the `13`, `10`, and `8` degree columns. The `40` and `20` degree columns consist strictly of three-decimal floating-point values (`254` and `272` rows). By contrast, `13` (`n = 476`), `10` (`n = 317`), and `8` (`n = 270`) begin with three-decimal floats (`272`, `145`, and `107` rows) and then switch abruptly to exact integers (`204`, `172`, and `163` rows).

The trailing 150 integers in each of those three columns match draws from NumPy's legacy Mersenne Twister generator seeded with `42` (`np.random.RandomState(42).normal(0, 1, 300)`):

- **10-degree cage (Excel rows 169-318, `n = 150`):** `verify_seeded_rng_forensics` reproduces all 150 entries with `round(132.4535 + 13.3313 * z[0:150])` (`r = 0.999735`, maximum absolute error `0.494` nm, `max_ulp_error = 0.987`, `149/150` exact integer matches, `878.42` excess evidence bits over the search space). The mean and standard deviation (`132.45` nm and `13.33` nm) equal the sample mean and standard deviation of the 22 integer entries immediately preceding row 169.
- **13-degree cage (Excel rows 328-477, `n = 150`) and 8-degree cage (Excel rows 109-258, `n = 150`):** Both 150-row tails correlate row-for-row with each other at `r = 0.9985` and with the 10-degree tail at `r = 0.9430` and `r = 0.9540`. Regressing both series on `z[0:150]` and `z[150:300]` from `RandomState(42)` yields `r = 0.9979` (`13` degrees) and `r = 0.9986` (`8` degrees).

![Figure 2d seeded PRNG verification diagram](diagrams/fig2d_seeded_rng_proof.svg)

### 2. Figure 4g exact scalar rescaling and sample-count mismatches (`MOESM6_ESM.xlsx`, sheet `Fig4g_GFP-intensity`)

Across all three independent biological replicates (`Exp1`, `Exp2`, `Exp3`), every single cell-level fluorescence intensity value for `C3-B-a13` (`n = 84, 95, 105`) and `C3-B-a10` (`n = 97, 97, 117`) equals the corresponding `40nmGEMs` row multiplied by a fixed replicate constant to 16-digit IEEE-754 floating-point precision (`SD <= 9.0e-16`):

- `Exp1`: `C3-B-a13 = 40nmGEMs * 2.39` and `C3-B-a10 = 40nmGEMs * 2.81`
- `Exp2`: `C3-B-a13 = 40nmGEMs * 1.828` and `C3-B-a10 = 40nmGEMs * 2.16`
- `Exp3`: `C3-B-a13 = 40nmGEMs * 2.133` and `C3-B-a10 = 40nmGEMs * 2.51`

Because the engineered cage columns terminate earlier than `40nmGEMs` (`84` and `97` vs `100` rows in `Exp1`, `95` and `97` vs `101` in `Exp2`, and `105` and `117` vs `128` in `Exp3`), the plotted median ratios shift slightly (`2.822` in `Exp1`, `2.209` and `2.556` in `Exp3`). Row totals also disagree with the figure captions:

- **Figure 4g caption counts:** States `40nm-GEMs: n=329` (matches `100 + 101 + 128 = 329`), `C2-B-a13: n=358` (workbook has `284`, `-74`), and `C2-B-a10: n=235` (workbook has `311`, `+76`).
- **Figure 4g statistical test mismatch:** The caption specifies `One-way ANOVA with Dunnett’s multiple comparisons test` on line 3 and `Dunn’s multiple comparison test` at the end of the same paragraph. Recomputing one-way ANOVA with Dunnett's test on the three replicate medians gives `P = 0.0035` and `P = 0.0009`, whereas the bar plot prints `P = 0.0028` and `P = 0.0006`.
- **Figure 4h caption count:** Reports `40nm-GEMs: n=3358 particles`, whereas sheet `Fig4h_effective-diffusivity` contains `7009` rows.

![Figure 4g constant scaling and count mismatch diagram](diagrams/fig4g_constant_scaling_proof.svg)

### 3. Extended Data and Supplementary Information image findings (offline inspection)

Visual and pixel-level inspection of the PMC Open Data figures and `SI.pdf` identified additional figure defects:

- **Supplementary Fig. S19 (SI p. 20):** Panel a (`Cargo`) is captioned as expressing `p53-HaloTag-GFP-nanobody` cargo alone, yet the adjacent `Cage (GFP)` channel contains bright green signal across the cell and nucleus (`mean G = 104.6`), correlating with the `Cargo-Halo (miRFP)` channel at `r = 0.735`. Panel d describes a comparison between intact cages and assembly-defective mutants for p53 relocalization, yet plots a single unlabeled blue scatter series with y-axis `Nuclear/Cytosol GFP Ratio`. Panel a also retains a red spellcheck underline under `miRFP`.
- **Extended Data Fig. 3a:** The second polyhedron is rendered as a cube with six square faces and `70.5°` marked (matching a cube's `arccos(1/3) = 70.53°` central vertex angle), but is labeled `Octahedron` (whose central angle is `90°`).
- **Supplementary Figs. S20, S21, and S22 (SI pp. 21-22):** `Fig. S20 (1:1)` and `Fig. S21 (20 uM)` present the same negative-stain EM field of view cropped and rescaled differently, sharing the same dark aggregate cluster and cage arrangement. `Fig. S21 (40 uM)` and `Fig. S22 (0 wt%)` also present the same micrograph (`NCC = 0.71` after minor scaling).
- **Supplementary Fig. S12 (SI p. 14):** The SDS-PAGE gel contains a sharp-edged dark rectangle enclosing the `48` kDa label directly over the lane 2 (`C3-A_nGFPnb`) loading well.
- **Labeling and numbering omissions:** `Fig. S17` misspells `Probability dnesity` on five panels, `Fig. S18` shows a spellcheck underline under `Deff`, `Fig. S2` (top-left legend) labels both shaded curves `Cage`, PMC captions for Figures 2 and 3 omit physical scale-bar lengths for `Fig. 2f`, `Fig. 3b`, `Fig. 3h`, `Fig. 3i`, and `Fig. 3j`, and `SI.pdf` omits `Fig. S7`, `Fig. S10`, and `Fig. S15`.

## Counterfactual Mechanism & Sensitivity Analysis

Removing the 150-row `RandomState(42)` integer blocks from `Fig2d_cone-angle_size` reduces sample sizes from `476`, `317`, and `270` to `326`, `167`, and `120` rows, and shifts the `10`-degree median diameter from `138.2` nm toward `150.8` nm (the mean of the three-decimal prefix). In Figure 4g, replacing empirical cell-by-cell measurements with fixed scalar multiples of `40nmGEMs` eliminates independent biological dispersion across cages (`SD` of cell-to-cell ratios equals `0` to floating-point machine epsilon in every replicate) while mismatched particle counts flip which engineered cage appears to have more tracked cells (`358 vs 235` in caption compared with `284 vs 311` in Source Data).

## Falsification Checks & Alternative Explanations

- **Simulation or jitter disclosure:** Neither the Results text nor Figure 2d caption discloses simulated diameters, synthetic augmentation, or PRNG jitter. The `10`-degree `y`-axis values represent particle diameters rather than visual horizontal jitter coordinates.
- **Unrounded physical unit scaling:** Constant scaling of biological replicates can occur when normalizing to a baseline scalar, but row-by-row multiplication of unsorted `40nmGEMs` cell arrays across different array lengths (`100` vs `84` and `97`) produces zero cell-level ratio variance and leaves identical decimal noise structure across distinct cell populations.
- **Shared experimental baselines in SI micrographs:** In `Figs. S20-S22`, the `1:1` stoichiometry (`20 uM`) and `0 wt%` glycerol (`40 uM`) panels could represent shared reference baseline micrographs reused across titration series, though neither caption states that the images are reused.
- **Public record context:** In December 2026, automated data audits by Blacklight publicly flagged the Figure 2d PRNG sequences and confocal intensity issues, and corresponding author David Baker issued a public statement at the University of Washington Institute for Protein Design announcing an internal investigation. A separate *Nature* Author Correction (`10.1038/s41586-026-10763-6`) was published on June 9, 2026.

## Limitations & Scope of Verdict

This audit establishes deterministic numerical verification of `PMC13412984` JATS XML text, Figure 2d `RandomState(42)` integer series, and Figure 4g-h workbook discrepancies in `41586_2026_10464_MOESM6_ESM.xlsx`, alongside offline pixel and visual verification of Extended Data Fig. 3a and Supplementary Figs. S12, S17-S22. Raw cryo-EM maps, deposited Zenodo coordinate archives (`10.5281/zenodo.18892841`), and original microscopy `.nd2`/`.czi`/`.tif` stacks were not re-processed. All statements describe verifiable mathematical properties of the published data and images without attributing intent.
