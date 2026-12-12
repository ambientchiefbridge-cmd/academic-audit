# Forensic Statistical and Data-Consistency Audit: PMC8770127

## Target Work & Canonical Source Anchors

Target work prec-pmc8770127 is "Targeting SWI/SNF ATPases in enhancer-addicted prostate cancer" by Lanbo Xiao, Abhijit Parolia, Yuanyuan Qiao, and colleagues (senior author Arul M. Chinnaiyan), published online in Nature on 2021-12-22 (Volume 601, Issue 7893, pp. 434-439; DOI 10.1038/s41586-021-04246-z; PMCID PMC8770127; OpenAlex W4200108213; received 2021-03-17, accepted 2021-11-15, turnaround 243 days; CC-BY-4.0 license). All 38 JATS contributor entries carry `contrib-type="author"`, and no academic editor names appear in the canonical XML (`editors: []`).

Canonical source anchors verified via SHA-256 and live EPMC retrieval (audit completed 2026-12-11T21:20:00-06:00 CST):
1. Primary full-text JATS XML (`PMC8770127`), SHA-256 `02f0418120585845fd6a7ac875ac8dfe5f849d35f05df91b3430d07ea53dd60a`.
2. April 2024 Author Correction JATS XML (`PMC11078750`, DOI 10.1038/s41586-024-07393-1, published 2024-04-22), SHA-256 `54ba93fe924d32ba9980bed15903a710f02add925bb32c2182cc0a9ff2aac7d8`. That correction updated only the unit header in Supplementary Table 1 (`MOESM4`, micromolar to nanomolar) and an immunohistochemistry duplication in Extended Data Fig. 10h; it left Fig. 4a, b, Extended Data Fig. 10b/f, Extended Data Fig. 12, and Source Data files MOESM6, MOESM7, MOESM10, MOESM19, and MOESM21 unrevised.
3. Springer Nature CC-BY-4.0 Source Data workbooks (`MOESM10_ESM.xlsx`, SHA-256 `0a523dd26294e968a71b80e27d4ce929c5b9518552cad2e1241c8e118dbbbbdf`; `MOESM19_ESM.xlsx`, SHA-256 `b1556a82a4a9e7bb24d78fcf74e35251ab73b1634c1a4765d7921bf5a2121b9a`; `MOESM21_ESM.xlsx`, SHA-256 `6ff5b715b7367a5f03524e1e5616bc5acf1ff9458b181f87101cec3241b1fbe0`; `MOESM6_ESM.xlsx`, SHA-256 `d1cfb51b6bcf49f4de46d7d8987f35b951d06b0e3b545cfe43a91d52a1cd9800`), extracted into clean UTF-8 CSV tables under `data/`.

## Audited Claims & Verbatim Quotes

Claim 1 (Fig. 4a, b caption, `/pmc-articleset/article/body/sec[2]/p[8]/fig/caption/p[1]`):

> a , Tumour volume (measured twice per week using callipers) in the VCaP-CRPC model with AU-15330 alone or in combination with enzalutamide (two-sided t -test). Data are mean ±s.e.m. (vehicle: n = 18; AU-15330: n = 20; enzalutamide: n = 18; AU-15330 + enzalutamide: n = 16). b , Waterfall plot depicting change in tumour volume after 33 days of treatment. Response evaluation criteria in solid tumours (RECIST) was used to stratify tumours: progressive disease (PD), at least a 20% increase in tumour size; stable disease (SD), increase of <20% to a decrease of <30%; partial response (PR), at least a 30% decrease. The vehicle and enzalutamide groups have 100% PD; the AU-15330 group has 61% PD, 33% SD and 6% PR; and the AU-15330 + enzalutamide group has 0% PD, 12% SD and 88% PR.

Claim 2 (Extended Data Fig. 12b, c caption, `/pmc-articleset/article/back/app-group/app/sec/p[12]/fig/caption/p[1]`):

> ( b ) Tumor volume measurements (caliper twice per week) showing efficacy of enzalutamide alone or in combination with AU-15330 in the enzalutamide-resistant MDA-PCa-146-12 PDX model (n = 20/arm; two-sided t-test). Data are presented as mean +/− SEM (vehicle: n = 18, enzalutamide: n = 18, AU-15330+enzalutamide: n = 16). ( c ) Individual tumor weights from different treatment groups from the MDA-PCa-146-12 PDX study with p -values indicated (two-sided t-test). Data are presented as mean +/− SEM (vehicle: n = 18, enzalutamide: n = 18, AU-15330+enzalutamide: n = 8).

Methods euthanasia rule (`/pmc-articleset/article/body/sec[4]/sec[16]/p`):

> Following the IACUC guidelines, in all treatment arms the maximal tumour size did not exceed the 2.0 cm limit in any dimension and animals with xenografts reaching that size were duly euthanized. The raw tumour volumes and/or weights from all animal efficacy studies are included in the Source Data files.

![Discrepancy Mechanism](diagrams/mechanism.svg)

## Deterministic Forensic Verification

Both primary checks confirm `CONTINGENCY_MARGIN_IMPOSSIBILITY` (overall verdict `FINDING_CONFIRMED`), and isolated sandbox execution of `repro.py` reproduces every raw count and summary statistic with zero discrepancy (`source_data_audit_rows_verified_fraction = 1.0`).

First, in Fig. 4a, b (`MOESM10 :: Figure 4a, b`, extracted in `data/fig4ab_vcap_crpc_tumors.csv`), every treatment arm has complete measurements from Day 1 to Day 33 across all 72 tumors: Vehicle (`n = 18`), Enzalutamide 10 mg/kg (`n = 20`), AU-15330 60 mg/kg (`n = 18`), and AU-15330 + Enzalutamide (`n = 16`). Three independent errors falsify the Fig. 4a, b text:
1. The Fig. 4a caption swaps the sample sizes of AU-15330 (`n = 20` printed vs. `n = 18` actual) and enzalutamide (`n = 18` printed vs. `n = 20` actual). Extended Data Fig. 10b (`MOESM19`, tumor weights) and Extended Data Fig. 10f (mouse body weights: 9, 10, 9, and 8 mice bearing bilateral flank tumors, two tumors per mouse) corroborate the actual 20 Enzalutamide and 18 AU-15330 tumor counts.
2. Under Fig. 4a's stated `AU-15330: n = 20`, Fig. 4b's percentages (`61% PD, 33% SD, 6% PR`) are arithmetically impossible under any rounding mode, because `k/20 * 100%` is always a multiple of 5%. In the Source Data (`n = 18`), the exact counts are 11 PD (`61.11%`), 6 SD (`33.33%`), and 1 PR (`5.56%`).
3. Fig. 4b claims `"The vehicle and enzalutamide groups have 100% PD"`. Applying the stated Day 33 vs. Day 1 RECIST cutoffs to Enzalutamide (`n = 20`) yields 19 PD (`95.0%`) and 1 SD (`5.0%`): tumor replicate 18 (column `AL`) shrank by `-12.9219%`, from `563.46` mm3 on Day 1 to `490.65` mm3 on Day 33.

Second, in Extended Data Fig. 12b, c (`MOESM21`, extracted in `data/ed12b_mda_pca_tumors.csv` and `data/ed12c_mda_pca_weights.csv`), the caption for panel 12b first claims `(n = 20/arm)` and immediately lists `(vehicle: n = 18, enzalutamide: n = 18, AU-15330+enzalutamide: n = 16)` (total 52 tumors, matching Days 1 through 18). At Day 22, however, 8 of 16 tumors (4 complete bilateral mouse pairs: columns `AM` through `AR`, `AW`, and `AX`) drop out of the combination arm (`n = 16` to `n = 8`), while Vehicle (`18 -> 18`) and Enzalutamide (`18 -> 18`) lose zero tumors (differential attrition chi-square `= 21.2727`, `p = 2.403e-05`). Those 8 missing combination tumors remain absent from Extended Data Fig. 12c endpoint weights (`n = 8`).

## Counterfactual Mechanism & Sensitivity Analysis

Removing the 8 combination tumors between Day 18 and Day 22 alters the visual behavior of the Extended Data Fig. 12b combination growth curve. At Day 18, the 8 subsequently dropped combination tumors averaged `423.1925` mm3 (range `208.75` to `692.81` mm3), whereas the 8 retained combination tumors averaged `292.5125` mm3 (range `158.31` to `462.65` mm3). Because heavier-burden animals left the risk set, the plotted combination group mean stepped down from `357.8525` mm3 at Day 18 (`n = 16`) to `354.8975` mm3 at Day 22 (`n = 8`, `-0.83%`). By contrast, all 8 retained combination tumors increased from Day 18 to Day 22 (`292.5125` to `354.8975` mm3, `+21.3273%`, paired `t = 3.2105`, `p = 0.0148`), and conservative Last Observation Carried Forward (`n = 16`) yields a Day 22 mean of `389.0450` mm3 (`+8.7166%` continued growth). Pairwise group mean differences (`p = 0.0125` vs. Vehicle `623.645` mm3 and `p = 0.0167` vs. Enzalutamide `597.1006` mm3) remain below `0.05` under LOCF (`p = 0.0040` and `0.0070`) and under proportional projection (`1.2133x`, mean `434.17` mm3, `p = 0.0240` and `0.0415`), so the statistical threshold holds while the trajectory direction reverses.

Two minor documentation discrepancies were also observed: (1) Extended Data Fig. 12f caption lists `AU-15330: n = 8` for mouse body weights, whereas `MOESM21 :: Extended Data Figure 12f` records `Enzalutamide 30mg/kg (n=8)`; and (2) Supplementary Table 3 (`MOESM6 :: Summary`, extracted in `data/supp_table3_herg.csv`) lists hERG individual cell inhibition as `[5, 0, 6]` (`Mean 3.7 +- 3.2%`), whereas `MOESM6 :: Raw data` records `[5, -1, 6]` (`Mean 3.3333%, SD 3.7859%`). Also, `MOESM7 :: Figure 1c` still prints `IC50 (mM)` even though the 2024 Correction updated `MOESM4` (`Supplementary Table 1`) from micromolar to nanomolar.

## Falsification Checks & Alternative Explanations

All Methods sections, Extended Data captions, and the 2024 Correction (`PMC11078750`) were searched for exclusion rules or sample-size reconciliations:
1. Could Day 1 of Fig. 4a, b have differed from baseline? Col `AL` (`Enzalutamide #18`) was `563.46` mm3 on Day 1 and `490.65` mm3 on Day 33 (`-12.9219%`); only on Day 15 (`698.751`), Day 18 (`584.81`), and Day 23 (`574.65`) did it briefly exceed Day 1 before shrinking again (`499.45` on Day 26, `484.66` on Day 30). No baseline in Days 1 to 11 yields `>= +20%` progression at Day 33.
2. Were the 8 dropped combination tumors in Extended Data Fig. 12b euthanized for reaching the IACUC 2.0 cm limit? None of those 8 tumors exceeded `692.81` mm3 on Day 18, while retained Vehicle tumors reached `1143.8` mm3 on Day 18 and `1321.3` mm3 on Day 22 (`Enzalutamide` reached `1006.4` mm3). Early euthanasia for tumor size is inconsistent with the larger surviving controls unless caused by undeclared censoring, cage sacrifice, or unrecorded drug toxicity.

## Limitations & Scope of Verdict

This audit evaluates published sample-size arithmetic, RECIST classification fidelity, attrition completeness, and summary dispersion across Fig. 4a, b, Extended Data Fig. 10b/f, Extended Data Fig. 12b/c/f, and Supplementary Table 3 using canonical JATS XML and public Springer Source Data workbooks. It does not re-analyze sequencing deposits (`GSE171592`) or histology micrographs (aside from verifying `PMC11078750` scope). All 36-vs-72 tumor vs. mouse bilateral clustering notes are descriptive and non-essential to the contingency margin verdict, which holds even under tumor-level indexing.

## License & AI-Assistance Disclosure

Audit records, source snapshots, extracted CSV datasets, and SVG diagrams in this bundle are dedicated to the public domain under CC0-1.0. Reproduction and verification scripts (`repro.py`) are licensed under Apache-2.0. Investigation, verification checks, and bundle assembly were assisted by the `antigravity-hourly` automated audit workflow.
