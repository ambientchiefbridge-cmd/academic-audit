# Audit Report: Genetic architecture of a Circadian Imbalance Index: genome-wide association, phenome-wide association, and Mendelian randomisation analyses.

- Work ID: `nutr-pmc13476902`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ebiom.2026.106380`
- PMCID: `PMC13476902`
- Journal: EBioMedicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13476902` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13476902&retmode=xml` (SHA-256: `ad5d393a23a0bbd79685d5501c227a3421e435c318c0123e6a76027812c54f47`)

The target paper reports a genome-wide association study of a five-component Circadian Imbalance Index (CII) in 312,935 European-ancestry UK Biobank participants, with replication in 11,344 Nurses' Health Study II women, polygenic-score PheWAS in the Mass General Brigham Biobank and All of Us, genetic correlation, and bidirectional two-sample Mendelian randomisation (MR). The canonical JATS XML contains four tables (baseline characteristics, 27 genomic risk loci, five circadian-related genes, and five CII-specific genes) and four figures. The precheck found no trial registration numbers, no retraction flags, and no funding groups in the extracted metadata. The MR forward estimates, the leave-one-component-out MR estimates, and the NHS2 likelihood-ratio statistic are printed in the text with enough precision for deterministic recomputation. The Supplementary Tables, which hold the full p-value lists for genetic correlation and PheWAS, were not available to this audit.

## Audited Claims & Verbatim Quotes

Four printed statistics were selected for recomputation. Each is quoted from the canonical source through the verified locator recorded in `proof.json`.

1. Forward two-sample MR estimates for CII on type 2 diabetes (T2D) and myocardial infarction (MI). The source prints T2D OR 1.170 (95% CI 1.053 to 1.299) and MI OR 1.208 (95% CI 1.029 to 1.418).
2. Leave-one-component-out MR for T2D after excluding chronotype. The source prints OR 1.086 (95% CI 1.015 to 1.161), with p = 0.016.
3. NHS2 replication of the CII polygenic score. The source prints a likelihood-ratio chi-square of 16.3 with p = 5.4 x 10^-5.

Tables 1 and 2 were used for the denominator and threshold checks in the falsification section. Their values are printed values; the recomputed values are derived from them.

## Deterministic Forensic Verification

All four checks returned REPRODUCED_CLEAN. Values are labelled as printed (read from the source), derived (computed here), or read from a figure image (none used).

- chk-1 (`table_ratio_and_subgroup`, log-ratio midpoint, T2D OR). Printed OR 1.170. Derived log-scale midpoint, the geometric mean of the printed bounds, is 1.1695, which rounds to 1.170 at three decimals. Derived two-sided p from the printed interval is 0.0034 (z = 2.93). No p-value was printed for this estimate.
- chk-2 (`table_ratio_and_subgroup`, log-ratio midpoint, MI OR). Printed OR 1.208. Derived geometric mean 1.2079, which rounds to 1.208. Derived p is 0.0209 (z = 2.31). No p-value was printed for this estimate.
- chk-3 (`table_ratio_and_subgroup`, midpoint and CI/p decision, T2D after excluding chronotype). Printed OR 1.086 and printed p 0.016. Derived geometric mean 1.0855, which rounds to 1.086. Derived p is 0.0161 (z = 2.41), which matches the printed 0.016. The decision (p below 0.05) agrees.
- chk-4 (`nhst`, chi-square). Printed chi-square 16.3 and printed p 5.4 x 10^-5. The one-degree-of-freedom upper tail gives a derived p of 5.41 x 10^-5. The text does not state the degrees of freedom; df = 1 is assumed here because the test adds one score term. The match at df = 1 supports that assumption but does not establish it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question was how far the printed three-decimal ORs and bounds could move before the derived p-values crossed a printed value or a significance threshold. For each printed OR and interval, all combinations of plus or minus 0.0005 on the three printed values were enumerated, and the derived p-value range was recorded.

- T2D after excluding chronotype: derived p range 0.0148 to 0.0175. The printed 0.016 lies inside the range.
- T2D after excluding sleep duration (printed OR 1.078, interval 1.012 to 1.149, printed p 0.019): derived range 0.0188 to 0.0221. The printed 0.019 lies inside the range.
- Mood swings after excluding neuroticism (printed OR 1.017, interval 0.998 to 1.036, printed p 0.085): derived range 0.0616 to 0.0944. The printed 0.085 lies inside the range.
- MI after excluding neuroticism (printed OR 1.144, interval 1.000 to 1.307, printed p 0.050): derived range 0.0474 to 0.0504. The range straddles 0.05, so the printed p cannot be used to decide significance at the 0.05 level. This is not counted.

Printed leave-one-component-out p-values for the remaining T2D and mood-swings estimates also fall inside their derived ranges, so none of them is counted. The LDSC attenuation ratio printed as 0.03 is consistent with the printed intercept of 1.01 and mean chi-square of 1.34 (derived (1.01 - 1) / (1.34 - 1) = 0.03). Two GWAS lead variants in Table 2 (rs34265662, rs117913124) were spot-checked by recomputing z from the printed beta and SE. Both fall within the printed-precision range of the printed p-values. These spot checks are not counted as checks.

## Falsification Checks & Alternative Explanations

The following were seen but not counted, under the rules for rounding, denominators, and decisions that are unchanged.

- Table 1, shift-worker total. The printed total 28,976 (9.3%) equals 28,976 / 312,935. Footnote b defines the percentages denominator as 183,238 (the number answering the shift-work question), which gives 15.8%. The per-level percentages in the same row use denominators that sum to about 183,238. The mismatch disappears under the full-sample denominator, which the paper does not rule out, so it is not counted.
- Table 1, household income rows. The printed percentages match denominators equal to the sum of the income categories, not the column N. For example, 1,354 / 4,067 = 33.3%, while 1,354 / 4,097 = 33.0%. The maximum difference under the category-sum denominator is 0.046 points. The mismatch disappears under this denominator, so it is not counted.
- Table 1, cell "5,7056 (18.3)". This is a single-cell typographic error; the category sum 57,056 gives 18.2% on the category-sum denominator. Not counted.
- Table 1, "Greater than 100,000" total "16,099 (5.2)". Recomputed 5.14% on the full sample; the difference is under 0.2 points. Not counted.
- Multiple-testing threshold for MGBB PheWAS. The text gives 0.05/1567 and prints 3.02E-5. Recomputed 0.05/1567 = 3.19E-5, which implies 1,656 tests. The denominator 1,656 is not disclosed, and no MGBB p-value near the threshold is printed in the main text. The effect on significance decisions cannot be assessed without Supplementary Table S14. Not counted.
- Threshold for genetic correlations. The text prints p < 0.0023 for "sixteen traits", while 0.05/16 = 0.0031. The printed threshold equals 0.05/22, and 22 is a plausible count of candidate phenotypes before the stated exclusions. Not counted.
- HEIDI outlier p-values. The printed multi-SNP HEIDI p-value for the mood-swings instrument set is 0.046. The text states that these values do not suggest pervasive pleiotropy. This is an interpretive statement, not a numeric mismatch, and it is noted only.

Alternative explanations for the matches above are limited. The MR estimates are consistent with the printed intervals at the printed precision, and the chi-square p-value is consistent with one degree of freedom. The MR estimates from the leave-one-out analysis are consistent with the printed p-values, so no mismatch was found in that set.

## Limitations & Scope of Verdict

This verdict covers four printed statistics and the internal arithmetic of Table 1 and the threshold statements. It does not cover the GWAS p-value lists in Table 2 beyond the two spot checks, the genetic correlation p-values, the PheWAS p-values, or the shift-work and sex interaction counts, because the supplementary tables were not available and the printed text does not give standard errors for those quantities. The chi-square degrees of freedom are assumed to be one. The MI estimate after excluding neuroticism has a printed p-value that the recomputed rounding range places on both sides of 0.05, so no decision is drawn from it. The audit does not assess the causal interpretation of the MR results, the choice of phenotypes, or the composite index design; those are outside the scope of a deterministic recomputation.
