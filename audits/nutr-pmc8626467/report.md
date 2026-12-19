# Forensic Audit of PMC8626467 (Ansari-Pour, Zheng et al., 2021)

## Target Work & Canonical Source Anchors

This audit examines "Whole-genome analysis of Nigerian patients with breast cancer reveals ethnic-driven somatic evolution and distinct genomic subtypes" by Naser Ansari-Pour, Yonglan Zheng, Olufunmilayo I. Olopade, David C. Wedge, and 24 co-authors, published in Nature Communications (2021, volume 12, article 6946, DOI 10.1038/s41467-021-27079-w, PMCID PMC8626467, PMID 34836952, OpenAlex W3215318424).

The publisher chronology records receipt on 2020-12-12, acceptance on 2021-11-02, and publication on 2021-11-26 (325 days from receipt to publication). All 28 contributors carry `contrib-type="author"` in the JATS XML, with no handling editor listed. Neither OpenAlex nor PubMed records a retraction, correction, or erratum notice for this article.

Two public canonical records are SHA-256 pinned in `source_snapshot.json`:

- `pmc_pmc8626467` (NCBI E-utilities JATS XML, SHA-256 `3e2de2c25b02ce35101d4bd3a324598e1d672963ed88e4b806649ecf16da227a`).
- `moesm6_reporting_summary` (`41467_2021_27079_MOESM6_ESM.pdf`, 3 pages, SHA-256 `6c7513e5790bb521324c0ec29e337cba73f1ec0c841f132ce4919f275486cd9c`).

Supplementary Information (`41467_2021_27079_MOESM1_ESM.pdf`, 41 pages, SHA-256 `0ad04254c929d4b9dbb62ef08900b7fc7bfe4d042200da29ed2f8da53fc1fcc6`), supplemental spreadsheets (`MOESM4_ESM.xlsx`, `MOESM5_ESM.xlsx`, and `MOESM7_ESM.xlsx` Source Data), the Peer Review File (`MOESM2_ESM.pdf`), Figure 5 (`Fig5.png`), and the bioRxiv v2 preprint (`10.1101/2020.10.28.359240`, dated 2020-10-29) were inspected locally outside `source_snapshot.json` because `pypdf` 6.x raises `LimitReachedError` on the 41-page vector stream in `MOESM1`.

Priority metadata lists two prior confirmed audits in the same journal (Nature Communications): `appl-pmc13369767` (`UNDECLARED_SUBSET_DEPENDENCE`) and `clin-pmc5876407` (`CLAIM_CONSISTENCY_MISMATCH`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`, and `REGISTERED_ENDPOINT_DIVERGENCE`). The `CLAIM_CONSISTENCY_MISMATCH` class recurs here as a discrepancy between main-text counts and a publisher-hosted supplementary PDF. Three linked catalog records (`clin-pmc11527438`, `ml-pmc9645660`, `prec-pmc6444936`) are unaudited. Funding records in OpenAlex include Novartis Institutes for BioMedical Research (NIBR), which the article acknowledges for sequencing services and names in Author Contributions (Jordi Barretina as Site-PI at NIBR). Competing-interest disclosures report roles at Tempus, CancerIQ, and 54gene for K.P.W. and O.I.O., and no competing interest for remaining authors.

## Audited Claims & Verbatim Quotes

- TP53 double-hit missense percentage (`Results > Identification of distinct genomic subtypes`): "In total, 74 tumors had both clonal LOH and mutation at TP53 . Half (49.5%) of these double-hit tumors had missense mutations". `MOESM1` Supplementary Fig. 30 (page 37) labels `Double Hit` with `N=65` (WGD) and `N=9` (noWGD).
- Nigerian WGS and RNA-seq overlap (`Results` paragraph 1): "High-depth WGS was performed on 100 breast tumors (90 × depth; of which 49 had complementary RNA-seq)". `Methods > Next-generation sequencing` repeats: "Among the remaining 96 samples, 49 have WGS data available from the same patients." By contrast, `MOESM6` Reporting Summary (page 2) states: "all Nigerian WGS passed QC (n=97, 46 of them also had RNA-seq data available)".
- Clean checks anchor the final cohort partition (`97`, `46`, `30`, and `173` in Results paragraph 1 and `111/173` in kataegis Results), `TP53` ER-negative enrichment (`TP53 was enriched in ER-patients (FDR = 0.0021, OR = 3.8, 95% CI 1.9-7.8)`), and `GATA3` versus `TP53` mutual exclusivity (`OR = 0.065, 95% CI 0.012-0.24`).

## Deterministic Forensic Verification

Two kernel checks confirm objective discrepancies, and three kernel checks reproduce cleanly:

1. `chk_tp53_double_hit_495_grim` (`grim`, `ARITHMETIC_IMPOSSIBILITY`): For `n = 74` binary tumor-level observations (`items_per_score = 1`, bounds `[0, 1]`), no integer count rounds to `0.495` (`49.5%`). Exact adjacent fractions are `36/74 = 48.649%` and `37/74 = 50.000%`, leaving a minimum gap of `0.50` percentage points.
2. `chk_moesm6_rnaseq_wgs_overlap_mismatch` (`claim_consistency`, `mode="matched"`, `CLAIM_CONSISTENCY_MISMATCH`): The matched count of QC-passed Nigerian WGS tumors with paired RNA-seq equals `49` in Results and Methods (consistent with `MOESM1` Supplementary Figs. 1b, 11, and 33, `MOESM7` `SupplFig1_SubtypeDist` `23 + 11 + 7 + 6 + 2 = 49`, and bioRxiv v2) versus `46` in `MOESM6` page 2 (discrepancy of `3` tumors).

Three anchored kernel checks reproduce cleanly:

- `chk_cohort_sample_sum`: `97 + 46 + 30 = 173` final WGS tumors.
- `chk_tp53_er_neg_or_ci`: Geometric midpoint of `(1.9, 7.8)` equals `3.850`, consistent with `OR = 3.8`.
- `chk_gata3_tp53_excl_or_ci`: Geometric midpoint of `(0.012, 0.24)` equals `0.0537` (log-scale asymmetry z = `0.250`), consistent with exact conditional Fisher `OR = 0.065`.

Standalone checks in `repro.py` and local inspection of `MOESM1`, `MOESM4`, `MOESM5`, and `MOESM7` reproduced Table S1 totals (`97`, `30`, `46`), Supplementary Fig. 30 Fisher exact tests (`2.342e-05`, `3.389e-05`, and `8.108e-01`, with Benjamini-Hochberg FDR `5.084e-05`), `MOESM4` (`4/7` germline and `7/8` somatic BRCA-positive tumors carrying SBS3), `MOESM5` (`111/173 = 64.2%` kataegis-positive, `4/111 = 3.6%` above 10 foci, all Nigerian), `MOESM7` `Fig4_CHORD` (`59/173 = 34.1%` HR-deficient, `34/51 = 66.7%` BRCA-negative in the high cluster, `23/33 = 69.7%` BRCA1-type, `S3` active in `30/32 = 93.8%`, `S2` active in `21/25 = 84.0%`), and `HIPPO` pathway ancestry-weighted trend (`P = 1.48e-5` vs text `1.7e-5`).

![Arithmetic and reporting discrepancies in PMC8626467](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the `49.5%` TP53 double-hit figure, `49.5%` was absent from the bioRxiv v2 preprint and Peer Review File (`MOESM2`), indicating it was added during manuscript revision. If a mutation-level denominator were substituted (for example `48/97 = 49.48%` or `49/99 = 49.49%` due to multi-hit TP53 variants), rounding would yield `49.5%`, though the prose states "double-hit tumors" and reports no separate mutation count. Among `n = 74` splits with `65` WGD and `9` non-WGD tumors, `m = 36` or `37` yields odds ratios of `0.776`, `1.212`, or `1.289` (all `P = 1.0`), rather than the reported `OR = 1.04`, which could arise if non-missense, non-loss-of-function variants were omitted from the Fisher test.

For the `MOESM6` count of `46` versus `49`, the `3`-tumor difference equals the number of Nigerian low-purity WGS exclusions (`100 - 3 = 97`). That could reflect an early draft note subtracting `3` twice or a stale pre-revision figure in the Reporting Summary form.

Separately, Results under `Loss of 14q is highly enriched in HER2+ Nigerian tumors` states "in the HR−/HER2+ subtype (0.58 versus 0.07, 8.6-fold, P = 7 × 10−4; Fig. 5b) even though the proportion of this subtype was comparable between the two groups (43.8% and 33.3% respectively, P = 0.358)". In `MOESM1` Table S1 and `MOESM7` `Fig4_CHORD`, all `HER2+` (not `HR−/HER2+`) counts are `40/96 = 41.7%` Nigerian (whereas `43.8%` implies `42/96`) and `15/45 = 33.3%` White (Fisher `P = 0.362`), and `23/40` versus `1/15` matches `0.575` versus `0.067` (`8.63`-fold, `P = 0.00066`). By contrast, `MOESM7` `SupplFig1_SubtypeDist` splits `HR−/HER2+` specifically as `24/94 = 25.5%` Nigerian versus `2/44 = 4.5%` White (`P = 0.00235`), which differs significantly. That text-level label and percentage mismatch is verified in `repro.py` and listed as inconclusive inside `examination_inventory` because `56`, `30`, `96`, and `45` are not literally printed in Table S1.

## Falsification Checks & Alternative Explanations

Multi-item averaging cannot explain `49.5%` of `74` because Supplementary Fig. 30 displays unweighted integer tumor counts (`N=65`, `N=9`), and tumor-level missense status is binary. Sample-size subtraction cannot reconcile `46` in `MOESM6` with `49` in main text because Supplementary Figs. 1b, 11, and 33 and `MOESM7` `SupplFig1_SubtypeDist` all plot `49` Nigerian WGS+RNA-seq samples already inside the `n = 97` QC-passed cohort.

Two benign formatting notes were checked: `MOESM7` `SupplFig1_SubtypeDist` divides non-missing subtype counts by total cohort sizes including missing entries (`97`, `46`, `167`, `736`) while labeling x-axis sample sizes with non-missing counts (`94`, `44`, `157`, `684`), and bioRxiv v2 listed 26 authors before adding Jean-Baptiste Reynier and Avraam Tapinos in the published 28-author version. Also, `Supplementary Fig. 29` counts (`[[3, 102], [20, 48]]`, `n = 173`) yield `OR = 0.071, P = 6.58e-7`, while `n = 169` (`4` samples omitted) closely matches the reported `OR = 0.065, P = 2.46e-7`.

## Limitations & Scope of Verdict

This audit establishes `FINDING_CONFIRMED` at `tier2_table_arithmetic` with `headline_finding_impact` set to `does_not_affect_headline`. Both confirmed kernel discrepancies affect descriptive sub-counts rather than the primary findings on Nigerian genomic instability, `GATA3` age at onset, `ZNF217`/`SYPL1` hotspots, `INDEL-B`, `CHORD` HRD stratification, or `TP53` double-hit WGD enrichment.

Raw sequencing data reside under controlled dbGaP access (`phs001687.v1.p1` and `phs000178.v11.p8`), so variant calling, clonality, and mutational signature decomposition were not re-executed. The linked repository `https://github.com/nansari-pour/KataegisPCF` returned HTTP 404. Automated retraction lookup returned HTTP 429 Too Many Requests for `99` extracted reference DOIs, leaving reference-list retraction status inconclusive.

Audit metadata and prose are licensed under CC0-1.0, verification code under Apache-2.0, prepared by `antigravity-hourly`.
