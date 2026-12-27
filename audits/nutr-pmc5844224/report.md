# Audit Report: Identification of new susceptibility loci for type 2 diabetes and shared etiological pathways with coronary heart disease

- Work ID: `nutr-pmc5844224`
- Track: `nutrition-public-health` (genetic association study)
- PMCID: `PMC5844224`
- Journal: Nature Genetics, 2017

## Target Work & Canonical Source Anchors

- `pmc_pmc5844224` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5844224&retmode=xml` (SHA-256: `7aa9caad2db9df9e27dc2feb59a000faa557c603b3c68239a847403073a5c9d1`)

The article reports a multi-ethnic genome-wide meta-analysis of type 2 diabetes (T2D) in up to 265,678 subjects and of coronary heart disease (CHD) in up to 260,365 subjects. The cached XML contains three tables and one figure. The figure was not read as a numerical source. The three supplementary files named in the article were not retrieved. The article reports no trial registration.

## Audited Claims & Verbatim Quotes

The audit covers the odds ratios and 95% intervals in Table 1 (lead variants of 16 novel loci plus one European-only locus), the odds ratios and P values in Table 3 (co-localized loci, T2D and CHD), the four row percentages of the consistent-direction enrichment in Table 2, the HLA-DRB5 odds ratio in the Results, and the Results and Methods statements of an HLA-DRB5 P value and a Bonferroni significance threshold. The Abstract statements that 16 novel T2D loci were identified and that 24% of T2D loci are associated with CHD were also checked against the body of the article.

The Results describe the non-coding HLA-DRB5 lead variant with an odds ratio of 1.06 (95% CI 1.04 to 1.08) and a P value of 2.1 x 10^-10. The Methods give the Bonferroni cut point for the phenotype scan as 1.7 x 10^-5, computed as 0.05 divided by 175 traits and 17 SNPs. The Results give the same threshold as 1.5 x 10^-5 for 4,275 analyses.

## Deterministic Forensic Verification

Thirty-nine checks were run, of which 37 reproduced cleanly and two found discrepancies. The two discrepancies are sealed as CLAIM_CONSISTENCY_MISMATCH entries and are described below.

Finding, HLA-DRB5 lead-variant P value (`chk-hla-lead-p`). The Results P value of 2.1 x 10^-10 for rs2050188 differs from the 5.20 x 10^-10 printed in Table 1 for the same variant, odds ratio and interval. The two printed values differ by a factor of about 2.5, so this is not a rounding difference.

Finding, Bonferroni threshold (`chk-bonferroni-threshold`). The Results threshold of 1.5 x 10^-5 differs from the Methods threshold of 1.7 x 10^-5. The Methods expression 0.05 / 175 / 17 gives 1.7 x 10^-5 (derived), while the Results count of 4,275 analyses gives 0.05 / 4,275 = 1.2 x 10^-5 (derived). The product 175 x 17 is 2,975 (derived), so the 4,275 count is not explained by the stated design.

Clean checks. The four Table 2 row percentages reproduce from their printed counts and totals: 959 of 1,260 (76.11%), 287 of 595 (48.24%), 948,292 of 1,874,138 (50.60%) and 29,634 of 36,242 (81.77%). Log-scale midpoints of the reported confidence intervals reproduce the printed odds ratios for all sixteen Table 1 loci and all sixteen Table 3 odds ratios (T2D and CHD for eight loci), within two-decimal rounding. The Results odds ratio of 1.29 (95% CI 1.23 to 1.35) for the HLA-DRB5 missense variant is consistent with its interval, and the Abstract figure of 1.29 matches it.

Items run but not sealed. Three further items were found, and the kernel did not classify any as a finding. The CCDC92 CHD P value is 2.9 x 10^-7 in the Results and 3.0 x 10^-7 in Table 3. Both are two-figure roundings of the same value and are accepted as consistent at one decimal. The count of novel T2D loci is 16 in the Abstract and 17 in the Discussion; the kernel accepts integer counts within rounding tolerance, so the difference was not sealed, but Table 1 lists 16 loci in the combined analysis plus CISD2 in Europeans only, which may account for it.

Items not sealed because no kernel check or token binding applied. The Abstract's 24% of T2D loci linked to CHD cannot be reproduced: the Results print 17 of 106 T2D SNPs, which is 16.0% (derived). The figure 24% is close to 17/71 = 23.9% (derived), but no denominator of 71 is printed. The Results binomial P value of 2.6 x 10^-33 for 959 of 1,260 is stated against a 50% null and cites Table 2. That test gives a one-sided P of about 4 x 10^-81 (derived). Table 2 itself prints 76.966 on the -log10 scale for the same row, which reproduces with the 50.60% background rate as the null (76.97, derived), so the Results value matches neither. The companion P value of 0.79 for 287 of 595 does reproduce as a one-sided test against 50% (0.794, derived), and the table's 0.062 reproduces against 50.60%. No kernel type covers binomial tests, and the text and table use different nulls, so this conflict is reported here and not sealed. The ZC3HC1 missense variant is R326H in the Results and R342H in Table 3; the residue number could not be bound to the kernel's numeric token. The MIR17HG lead variant (rs7985179) has effect allele T in Table 1 and effect allele A in Table 3, both with an odds ratio of 1.07; opposite effect alleles cannot share the same odds ratio, and allele orientation is not a kernel field.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HLA-DRB5 P value, the counterfactual is that the Results value is 5.2 x 10^-10 as in Table 1. The Results would then agree with the table, and the finding would disappear. Since the odds ratio and interval for this variant are identical in both places, the gap is confined to the P value.

For the Bonferroni threshold, the counterfactual is that the Results use 1.7 x 10^-5 as in the Methods. That would remove the conflict between sections, but the 4,275 analysis count would still be unexplained by the stated 175 traits and 17 SNPs. The headline is unaffected by either outcome, because the scan threshold does not enter the joint T2D-CHD locus list.

For the Abstract's 24%, the counterfactual is a denominator of 71 loci with 17 positives, which gives 23.9%. If that denominator is the intended one, the Abstract figure would reproduce, and the Results statement of 17 of 106 SNPs would then use a different unit. No denominator of 71 is printed, so this remains an open question and not a finding.

For the binomial P values, using the 50.60% background rate in place of 50% moves the P value for 959 of 1,260 only from about 10^-80 to about 10^-77, so the choice of null does not explain the printed 2.6 x 10^-33. The enrichment is overwhelming under every version, so the conclusion drawn from it is unchanged.

## Falsification Checks & Alternative Explanations

For the HLA-DRB5 P value, an alternative explanation is that the Results quote a different analysis (for example the exome-chip association of rs701884) as the P value for the non-coding lead variant. The sentence names the variant as the non-coding lead variant with the odds ratio of 1.06 from Table 1, and the P value of rs701884 is printed separately as 4.8 x 10^-7, so this explanation does not account for 2.1 x 10^-10.

For the Bonferroni threshold, an alternative is that the Results threshold applies to a larger set of phenotypes than the Methods describe. The Methods state 175 traits and 17 SNPs; the Results state 4,275 analyses for 17 loci, which implies about 251 traits per locus. The paper does not describe that expansion, so the alternative is recorded as unexplained rather than accepted.

For the Table 1 and Table 3 odds ratios, the log-scale midpoint check assumes a symmetric interval on the log scale. No asymmetric method is disclosed, and all intervals reproduced within rounding, so the assumption did not change any verdict.

For the Table 2 percentages, the methods text does not state a missing-data rule, and the four rows reproduce from their printed totals, so no exclusion explains the values.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the cached JATS XML of this article. The meta-analysis inputs, the study-level summary statistics, the colocalization posterior probabilities, the GRAIL and ontology results, and the supplementary tables and figures were not retrieved, so no value that appears only there was tested. The figure was not read as a numerical source.

The verdict is FINDING_CONFIRMED on two claim entries, both tier 2 and both sealed as CLAIM_CONSISTENCY_MISMATCH. Neither affects the headline: the HLA-DRB5 variant is genome-wide significant with either P value, and the phenotype-scan threshold does not enter the locus lists. The 24% figure in the Abstract could not be reproduced from the printed counts, and the binomial P value and the MIR17HG allele orientation are unresolved; these are open items outside the sealed findings. The Results P value for HLA-DRB5 could come from an analysis stage reported only in the supplement, which was not retrieved, but the sentence prints the odds ratio and interval of the combined analysis in Table 1 and names no other stage. The verdict does not assess the biological conclusions of the article.
