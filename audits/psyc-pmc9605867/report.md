# Audit Report: A saturated map of common genetic variants associated with human height.

- Work ID: `psyc-pmc9605867`
- Track: `psych-behavior`
- DOI: `10.1038/s41586-022-05275-y`
- PMCID: `PMC9605867`
- Journal: Nature

## Target Work & Canonical Source Anchors

- `pmc_pmc9605867` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9605867&retmode=xml` (SHA-256: `6ed40bb6dbc46b731739dac209dfef18f67af46ec44008bc934288d8a748e38f`)

The target article is a genome-wide association meta-analysis of adult height by Yengo and colleagues (2022). Its discovery sample combines 281 studies and 5,380,080 individuals across five ancestry groups, and it reports 12,111 quasi-independent genome-wide significant SNPs in 7,209 non-overlapping loci. The audit used the cached JATS full text, which contains the main text, two tables with their footnotes, and the figure legends. Supplementary tables and figure images were not retrieved, so the supplementary counts and correlations cited in the text are not tested here.

## Audited Claims & Verbatim Quotes

The checked claims come from the abstract, the results text and the two tables. The verbatim passages used as locators for the sealed checks are:

- Ancestry sample: "Altogether, our discovery sample includes 4,080,687 participants of predominantly European ancestries (75.8% of total sample); 472,730 participants with predominantly East Asian ancestries (8.8%); 455,180 participants of Hispanic ethnicity with typically admixed ancestries (8.5%); 293,593 participants of predominantly African ancestries"
- Ancestry sample, continued: "77,890 participants of predominantly South Asian ancestries (1.4%)"
- Ancestry total: "smaller than the sum of ancestry-group-specific meta-analyses ( n = 5,380,080)" (Table 1 footnote)
- Primary and secondary signals: "We identified 12,111 quasi-independent GWS SNPs, including 9,920 (82%) primary signals with a GWS marginal effect and 2,191 secondary signals"
- Replication count: "Of the 12,111 GWS SNPs identified through our COJO analysis, 11,847 were available in the EBB dataset, 97% of which (11,529) have a MAF greater than 1%"
- Genome percentage rule (Table 1 footnote): "The percentage of the genome covered was calculated by dividing the cumulative of GWS loci by 3,039 Mb (the approximated length of the human genome)."

## Deterministic Forensic Verification

Three sealed checks, all contingency checks, each recomputing printed percentages from printed counts:

- chk-1 (ancestry shares): five counts with a printed row total of 5,380,080. Recomputed shares are 75.85, 8.79, 8.46, 5.46 and 1.45 percent. All five printed values (75.8, 8.8, 8.5, 5.5, 1.4) reproduce at one decimal. The five counts sum exactly to the printed total. Rows run: 5. Rows passed: 5.
- chk-2 (primary and secondary signals): 9,920 + 2,191 = 12,111. Recomputed share 9,920 / 12,111 = 81.91 percent, printed 82. Rows run: 1. Rows passed: 1.
- chk-3 (replication availability): 11,529 / 11,847 = 97.32 percent, printed 97. Rows run: 1. Rows passed: 1.

Rows run in sealed checks: 7. Rows passed: 7. Sealed checks: 3. The verify output lists the same three checks.

Hand checks that were not sealed or were not substantive:

- Table 1 percentage of the genome (six rows). At the 3,039 Mb named in the footnote, the recomputed values are 2.0 (EAS, printed 2.0), 3.3 (HIS, printed 3.3), 1.0 (AFR, printed 1.0) and 0.2 (SAS, printed 0.2, recomputed 0.155, which sits near the lower rounding edge). Four rows pass. The European row (552.5 Mb, printed 18.4) recomputes to 18.18 and the trans-ancestry row (647.5 Mb, printed 21.6) to 21.31. Both miss by more than the half-unit rounding tolerance. Not sealed; see the counterfactual section.
- 647.5 Mb divided by 3,039 Mb gives 21.3 percent, which agrees with the text's "about 21%". The Table 1 value of 21.6 percent for the same loci would round to 22. That text-against-table gap is not sealed, because the text words its figure as approximate. 647.5 Mb divided by 7,209 loci gives a mean of 89.8 kb, which agrees with "around 90 kb".
- 60 percent of 238 rare variants: 143 of 238 gives 60.08 percent and 142 gives 59.66 percent, so both round to the printed 60 percent. The Fisher exact test p value (P = 0.001) needs the comparison group counts, which the text does not print, so it could not be recomputed.
- Table 1 study counts 173 + 56 + 11 + 29 + 12 = 281 match the trans-ancestry row. This is a sum of counts with no percentage to recompute, so no check was sealed for it.
- Table 1 ancestry-specific SNP counts (9,863 + 918 + 1,511 + 453 + 69 = 12,814) do not sum to the trans-ancestry 12,111. The ancestry-specific analyses overlap, so this is not a partition and is not a finding.
- The trans-ancestry sample size 5,314,291 in the Table 1 row is explained by the footnote (per-SNP sample sizes), and it differs from 5,380,080 for that reason.
- Table 2 percentages of the genome (0.5, 1.4, 5.8, 9.7, 13.6) could not be recomputed because Table 2 prints no megabase or locus-length values.
- The 69 percent of GWS SNPs that share a location with another associated SNP, and the fractions 0/2, 5/17, 27/49 and 27/63 with 24 overlapping SNPs, are not supported by printed denominators that form a partition. Not tested.
- Replication gap: 11,847 SNPs available minus 11,529 with MAF above 1 percent leaves 318 SNPs. The text describes 238 of them as rare (MAF below 1 percent). The remaining 80 are not described. This is not sealed, because the text does not say what the 80 are.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are in the table and text. Derived values are computed from those printed values. No value was read from a figure image.

The genome-percentage column would reproduce at the printed precision only for a denominator in a narrow range for each row. Back-solved denominators, computed as loci length divided by the printed percentage plus or minus 0.05 points, are:

- EUR (552.5 Mb, 18.4 percent): 2,995 to 3,011 Mb
- Trans-ancestry (647.5 Mb, 21.6 percent): 2,991 to 3,005 Mb
- HIS (101.0 Mb, 3.3 percent): 3,015 to 3,108 Mb
- EAS (60.5 Mb, 2.0 percent): 2,951 to 3,103 Mb
- AFR (30.4 Mb, 1.0 percent): 2,895 to 3,200 Mb
- SAS (4.7 Mb, 0.2 percent): 1,880 to 3,133 Mb

The EUR and trans-ancestry rows fit only a length of about 2,995 to 3,005 Mb, and the HIS row needs at least 3,015 Mb. No single genome length fits all printed values at printed precision. The stated 3,039 Mb lies outside the EUR and trans-ancestry ranges. At the stated 3,039 Mb, the EUR and trans-ancestry rows would print 18.2 and 21.3 percent. The footnote calls 3,039 Mb an approximation. For these reasons the discrepancy is reported here but not sealed: no kernel tests a percent of genome, and the denominator is described as approximate.

For the replication count, a denominator of 11,767 (11,529 + 238) would give 98.0 percent, which does not match the printed 97. The printed 97 percent therefore uses 11,847 as its denominator, which is the count the paper describes as available.

## Falsification Checks & Alternative Explanations

- chk-1 alternatives. The five groups are described as the full discovery sample, and the counts sum to the printed total of 5,380,080. Using the trans-ancestry total of 5,314,291 instead would give different shares, which do not match the printed values. The footnote attributes the trans-ancestry difference to per-SNP sample sizes, so it does not affect the group counts.
- chk-2 alternatives. The 12,111 denominator is printed in the same sentence and in Table 1, and the 9,920 count matches the Table 1 trans-ancestry entry. A different denominator would not reproduce 82 percent.
- chk-3 alternatives. The 11,847 denominator is the count described as available. The 11,767 alternative gives 98.0 percent, which does not match the printed value.
- Table 1 genome percentages. Rounding of the Mb values to one decimal place shifts each percentage by less than 0.002 points, which cannot account for gaps of 0.2 to 0.3 points. A different loci set (before overlap merging) would change the lengths, but the footnote describes the merged non-overlapping loci. Neither alternative was stated in the paper.
- Fisher exact test. The P = 0.001 value cannot be tested because its comparison-group counts are not printed. The 60 percent figure is consistent with 143 of 238 variants.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on three sealed checks. Each recomputes printed percentages from printed counts in the main text. It does not cover the out-of-sample prediction accuracy values (40 and 45 percent in European ancestries, 10 to 20 percent and 14 to 24 percent elsewhere), the heritability estimates, the P values from the gene-density and VNTR analyses, or any figure.

The unsealed Table 1 genome-percentage discrepancy is a material limitation of the verdict. It concerns two of six printed percentages, and the footnote names a denominator that the paper describes as approximate. The discrepancy and the unexplained 80-SNP gap in the replication count are listed for reviewers. Supplementary tables (including the Supplementary Table 9 to 11 counts cited in the text) were not retrieved, so their values were not tested.
