# Audit Report: The effects of an afterschool STEM program on students' motivation and engagement

- Work ID: `educ-pmc6310368`
- Track: `education-policy`
- DOI: `10.1186/s40594-017-0065-4`
- PMCID: `PMC6310368`
- Journal: International journal of STEM education

## Target Work & Canonical Source Anchors

- `pmc_pmc6310368` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6310368&retmode=xml` (SHA-256: `c974cb215648b6c9c91f6a19f87b87cf1bb9d7cc26fb2356916f314459728ed3`)

The study compares 19 Studio STEM participants with 102 classmates who did not take part, on science motivation beliefs (attainment value, interest value, utility value, competence beliefs, and college plans), at two time points (December 2011 and May 2013). A separate qualitative analysis covers 14 participants in one spring 2013 unit. The quantitative comparisons are printed in Table 3 (before the program) and Table 4 (after the program), each with mean, standard deviation, n, t, df and p. Tables 1 and 2 print reliability coefficients (alpha) and item examples; those values cannot be recomputed from the printed information. The precheck found no supplementary file for this work.

## Audited Claims & Verbatim Quotes

The Results text reports nine t statistics with degrees of freedom and two-tailed p-values. Five use df 101, from paired-samples comparisons of the non-participants across the two time points. Four use df 18, from paired-samples comparisons of the participants. Each was extracted with the quote tool. One of the df 101 sentences reads: "science attainment value ( t (101) = 2.10, p = .039), science interest value ( t (101) = 2.29, p = .024), and science utility value ( t (101) = 3.33, p = .001) significantly decreased over time".

The Methods state the test design in these words: "computing separate paired-samples t tests for the Studio STEM participants and again for the non-participants". The Results also describe the Table 3 and Table 4 comparisons as "independent samples t tests", without naming a variance assumption. The Table 3 and Table 4 values were read from the table text in the cached JATS XML, not from a figure. Figure 1 was not read.

## Deterministic Forensic Verification

Nine nhst checks were run on the printed Results t statistics. For each, the two-tailed p was recomputed from the printed t and df, the printed t was widened by half a unit in its last printed place, and the resulting p range was compared with the printed p range (half a unit in its third decimal). All nine ranges overlap their printed p ranges. The recomputed p at the printed t values are 0.03822 (t = 2.10, df 101), 0.02410 (2.29), 0.00121 (3.33), 0.07327 (1.81), 0.58901 (-0.542), 0.20933 (t = -1.302, df 18), 0.56449 (0.587), 0.88243 (-0.150) and 0.03950 (-2.22). Every printed statistic and p is printed; every recomputed p and range is derived.

Tables 3 and 4 were recomputed from the printed means, standard deviations and sample sizes (n = 19 and n = 102). The printed df of 119 equals 19 + 102 - 2, which is the pooled-variance df. Under the pooled-variance t, none of the ten printed t values reproduce within rounding bounds. The pooled t values are: Table 3, college plans -0.271, attainment value 2.888, interest value 1.408, utility value 1.894, competence beliefs 1.393; Table 4, college plans 1.761, attainment value 2.925, interest value 2.538, utility value 3.379, competence beliefs 3.161. Under Welch's unequal-variance t, nine of the ten printed values reproduce within bounds. The exception is Table 3 college plans, where the printed t is -0.11 and the Welch point value is -0.229 (bounds -0.263 to -0.196). The Welch df computed per row range from 22.3 to 70.9, not 119. These Welch and pooled values are derived; the means, SDs, ns, t and p are printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 4 college plans, the printed means differ by 0.53 (5.84 - 5.31). The pooled standard error from the printed SDs is 0.3009, giving t = 1.761 and a two-tailed p of 0.0807 at df 119. The printed t of 3.07 would require a standard error of 0.173 (0.53 / 3.07) for the same difference, or a mean difference of 0.924 at the pooled standard error. Rounding the means and SDs across their printed bounds moves the pooled t only between 1.721 and 1.802, which does not reach 3.07. Under Welch the same row gives t = 3.087 (bounds 3.009 to 3.166) and p = 0.0029, which reproduces the printed t and p. For Table 3 college plans, the printed t of -0.11 would require a mean difference of about 0.028 at the pooled standard error, against a printed difference of 0.07. These sensitivity values are derived; they are not asserted as the source of the printed values.

## Falsification Checks & Alternative Explanations

The first alternative is that the authors used Welch's unequal-variance t for Tables 3 and 4. The text says only "independent samples t tests", so this alternative is not ruled out. Under it, nine of ten rows reproduce within rounding, and most printed p values sit closer to the Welch-df values than to the df 119 values. The printed df column still matches the pooled test, so the t and df columns disagree with each other. This mismatch disappears under a plausible test scheme the paper does not rule out, so it is reported here and not counted.

A second alternative is that the printed df 119 is correct and the printed t values carry transcription errors. Table 3 college plans does not reproduce under either scheme, which is consistent with a single-cell transcription error in one of its printed means or SDs. That is a possibility only; the printed values do not establish it. Not counted.

One Results p-value does not reproduce. The utility-value comparison reads t(18) = -0.228, p = .882. The recomputed p is 0.8222, with a rounding range of 0.8218 to 0.8226, and the printed p range is 0.8815 to 0.8825. The significance decision is unchanged, because both values are above .05. Per the audit rules this is a p mismatch that does not change the decision, so it is not counted. The printed p equals that of the adjacent interest-value comparison (t(18) = -0.150, p = .882), which is consistent with a copied cell, but that is not established.

Whole-row duplication was checked for Tables 3 and 4 and found absent; no row repeats another row's values. Under the pooled test, the Table 4 college-plans row would change a significance decision (printed p .003, pooled p 0.0807). It is stated here because it would matter if the pooled test were the intended one, but it is not counted because Welch reproduces it.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the nine Results t statistics that are internally consistent as t, df and p triples under a two-tailed test. It does not establish which t test produced Tables 3 and 4, and the table discrepancy described above is excluded from the verdict by the audit rules. Not audited: Figure 1 values (not read), Tables 1 and 2 alpha coefficients (no item-level data), the qualitative interview coding (not recomputable), the raw questionnaire data (not available), and supplementary material (none found). The percentages in the text, including the 87.5 percent response rate and the 81.2 percent inter-rater reliability, are printed without their denominators or raw counts and were not verified. No claim in this report concerns intent or the conduct of the authors.
