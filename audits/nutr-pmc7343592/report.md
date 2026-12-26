# Audit Report: Discovery of 318 new risk loci for type 2 diabetes and related vascular outcomes among 1.4 million participants in a multi-ancestry meta-analysis.

- Work ID: `nutr-pmc7343592`
- Track: `nutrition-epi`
- DOI: `10.1038/s41588-020-0637-y`
- PMCID: `PMC7343592`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

- `pmc_pmc7343592` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7343592&retmode=xml` (SHA-256: `34a8c7342bcc2658c74e119e8ca4ece3f703e060b9b1c37c176a7b62e765d954`), retrieved 2026-12-26 16:13 UTC.

The target is a genome-wide association meta-analysis of type 2 diabetes across several ancestry groups, with follow-up of vascular and non-vascular complications. The cached JATS XML prints six tables that this audit uses. Table 1 lists lead variants from the African American and trans-ethnic analyses. Table 2 lists chromosome X results, with trans-ethnic, European and African American blocks. Table 3 gives the PheWAS of two predicted loss-of-function variants. Table 4 is the complications table with case totals in its footnote. Tables 5 and 6 give odds ratios by polygenic risk score decile for vascular and non-vascular outcomes. Supplementary Tables 1 to 26 were not downloaded, so no supplementary value was checked. The figures were not examined as data sources.

## Audited Claims & Verbatim Quotes

The audit tested the printed numbers in each table against the statistics printed beside them, and tested text values against the tables where both print the same quantity. The passages used as locators are these.

- Table 2, European block, lead variant chrX:56759371: "69,869 127,197 0.069 0.013 1.7E-08" (cases, controls, beta, SE and P as printed).
- Table 2 footnote: "Output from ancestry-separated male and female analyses were then meta-analyzed using a fixed-effects model with inverse-variance weighting of log odds ratios."
- Methods, meta-analysis: "a fixed-effects model using METAL with inverse-variance weighting of log odds ratios."
- Methods, Table 3 analysis: "tested using logistic regression adjusting for age, sex, and 10 principal components in an additive effects model."
- Methods, decile analysis: "a logistic regression model using the lowest decile as a reference."
- Results: "rs10305420, OR 1.15, P = 8.5 × 10 −9".
- Results: "One novel X chromosome locus was associated with T2D specifically in African Americans."
- Results: "Analyses of coding variants identified 44 variants associated with T2D, including three pLoF variants".
- Table 3 title: "PheWAS of two pLoF variants in MVP participants of European ancestry".
- Discussion: "8 variants on the X chromosome".
- Results: "OR = 5.21, 95% CI 4.94 to 5.49" for the top gPRS decile.
- Results: "MVP participants (n = 273,409)" with "African Americans (19.5%)".

## Deterministic Forensic Verification

Odds ratios. All 67 printed odds-ratio rows were run through the log-ratio confidence interval kernel with their printed P values: 13 rows of Table 3, 27 rows of Table 5 and 27 rows of Table 6. Every row returned REPRODUCED_CLEAN, with no containment, midpoint or confidence-interval/P-decision anomaly. All 67 are sealed as substantive checks. For each row, the audit also computed a Wald P value from the printed odds ratio and interval on the log scale, with a range over rounding bounds on the odds ratio and both interval limits. The printed P lies inside that range in all 67 rows. The paper states logistic regression, so the Wald test is the stated method.

Beta, standard error and P (Tables 1 and 2). The 38 printed rows were run through the normal-reference regression kernel. Thirty-seven lie within their rounding bounds. These rows print no confidence interval or t value, so they do not meet the routine's substantive-check requirement and are reported as explained in the examination inventory. One row returned REGRESSION_CI_STAT_IMPOSSIBILITY with a stat_p_mismatch anomaly. It is sealed as a finding, described below.

The finding. For the European block row chrX:56759371, the printed beta is 0.069, the printed SE is 0.013 and the printed P is 1.7E-08. The Novel column reads 0 and the previously reported SNP column lists X:57170781 with genes SPIN2A and FAAH2. The beta-over-SE ratio is 5.31, giving a two-sided normal P of about 1.1E-07. Rounding bounds of plus or minus 0.0005 on each printed value give a ratio between 5.07 and 5.56, and a P between 2.7E-08 and 3.9E-07. The printed P of 1.7E-08 lies below that whole range. The kernel returned the range [2.70e-08, 3.89e-07] and flagged a stat_p_mismatch.

Text and table checks. Table 1 prints beta 0.142, SE 0.025 and P 8.5E-09 for rs10305420, matching the text's P. exp(0.142) = 1.153, which rounds to the stated OR 1.15. The Discussion gives 8 X-chromosome variants. Table 2 flags seven novel rows in the trans-ethnic block and two in the African American block (chrX:67255974 and chrX:132597984). The Table 4 footnote case totals match the case counts in the Results text. The text's 72.1 percent European share and 19.5 percent African American share match the printed MVP percentages, and 273,409 is the printed MVP total.

Case counts in the captions. The Results text, the Table 4 footnote and the Figure 2 caption give 35,882 cases of peripheral artery disease. The Extended Data caption for the interaction Manhattan plots gives 5,882 cases with the same 161,348 controls. This is sealed as a second finding. With 35,882 cases the total is 197,230 (derived), equal to the totals for coronary heart disease and chronic kidney disease in that caption. The other five case counts agree in all four places.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the finding row, the printed P of 1.7E-08 corresponds to a beta-over-SE ratio of about 5.64. With the printed SE of 0.013, that ratio requires a beta of about 0.073. With the printed beta of 0.069, it requires an SE of about 0.0122. Neither value lies within the printed rounding of the printed statistics. The largest ratio that rounding allows is 5.56.

Sensitivity. Four benign explanations were checked. (1) Rounding: the bounds were exhausted, and the largest allowed ratio still gives a P above the printed value. (2) Degrees of freedom: two-sided t p-values for degrees of freedom from 1 to 10,000 at the widest bound are all at least 2.8E-08, so no choice of degrees of freedom reproduces 1.7E-08; the normal reference gives the smallest value. (3) Multiple-testing correction: corrections raise P, so they cannot lower it to 1.7E-08. (4) Averaging scheme: the Table 2 footnote and the Methods both state inverse-variance fixed-effects weighting, which a sample-size-weighted combination would not follow. A different combination would give a different P, but the per-ancestry and per-sex outputs needed to compute one (Supplementary Table 9) were not downloaded. None of the four reproduces 1.7E-08 from the printed beta and SE.

## Falsification Checks & Alternative Explanations

- table_footnotes_checked: The Table 2 footnote describes the ancestry-separated, sex-stratified analysis and the inverse-variance fixed-effects meta-analysis. It reports beta and SE as the effect estimate and its standard error. It does not describe a different P-value method for the European block.
- methods_quote: The Methods paragraph on the meta-analysis states the same fixed-effects inverse-variance method for the type 2 diabetes GWAS.
- Alternative explanations not excluded: a P value from a different output file than the printed beta and SE, or a P value from a combination method that the paper does not state. Neither is supported by the printed Methods. Resolving them would need Supplementary Table 9 and the meta-analysis output files, which were not downloaded.
- Headline impact: The row carries a Novel value of 0, so it does not contribute to the novel-variant counts in the abstract. The headline count is judged not affected.

Alternative test form. The Mplus-form z statistic (OR - 1) / (OR x SE) differs from the Wald statistic. Under that form, the printed P values for a subset of Table 3, Table 5 and Table 6 rows fall outside the rounding range. The paper names logistic regression, so the Wald statistic is the applicable form, and these rows are reported here for transparency. They are not presented as discrepancies.

## Limitations & Scope of Verdict

The verdict covers the printed values in Tables 1 to 6, the text values that correspond to them, and the cached JATS XML retrieved on 2026-12-26. It also covers the case counts printed in the figure captions. It does not cover the supplementary tables, the figure images, or any other version of the paper. The first finding is confined to one printed row; the second is confined to one caption.

Items recorded in the examination inventory and not sealed, with reasons:

- Novelty statements for X-chromosome loci. The text and Table 2 classify novelty in ways no kernel mode compares.
- Count of pLoF variants. The Results text gives three; the Table 3 title and blocks give two. Counts stated in prose have no kernel mode.
- Odds ratio 5.21 for the top gPRS decile. It is printed in the text only, with no P value.
- African American sample size. The text does not say whether the 19.5 percent share and the Table 1 figure of 56,150 describe the same population. The Extended Data caption gives 24,646 cases and 31,446 controls, which sum to 56,092 (derived) against 56,150 in Table 1; the paper does not say that the two counts describe the same analysis set.
- Supplementary material. Not downloaded.

The verdict does not assess whether the study design or the causal interpretation is correct.
