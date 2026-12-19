# Audit Report: Validation of RadAnalyzer for vertebral heart size and vertebral left atrial size in dogs (PMC13170878)

## Target Work & Canonical Source Anchors

This audit examines "Validation of deep learning enabled web based and smartphone optimized application RadAnalyzer to measure vertebral heart size and vertebral left atrial size in dogs." by Sonya Gordon (ORCID `0000-0001-7733-7662`), Tomas Reyes (ORCID `0000-0002-8165-8650`), Tabitha Baibos-Reyes, Katharine Tess Sykes, Sukjung Lim, and Alice Watson (ORCID `0009-0001-1048-6521`), published in PLoS ONE on 2026-05-13 (DOI `10.1371/journal.pone.0337679`, PMCID `PMC13170878`). The JATS XML lists handling editor Sanaullah Sajid (`contrib-type="editor"`, `role="Editor"`, PRISM CRO, Pakistan) in `contrib-group[2]`. Timeline dates record receipt on 2025-11-11, acceptance on 2026-04-08, and publication on 2026-05-13 (148 days from receipt to acceptance). The competing interests statement discloses that Tomas Reyes and Tabitha Baibos-Reyes are co-founders of RadAnalyzer, Tomas Reyes is CEO of RadAnalyzer, Inc., and Sonya Gordon serves as a collaborator on RadAnalyzer development. Funding discloses no specific funding.

All automated checks anchor to SHA-256-verified public open-access sources from NCBI E-utilities and the PMC Open Access S3 archive:

- JATS XML (`pmc_pmc13170878`): 67,519 bytes, SHA-256 `784b05d74bec02c211ecc7a125ce182bcc01726ca2b61c724a3c17eede028d58`
- S1 Table (`pone.0337679.s001.csv`, sandbox alias `blob_supp_s001_csv.csv`): 2,879 bytes, SHA-256 `c07b691e04bf0ccc92b7c4a07abdd9ccac4d8c6693e450c14924eb709fa53a8e`
- S1 File (`pone.0337679.s003.csv`, sandbox alias `blob_supp_s003_csv.csv`): 61,001 bytes, SHA-256 `a67e2614321de4596db906e675c3a22826a9db31cbbcc90bcbaf9ff38358e8ef`

Inspection also examined S2 Code (`pone.0337679.s002.R`, 11,247 bytes, SHA-256 `49bdf9e84b39deb3c345cf3213ec677c56d8aeef7a527d1812821143d1317f9c`, omitted from the automated dataset list because `repro.py` reads the CSV tables directly), Fig. 2 (`pone.0337679.g002.jpg`, 86,738 bytes), and Fig. 4 (`pone.0337679.g004.jpg`, 83,758 bytes), none committed to git. All 23 PMID-indexed references checked clean via PubMed E-utilities with zero retractions or errata. Web search found no retraction, correction, erratum, or PubPeer entry for `10.1371/journal.pone.0337679`. Cross-audit context in `priority_profile.json` lists one confirmed link via `same_journal` (`PloS one`) to `educ-pmc9387834` (2022, unrelated authors and institution). That prior audit flagged `CLAIM_CONSISTENCY_MISMATCH`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and `MINOR_NHST_DRIFT`.

## Audited Claims & Verbatim Quotes

VLAS Bland-Altman bias statement (Results `id=sec013`, repeated as `0.007` in Abstract and Discussion):

> for the slope and 0.13 to 0.25 for the intercept. Bland-Altman analysis ( Fig 4B ) showed a bias of 0.007 (SE 0.007; 95% CI -0.004 to 0.025) between VLAS-AI and VLAS-M with limits of agreement between

Abstract breed count (`.//abstract`):

> to a trained observer. Animals High-quality radiographs from 1058 client-owned dogs, across 80 breeds with a variety of heart sizes and thoracic confirmations. Methods Retrospective, single center,

Results breed count (`.//sec[@id='sec013']`):

> Results Radiographs from 1058 dogs representing 106 breeds were included in this study with the most common breeds including: Cavalier King Charles Spaniel

VHS and VLAS correlation claims (`.//sec[@id='sec013']`):

> VHS-AI were available from right lateral radiographic views. For VHS, Pearson’s correlation was 0.917 (95% CI 0.907 to 0.926, p < 0.001). Passing-Bablok analysis ( Fig 2A ) yielded the equation

> VLAS-AI were available from right lateral radiographic views and Pearson’s correlation was 0.873 (95% CI 0.857 to 0.887 p < 0.001). Passing-Bablok analysis ( Fig 4A ) yielded the equation

## Deterministic Forensic Verification

Six formal kernel checks ran against `pmc_pmc13170878` and the two SHA-256-verified CSV supplements using the pure-stdlib witness script `audits/nutr-pmc13170878/repro.py` (`csv`, `hashlib`, `io`, `json`, `math`, `statistics`), `regression_consistency`, and `claim_consistency`. Three confirm discrepancies and three pass as positive controls.

![Raw CSV re-execution of VLAS bias, CKCS breed divergence, and breed count in PMC13170878](diagrams/mechanism.svg)

1. `chk_vlas_bias_se_copy` (`reexecution_sandbox`, token `UNDECLARED_SUBSET_DEPENDENCE`): re-running `pone.0337679.s003.csv` (`n = 981` paired VLAS dogs, 4 missing `VLAS.M`, 73 missing `VLAS.Rad`) yields true mean bias (`VLAS.M - VLAS.Rad`) of `0.01063` vertebrae (SD `0.22953`, SE `0.00733`, 95% CI `-0.00375` to `0.02501`, LoA `-0.4392` to `0.4605`). The Abstract, Results, and Discussion all report the bias as `0.007` (delta `0.00363`), matching the rounded standard error (`0.00733`) instead of the mean bias (`0.01063`). By contrast, the Fig. 4 caption prints `"mean bias of 0.01 vertebrae (95% CI -0.003 to 0.03)"`, consistent with the true value.
2. `chk_vlas_bias_ci_asymmetry` (`regression_consistency`, `REGRESSION_CI_STAT_IMPOSSIBILITY`): testing the printed tuple `bias = 0.007, SE = 0.007, 95% CI [-0.004, 0.025]` fails symmetric CI algebra because `0.007 +/- 1.96 * 0.007 = [-0.0067, +0.0207]`. The printed CI sits asymmetrically around `0.007` (`-0.011` below, `+0.018` above) because it is actually centered on `+0.01063`.
3. `chk_abstract_vs_results_breeds` (`claim_consistency`, `CLAIM_CONSISTENCY_MISMATCH`): the Abstract states `80` breeds for the `1,058`-dog cohort, whereas Results states `106` breeds. Both `pone.0337679.s001.csv` and `pone.0337679.s003.csv` contain `106` distinct raw breed strings summing to `1,058` dogs.
4. Positive controls (`REPRODUCED_CLEAN`): `chk_ctrl_vhs_pearson_r` reproduces VHS Pearson `r = 0.91708` (`n = 1,058`, published `0.917`, 95% CI `0.9069` to `0.9262`), `chk_ctrl_vlas_pearson_r` reproduces VLAS Pearson `r = 0.87267` (`n = 981`, published `0.873`, 95% CI `0.8569` to `0.8868`), and `chk_ctrl_s1_breeds_total` confirms S1 Table sums to `1,058` dogs.

Additional verified findings from `s002.R`, `s003.csv`, and figure inspection:

- Breed-subgroup VLAS bias divergence: Discussion `sec015` states `"These results were consistent for sub-analysis of Cavalier King Charles Spaniels and all other breeds."` Recomputing the exact subgroup split in `s002.R` lines 297 to 338 gives Cavalier King Charles Spaniel (`n = 282`) VLAS bias `-0.0706` (LoA `-0.511` to `0.369`, AI overestimates) versus non-CKCS (`n = 699`) VLAS bias `+0.0434` (LoA `-0.395` to `0.481`, AI underestimates), matching the inline comments in `s002.R` (`-0.071` and `0.043`). That `-0.1141`-vertebra shift is statistically extreme (Welch `t = -7.212`, `p = 1.97e-12`) and more than ten times the overall bias (`0.011`). For VHS, CKCS (`n = 300`, bias `-0.0026`) and non-CKCS (`n = 758`, bias `+0.0045`) are closely aligned.
- Correlation test label mismatch: Methods `sec012` says `"Correlation between methods was assessed using Spearman correlation."`, yet `s002.R` lines 193 and 236 call `cor.test()` with its default Pearson method, and all reported values match Pearson (`0.91708` and `0.87267`) rather than Spearman (`0.89471` and `0.84193`).
- Minor text and caption inconsistencies: Results prints VHS Passing-Bablok intercept `0.97` whereas Fig. 2 caption and `g002.jpg` show `0.98`, Results prints VHS bias CI `-0.024 to 0.029` (exact `-0.02384 to 0.02883`) whereas Fig. 2 caption prints `-0.023 to 0.029`, Abstract prints VHS upper LoA `0.85` versus Results `0.86` (exact `0.8581`), and Fig. 4 caption prints `"for the VHS-AI method"` on the VLAS figure.
- Proportional bias and extreme VLAS cases: the raw CSV confirms positive proportional bias in `M - Rad` versus mean (`VHS` slope `+0.0918`, `r = 0.2159`, `p = 1.28e-12`; `VLAS` slope `+0.1516`, `r = 0.2805`, `p = 3.43e-19`). Two dogs with severe left atrial enlargement (`Study Code 1054`, Labrador Retriever, `VLAS.M = 5.0`, `VLAS.Rad = 3.62`, diff `+1.38`; `Study Code 1055`, Chihuahua, `VLAS.M = 5.0`, `VLAS.Rad = 3.71`, diff `+1.29`) show underestimation exceeding `1.25` vertebrae, visible on `g004.jpg`.

## Counterfactual Mechanism & Sensitivity Analysis

In `repro.py`, the declared Bland-Altman computation produces `vlas_bias = 0.01063`, diverging from the printed `0.007` by `0.00363` (above the `0.003` threshold). Substituting the recomputed standard error (`0.00733`) into `mechanism_counterfactual_run` matches `0.007` within `0.00033` (tolerance `0.0005`). This audit uses the repository schema token `UNDECLARED_SUBSET_DEPENDENCE` because it is the sandbox verdict token triggered when the declared pipeline diverges from the published number while a documented counterfactual reproduces it. Substantively, the evidence points to copying the SE (`0.007`) into the bias field across Abstract, Results, and Discussion, not to undeclared row filtering.

Demographic summary checks reproduce cleanly from `s003.csv`: `540` males (`51.04%`), `518` females (`48.96%`), `887` sterilized (`83.84%`), median age `9.4` years (IQR `6.725` to `11.2`, range `0.4` to `17.3`), and median weight `11.6` kg (IQR `7.5` to `30.4`, range `1.6` to `90.0`). VHS mean bias (`0.00250`, SD `0.43651`, SE `0.01342`, LoA `-0.8531` to `0.8581`, 95th percentile absolute difference `0.8815`) and VLAS 95th percentile absolute difference (`0.4900`) match the published text.

## Falsification Checks & Alternative Explanations

1. Could `s002.R`'s `na.strings = c("","NA","na","0")` have dropped legitimate zero values? No. Scanning all 1,058 rows of `pone.0337679.s003.csv` finds zero literal `"0"` entries in any column.
2. Could `VLAS` bias `0.007` come from `Rad - M` instead of `M - Rad`? No. `Rad - M` gives `-0.01063`, neither equal to `0.007` nor positive.
3. Could deduplicating breed naming variants (such as `"Mixed Breed"` and `"Canine, Mixed Dog"`, or typo `"Min Pinshcer"`) turn `106` breeds into `80`? Unverified: no breed-merging rule appears in Methods, Results, or `s002.R`, which groups raw `Breed` strings directly.
4. Could `s002.R` comments mentioning `n = 1061` (line 193) and `n = 1055` (line 236) affect the final results? No. Those comments appear to be stale notes from an earlier workspace (`Rad.RData`), because the final deposited CSV (`s003.csv`, `n = 1,058`, `n = 981` paired VLAS) reproduces every printed correlation, CI, and LoA in Figures 2 and 4.

## Limitations & Scope of Verdict

The verdict `FINDING_CONFIRMED` carries severity tier `tier2_table_arithmetic` and headline impact `does_not_affect_headline`. This audit re-executed the deposited CSVs and R script logic in Python but did not have access to the underlying canine radiograph images, the proprietary RadAnalyzer software, the 801/199 train-test split, or the `blandr`/`mcr`/`boot` R package versions used to run Passing-Bablok regression and 10,000-replicate bootstrap intervals. This report was prepared by `antigravity-hourly` under `CC0-1.0` (proof bundle and data) and `Apache-2.0` (repository tooling) and records observable source values and deterministic computations only.
