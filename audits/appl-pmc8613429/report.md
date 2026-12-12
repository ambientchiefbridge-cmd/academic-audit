# Audit Report: Naturalistic smartphone keyboard typing reflects processing speed and executive function.

- Work ID: `appl-pmc8613429`
- Track: `applied-econ`
- DOI: `10.1002/brb3.2363`
- PMCID: `PMC8613429`
- Journal: Brain and behavior

## Target Work & Canonical Source Anchors

- `pmc_pmc8613429` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8613429&retmode=xml` (SHA-256: `97c14ed15bc75f8e0f4a441930a3923fd096ea85fa47eacecf9fb96b1484fd43`)

The study is a small longitudinal comparison of 8 nonbipolar controls and 11 participants with bipolar disorder. Participants completed a smartphone version of the Trail Making Test part B (dTMT-B), and keyboard metadata was recorded during the same period. Table 1 reports the group characteristics, Table 3 reports likelihood-ratio comparisons between forward-fitted hierarchical models, and Table 4 reports the coefficients of the final models. The editorial dates in the cached metadata are received 2021-05-03, accepted 2021-08-31, and published 2021-10-06. Only the PMC JATS full text was used as the canonical source. The supplementary methods file listed in the precheck was not opened.

## Audited Claims & Verbatim Quotes

This audit checks the printed statistics that can be recomputed from other printed values. Four claims were tested.

1. The sex split in Table 1: the printed row reads "Gender (% Male) 3 (37.5) 3 (27.3) 1.000".
2. The age comparison in Table 1: the printed row reads "Age (mean (SD)) 46.12 (10.72) 47.09 (10.57) .847".
3. The likelihood-ratio comparisons in Table 3, which read "16.02 (3) .001" and "29.57 (2) < .001".
4. The Methods sentence that names the comparison procedure: "Forward-fitted hierarchical models, compared with the likelihood-ratio test, were built to examine the fixed effect of practice on dTMT-B time".

The Results sentence that accompanies Table 1 reads "There were no significant differences in age, gender, or mean number of dTMT-B tasks completed between the two groups". The main text does not name the test used for Table 1.

## Deterministic Forensic Verification

Each value below is either printed in the paper or derived by arithmetic from printed values. No value was read from a figure image.

- chk-1 (chi-square, 16.02 on 3 df, printed p .001): recomputed p = 0.00112, which prints as .001. Verified.
- chk-2 (chi-square, 29.57 on 2 df, printed p < .001): recomputed p = 3.8 x 10^-7. Verified.
- chk-3 (Fisher exact test on the sex split, printed p 1.000): the 2 x 2 table is 3 male and 5 female in controls (n 8) and 3 male and 8 female in the bipolar group (n 11). The female counts are derived as group size minus male count. Two-sided Fisher p = 1.000. The printed percentages recompute to 37.50% (3 of 8) and 27.27% (3 of 11), which print as 37.5 and 27.3. Verified.
- chk-4 (t test, printed p .847): the pooled-variance t computed from the printed means, SDs, and group sizes is -0.1963 on 17 df, giving p = 0.84667. Verified.

Two further arithmetic checks were run without a verdict code. First, minus two times the printed log-likelihoods gives deviances of 92.634, 76.614, and 47.046, which print as 92.63, 76.61, and 47.05. Second, the degrees of freedom match the Table 3 note: Model 1 to Model 2 adds three terms (diagnosis, HDRS-17 grand mean, HDRS-17 subject-centred), and Model 2 to Model 3 adds two terms (typing speed grand mean and subject-centred). Both agree with the printed df of 3 and 2.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for each check: printed summary values, then a derived test statistic, then a recomputed p-value, then a comparison at the printed number of decimals. The sensitivity of this path to rounding was bounded by computation, not by assertion.

For the chi-square checks, the printed deviances carry two decimals, so the difference between adjacent models lies between 16.01 and 16.03 for the first comparison. The corresponding p-values are 0.00112 to 0.00113. Using the printed log-likelihoods instead, twice the difference is 16.020, with bounds 16.018 to 16.022. Over the range of chi-square values on 3 df that print as .001 (p between 0.0005 and 0.0015), the statistic lies between 15.407 and 17.73. The printed 16.02 sits inside this window, and the printed p-value alone does not narrow the statistic further.

For the age comparison, rounding each printed mean and SD by plus or minus 0.05 gives a Student p-value between 0.8303 and 0.8629 under a corner search of 16 combinations. The printed .847 lies inside that range. The Welch variant gives p = 0.84731 at the printed values, which also prints as .847. The printed test variant is not stated, so both are reported.

## Falsification Checks & Alternative Explanations

Test variant for Table 1. The main text does not name the test for Table 1. For the age row, both the pooled-variance and Welch variants print as .847. For the dTMT-B row (printed .862, n 8 and 11), the pooled-variance p is 0.8628 and the Welch p is 0.8615. The pooled-variance value differs from the printed value by 0.0008, which is outside half a unit at three decimals, and lies within the rounding envelope of 0.8524 to 0.8732. This row was not counted as a check. The HDRS-17 row (printed .001) gives p = 0.00068 (pooled) or 0.00052 (Welch), which also prints as .001. It was not counted for the same reason.

Sex test. The uncorrected Pearson chi-square on the same 2 x 2 table gives p = 0.636. Only the Fisher exact variant reproduces the printed 1.000, so the printed value is consistent with Fisher's test and not with the uncorrected Pearson test.

Alternative explanation for the chi-square checks. A printed p of .001 could come from a different model specification if the deviances were taken from different fits. The deviance-to-log-likelihood conversion and the df agreement both support the printed models being the same fits, but this does not establish which model specification was used.

Discrepancies seen but not counted. In Table 4, the Model 3 rows for HDRS-17 grand mean and for median typing speed both read "0.189 <.001", which may be a copy or layout error. The Diagnosis row in Table 4 has two values where Model 1 omits the variable; the values were read as Model 2 (-0.036, p .604) and Model 3 (-0.180, p .001), which agrees with the text ("b = -0.180, p = 0.001"). Table 1 contains the header "HDRS-17 (mean SD))". Table 2 reports a lower confidence bound of -1.38 for an intraclass correlation of 0.14, which cannot be checked without raw data.

Crossref and citation lookups in the precheck returned an HTTP 429 response for the reference list, so the citation integrity leads were not completed.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of four printed statistics and the two chi-square deviance checks. It does not evaluate the modelling choices, the random-effects structure, or the interpretation of the coefficients. The mixed-model estimates and the marginal and conditional R-squared values in Table 4 cannot be recomputed from printed values because standard errors and raw data are not printed. The sample is small (8 and 11 participants), and the statistics from it carry wide uncertainty that this audit does not quantify beyond the rounding bounds given above.

The supplementary methods file was not opened and may name the test used in Table 1. No raw data, code, or registry record for this study was available to the audit. The overall verdict of REPRODUCED_CLEAN rests on four checks that were each verified against printed values, which meets the two-check minimum for that verdict.
