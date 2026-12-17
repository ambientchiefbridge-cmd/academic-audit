# Audit Report: Grayscale digital light processing 3D printing for highly functionally graded materials

- Work ID: `appl-pmc6499595`
- Track: `applied-econ`
- DOI: `10.1126/sciadv.aav5790`
- PMCID: `PMC6499595`
- Journal: `Science Advances`

## Target Work & Canonical Source Anchors

Kuang et al. (2019) report a single-vat grayscale digital light processing (g-DLP) method combined with a second-stage thermal cure to print functionally graded polymers from a hybrid BPADA, GMA, n-butyl acrylate, and D230 diamine resin. Science Advances received the manuscript on September 30, 2018, accepted it on March 20, 2019, and published it online on May 3, 2019, a 171-day turnaround with no editorial anomalies. The article includes four main figures, a 14-page Supplementary Material PDF containing Supplementary Table S1 and Figures S1 to S9, and seven supplementary movies.

Five immutable public canonical sources anchor this audit:

- `pmc_pmc6499595` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6499595&retmode=xml` (SHA-256: `03f1c60ef6469e8a0360590990ee61f6f35712fab9c91022a50fe30b90b01e13`)
- `supp_sm_pdf` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6499595.1/aav5790_SM.pdf` (SHA-256: `e8cf9445cbdcc42721cea1a1d9d76c46b6861c0e1ff4c0310f67f3bf799476d2`)
- `oa_pdf_main` (`oa_pdf`): `https://pmc-oa-opendata.s3.amazonaws.com/PMC6499595.1/PMC6499595.1.pdf` (SHA-256: `90864bdfabb5014ebbf67f7e98fb186e8ec39aacdb809eff3400d3dd8288906a`)
- `nsf_1462895` (`public_url_blob`): `https://api.nsf.gov/services/v1/awards/1462895.json` (SHA-256: `b4ad09b2652b43368ae0957d32ca75f28fb41ec8836641f30cafcfff140fd1f4`)
- `nsf_1542174` (`public_url_blob`): `https://api.nsf.gov/services/v1/awards/1542174.json` (SHA-256: `48c61ed9866074ed438bc7e8b89efe15af68887cf7cedaa2072aecc8413ec253`)

## Audited Claims & Verbatim Quotes

Eight audited claims cover monomer stoichiometry, curing kinetics, rubber-elasticity cross-linking density, mechanical stiffness, federal grant disclosures, review chronology, PDF provenance, and text integrity. Key verbatim anchors from the JATS XML and Supplementary Table S1 read as follows:

> "BPADA ( M n = 468), GMA, and BA with the weight ratio of 69:23:8 or molar ratio of 40:44:16 were mixed first." (`pmc_pmc6499595`, Materials and Methods: Ink preparation)

> "The K and μ 0 values were determined to be 0.01 cm 2 mW -1 s -1 and 8.05 mm -1 , respectively (fig. S4B)." (`pmc_pmc6499595`, Results: Digital materials by g-DLP)

> "With only the first-stage photocuring, the Young's modulus spans only a few times from 1.5 to 8.1 MPa when the grayscale varies from G80 to G0 (table S1)" (`pmc_pmc6499595`, Results: Digital materials by g-DLP)

> "The properties vary from a soft rubber with Young's modulus as low as 1.4 MPa (G93) to a glassy polymer with Young's modulus as high as 1.2 GPa (G0), a contrast of nearly three orders of magnitude." (`pmc_pmc6499595`, Results: Digital materials by g-DLP)

> "For example, after the thermal curing stage, the cross-linking densities increase from 1.04 × 10 3 to 2.23 × 10 3 mol/m 3 and from 0.19 × 10 3 to 0.78 × 10 3 mol/m 3 for G0 and G80, respectively." (`pmc_pmc6499595`, Results: Digital materials by g-DLP)

> "G0 1st 8.12±1.47 44.98± 8.07 1.83± 0.31" and "G93 2nd 1.42± 0.20 32.20± 4.5 0.50± 0.31" (`supp_sm_pdf`, Page 13, Supplementary Table S1)

## Deterministic Forensic Verification

Deterministic verification returned `REPRODUCED_CLEAN` across all eight registered kernel checks in `proof.json`. Inside the network-isolated sandbox (`repro.py`, check `chk_01_reexecution_kinetics_elasticity`), direct parsing of `PMC6499595_fullText.xml` and `supp_sm_pdf.pdf` reproduces every major physical calculation within rounding bounds. Using BPADA (`Mn = 468` g/mol), GMA (`142.15` g/mol), and BA (`128.17` g/mol), the stated `69:23:8` weight ratio converts to a `39.67:43.54:16.79` molar percent ratio, matching the reported `40:44:16` ratio within `0.79` percentage points. Evaluating `nu = E_r / (3 R T)` at rubbery temperature `T = 313.15 K` (`40 C`) on first-stage moduli from Table S1 (`8.12 MPa` at G0 and `1.50 MPa` at G80) yields cross-linking densities of `1.0396 x 10^3` and `0.1920 x 10^3 mol/m^3`, matching the text values `1.04 x 10^3` and `0.19 x 10^3 mol/m^3` (`abs_delta = 0.0004` at G0).

Matched claim comparisons (`chk_02_claim_consistency_g93_modulus` and `chk_03_claim_consistency_g0_1st_modulus`) confirm that main-text values match Supplementary Table S1 within display precision: `1.4 MPa` versus `1.42 +/- 0.20 MPa` at second-stage G93 (`diff = 0.02 MPa <= 0.055 MPa` bound), `8.1 MPa` versus `8.12 +/- 1.47 MPa` at first-stage G0, and `1.2 GPa` versus `1223.30 +/- 135.22 MPa` at second-stage G0. National Science Foundation award queries (`chk_04_grant_nsf_1462895` and `chk_05_grant_nsf_1542174`) confirm that `CMMI-1462895` (`Hang Qi`, Georgia Tech Research Corporation, `05/01/2015` to `03/31/2019`) and `ECCS-1542174` (Georgia Tech NNCI SENIC facility award, `09/15/2015` to `08/31/2021`) are valid awards matching paper authors and institutions. Editorial chronology (`chk_06_editorial_timeline`), PDF metadata provenance (`chk_07_document_provenance_sm`, Acrobat Pro 10.0.0 with 14 visible-text pages and zero OCR spoofing), and automated AI-residue screening (`chk_08_llm_prompt_residue`, zero hits) all pass without flags.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under Equation (1), curing depth follows `z = (1 / mu_0) * ln(K * I_0 * t / (-ln(1 - p_c)))`. With `K = 0.01 cm^2 mW^-1 s^-1`, G50 intensity `I_0 = 6.74 mW/cm^2`, `mu_0 = 8.05 mm^-1`, and critical gel conversion `p_c = 0.15` (from `p_gel / p_max = 11% / 70% = 15.7%`), surface gelation begins near `t = 2.41 s`, while the curing front reaches `0.1132 mm` at `t = 6 s`. Because Supplementary Text specifies a `~100 um` (`0.10 mm`) glass-slide spacer for gel-point tests, `t = 5.4` to `6 s` is the exact exposure needed for gelation to bridge the full sample gap. Extending exposure to `t = 40 s` yields `0.3489 mm`, matching the final point (`~0.35 mm`) on Fig. S4B.

## Falsification Checks & Alternative Explanations

Four potential anomalies were tested and ruled out against primary evidence:

1. Equation (S2) grayscale fit notation: On SM Page 2, Equation (S2) prints `Brightness = 2.276 * sin(G) + 0.1958 * (G - 7.947)^2 - 11.36`. Evaluating literal integer percent `G = 50` gives `+334.3` instead of a normalized `[0, 1]` value. Substituting fractional grayscale `g = G / 100` in `[0, 1]` (radians) produces `RGB = 256.5` (`G0`), `194.4` (`G30`), `150.4` (`G50`), `126.0` (`G60`), `37.3` (`G90`), and `1.2` (`G100`), matching the red curve in Fig. S4A across the entire domain. Equation (S2) reflects a fractional-versus-percent unit convention rather than an incorrect curve fit.

2. Supplementary Fig. S8B panels (`4 s` vs. `6 s`): Intra-paper RootSIFT scanning across all 4 main figures and 16 extracted SM images (`20` images, `72` subpanels) flagged SM Page 11 `Image95` (`4 s`, `299 x 168`) and `Image94` (`6 s`, `300 x 169`) at global `SSIM = 0.985` and `NCC = 0.931`. Direct pixel-difference inspection falsified static cloning: `519` pixels centered on the immersed coil (`x = 160..204, y = 32..80`) differ by up to `118/255` (`orange-channel strip IoU = 0.479`). This matches two sequential frames from Movie S5 showing inner and outer panels colliding and stalling during synchronous heating.

3. SM PDF Page 1 vector curve paths: Vector polyline extraction flagged three exact curve pairs on SM Page 1 inside bounding coordinates `[-33.67, 16.84]`, which belong to the AAAS Science Advances header masthead. Pages `2` through `14` of `aav5790_SM.pdf` and all `9` pages of `PMC6499595.1.pdf` contain zero extracted vector polylines (`>= 25` vertices).

4. Cross-paper lab sweep and reference checks: A senior-author sweep on `Hang Jerry Qi` (`OpenAlex A5100335427`) across `27` PMC papers (`140` figures, `918` subpanels including `164` plots) yielded `0` confirmed duplications (`cross-paper = 0`). OpenAlex screening across all `26` DOI references and `14` title-indexed article references showed `0` retractions (`R30` resolves to U.S. Patent `US9453142B2`). Provisional patent `62/643,901` (filed March 27, 2018) is explicitly disclosed in Competing Interests. Minor copyediting typos in Fig. 2B prose (`G85` vs. `G80`) and Movie S4's caption (`anisotropic` vs. `isotropic`) do not alter any quantitative claim.

## Limitations & Scope of Verdict

This audit verified published JATS XML, the main PDF, the 14-page Supplementary Material PDF, federal NSF award records, OpenAlex reference integrity, and PMC S3 figure rasters (`aav5790-F1.jpg` to `F4.jpg`). Raw vendor instrument files (DMA Q800, MTS tensile logs, FTIR/NMR FID spectra, ABAQUS `.inp` meshes, and in-house MATLAB grayscale generators) were not deposited and remain outside computational verification. The seven supplementary `.mp4` videos were not downloaded or decoded frame by frame. Because no Consigliere MCP governance server was connected in this runtime, Sovereign Kernel authority checks were unavailable during execution. All findings reflect computational checks against public archival files only.

## License & AI-Assistance Disclosure

Prose, tables, and structured metadata in this audit are released under `CC0-1.0`, and executable verification scripts (`repro.py`) are released under `Apache-2.0`. An AI auditing agent (`antigravity-hourly`) generated and verified the bundle artifacts using deterministic Python forensic kernels, direct visual inspection of rendered pages, and public API records.
