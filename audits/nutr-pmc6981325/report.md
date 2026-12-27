# Audit Report: Whole genome sequencing of orofacial cleft trios from the Gabriella Miller Kids First Pediatric Research Consortium identifies a new locus on chromosome 21.

- Work ID: `nutr-pmc6981325`
- Track: `nutrition-epi`
- DOI: `10.1007/s00439-019-02099-1`
- PMCID: `PMC6981325`
- Journal: Human genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc6981325` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6981325&retmode=xml` (SHA-256: `e84e4b61c12d9bf3bbb2a7ad2b9f9bec139ae5f1ba2044e1c0e264ab1429b5a5`)

The target study is a family-based genetic association study of cleft lip with or without cleft palate (CL/P). It analyses whole genome sequence data from case-parent trios in two samples: 315 complete European trios and 265 complete Colombian trios, giving 580 trios in the combined analysis (Table 1). Association was tested with the allelic transmission disequilibrium test (aTDT) and the genotypic TDT, and the Methods state that aTDT p values were calculated from the exact binomial distribution. Variants were restricted to a minor allele frequency of at least 10% for the genome-wide analyses. The Supplement, the Kids First harmonization description and Table S2 were not retrieved, so statements that depend on them are not tested here. The canonical source is the JATS XML record listed above; the article was published in 2020 (volume 139, pages 215 to 226).

## Audited Claims & Verbatim Quotes

The claims below are the primary and secondary results printed in the Results text and the three tables. Each quote was taken from the cached JATS XML.

- Headline locus, Colombian trios (Results, chromosome 21q22.3 section): "The smallest p value was observed at rs2839575 ( p = 9.75e-09, odds ratio = 2.48, 95% CI = [1.81 – 3.45])." Table 3 prints the same lead variant with "rs2839575 (42,706,006) 9.8E-09 (2.48)" in the Colombian aTDT column.
- Combined aTDT, lead variant rs72728755 at 8q24.21 (Results, Combined aTDT paragraph): "In the Combined aTDT, a single genome-wide significant association ( p = 9.35E-14, OR = 2.13, 95% CI = [1.74–2.62], SNP rs72728755) was observed in the 8q24.21 chromosomal region." Table 2, row 8q24.21, prints "rs72728755 (128,978,136) 1.29E-10 (2.39) 4.92E-06 (2.37) rs79382561 (128,819,668) 1.4E-14 (2.13) rs72728755 (128,978,136)", so the Combined aTDT column for this row is 1.4E-14 with OR 2.13.
- Chromosome 17 indel, European trios (Results, Previously reported OFC risk loci): "( p = 2.77e-07, odds ratio = 0.29, CI = [0.18– 0.48])".
- Colombian rs987525 (Results, 8q24.21 discussion): "( p value 8.609e-06, odds ratio = 1.984, CI = [1.46–2.69])".
- Methods: "Significant p values for the allelic TDT statistic were calculated using the exact binomial distribution."
- Count claims: "In the European sample, 17 significant associations are observed across multiple chromosomes (Table 2)." and "In the Colombian sample, four significant associations are observed for markers on chromosomes 6, 8, 19 and 21."

## Deterministic Forensic Verification

Six checks were sealed. One is a failing claim-consistency check (chk-1) and drives the verdict. Five pass: one text-against-table match (chk-2) and four log-scale midpoint recomputations of printed odds ratios (chk-3 to chk-6).

Rows run and sealed, stated per table. Table 1 has no printed percentages. Every row sum (the European block and its five site rows, the Colombian row and the total row) and every column sum (no affected parents, one affected parent, two affected parents) reconciles by hand. These sums are count-only and are not sealed as substantive checks. Table 2 has 19 rows and Table 3 has four rows. Both tables print p values and odds ratios without confidence intervals, test statistics or counts, so no kernel recomputation applies row by row. Their values were checked against the Results text, against the genome-wide threshold of 5.0E-08 stated in the Methods, and against the count claims in the text. One Table 2 row (12p13.31, European p = 6.0E-08) sits above that threshold. Four odds ratios with printed confidence intervals were run through the log-midpoint kernel and passed. The four printed odds ratios that have intervals are 2.48, 2.13, 0.29 and 1.984.

The failing check (chk-1) compares the Combined aTDT p value for rs72728755. The Results text gives 9.35E-14 and Table 2 gives 1.4E-14. Both are the same SNP, the same Combined analysis and the same printed odds ratio (2.13), so the two p values should agree to their printed precision. The kernel result is CLAIM_CONSISTENCY_MISMATCH. Derived values: the text value has 16 decimals in plain notation and the table value has 15, giving tolerances of 0.5E-16 and 0.5E-15, a combined tolerance of 5.5E-16. The absolute gap is 7.95E-14, and the ratio of the two printed values is 6.7. The kernel compares absolute values and adds a fixed slack of 1E-12, which would hide any gap at this scale. The two values were therefore entered in units of 1E-14 (9.35 with 2 decimals and 1.4 with 1 decimal, as printed), giving a tolerance of 0.055 units against a gap of 7.95 units. The rescaling does not change the printed precision.

The matched text-against-table check on rs2839575 (chk-2) passes: 9.75e-09 in the text and 9.8E-09 in Table 3 are entered in units of 1E-9 (9.75 with 2 decimals, 9.8 with 1 decimal) and differ by 0.05 units against a combined tolerance of 0.055 units.

The four log-midpoint checks pass. The geometric midpoints of the printed intervals are 2.4989 for 2.48 [1.81, 3.45], 2.1351 for 2.13 [1.74, 2.62], 0.2939 for 0.29 [0.18, 0.48] and 1.9818 for 1.984 [1.46, 2.69]. The distances from each printed ratio to its midpoint are 0.019 (2.48), 0.005 (2.13), 0.004 (0.29) and 0.002 (1.984). The kernel tolerance for this comparison is the larger of 2.5 half-units of the printed decimals and 3% of the ratio, so all four sit inside it. The 2.48 row differs most (about 0.8% of the ratio), and at this interval width the test has little power to separate a rounding effect from a real asymmetry. The asymmetry statistics are 0.046, 0.023, 0.054 and 0.007, all below the kernel threshold of 0.35, and the kernel records no anomaly for any of the four.

Values in this section are of three kinds. Printed values are the p values, odds ratios and confidence limits quoted above. Derived values are the midpoints, asymmetry statistics, tolerances and gaps, all computed from the printed values. No value was read off a figure image; the Manhattan and regional plots were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism of the failing check is a single p value printed in two places. The Results text gives 9.35E-14 for the Combined aTDT association at rs72728755. Table 2 gives 1.4E-14 for the same SNP in the Combined aTDT column. The odds ratio in the text (2.13) matches the row in Table 2 at the printed precision (Table 2 prints no confidence intervals), so the disagreement sits in the exponent-level p value, not in the effect size.

Sensitivity to the rounding rules does not close the gap. At the printed precision the two values would need to lie within 5.5E-16 of each other, and they differ by 7.95E-14. Two benign alternative readings were recomputed. Halving both values, as a one-sided reading would, gives 4.675E-14 and 0.7E-14, a gap of 3.975E-14. Doubling both values, as a different two-sided convention would, gives a gap of 1.59E-13. Both alternatives still fail the tolerance. Each printed value is internally consistent with its own odds ratio and interval, so neither value is ruled out by the other printed numbers in this paper. The paper does not state which of the two is intended.

The sealed headline result is not affected by the mismatch. Both values are far below the genome-wide threshold of 5.0E-08 stated in the Methods, and the 8q24.21 association is described as genome-wide significant under either value. The headline claim of the paper concerns the chromosome 21q22.3 locus, and that locus reproduces (chk-2 and the odds ratio checks in chk-3). The impact is therefore recorded as not affecting the headline.

## Falsification Checks & Alternative Explanations

Each sealed check was run with the falsification fields its verdict requires.

For chk-1, the matched context is the same SNP, the same Combined aTDT analysis and the same odds ratio on both sides. The alternative explanations considered were a different sidedness, a different test and a different correction. The Methods state only the exact binomial aTDT p value, so no alternative is named in the paper that would produce both printed values. The supplementary gTDT comparison was not retrieved and cannot be used to test the Combined aTDT values.

For chk-2, the matched context is the same SNP and the same Colombian analysis. The check passes, so it adds no alternative to the verdict.

For chk-3 to chk-6, the methods quote is the Methods sentence on the exact binomial aTDT. The paper does not state the method used to compute the confidence intervals. The log-midpoint check tests only that the printed ratio is consistent with a log-symmetric interval at the printed precision. A pass does not show that the interval is a Wald, exact or profile interval.

Discrepancies that were seen but not sealed, with the reason for each:

- Count claim: the text says "17 significant associations" in the European sample. Table 2 prints 19 rows, and 18 have p values below 5.0E-08. The row 12p13.31 has p = 6.0E-08 and sits above the stated threshold while the table is captioned as significant associations. The paper does not say which rows the count of 17 excludes, so this is recorded as inconclusive rather than sealed. No kernel mode tests a count of rows against a printed count in a different place.
- Identifier: the text gives the lead SNP among Europeans for 8q24.21 as rs55658222. Table 2 gives rs72728755 as the European lead for the same region. An identifier mismatch is not a numeric quantity, so it is recorded as inconclusive.
- Window unit: the Results text describes a window of 500 KB on either side of each lead SNP. The footnotes of Tables 2 and 3 state 500 MB. This is a unit conflict between two printed statements and is not a kernel quantity.
- Chromosome 17 indel: the text gives p = 2.77e-07 with OR 0.29 and CI 0.18 to 0.48. The CI method is not stated, and an exact binomial p value cannot be tested against a CI without the discordant-pair counts, which are not printed. The log-midpoint check passes (chk-5), but the p value is not tested against the interval.
- Odds ratio range: the text gives ORs of 2.33 to 2.48 for common variants in 21q22.3 without printed intervals or p values for each variant, so no check was run.

Items that were not checked: the Supplement and Table S2 were not retrieved, so the comparison of aTDT and gTDT p values, the SNP-array comparison and the rare-variant results could not be tested.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of one sealed claim-consistency mismatch and five passing checks. The scope is the printed Results text, Tables 1 to 3, and the Methods paragraphs quoted above, taken from the cached JATS XML. The supplementary material, the Kids First harmonization description, the gTDT results and the rare-variant tables were not retrieved, so any statement that depends on them is not tested.

Table 1 contains counts only, so it supports the sample sizes but not a test of the reported association statistics. The aTDT p values are not recomputed from genotype counts, because the discordant-pair counts behind each lead variant are not printed; the odds ratios and their intervals are therefore tested for internal consistency only. The verdict does not address the biological interpretation of the 21q22.3 locus or the functional annotation of the variants.

The mismatch in chk-1 is a printed-value discrepancy. It does not show which of the two values is correct, and it does not show the reason for the difference. The headline impact is recorded as does_not_affect_headline because both values are far below the stated significance threshold and the headline locus reproduces. The unsealed items above are recorded so that a reader can assess them against the source.
