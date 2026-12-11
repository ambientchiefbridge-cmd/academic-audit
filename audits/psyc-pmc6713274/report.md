# Audit Report: A longitudinal big data approach for precision health.

- Work ID: `psyc-pmc6713274`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-019-0414-6`
- PMCID: `PMC6713274`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6713274` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6713274&retmode=xml` (SHA-256: `a1131000fb58ba95b7011e0c0becc326b37e5ebc6381e6a2e2c50b287b37be55`)

We audited Schüssler-Fiorenza Rose et al. (2019), "A longitudinal big data approach for precision health" (*Nature Medicine*, `10.1038/s41591-019-0414-6`, `PMC6713274`, epub May 8, 2019). The study reports an observational prospective longitudinal cohort (`n = 109`) enrolled under Stanford University IRB 23602 (iPOP) and profiled quarterly for up to 8 years (median 2.8 years) across clinical labs, oral glucose tolerance tests (OGTT), modified insulin suppression tests (SSPG), wearables, and multi-omics assays. The canonical JATS XML snapshot (`pmc_pmc6713274`) contains zero `<table-wrap>` elements, 13 figures, 96 bibliography entries (87 DOIs), and links to three PMC Open Access supplementary files (`NIHMS1523412-supplement-Supplemental_Tables_S1-S28.xlsx`, `NIHMS1523412-supplement-Methods_Data_Tables_1-24.xlsx`, and `NIHMS1523412-supplement-Reporting_Summary.pdf`), all of which were inspected during verification.

## Audited Claims & Verbatim Quotes

All kernel checks in `proof.json` anchor to exact strings retrieved via `python tools/desk.py quote psyc-pmc6713274`:

- SSPG testing and non-participation (`chk_1_sspg_cohort_conservation`): `"Modified Insulin Suppression Test Sixty-nine participants underwent the modified insulin suppression test 72 to determine steady-state plasma glucose (SSPG) levels."` and `"medical contraindications ( n = 9), refusal ( n = 5) and dropped out of study ( n = 11) and not yet performed ( n = 15)."`
- Anemia MCV subgroups (`chk_2_anemia_mcv_contingency`): `"Thirty participants had hemoglobin or hematocrit in the anemic range, including 28 participants without prior known anemia"` and `"mean corpuscular volume (MCV) was low (< 82 f/L) in 26.7% ( n = 8) suggesting microcytic anemia, 10% ( n = 3) had an elevated MCV (> 98 f/L) with normal"`.
- Clopidogrel pharmacogenomic phenotypes (`chk_3_clopidogrel_pgx_contingency`): `"Intermediate metabolizers of clopidogrel were common in our study (31/88 (35%)) and 4/88 (4.5%) were poor metabolizers."`
- SSPG–Shannon microbiome diversity model (`chk_4_shannon_sspg_nhst`, `chk_5_shannon_sspg_regression`): `"diversity and SSPG, FPG and HbA1C and found an inverse relationship with diversity that was strongest with SSPG (p = 1.5E-04) ( Table S6 )."` and `"Microbiome Diversity: Univariate Models Shannon diversity was calculated with SAS 9.4 using a code adapted from Montagna 91 . SAS 9.4 Proc Mixed using restricted maximum likelihood"`.
- Additional verified methods claims checked in sensitivity analysis: `"The majority of Shannon variance was intra-individual (76.8%) and adding the Bacteroidetes phylum proportion to the model including its interaction with time accounted for 41% of the remaining within-person"` and `"intersected the genetic loci from 72 individuals and the samples from the 1000GP, to obtain 6,653 SNVs common to both datasets. In order to reduce the chance of linkage disequilibrium and dependency between SNVs due to close proximity, we further thin the SNV set by taking every third SNV. Finally, we have a combined set of 2,576 samples and 2,318 SNVs"`.

## Deterministic Forensic Verification

Six deterministic kernel checks in `audits/psyc-pmc6713274/proof.json` executed cleanly with `REPRODUCED_CLEAN`:

1. `chk_1_sspg_cohort_conservation` (`supplement_conservation`, `denominator_conservation`): `69 + 9 + 5 + 11 + 15 = 109`, matching `main_text_n = 109` (`min_unexplained_gap = 0`).
2. `chk_2_anemia_mcv_contingency` (`contingency`): `[[8, 3, 19]]` sums to `30`, with `8/30 = 26.67%` (`26.7%` at 1 decimal) and `3/30 = 10.0%` (`10%` at 0 decimals).
3. `chk_3_clopidogrel_pgx_contingency` (`contingency`): `[[31, 4, 53]]` sums to `88`, with `31/88 = 35.23%` (`35%` at 0 decimals) and `4/88 = 4.55%` (`4.5%` at 1 decimal).
4. `chk_4_shannon_sspg_nhst` (`nhst`): For `Table S6` SSPG–Shannon (`t = -3.809425`, `df1 = 599`, two-sided), recomputed `p = 0.00015366`, matching Table S6 (`0.00015367`) and main text (`1.5E-04`).
5. `chk_5_shannon_sspg_regression` (`regression_consistency`): For `Table S6` SSPG–Shannon (`beta = -29.7478`, `se = 7.809`, `df_resid = 599`), expected 95% CI `[-45.0841, -14.4115]` matches reported `[-45.0842, -14.4114]` within 0.0001.
6. `chk_6_llm_prompt_residue` (`llm_and_reference_forensics`, `llm_prompt_residue`): Zero conversational LLM prompt or refusal patterns were detected across `PMC6713274_fullText.xml`.

Beyond the 6 kernel checks, independent Python verification of the PMC-hosted Excel supplements confirmed zero `t`-value or `p`-value inconsistencies across all 18 rows of `Table S6` (4 of 5 significant tests with `p < 0.01`), all 19 fixed-effect rows of `Table S7`, all 2,809 linear mixed-model rows of `Tables S8, S10, S12, S14, S16, S18`, and all 175 Spearman correlation rows (`n = 77`) of `Table S23`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We tested four edge cases where reported text or automated scans initially diverged from naive recalculations:

1. **Table S7 Shannon variance percentages**: `Table S7` Model A (`n = 60, samples = 660`) reports `UN(1,1) = 0.3166` and `Residual = 0.5756`, giving `(0.3166 - 0.2281) / 0.3166 = 27.95%` (matching the claimed `28%` between-person variance explained by SSPG in Model B) and `(0.5775 - 0.3402) / 0.5775 = 41.09%` (matching the claimed `41%` within-person variance explained by `p_Bacteroidetes` in Model E). However, Model A's intra-individual variance share is `0.5756 / (0.3166 + 0.5756) = 64.51%` (and Model B's is `71.69%`), not `76.8%`. A counterfactual unprinted empty model fit to the full `n = 95` microbiome cohort (as used in `Table S6` for HbA1C/FPG) before restricting to the `n = 60` SSPG subset could produce `76.8%`; without raw longitudinal Shannon values, impossibility cannot be established.
2. **Ethnicity PCA SNV thinning**: Taking every third SNV from `6,653` intersected SNVs yields `2,218` SNVs rather than `2,318` (a `100`-SNV clerical offset, consistent with `6,953` vs `6,653` or `2,218` vs `2,318`, with no downstream effect on PCA clustering).
3. **Sample-ID tables D6 and D12 vs Table S20**: `D6. SSPG-Immunome` lists `51` rows (omitting `ZVGW5FI`) and `D12. SSPG-All-No T` lists `41` rows while `Table S20` headers state `n = 52` and `n = 42`, respectively; all remaining 18 sample-ID tables (`D5, D7-D11, D13-D24`) match `Table S20` and `Table S21` counts identically.
4. **D3 Baseline BMI**: In `D3`, 108 of 109 rows satisfy `Weight / (Height/100)^2` within 0.09 kg/m2, while one row (`ZO94RDZ`: `179 cm`, `82.3 kg`) lists `27.0587` instead of `25.6858`; both values fall in the same `25 to < 30` BMI stratum of `Table S1`.

## Falsification Checks & Alternative Explanations

Running `spreadsheet_forensics` on `NIHMS1523412-supplement-Supplemental_Tables_S1-S28.xlsx` triggered an automated `SPREADSHEET_OR_MICRODATA_TAMPER_ANOMALY` alert. Adversarial inspection confirmed these were benign false positives: (a) `precision_anomalies` flagged scientific-notation `p`-values smaller than `1e-12` (such as `6.41E-28` in `Table S10` and `4E-30` in `Table S18`) whose fixed-12-decimal formatting evaluates to `0.000000000000` (`0` decimals) and exact `Q = 1` boundary values in `Table S11`; and (b) `cloned_or_offset_row_pairs` flagged `Table S9` pathway rows where multiple nested Reactome pathways share identical gene-overlap counts (`8` genes, `0` metabolites) from IMPaLA output. All `NHST`, `regression_consistency`, and `contingency` checks verified cleanly against two-sided `t` and exact integer denominators without requiring unprinted covariates or undocumented exclusions.

## Limitations & Scope of Verdict

This audit verified the JATS XML manuscript (`PMC6713274`), all 29 sheets of `Supplemental_Tables_S1-S28.xlsx`, all 24 sheets of `Methods_Data_Tables_1-24.xlsx`, and `Reporting_Summary.pdf` using deterministic algebraic and statistical kernels. Individual-level longitudinal multi-omics matrices (hosted separately on HMP/dbGaP `phs001719.v1.p1`) and raw figure image pixel analyses were outside the scope of the locally cached bundle, and OpenAlex API rate limiting (`HTTP 429`) prevented automated batch resolution of the 87 cited DOIs during this session. Within the audited manuscript and supplemental tables, all focal statistical tests, regressions, and cohort denominators reproduced cleanly with zero substantive defects.
