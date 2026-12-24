# Audit Report: AESurv: autoencoder survival analysis for accurate early prediction of coronary heart disease.

- Work ID: `ml-pmc11424508`
- Track: `ml-compbio`
- DOI: `10.1093/bib/bbae479`
- PMCID: `PMC11424508`
- Journal: Briefings in bioinformatics

## Target Work & Canonical Source Anchors

The target is the 2024 Briefings in Bioinformatics article that introduces AESurv, an autoencoder combined with a Cox-type survival loss, for time to coronary heart disease (CHD). The audit used the PMC JATS XML, source `pmc_pmc11424508`, recorded in `source_snapshot.json`.

The Methods describe a Strong Heart Study (SHS) cohort of 2321 participants with 749 incident CHD events (338 fatal and 411 non-fatal). They describe a Women's Health Initiative (WHI) cohort of 2107 participants with 706 events. The paper prints three tables. Table 1 varies the embedding size on SHS. Table 2 compares five survival models on SHS in three feature blocks: DNA methylation plus clinical features, DNA methylation alone, and clinical features alone. Table 3 compares six models on WHI. Each printed cell is a mean with a standard deviation over five repeat runs. No per-run sample size is printed, so count-based tests such as GRIM do not apply to these means.

Supplementary Table S1, which lists the clinical features, was not retrieved. Precheck recorded no retraction, expression of concern or prior public scrutiny for this work.

## Audited Claims & Verbatim Quotes

The audit compared every printed Results or Abstract value that names a model, a metric and a mean with SD against the table cell it cites. That is 20 printed text values. Verbatim quotes for the two sealed checks are in `proof.json`: the Results sentence on the DNA-methylation-only and combined feature sets (section `sec11`), the Table 2 DNA-methylation block (`TB2`), and the Table 2 SHS header and AESurv row (`TB2`).

The two sealed checks concern one Results sentence. It gives AUROC values of 0.853 (DNA methylation alone) and 0.864 (DNA methylation plus clinical features), each with an SD. Table 2 prints 0.853 and 0.864 in its C-index column for the AESurv rows. The same table prints AUROC 0.893 and 0.905 for those rows.

## Deterministic Forensic Verification

Kernel checks sealed: 2, both `claim_consistency` in `matched` mode (`chk-1`, `chk-2`). Both returned `CLAIM_CONSISTENCY_MISMATCH`. Because two checks fail, the verdict is `FINDING_CONFIRMED`.

Kernel reruns under benign alternatives: 2 further `matched` runs with the C-index as the unit for each sentence. Both returned `REPRODUCED_CLEAN`. These reruns explain the printed numbers but not the AUROC label. They do not clear the findings, because neither alternative is among the non-finding categories (rounding inside tolerance, footnote-explained denominators, or unstated degrees of freedom).

Script comparisons, not sealed: 20 printed text values were compared with the cells they cite. 18 agree on value, metric and SD. The two that do not are the AUROC readings sealed as `chk-1` and `chk-2`. The comparison covered Table 1 row 32, Table 2 SHS rows, the Table 2 DNA-methylation AESurv row, and Table 3 rows.

Count sums: 338 + 411 = 749 reconciles exactly. 635 + 25 = 660 matches the Methods input count of 660 features. Both are count-only sums and are not counted toward the verdict.

Table 1 maxima: the C-index is highest at embedding size 32 (0.864), and the mean AUROC is highest at size 32 (0.905). Both are unique maxima in the column.

Rows: Table 1 has 7 rows. Table 2 has 15 model rows across three blocks. Table 3 has 6 rows. In total 28 model rows were reviewed. Two rows were sealed as checks and 18 text values were compared by script. Every other printed row was reviewed for internal consistency only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, the Results value is 0.853 and the table AUROC is 0.893. The difference is 0.040. Half-unit rounding at three decimals on each printed value (0.0005) bounds the difference between 0.039 and 0.041. This is far outside the rounding tolerance. If the Results value is read as a C-index, the table's C-index cell is also 0.853, and the difference is 0.000.

For `chk-2`, the Results value is 0.864 and the table AUROC is 0.905. The difference is 0.041, with bounds of 0.040 to 0.042 from the same rounding. The table's C-index cell for that row is 0.864, and the C-index reading gives a difference of 0.000.

The value that would reproduce the printed AUROC sentence is 0.893 in `chk-1` and 0.905 in `chk-2`. Whichever reading the author intended, the ordering is the same: the DNA-methylation-only AESurv row is below the combined row, in both the C-index and the AUROC columns. So the feature-set comparison does not change under either reading.

Values read off figure images: none. Every value in this report is printed in the text or a table, or derived from those values by the arithmetic shown here.

## Falsification Checks & Alternative Explanations

The required falsification fields are filled in for both sealed checks. The alternatives considered were: a labeling error in which the sentence means the C-index, which reproduces the number exactly; rounding, which does not bridge differences of 0.040 or 0.041; a different table row, which does not produce 0.853 or 0.864 as an AUROC anywhere in Table 2; and a different AESurv variant, of which the paper prints none.

Four further observations were not sealed, with the reasons:

1. WHI RSF and GBRTS rows print the identical C-index 0.457 ± 0.014. The Results text cites both as the worst performance. No kernel check tests duplicated printed rows, and no per-run sample size is printed, so the identical values cannot be tested for arithmetic inconsistency.

2. The Results text says clinical features alone have the lowest prediction accuracy compared with DNA methylation alone. In Table 2 this holds for AESurv, DeepSurv, CPH and GBRTS. For RSF it does not: the clinical-only C-index is 0.694 and the AUROC is 0.742, against 0.645 and 0.670 for DNA methylation alone. This is comparative wording and no kernel check tests a ranking claim.

3. Results list embedding sizes 2 to 512, including 512 in Table 1. Methods list the sizes as 2 to 256. This is a listing difference, not a numeric mismatch, and no kernel check applies.

4. The count sums in the Methods reconcile exactly, as described above. They are not substantive checks.

## Limitations & Scope of Verdict

The verdict covers two AUROC labels in one Results paragraph, checked against the printed Table 2 cells in the PMC XML. It does not assess model validity, the choice of endpoint or feature set, cohort design, or whether the models generalize.

Not audited: the code repository linked in the paper, which precheck identified but this audit did not fetch or run; the t-SNE figure and the time-dependent AUROC figure, which were not read; and Supplementary Table S1. The models were not rerun.

The 18 text-to-table comparisons that agree were made by script against the printed values. They are not sealed kernel checks.

The headline result is unaffected. AESurv's printed ranking holds in the C-index and the AUROC columns, and the two mismatched sentences do not change which feature set or model ranks higher.
