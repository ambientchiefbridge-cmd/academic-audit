# Audit Report: Psychopathology profiles and longitudinal correlates of nonsuicidal self-injury in youth: a machine-learning approach.

- Work ID: `ml-pmc12923860`
- Track: `ml-compbio`
- DOI: `10.1038/s41398-026-03832-x`
- PMCID: `PMC12923860`
- Journal: Translational psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc12923860` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12923860&retmode=xml` (SHA-256: `117b304728c45e3bdb103719f54290e5cf89be6ac92ea7ab372f444fc858f2f3`)

The target is a 2026 Translational Psychiatry article that uses the Brazilian High-Risk Cohort Study. It derives two psychopathology-based profiles among 244 youth who reported nonsuicidal self-injury (NSSI) at the second follow-up, from an analytic sample of 1,345 participants: 117 in the High Psychopathology Profile group (Group 1), 127 in the Low Psychopathology Profile group (Group 2), and 1,101 in the comparison group. The analysis combines self-organizing maps with k-means for profile derivation, and logistic regression, elastic net and random forest for predicting group membership.

The canonical source is the PMC JATS XML. Before extraction I confirmed that the cached file hashes to the snapshot value above and that its article title matches the work title. The automated precheck counted two tables and four figures and reported no flagged leads in its fabrication, NHST, GRIM, random-number and language sweeps. Its citation-integrity lookup returned HTTP 400, so the reference list was not checked. The four PMC S3 figure images and the supplement were not used for any value reported here.

## Audited Claims & Verbatim Quotes

The audit covers the sample-size sentence in the Methods, the sex and site comparisons in Table 1, the SDQ, SMFQ and NSSI totals in Table 2, and the Table 1 footnote naming the test. Quotations are the source locators returned by `desk.py quote`, which contain spaces around punctuation from the JATS extraction.

1. Sample composition (Methods, `Sec2`): "Of these, 244 (18.1%) reported NSSI and 1 101 (81.9%) did not." Printed values 244 and 1,101 sum to the analytic sample of 1,345.
2. Table 1, sex row (`Tab1`): "Sex Assigned at Birth (Female) , n (%) 494 (45%) 70 (60%) 50 (39%) 0.003".
3. Table 1, site row (`Tab1`): "Site (São Paulo) , n (%) 546 (50%) 55 (47%) 78 (61%) 0.021".
4. Table 1 footnote (`Tab1`): "a Fisher’s exact test for categorical variables (Site, High-risk Strata, Sex, Ethnicity, Mother’s Education Level)."
5. Table 2, NSSI total (`Tab2`): "NSSI Total Score , M (SD) 0 6.22 (7.87) 3.74 (5.13)".
6. Table 2, SDQ total (`Tab2`): "SDQ Total Score , M (SD) 11.67 (7.38) 20.21 (5.44) 8.13 (4.13)".

## Deterministic Forensic Verification

Six checks are recorded in `proof.json`. Five are consistent with the printed values. One is not.

- Check c5 (`contingency`) tests the sex-by-group counts in Table 1. Female counts are the printed values and male counts are the complements of the printed group sizes. The uncorrected chi-square (df 2) is 11.77 with p = 0.00278. Exact enumeration over the same margins also gives p = 0.00278. The printed 0.003 is consistent. Female percentages recompute to 44.87, 59.83 and 39.37, which print as 45, 60 and 39.
- Checks c1 to c4 (`grim`) test four Table 2 means against integer totals. For n = 117 the printed NSSI mean 6.22 admits only the total 728. For n = 127 the printed NSSI mean 3.74 admits only 475. For n = 117 the printed SDQ mean 20.21 admits 2364 or 2365. For n = 127 the printed SMFQ mean 7.33 admits only 931. All four are arithmetically feasible.
- Check c6 (`nhst`, chi-square form) tests the printed Site p-value. The chi-square statistic from the printed Site counts is 6.9894 with df 2, giving p = 0.0304. Exact enumeration of the Fisher-type test named in the footnote gives p = 0.0302. A 60,000-draw permutation check of the chi-square statistic gave about 0.031. The printed 0.021 has a rounding band of [0.0205, 0.0215), which excludes all three recomputed values. Both recomputed values lie below 0.05, so the significance decision is unchanged. This is recorded as a minor drift, provisional.

Values that were recomputed but not recorded as checks are listed here so that they can be verified. All nine Cohen h values in Table 1 reproduce at two decimals (for example, Site Group 2 versus comparison: 0.2386, printed 0.24). Cohen d values in Table 2 were recomputed with an n-weighted pooled SD, the formula that reproduces the printed comparison-group values. SDQ Group 1 versus comparison gives 1.183 (rounding bounds 1.181 to 1.185; printed 1.18). SDQ Group 2 versus comparison gives -0.498 (bounds -0.499 to -0.496; printed -0.50). SDQ Group 2 versus Group 1 gives -2.515 (bounds -2.520 to -2.511; printed -2.51). The central value rounds to -2.52, but the bounds include -2.51, so the printed value is consistent within input rounding. SMFQ and NSSI differences also fall within their bounds.

One Table 1 p-value is not recorded as a check. The printed p-value for the High-risk Cohort Strata row is 0.002. Its chi-square p is 0.00157, which rounds to 0.002, while exact enumeration gives 0.00114, which rounds to 0.001. Because the two methods disagree about whether the printed value reproduces, I did not count it. It is reported here for the reviewer.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three-stage path used here: printed counts and means from the paper, the recomputation step, and the comparison with the printed value. No printed value was altered to test sensitivity. The sensitivity question for the Site p-value is which computation, if any, yields 0.021 from the printed counts. The chi-square test gives 0.0304, the exact test gives 0.0302, and the permutation check gives about 0.031. None of these reproduces 0.021, so no alternative test on the printed counts was identified that does.

The sample sizes used as denominators are printed values (1,101, 117 and 127), and the 1,345 total is their sum. The percentages in the sex and site rows are derived from those counts. The h and d effect sizes are derived from printed means, SDs and counts. No value was read from a figure image; the Figure 1 to Figure 4 images were not used for any number in this report. The counterfactual statements for the GRIM checks are integer-total arithmetic, not inference about the underlying data.

## Falsification Checks & Alternative Explanations

For the Site p-value, I considered four explanations that would make the printed value consistent with the printed counts. First, a different test on the same table could produce 0.021. The chi-square test, exact enumeration and the permutation check did not. Second, the group totals could differ in the analysis if some participants were excluded from the Site comparison. The Site row totals (546 plus 555, 55 plus 62, and 78 plus 49) equal the printed group sizes, so no exclusion is visible in Table 1. Third, the Methods sentence "All analyses were adjusted for age, sex assigned at birth, site, and SES" could describe a different p-value computation. Site cannot be adjusted for itself, and no adjusted Table 1 test is described, so this explanation is not supported by the text. Fourth, the printed value could come from a different data cut that is not described in the paper. This cannot be tested from the article alone, and the supplementary tables were not accessed.

For the GRIM checks, the alternative is that the reported totals are not integer sums, for example if a score were averaged or prorated. The methods describe the SDQ, SMFQ and NSSI measures as item-level scales, but the scoring rules for the prorated or imputed scores are in the supplement, which was not accessed. This alternative is noted, not tested.

The Table 2 comparisons use Cohen d with a pooled SD. Using an unweighted pooled SD would change some d values. The printed comparison-group d values match the n-weighted formula, so the weighted formula is the one used here.

## Limitations & Scope of Verdict

This verdict covers only the printed Table 1 and Table 2 values, the Methods sample-size sentence, and the Table 1 footnote. The machine-learning results (logistic regression AUC 0.55, elastic net AUC 0.72, random forest AUC 0.73, with confidence intervals) depend on bootstrap resampling, multiple imputation, stability selection and test-set splits that are not reproducible from the article text alone, so they were not checked. The SOM and k-means partition, the silhouette value of 0.31, and the GEE trajectory models were not recomputed. The supplementary tables and the S3 figure set were not accessed, and no re-execution was performed.

The finding is a minor drift in one printed p-value. It does not change the significance decision at 0.05 under either recomputed test, and it does not bear on the predictive or profile analyses. It is provisional because the printed value could derive from an analysis detail that the article does not describe. The three other Table 1 p-values checked are either consistent (sex) or unresolved (strata, not counted). The Methods statement about covariate adjustment is ambiguous with respect to Table 1 and is noted here as a reading choice.

Reviewer downgrade (Opus review): the overall verdict is REPRODUCED_CLEAN and rests only on the checks that reproduce. The printed Site p-value (0.021 against a recomputed 0.030 to 0.031) was moved out of the verdict. Both values lie below 0.05. The Methods say all analyses were adjusted for age, sex, site and SES, so a covariate-adjusted test that the paper does not describe could explain the gap. It remains an unresolved discrepancy for the reader.
