# Audit Report: Exploring the phenotypic consequences of tissue specific gene expression variation inferred from GWAS summary statistics.

- Work ID: `appl-pmc5940825`
- Track: `applied-econ`
- DOI: `10.1038/s41467-018-03621-1`
- PMCID: `PMC5940825`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

- `pmc_pmc5940825` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5940825&retmode=xml` (SHA-256: `7a70a4e3d534b34a9bba8f1bd0ca2ab5a02416912ab589182e6268b1994aaa04`)

Barbeira et al. (2018) derive Summary-PrediXcan (S-PrediXcan), a summary-statistics extension of PrediXcan, and apply the MetaXcan framework using elastic-net prediction models trained across 44 GTEx V6p tissues and DGN whole blood to over 100 GWAS/GWAMA phenotypes from 40 consortia, with colocalization filtering via COLOC and comparisons against S-TWAS and SMR. For independent replication, the authors impute and analyze 61,444 European-ancestry samples (7,120,064 variants) from the GERA cohort (`phs000674.v2.p2`) across four phenotypes: coronary artery disease (`Any cardiac event`), LDL cholesterol (`Dyslipidemia`), triglycerides (`Dyslipidemia`), and schizophrenia (`Any psychiatric event`). According to JATS publication metadata, the manuscript was received on 2017-06-22, accepted on 2017-12-27 (188-day turnaround), and published on 2018-05-08.

## Audited Claims & Verbatim Quotes

Two primary empirical claims governing the GERA replication summary in Section `Replication in an independent cohort` (`.//sec[@id="Sec2"]`) and Table 1 (`.//table-wrap[@id="Tab1"]`) were audited alongside three control checks:

1. Results prose summary of GERA replication (`.//sec[@id="Sec2"]`):
   > "matching phenotype, 78.5% and 43.5% of LDL and triglyceride genes replicated, respectively. Among the 285 genes associated with schizophrenia in the discovery set, 51 (21%) replicated. The low replication rate for CAD and Schizophrenia"
2. Table 1 (`Replication of results in GERA`, `.//table-wrap[@id="Tab1"]`):
   > "cardiac event 56 6 0.4% 49.1% 10.7% 6 LDL cholesterol Dyslipidemia 282 219 5.8% 90.8% 78.5% 184 Triglycerides Dyslipidemia 233 100 5.8% 73.1% 43.5% 69 Schizophrenia Any psychiatric event 285 60 1.2% 47.6% 21.1% 51"
3. Table 1 footnote (`.//table-wrap[@id="Tab1"]`):
   > "replicated using a closely matched phenotype in an independent dataset from the GERA cohort 36 . The criteria consisted in significance threshold for replication at p < 0.05, concordant directions of effect, and meta analysis p -value less"
4. `SORT1` liver S-PrediXcan statistic (`.//sec[@id="Sec2"]`):
   > "component) with the most significant S-PrediXcan association in liver ( p -value ≈ 0, Z = -28.8), consistent with our prior knowledge of lipid metabolism. In this example, tissue specific"
5. GERA GWAS filtering cohort (`.//sec[@id="Sec14"]`):
   > "Following all filtering, our analysis included 61,444 European samples with 7,120,064 variants. MetaXcan was then applied to these GWAS results,"

## Deterministic Forensic Verification

- `chk_table1_scz_prose_mismatch` (`contingency`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Recomputing the percentage implied by the prose statement (`51 / 285`) gives `17.8947%` (integer-rounded `18%`, one-decimal `17.9%`), which disagrees with the reported `21%` by 3.11 percentage points. In Table 1, `# Signif genes in disc set` is `285`, `# Replicated genes` is `60` (`60 / 285 = 21.0526%`, printed as `21.1%`), and `# Replicated coloc or undeterm` is `51`.
- `chk_table1_lipid_pct_denominator` (`contingency`, verdict `CONTINGENCY_MARGIN_IMPOSSIBILITY`): Recomputing `% Replicated genes` from `# Replicated genes / # Signif genes in disc set` across all four rows of Table 1 reproduces coronary artery disease (`6 / 56 = 10.714%`, printed `10.7%`) and schizophrenia (`60 / 285 = 21.053%`, printed `21.1%`), but fails for LDL cholesterol (`219 / 282 = 77.660%` -> `77.7%`, printed `78.5%`, +0.84 percentage-point gap) and triglycerides (`100 / 233 = 42.918%` -> `42.9%`, printed `43.5%`, +0.58 percentage-point gap).
- `chk_sort1_zscore_clean` (`nhst`, verdict `REPRODUCED_CLEAN`): At `Z = -28.8`, the two-sided normal tail probability is `2 * Phi(-28.8) = 2.2e-182`, consistent with the reported `p-value ≈ 0` in prose and `7.4e-183` in Supplementary Table 3.
- `chk_llm_residue_clean` (`llm_and_reference_forensics`, mode `llm_prompt_residue`, verdict `REPRODUCED_CLEAN`): Full-text scan of the JATS XML confirmed zero conversational assistant boilerplate hits.
- `chk_review_timeline_clean` (`editorial_and_cartel_forensics`, mode `review_timeline_impossibility`, verdict `REPRODUCED_CLEAN`): Receipt (2017-06-22), acceptance (2017-12-27), and publication (2018-05-08) dates follow a consistent 188-day review chronology.

Additionally, supplemental checks outside the kernel bundle verified all 22 rows of Supplementary Table 1 for row-sum and percentage consistency, verified all 22,583 rows of Supplementary Data 3 (`MOESM6_ESM.csv`) and 109 rows of Supplementary Data 4 (`MOESM7_ESM.csv`) for exact Z-score-to-p-value agreement, reproduced the SMR null simulation mean of `0.930` (`lambda = 29`, `p < 5e-8`), and checked 15 bibliography DOIs against Crossref with zero title mismatches.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the schizophrenia prose claim (`chk_table1_scz_prose_mismatch`), integer rounding at denominator `285` permits counts from `59` (`20.70%`) to `61` (`21.40%`) to round to `21%`. The printed value `51` (`17.89%`) sits 8 to 9 genes below that feasible window (`15.0%` relative to `60`). Because Table 1's final column (`# Replicated coloc or undeterm`) equals `51`, the counterfactual mechanism is a column-transposition error in which the colocalization-filtered replicated count (`51`) was transcribed in place of the total replicated count (`60`) while retaining the total-replication percentage (`21%`).

For Table 1's lipid rows (`chk_table1_lipid_pct_denominator`), one-decimal rounding (`[78.45%, 78.55%)` for LDL cholesterol and `[43.45%, 43.55%)` for triglycerides) cannot be satisfied at the printed denominators `282` (`77.66%`) and `233` (`42.92%`) under either half-up or half-even rounding. Solving `219 / D` in `[0.7845, 0.7855)` yields a unique integer denominator `D = 279` (`219 / 279 = 78.4946%`), and solving `100 / D` in `[0.4345, 0.4355)` yields a unique integer denominator `D = 230` (`100 / 230 = 43.4783%`). Both rows imply an exact three-gene reduction (`282 - 3 = 279` and `233 - 3 = 230`) relative to the printed `# Signif genes in disc set` column.

## Falsification Checks & Alternative Explanations

We tested benign explanations for both discrepancies:

1. Rounding rule sensitivity: Neither half-up nor half-even rounding narrows the gaps (`3.11` pp for `51/285` vs `21%`; `0.84` pp for `219/282` vs `78.5%`; `0.58` pp for `100/233` vs `43.5%`).
2. Table footnotes and Methods missingness disclosures: Table 1's footnote defines the replication p-value criterion, `pi_1(all)`, `pi_1(sig)`, and `# replicated genes coloc or undeterm`, with no mention of missing genes or excluded rows in the `% Replicated genes` denominator. Moreover, Table 1's `# Signif genes in disc set` column (`56`, `282`, `233`, `285`) already reflects subsetting relative to the full discovery unique-gene counts in Supplementary Data 2 (`57`, `296`, `245`, `305`), indicating that any GERA availability filtering was expected to have already been applied to `# Signif genes in disc set`.
3. Colocalization subset explanation: For schizophrenia, `51` is the colocalized-or-undetermined replicated count (`# Replicated coloc or undeterm`), which rules out an unprinted subgroup denominator because the sentence explicitly states `285` discovery genes and `21%` (the rate for `60 / 285`).

## Limitations & Scope of Verdict

This audit is restricted to deterministic verification of published tables, main-text claims, JATS XML metadata, and publicly available supplementary datasets (`MOESM1_ESM.pdf`, `MOESM4_ESM.csv` through `MOESM7_ESM.csv`). Individual-level dbGaP genotypes and phenotypes for GTEx (`phs000424.v6.p1`) and GERA (`phs000674.v2.p2`) require controlled-access authorization and were not re-executed. Because the three-gene denominator offset in LDL cholesterol (`282` vs `279`) and triglycerides (`233` vs `230`) affects two rows sharing the GERA `Dyslipidemia` replication phenotype, access to the authors' GERA gene-level replication output table would be needed to determine whether three shared lipid genes failed replication QC after discovery counts were tabulated. The findings identify localized reporting and denominator-consistency discrepancies in Table 1 and its narrative summary without implying any flaw in the S-PrediXcan derivation, the MetaXcan software, or the broader gene-level association catalog.
