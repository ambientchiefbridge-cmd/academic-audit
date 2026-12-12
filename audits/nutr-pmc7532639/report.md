# Audit Report: Zhuang et al. (2020), Journal of Neuroinflammation (`nutr-pmc7532639`)

Verdict: `FINDING_CONFIRMED` (`DECISION_P_MISMATCH`, `MINOR_NHST_DRIFT`, `UNDECLARED_SUBSET_DEPENDENCE`)

## Target Work & Canonical Source Anchors

- Title: Associations between gut microbiota and Alzheimer's disease, major depressive disorder, and schizophrenia
- Authors: Zhenhuang Zhuang (ORCID `0000-0001-9150-3081`), Ruotong Yang (ORCID `0009-0005-3829-8943`), Wenxiu Wang (ORCID `0000-0001-6490-9553`), Lu Qi (ORCID `0000-0002-8041-7791`, corresponding), Tao Huang (ORCID `0000-0002-0328-1368`, corresponding)
- Affiliations: Peking University (ROR `02v51f717`), Tulane University (ROR `04vmvtb21`), Harvard University (ROR `03vek6s52`)
- Handling Editor: None disclosed in JATS XML (`editors: []`)
- Timeline: Received `2020-07-02`; Accepted `2020-09-23`; Published `2020-10-02` (turnaround `83` days)
- Identifiers: DOI `10.1186/s12974-020-01961-8`; PMCID `PMC7532639`; PMID `33008395`; OpenAlex `W3090879627`
- Canonical XML SHA-256 (`PMC7532639`): `b6ce35b33fd64703e8825c5a3244197756a35a0b0001cab5544880548dcb9323`
- Extracted Open Source Data (`data/`, converted from CC BY 4.0 Springer Nature Additional file 1 `12974_2020_1961_MOESM1_ESM.docx`): `table_s1_microbiota_snps.csv`, `table_s3_disease_snps.csv`, `table_s5_sensitivity_mr.csv`, `table_s6_loo.csv`, `table_s7_metabolite_mr.csv`, `table_s8_power.csv`, and `table_s9_reverse_mr.csv`

Weighted triage (`24.8` score; `stratum: stratified_random`) selected `nutr-pmc7532639` with cluster tag `cluster:team(3)`. Crossref metadata shows no post-publication correction or retraction (`update-to: None`, `updated-by: None`).

## Audited Claims & Verbatim Quotes

Six claims and cohort parameters in `PMC7532639` were audited against JATS XML paragraphs, `Table 1`, and Supplementary `Tables S1` to `S9`:

1. Schizophrenia reverse Mendelian randomization (MR) estimate on `unclassified Erysipelotrichaceae` (`Par36` Results and `Table S9` rows `33-36`):

> We further identified that SCZ was nominally related to 2 genera, including higher relative abundance of OTU10589 unclassified Enterobacteriaceae (0.457 ± 0.220; P = 0.037) and lower relative abundance of unclassified Erysipelotrichaceae (- 0.248 ± -0.019; P = 0.045) (Fig. 1 , Table S9 ).

2. Alzheimer's disease reverse MR sensitivity estimates on `Erysipelotrichaceae family`, `Erysipelotrichales order`, and `Erysipelotrichia class` (`Par36` Results and `Table S9` rows `1-12`):

> We found a suggestive association of AD with lower relative abundance of Erysipelotrichaceae family , Erysipelotrichales order , and Erysipelotrichia class (per 1-unit odds ratio: Beta±SE, - 0.274 ± 0.090; P = 0.003) and higher relative abundance of unclassified Porphyromonadaceae (0.351 ± 0.170; P = 0.040) (Fig. 1 , Table S9 ).

3. Statistical methods and multiple-testing thresholds (`Par31`):

> We combined MR estimates by using inverse variance weighting (IVW) as primary method. Weighted mode, weighted median, and MR-Egger methods were used as sensitivity analyses. ... Bonferroni correction was used to adjust for multiple comparisons, giving a cutoff of P = 7.6 × 10 -4 for the causal effect of gut microbiota on disorders and a cutoff of P = 1.7 × 10 -4 for reverse causation.

4. Schizophrenia GWAS cohort and neuropsychiatric SNP counts (`Par29` Methods vs `Table 1`, `Table S3`, and `Table S8`):

> Genetic associations for SCZ were obtained from a meta-analysis of Sweden and PGC including 13,833 SCZ cases and 18,310 controls [ 23 ]. Detailed information on diagnostic criteria for AD, MDD, and SCZ are provided in Table S4 . These GWASs identified 19 SNPs for AD, 44 SNPs for MDD, and 24 SNPs for SCZ ( P < 5 × 10 -8 ), respectively (Table S3 ).

5. Core microbiota trait counts and statistical power calculation (`Par27` and `Par35`):

> Accordingly, the GWAS further identified 54 genome-wide significant associations involving 40 loci and 22 bacterial traits (meta-analysis P < 5 × 10 -8 ).
>
> MR power calculation showed strong power to detect significant ( P < 7.6 × 10 -4 ) causal effect (OR = 1.2) for most of gut microbiota with the risk of AD, MDD, and SCZ, respectively (Table S8 ).

6. Valid forward and reverse MR controls (`Par33` `Blautia` -> AD and `Par36` MDD -> `unclassified Clostridiales`):

> We found suggestive evidence of a protective effect of the host-genetic-driven increase in Blautia on the risk of AD (per relative abundance: OR, 0.88; 95% CI, 0.79-0.99; P = 0.028)

> Additionally, MDD was associated with higher relative abundance of unclassified Clostridiales (0.577 ± 0.241; P = 0.017)

## Deterministic Forensic Verification

Running `repro.py` in the offline Python sandbox alongside deterministic NHST and regression verifiers isolates impossible standard errors, test-statistic vs P-value contradictions, cohort mismatches, and variance-aggregation discrepancies while confirming valid control analyses:

| Check ID | Target Claim | Published Value | Recomputed Result | Outcome |
| --- | --- | --- | --- | --- |
| `chk-scz-erysip-ivw-nhst` | `Par36` SCZ -> `unclassified Erysipelotrichaceae` (IVW) | `-0.248 ± -0.019; P = 0.045` | `SE = -0.019 < 0`; `|z| = 13.0526`, `P = 6.14e-39 < 1.7e-4` | `DECISION_P_MISMATCH` |
| `chk-scz-erysip-wmedian-nhst` | `Table S9` SCZ -> `unclassified Erysipelotrichaceae` (W. median) | `-0.261 ± -0.011; P = 0.128` | `SE = -0.011 < 0`; `|z| = 23.7273`, `P = 1.91e-124 < 0.05` | `DECISION_P_MISMATCH` |
| `chk-ad-erysip-wmedian-nhst` | `Table S9` AD -> `Erysipelotrichaceae` block (W. median) | `-0.223 ± 0.110; P = 0.076` | `|z| = 2.0273`, `P = 0.04263 < 0.05` | `DECISION_P_MISMATCH` |
| `chk-ad-erysip-wmode-drift` | `Table S9` AD -> `Erysipelotrichaceae` block (W. mode) | `-0.151 ± 0.236; P = 0.301` | `|t(10)| = 0.6398`, `P = 0.53667` (`delta = 0.2357`) | `MINOR_NHST_DRIFT` |
| `chk-scz-power-undeclared-cohort` | `Table S8` SCZ power for `Actinobacteria class` (`R^2 = 0.0209`) | `0.42` (Methods states `13,833/18,310`) | Methods N=`32,143` -> `0.1578`; Table 1 N=`59,318` -> `0.4144` | `UNDECLARED_SUBSET_DEPENDENCE` |
| `chk-otu10032-variance-aggregation` | `Table S8` `OTU10032` summed `Variance explained` | `0.1326` across `22` rows | `OTU10032` alone = `0.0768`; +Species OTU = `0.1326` | `UNDECLARED_SUBSET_DEPENDENCE` |
| `chk-ad-power-reexec-clean` | `Table S8` AD power (`Actinobacteria class`, `25,580/48,466`) | `0.56` | `0.5527` (`max_abs_diff = 0.0080` across 12 rows) | `REPRODUCED_CLEAN` |
| `chk-blautia-ad-or-ci-clean` | `Par33` `Blautia` -> AD log-OR and 95% CI symmetry | `0.88 (0.79-0.99)` | `expected_ci = [-0.2406, -0.0151]` vs `[-0.2357, -0.0101]` | `REPRODUCED_CLEAN` |
| `chk-mdd-clost-ivw-nhst-clean` | `Par36` MDD -> `unclassified Clostridiales` (IVW) | `0.577 ± 0.241; P = 0.017` | `z = 2.3942`, `P = 0.01666` (`diff = 0.00034`) | `REPRODUCED_CLEAN` |

![Forensic Reconstruction of Reverse-MR Sign/Test Failures and Cohort/Instrument Mismatches](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Quantitative inspection of the JATS XML, `Table 1`, and extracted `Tables S1` to `S9` CSVs reveals four distinct structural mechanisms behind the reported contradictions:

1. Strictly negative standard errors and 37-to-122-order P-value contradictions in `SCZ -> unclassified Erysipelotrichaceae`: In both `Par36` and `Table S9` rows `33-36` (`k = 14` SNPs), all four MR estimators print negative SEs: Weighted mode `-0.446 ± -0.035` (`P = 0.156`), Weighted median `-0.261 ± -0.011` (`P = 0.128`), MR-Egger `-0.734 ± -0.087` (`P = 0.206`), and IVW `-0.248 ± -0.019` (`P = 0.045`). Standard errors are non-negative square roots of sampling variances and cannot be negative. Even if only the minus signs on SE were typographical errors, the resulting ratios (`12.74`, `23.73`, `8.44`, and `13.05`) produce two-sided P-values of `1.01e-8` (`t(13)`), `1.91e-124` (`z`), `2.17e-6` (`t(12)`), and `6.14e-39` (`z`), respectively. Three sensitivity estimators (`0.156`, `0.128`, `0.206`) flip across `alpha = 0.05`, and IVW flips across the reverse-causation Bonferroni cutoff `1.7e-4` (`Par31`), shifting the implied `SE` needed for `P = 0.045` (`0.1237`) by `6.5`-fold relative to `0.019`.
2. Method-specific P-value inconsistencies and 3-fold taxonomic block duplication in `AD -> Erysipelotrichaceae`: Rows `1-12` of `Table S9` repeat identical numbers verbatim under `Erysipelotrichaceae_FAMILY`, `Erysipelotrichales_ORDER`, and `Erysipelotrichia_CLASS` (`k = 11` SNPs; mirrored forward in `Table S1` where all three ranks share the same `2` SNPs `rs11877825` and `rs17421787`). Within that block, Weighted median (`Beta = -0.223`, `SE = 0.110`) yields normal `z = -2.0273` (`P = 0.04263 < 0.05`, matching the normal distribution used across all other Weighted median rows in `Table S9`, such as `r14` `P = 0.036` vs `z P = 0.0362`) rather than reported `P = 0.076`. Meanwhile Weighted mode (`-0.151`, `0.236`) yields `t(10) P = 0.5367` (`z P = 0.5223`) vs reported `0.301`, and MR-Egger (`0.191`, `0.193`) yields `t(9) P = 0.3482` (`z P = 0.3224`) vs reported `0.525`. Every other row in `Table S9` (`20/20` rows `13-32`) matches its standard MR distribution within `<= 0.002`.
3. Undisclosed cohort expansion between `Methods` and `Table 1` driving `Table S8` SCZ power: `Par29` specifies `13,833 SCZ cases and 18,310 controls` (`N = 32,143`, matching `Sweden 5,001 + PGC 8,832` in `Table S4(c)`), whereas `Table 1` states `21,246 cases and 38,072 controls` (`N = 59,318`, including `7,413` replication cases). Re-executing the Brion et al. (2013) `mRnd` binary power calculation (`OR = 1.2`, `alpha = 7.6e-4`) yields `0.1578` for `Actinobacteria class` (`R^2 = 0.0209`) under `N = 32,143` (`max_abs_diff = 0.3865` across the `13` non-saturated SCZ rows), compared with `0.4144` under `Table 1`'s `N = 59,318` (`max_abs_diff = 0.0091` across all `13` rows, matching published `0.42`).
4. Cross-table SNP set and trait count mismatches (`Tables S1`, `S3`, `S5`, `S6`, and `S8`): `Par29` states `Table S3` contains `19` AD SNPs and `44` MDD SNPs (`24` SCZ SNPs), whereas `table_s3_disease_snps.csv` actually holds `20` AD rows, `40` MDD rows, and `24` SCZ rows (`Table S4(a)` sums AD sub-cohorts to `17,008` Stage 1 cases rather than `25,580`). In gut microbiota tables, `Table S1` defines `23` trait names across `51` SNP rows (with `Bacilli rs2071199` missing allele `A1`), yet `Table S8` reduces the count to `22` rows matching Bonferroni `0.05 / (22 * 3) = 7.6e-4` by summing `OTU10032 unclassifed Enterobacteriaceae` (`0.0768`, `4` SNPs) with `OTU10032 Species-level OTU` (`0.0558`, `3` SNPs) into `0.1326`. Simultaneously, `Table S5` and `Table S6` run `OTU10032` with `5` SNPs by borrowing `rs938295` from `Unclassifed Enterobacteriaceae`, and run `Marinilabiliaceae` (`3` SNPs in `Table S1`) with `4` SNPs in MDD and SCZ via unlisted SNP `rs9996716`, while `4` nested taxon sets (`Actinobacteria`, `Enterobacteriaceae/ales`, `Erysipelotrichaceae/ales/ia`, `Marinilabiliaceae`) remain verbatim duplicates inside `Table S8` and inflate the `14` reported trait hits (`Fig. 1`).

## Falsification Checks & Alternative Explanations

Four alternative explanations were tested against the source files:

1. Student-t versus normal reference distributions in `Table S9`: Evaluating `Weighted mode` (`r1, r5, r9`) under `t(k - 1)`, `t(k - 2)`, or normal `z` produces `P = 0.5367`, `0.5382`, and `0.5223`, all far from reported `0.301`; likewise `MR-Egger` (`r3, r7, r11`) gives `0.3482` (`t(9)`), `0.3457` (`t(10)`), and `0.3224` (`z`) vs `0.525`, ruling out df choice. For `SCZ -> unclassified Erysipelotrichaceae`, negative SEs (`-0.019`, `-0.035`, `-0.011`, `-0.087`) remain impossible under any distribution, and `|Beta / SE|` gives `P <= 2.17e-6` across all four rows under both normal and Student-t tests.
2. Pure sign typo on `-0.019`: Even replacing `SE = -0.019` with `+0.019` leaves a `37`-order-of-magnitude P-value conflict (`6.14e-39` vs `0.045`), showing the SE column values in `r33-36` cannot be signed versions of the true SEs underlying the reported Betas and P-values.
3. Table parsing artifacts or rounding in `Table S5` and `Table S7`: Every `OR (95% CI)` and `P` value across all `57` rows of `Table S5` and all `24` rows of `Table S7` was re-checked under `2`-decimal rounding bounds (`df = k - 2` for MR-Egger, `t(k - 1)` for Weighted mode, normal `z` for IVW and Weighted median); zero rows in `Table S5` or `Table S7` showed unexplainable NHST drift.
4. Power-formula conventions in `Table S8`: Using `Table 1` case-control totals under Brion et al. (2013) `mRnd` reproduces all `12` intermediate AD powers within `<= 0.0080` and all `13` intermediate SCZ powers within `<= 0.0091`, proving the `0.42` vs `0.1578` SCZ discrepancy comes directly from `13,833 / 18,310` (`Methods`) vs `21,246 / 38,072` (`Table 1`).

## Limitations & Scope of Verdict

This audit relies exclusively on the open-access JATS XML (`PMC7532639`) and publisher-hosted CC BY 4.0 Word supplement (`12974_2020_1961_MOESM1_ESM.docx`). Unabridged GWAS summary-statistics files for PopGen/FoCus (`n = 1812`), Framingham Heart Study metabolites (`n = 2076`), IGAP, PGC29, and Sweden/PGC, as well as the authors' R scripts for `TwoSampleMR`, were not deposited alongside the paper. Accordingly, all findings document exact internal inconsistencies, mathematically impossible table values, and undocumented cohort/trait discrepancies inside the published record; no claim is made regarding author intent.

## License & AI-Assistance Disclosure

All structured verification records, JSON artifacts, CSV extracts, Markdown reports, and SVG diagrams in this bundle are dedicated under `CC0-1.0`, except `repro.py`, which is licensed under `Apache-2.0`. CSV files in `data/` extract tables published under CC BY 4.0 in `PMC7532639` (`12974_2020_1961_MOESM1_ESM.docx`). Data extraction, sandboxed re-execution, and drafting were assisted by `antigravity-hourly`, with every quoted anchor, SHA-256 hash, and numerical test verified deterministically.
