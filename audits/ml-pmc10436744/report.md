# Audit Report: Machine learning-driven exploration of drug therapies for triple-negative breast cancer treatment

- Work ID: `ml-pmc10436744`
- Track: machine learning and pharmacogenomics
- PMCID: `PMC10436744`
- Journal: Frontiers in Molecular Biosciences (2023)

## Target Work & Canonical Source Anchors

- `pmc_pmc10436744` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10436744&retmode=xml` (SHA-256: `960e3aad0679b5bc288775072ab17e7a4c2ec9ef05b1e7a0d0a907d03d86dc09`)

The canonical source is the PMC JATS XML above. The article trains drug-sensitivity models on GDSC cell-line data and tests them on CCLE, reports similarity searches for three drugs, lists biomarkers (Table 4), and lists radiation-response signatures from the Cleveland database (Tables 5 to 7). Tables 5 and 7 print, for each gene, an estimate, a standard error, a sample size of 517, a t statistic, an F statistic, a p-value, a residual df of 493 and a false discovery rate. The recomputations in this report use only those printed values. Supplementary files and figure images were not retrieved, so no value read from a figure is used. Table 1 prints 540 Cleveland cell lines, while Tables 5 and 7 use n = 517; the text does not state an exclusion that accounts for the difference.

## Audited Claims & Verbatim Quotes

The audited claims are the regression rows of Table 5 (SRARP and YIPF5) and Table 7 (ADAT2, KDM1A, RRP1B, POLR3G, TAF5 and ILF3). Each row is a gene-level regression of radiation response on the gene signal. The methods state the test used for the coefficients: "compute the validity and evaluate the significance of the gene-drug interaction, β i β i (two-sided t -test) is used. The false discovery rate (FDR) technique is then used to fix p -values for multiple".

The Table 5 row for SRARP reads, verbatim: "SRARP 0.2589937 0.0510493 517 5.073401 25.73940 6.0e-07 493 0.0001125". The Table 7 row for ADAT2 reads, verbatim: "ADAT2 -0.2668198 0.0473300 517 -5.637440 31.78073 0 493 2.23e-05".

## Deterministic Forensic Verification

Eight regression_consistency checks were sealed, one for each row of Tables 5 and 7. Each row passes: beta divided by the printed standard error equals the printed t statistic to within 0.000007 (derived), and the printed F statistic equals t squared to the printed precision (derived). Checks used the printed beta, standard error, t statistic, df of 493 and n of 517.

Rows run: 8. Rows sealed as REPRODUCED_CLEAN: 8. Rows sealed as findings: 0.

The p-values were compared by hand. From the printed t statistics at df 493, the two-sided p is 5.54e-07 for SRARP (printed 6.0e-07) and 1.59e-07 for YIPF5 (printed 2.0e-07), both derived. At seven decimal places these are 0.0000006 and 0.0000002, which are the printed values; the ".0" in the printed notation is a format digit and not a second significant figure. Table 7 supports this reading: its six recomputed p-values run from 1.9e-11 to 2.9e-08 (derived), all of which are 0 at seven decimals, and the table prints 0 for each. The false discovery rate in Table 5, 0.0000497, is also printed to seven decimals. The p-values therefore agree with the t statistics, and they are not sealed as separate checks because the notation does not show the rounding.

Not sealed, with reasons: (a) The text gives two sets of sensitivity, specificity and AUC for the random forest, support vector and neural network models on Tanespimycin, Selumetinib and Lapatinib. The first set differs from Table 3 (for example, sensitivity 0.79 against 0.84 for the random forest on Tanespimycin). The second set is introduced as cross-validation means, and all nine model-drug rows of it equal the Table 3 means. The first set is a different quantity, so there is no mismatch, although the text cites Table 3 for it. (b) The accuracies of 76 to 87 percent quoted for the five methods on each drug come from Figures 4 to 7 and supplementary figures, which were not used. (c) Table 4 labels its rows as estimates and p-values, prints no standard error, n or df, and its labels do not match its values, so no kernel check applies. (d) Table 6 prints the same p-value, 0.009950249, for all six drugs; the test and any permutation count are not stated, so the value cannot be recomputed. It equals 2/201 (derived), which would fit a permutation test with 200 permutations. (e) The false discovery rate columns in Tables 5 and 7 depend on a number of tests that is not stated. (f) The Cleveland sample of 540 in Table 1 differs from the n of 517 in Tables 5 and 7, and no exclusion is printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used for each regression row: the printed beta and standard error give a ratio that must equal the printed t statistic, and the printed t statistic and df determine the two-sided p-value. For the two Table 5 rows, the recomputed p-values at df 493 are 5.54e-07 and 1.59e-07 (derived), which round to the printed values at seven decimals.

Rounding bounds: the printed beta and standard error carry 7 decimal places, so the ratio beta divided by SE can differ from the printed t by no more than about 0.00001 (derived). All eight rows are inside that bound. A change of 1 in the third decimal of any printed estimate would take the ratio outside it. No value in this section was read from a figure image.

## Falsification Checks & Alternative Explanations

For the Table 5 p-values, a mismatch was considered first, reading 6.0e-07 and 2.0e-07 as two-significant-figure values. Under that reading the recomputed 5.5e-07 and 1.6e-07 would not match. A one-sided test (2.77e-07 and 7.97e-08) and a normal approximation (3.91e-07 and 1.05e-07) do not match either (all derived). Rounding to seven decimals matches both Table 5 values and all six zeros in Table 7, so it is the reading that fits the whole column. The methods also say that a false discovery rate adjustment is applied, but the tables print that in a separate column.

The eight regression rows do not depend on the p-value column, so they are not affected by how the p-values were rounded. The methods text states a two-sided test for these coefficients, and the regression checks use that tail.

## Limitations & Scope of Verdict

The verdict covers the eight regression rows of Tables 5 and 7 and the methods sentence on the two-sided t-test. It does not cover the model-accuracy claims, which appear in the text, Figures 4 to 9 and Table 3 (listed above, not sealed), or the supplementary material, which was not retrieved. The Table 4 and Table 6 values are listed above as not testable. The verdict does not assess the cell-line data, the choice of models or the biomarker interpretation. The unsealed items are recorded as differences between printed values and are not conclusions about the authors' reasoning or about the quality of the work.
