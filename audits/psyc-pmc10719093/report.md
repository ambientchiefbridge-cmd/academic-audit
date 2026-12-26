# Audit Report: Multi-ancestry study of the genetics of problematic alcohol use in over 1 million individuals.

- Work ID: `psyc-pmc10719093`
- Track: `psych-behavior`
- DOI: `10.1038/s41591-023-02653-5`
- PMCID: `PMC10719093`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10719093` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10719093&retmode=xml` (SHA-256: `7adf9c7796398fe4b21ddbd2008848f55f2d7201260c7b65eeaf7e3560ce4d2d`)

The paper is a genome-wide association meta-analysis of problematic alcohol use (PAU) in 1,079,947 individuals from five ancestry groups: European (N = 903,147), African (N = 122,571), Latin American (N = 38,962), East Asian (N = 13,551) and South Asian (N = 1,716). The only printed table in the main text is Table 1, which gives case, control, total, female, and effective sample counts for each cohort, with ancestry-group subtotals and an overall total. This audit used the cached full-text JATS XML. The genome-wide association results, locus counts and polygenic score comparisons are not tabular in the main text and were not tested. Supplementary material was not retrieved.

## Audited Claims & Verbatim Quotes

The Table 1 female-percentage column was tested against the printed female counts and the printed total N of each row. The total row prints "Total PAU 165,952 762,876 1,079,947 317,000 (29.4) 646,371", and the text states "in 1,079,947 individuals (European, N = 903,147; African, N = 122,571; Latin American, N = 38,962; East Asian, N = 13,551; and South Asian, N = 1,716 ancestries)". The text also states that "the total number of AUD and AD cases was 165,952". The UK Biobank rows print "UKB-EUR2 AUDIT-P - - 17,898 10,529 (58.5) 17,898", which is the row that does not reproduce.

## Deterministic Forensic Verification

Seven checks were run and all seven were sealed. Four reproduce: the EUR cohort rows except UKB-EUR2 (ten rows), the AFR MVP and PGC rows (two rows), the LA, EAS and SAS rows (eight rows), and the five subtotal and total rows. Three do not reproduce: the UKB-EUR2 female percentage, the AFR YP3 female percentage, and the AFR effective-sample column sum. In total, 27 printed percentage rows were tested. Twenty-five reproduce at the printed precision and two do not.

The percentage checks use the printed female count as the numerator and the printed total N of the same row as the denominator. The female count of UKB-EUR2 is 10,529 and its total is 17,898. That gives 58.83 percent, which rounds to 58.8, not the printed 58.5. The female subtotal for EUR (289,999) and the total-N subtotal for EUR (903,147) both sum correctly with the printed UKB-EUR2 values, so the printed percentage is the value that does not reproduce from the printed counts. The AFR YP3 row gives 430 of 861, which is 49.94 percent and rounds to 49.9, not the printed 50.0. The row sums correctly: 451 cases plus 410 controls gives 861.

The AFR effective-sample column sums to 99,583 + 4,991 + 959 = 105,533. The printed AFR subtotal is 105,433, a difference of 100. The Methods define the effective sample size of a case-control cohort as 4 / (1/Ncase + 1/Ncontrol). For the YP3 row, with 451 cases and 410 controls, that formula gives 859.0, not the printed 959. With 859 in that cell the column sums to the printed 105,433. The printed total effective sample (646,371) equals the sum of the EUR subtotal (502,272), the printed AFR subtotal (105,433), the single LA cohort (30,023), the EAS subtotal (7,087) and the SAS subtotal (1,556). The subtotal and the total therefore agree with each other, and the YP3 cell is the value that does not fit.

Other count arithmetic was checked by hand and matches, though these count-only sums are not sealed as substantive checks. All 19 rows with printed case and control counts sum to their printed totals. The ancestry-group case, control, total and female subtotals sum correctly, and the total row sums correctly over the five subtotals. The text figures for AUD cases (136,182), AUD controls (692,594), AD cases (29,770), AD controls (70,282), total cases (165,952) and AUDIT-P N (151,119) each match the sum of the Table 1 rows that carry those labels.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For UKB-EUR2, a female count of 10,529 reproduces the printed 58.5 percent only with a denominator between 17,984 and 18,013, which does not include the printed total of 17,898. Alternatively, with the printed total of 17,898, a female count between 10,462 and 10,479 reproduces 58.5 percent. Neither alternative is printed. The printed subtotal sums support 10,529 and 17,898, so the printed percentage is the value that disagrees.

For AFR YP3, the printed percentage of 50.0 is reproduced by 430 over 860. The printed case and control counts sum to 861, so 860 is not supported by the table. The printed count 430 over the printed total of 861 is 49.94 percent. The discrepancy is 0.06 percentage points, just beyond the 0.05 rounding half-unit at one decimal.

For the AFR effective-sample column, the printed subtotal would be correct if the components summed to 105,433. The value that closes the gap is 859 in the YP3 cell, which is also the value the paper's formula gives. The same formula reproduces the AFR MVP value (99,583). It does not reproduce the PGC values (6,256 against the printed 4,991 for AFR, and 30,100 against 23,075 for EUR). PGC is itself a set of studies, and an effective size built up from its component studies would be smaller than one computed from the pooled counts, so those two cells do not test the formula.

## Falsification Checks & Alternative Explanations

The principal benign explanations for a percentage that does not reproduce on the printed total are unreported missing data, a footnoted subgroup denominator, and a rounding convention. The table has no footnote that describes a missing count or subgroup denominator for these rows, and the UK Biobank rows print a dash for case and control counts. Those dashes do not enter the female-percentage checks, which use the printed total N.

Rounding was tested at the printed precision on both sides. For the UKB-EUR2 and AFR YP3 rows, the difference between the exact value and the printed value (0.33 and 0.06 percentage points) exceeds half of the printed unit (0.05 for one decimal place). The rounding tolerance does not explain either row. The AFR effective-sample column difference of 100 cannot arise from rounding, because the printed values are exact integers.

The two percentage discrepancies are tier 3 under the severity scheme, and the count discrepancy is tier 2. None of the three is cited in the abstract or in the headline results: the total sample size, the ancestry subtotals, and the locus and polygenic score claims do not use these cells. The text statement that AUD in EUR ancestry has N = 753,249 was not sealed. The EUR rows labelled AUD sum to 666,933, and the non-UK Biobank EUR rows labelled AD sum to 86,315, which together give 753,248. The paper does not define which rows make up the AUD figure in that sentence, so the one-unit difference is not treated as a finding.

## Limitations & Scope of Verdict

The verdict covers the printed counts and percentages of Table 1 in the cached full-text XML. It does not cover the genome-wide association results, the locus counts, the polygenic score comparisons, the supplementary tables, or the prior-study sample sizes cited in the introduction. The three discrepancies are arithmetic findings in the cohort table. Whether they reflect a transcription error, a different denominator in the source data, or a different analysis choice cannot be determined from the printed text, and the audit does not assess the genetic analysis or the study's conclusions.
