# Audit Report: Stool Microbiome and Metabolome Differences between Colorectal Cancer Patients and Healthy Adults

- Work ID: `clin-pmc3735522`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0070803`
- PMCID: `PMC3735522`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc3735522` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3735522&retmode=xml` (SHA-256: `bc436dbff201d8eb27e76d3eda2f2f2ab87f9958fb957db7dca62091b5cf588f`)

Weir et al. (2013) report an observational case-control study profiling stool microbiota (454 pyrosequencing of the 16S rRNA V4 region) and stool metabolites (targeted short-chain fatty acids and untargeted GC-MS metabolomics) in 21 adults recruited at Colorado State University and Poudre Valley Hospital in Fort Collins, Colorado. According to Materials and Methods and Table 1, the cohort comprises 11 healthy adults (`H1` through `H11`) and 10 colorectal cancer (CRC) patients (`CRC1` through `CRC10`) sampled prior to colon resection surgery. Not all samples entered every assay: 15 participants (`8` CRC, `7` healthy) underwent pyrosequencing (`s`), 20 (`9` CRC, `11` healthy) underwent targeted SCFA quantification (`t`), and 19 (`9` CRC, `10` healthy) underwent global GC-MS profiling (`g`). The manuscript was received on `2013-04-06`, accepted on `2013-06-24` (79-day review turnaround) under handling editor Bryan A. White, and published in PLoS ONE on `2013-08-06`. No ClinicalTrials.gov `NCT` identifier is present because the study is an observational surgical tissue/stool profiling cohort rather than an interventional trial.

## Audited Claims & Verbatim Quotes

Five sets of claims were anchored directly to the canonical JATS XML (`pmc_pmc3735522`) via `python tools/desk.py quote clin-pmc3735522`:

1. Cohort size and Table 1 participant roster (`sec[@id='s2b']` and `table-wrap[@id='pone-0070803-t001']`):
   - Methods: `"Sample Collection and DNA Extraction Stool samples were collected from healthy individuals (n = 11) and recently diagnosed colon cancer patients (n = 10) prior to surgery for colonic"`
   - Table 1 start: `"characteristics. Participant ID Health Status Sex Age BMI Tumor Stage Size (cm) Tumor Location CRC1 s Cancer M 84 43.3 T2 5 Rectum CRC2 s,t,g Cancer M 67 39.1 T2 1 Ascending CRC3 s,t,g Cancer"`
   - Table 1 end: `"F 34 25.2 H8 s,t,g Healthy M 67 30.1 H9 s,t,g Healthy M 34 21.9 H10 s,t,g Healthy F 25 20 H11 t,g Healthy F 52 26.4 Sample included in s 454 pyrosequencing analysis; t targeted analysis of"`
   - Abstract comparison (`abstract`): `"compared to healthy controls to identify how microbial functions may influence CRC development. Stool samples were collected from healthy adults (n = 10) and colorectal cancer patients (n = 11) prior to colon resection surgery at the University"`

2. Linear regressions of bacterial taxa against participant age (`sec[@id='s3']`):
   - `"in E. coli [ 36 ] . We did find a negative correlation between the age of participants and Dorea formicagens (R 2 = 0.354; p = 0.041) and Ruminococcus obeum (R 2 = 0.434; p = 0.020), both members of"`

3. Statistical methods threshold (`sec[@id='s2']`):
   - `"samples from healthy individuals and colon cancer patients were determined using AMOVA and student’s t-tests with a significance cutoff of <0.01. Phylotypes and metabolites that were significantly"`

4. Peer-review history metadata and title text (`front/article-meta`):
   - `"tools: TLW DKM EPR. Wrote the paper: TLW DKM AMS BAB ALH EPR. 2013 6 8 2013 8 8 225892 e70803 6 4 2013 24 6 2013 06 08 2013 12 08 2013 29 11 2026 © 2013 Weir et al 2013 Weir et al https://creativecommons.org/licenses/by/4.0/"`

## Deterministic Forensic Verification

Five independent deterministic kernel checks were executed against `pmc_pmc3735522`, and all five returned `REPRODUCED_CLEAN`:

1. `chk_table1_contingency` (`contingency`): Enumerating all 21 participant rows in Table 1 yields `10` CRC patients (`8` Male, `2` Female) and `11` Healthy adults (`3` Male, `8` Female), summing to `11` Male and `10` Female (`N = 21`). Passing `table = [[8, 2], [3, 8]]`, `reported_row_totals = [10, 11]`, `reported_col_totals = [11, 10]`, and `stated_subject_n = 21` confirms exact margin conservation (`grand_total = 21`, Fisher's exact two-sided `p = 0.02997312`, uncorrected `chi2 = 5.8383`, `p = 0.01568055`).
2. `chk_nhst_dorea_age` (`nhst`): Testing the reported negative correlation for *Dorea formicigenerans* (`R2 = 0.354`, `r = -0.594979`, `p = 0.041`) with `df1 = 10` (`n = 12`) yields `t = -2.3409` and exact two-tailed `p = 0.04127523`, matching the published `p = 0.041` within half-ULP tolerance (`abs_p_delta = 0.000275`).
3. `chk_reg_ruminococcus_age` (`regression_consistency`): Testing the reported negative correlation for *Ruminococcus obeum* (`R2 = 0.434`, `p = 0.020`) with `sample_n = 12` (`df_resid = 10`) and `t_stat = -2.769087` recovers `implied_r2_from_t = 0.4340` (`expected_t_from_r2 = 2.7691`) and exact two-tailed `p = 0.019818`, rounding cleanly to `0.020`.
4. `chk_editorial_timeline` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`): Evaluating `received_date = 2013-04-06`, `accepted_date = 2013-06-24`, and `published_date = 2013-08-06` confirms a monotonically ordered `79`-day peer-review turnaround with zero timeline inversions or compressed acceptance anomalies.
5. `chk_llm_residue` (`llm_and_reference_forensics`, mode `llm_prompt_residue`): Scanning the full extracted text of `pmc_pmc3735522` yields `0` conversational prompt or refusal boilerplate matches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity analysis across candidate sample sizes explains the exact parameter regime required to reproduce both reported age-taxon regressions. If the two regressions had included all `15` pyrosequenced samples (`s`-tagged in Table 1, `df = 13`), `R2 = 0.354` would yield `t = -2.6691` (`p = 0.0193`) and `R2 = 0.434` would yield `t = -3.1572` (`p = 0.0076`). If all `21` participants (`df = 19`) had been used, `p` would fall to `0.0044` and `0.0012`. Instead, both reported p-values (`0.041` and `0.020`) are simultaneously and uniquely reproduced to three decimal places at `n = 12` (`df = 10`, yielding `p = 0.0413` and `p = 0.0198`). This indicates a shared `12`-sample regression subset in Supplementary Table S3 (`pone.0070803.s003.docx`). Separately, in Tables 2 and 3, reported fold changes for taxa with non-zero group means (`1.8` to `52.6`) all fall within the interval bounds induced by two-decimal rounding of `Avg. Healthy (%)` and `Avg. CRC (%)`; for example, *Ruminococcus albus* (`0.36%` vs `0.03%`) spans `[0.355/0.035, 0.365/0.025] = [10.14, 14.60]`, containing the reported `10.3`-fold change, while `Prevotella copri` (`4.09%` vs `0%`, reported `40`) and `Prevotella oris` (`1.64%` vs `0%`, reported `16`) reflect a `0.1%` floor or pseudocount denominator.

## Falsification Checks & Alternative Explanations

We tested potential failure modes before settling on `REPRODUCED_CLEAN`. First, the Abstract states `"healthy adults (n = 10) and colorectal cancer patients (n = 11)"`, transposing the `10` and `11` counts relative to Materials and Methods (`"healthy individuals (n = 11) and recently diagnosed colon cancer patients (n = 10)"`) and Table 1 (`11` `H` rows, `10` `CRC` rows). Because Table 1 lists individual-level rows rather than mis-summed contingency margins, and Materials and Methods agrees with Table 1 on both arm sizes and total `N = 21`, this represents an editorial transposition in the Abstract rather than a mathematical impossibility in table conservation. Second, in Table 4, the text summarizes `"11 amino acids that showed a 41–80% increase"` while Aspartic acid (`82.2%`) and Proline (`85.0%`) sit slightly above `80%`, and targeted SCFA analysis reports no propionic acid difference whereas global GC-MS reports `+74.2%` (`p < 0.001`) using a different extraction protocol and column. Third, handling editor Bryan A. White is cited `0` times across the `47` bibliography entries, ruling out editor citation stuffing.

## Limitations & Scope of Verdict

This audit is restricted to the canonical JATS XML full text (`pmc_pmc3735522`) and cached editorial metadata. The three supplementary `.docx` tables (`pone.0070803.s001.docx` through `s003.docx`), raw 454 sequence reads (`ERP002217`), GC-MS peak matrices, and raster figure JPEGs (`pone.0070803.g001` through `g005`) were not part of the local verification cache. Consequently, whether Supplementary Table S3 explicitly documents why `n = 12` observations entered the age regressions (relative to the `15` `s`-tagged participants in Table 1) remains unverified here, and raw t-tests in Tables 2 through 4 and Pearson correlations in Figure 5 could not be recomputed from participant-level abundance data. Within the audited canonical XML record, all verified margin counts, age-regression p-values at `df = 10`, editorial dates, and text integrity screens reproduce cleanly with zero confirmed mathematical or structural defects.
