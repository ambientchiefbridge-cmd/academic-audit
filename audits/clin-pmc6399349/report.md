# Audit Report: ACVR1 R206H cooperates with H3.1K27M in promoting diffuse intrinsic pontine glioma pathogenesis

- Work ID: `clin-pmc6399349`
- Track: `clinical-trials`
- PMCID: `PMC6399349`
- Journal: as listed in the JATS record

## Target Work & Canonical Source Anchors

- `pmc_pmc6399349` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6399349&retmode=xml` (SHA-256: `18cb7ab42e817fddb77784c70ab8376c95a15751d099665b02a636cad12859c6`)

The study is a mouse and avian-virus glioma study. ACVR1 R206H, H3.1K27M and related viruses were injected into neonatal mice with PDGFA and Cre, and tumor incidence and survival were compared across virus groups. The JATS record prints four tables. Table 1 and Table 3 are log-rank survival p-values, Table 2 is tumor incidence with the counts (total tumors over total injected) and Fisher exact p-values, and Table 4 is Fisher exact p-values for tumor grade. Only the JATS full text was used. No figure image was read, so every value in this report is printed in the JATS text or derived from those printed values. The registry identifier cited in the record was not compared with a registry entry.

## Audited Claims & Verbatim Quotes

The abstract states that "in combination with PDGFA signaling, ACVR1 R206H and H3.1K27M significantly decrease survival and increase tumor incidence." The tumor-incidence part of that sentence is the claim recomputed here. The survival part rests on log-rank p-values that cannot be recomputed from the printed text.

The Table 2 caption reads "ACVR1 R206H and H3.1K27M significantly increase tumor incidence" and the column heading is "Tumor incidence (total tumors/total injected)". The methods state: "Tumor incidence and grade were measured by Fisher's exact test (two-tailed)." The table footnote reads "* p < 0.05; ** p < 0.01; *** p < 0.001, Fisher's exact test."

## Deterministic Forensic Verification

Rows run: Table 2 has 12 pairwise Fisher p-values, each recomputed from the printed tumor and injected counts of its two groups. All 12 were sealed as substantive checks and all 12 reproduce under the two-sided Fisher exact test named in the methods. Each comparison appears as a separate check, with the group counts bound to printed tokens and the non-tumor counts derived by subtraction from the printed injected totals.

Table 2 tumor-incidence percentages: 10 printed values, each reproduced at integer precision: 28/31 = 90.32 percent (printed 90%); 20/22 = 90.91 percent (printed 91%); 10/17 = 58.82 percent (printed 59%); 11/25 = 44.00 percent (printed 44%); 15/26 = 57.69 percent (printed 58%); 21/26 = 80.77 percent (printed 81%); 16/24 = 66.67 percent (printed 67%); 10/20 = 50.00 percent (printed 50%); 13/22 = 59.09 percent (printed 59%); 14/19 = 73.68 percent (printed 74%). These integer-precision percentages are not counted as substantive checks.

Tables not recomputed: Table 1 (19 log-rank survival p-values), Table 3 (3 log-rank survival p-values) and Table 4 (6 Fisher p-values for tumor grade). The log-rank values depend on survival curves and risk-set counts that are not printed. The Table 4 p-values have no grade counts printed beside them.

Substantive checks sealed: 12 of 12 Table 2 rows. Each recomputed two-sided Fisher p, to six decimals, is: R206H; H3.1K27M vs WT; H3.1K27M printed 0.0220, recomputed 0.021993; R206H; H3.1K27M vs R206H; H3.1 WT printed 0.0003, recomputed 0.000300; R206H; H3.1K27M vs WT; H3.1 WT printed 0.0059, recomputed 0.005872; R206H; H3.1K27M vs WT printed 0.0023, recomputed 0.002349; R206H; H3.1K27M vs RCAS Y printed 0.0428, recomputed 0.042843; R206H; H3.1K27M vs BMP4 printed 0.0171, recomputed 0.017104; R206H; H3.3K27M vs WT; H3.1K27M printed 0.0262, recomputed 0.026185; R206H; H3.3K27M vs R206H; H3.1 WT printed 0.0008, recomputed 0.000801; R206H; H3.3K27M vs WT; H3.1 WT printed 0.0204, recomputed 0.020399; R206H; H3.3K27M vs WT printed 0.0055, recomputed 0.005539; R206H; H3.3K27M vs BMP4 printed 0.0339, recomputed 0.033858; R206H; H3.1 WT vs R206H printed 0.0095, recomputed 0.009465. Every printed value matches to the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a one-decimal or four-decimal printed p, the kernel tolerance is the printed rounding interval of half a unit in the last printed place. Under that tolerance, each of the 12 printed p-values falls inside its interval when recomputed. The closest value to a threshold is the RCAS Y comparison: printed 0.0428 with recomputed 0.042843, which is 0.0072 below the 0.05 threshold and would have to rise by more than that to change the starred significance level. The ACVR1 R206H; H3.1K27M versus ACVR1 WT row is the tightest printed value at four decimals: printed 0.0023 with recomputed 0.002349, whose rounding interval is 0.00225 to 0.00235. Its recomputed value sits at the upper edge of that interval, so this row rests on the four-decimal rounding and not on a margin.

Counterfactual rounding: if the printed incidence counts were off by one tumor in either group, the Fisher p would change. The printed counts are the only inputs, and no alternative count is asserted here. The percentages in Table 2 are consistent with the printed counts at their stated precision, so no alternative count is implied by them.

## Falsification Checks & Alternative Explanations

The methods name a two-tailed Fisher exact test. The two-sided Fisher value is the printed value in all 12 rows. Alternative tests on the same counts do not reproduce the printed values: the uncorrected chi-squared test gives values near 0.010 for the first row against a printed 0.0220, and the Yates variant gives 0.028. Those alternatives were run and are not the named test, so the printed Fisher values stand as the reproduced values.

Denominator alternatives were considered. The printed denominators are the injected totals in the table header, and the percentages reproduce from them. No alternative denominator is printed in the paper, so none was substituted.

Sibling rows were checked for consistency. The same ACVR1 R206H; H3.1K27M group appears in several comparisons with different partners, and its printed count of 28 of 31 is used identically in each row where it appears. The same applies to the ACVR1 R206H; H3.3K27M group at 20 of 22, and to the ACVR1 WT group counts at 10 of 17, 15 of 26 and 10 of 20, each of which is used consistently. No sibling-row conflict was found.

Table 2 does not state a multiple-comparison correction. The printed p-values are therefore unadjusted, and this report does not apply one.

## Limitations & Scope of Verdict

The verdict is limited to the tumor-incidence Fisher values in Table 2 and to the printed percentages in that table. The survival p-values in Tables 1 and 3, and the tumor-grade p-values in Table 4, were not recomputed because the printed tables do not contain their underlying counts. The survival claims in the abstract therefore remain untested. The supplementary files, the figures, the registry record and the preprint-version layer were not examined. The verdict reports that the printed Fisher p-values reproduce from the printed counts. It does not assess the biological interpretation, the choice of comparisons, or the study design. Neutral reading only: the findings are limited to printed values that reproduce from printed counts.
