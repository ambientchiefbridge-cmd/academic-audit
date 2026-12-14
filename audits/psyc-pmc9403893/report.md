# Audit Report: Adoption of mobile health services using the unified theory of acceptance and use of technology model: Self-efficacy and privacy concerns.

- Work ID: `psyc-pmc9403893`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2022.944976`
- PMCID: `PMC9403893`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc9403893` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9403893&retmode=xml` (SHA-256: `b07d7d6e55a06f232b584bd5ec8ad9c929850531802f5dd3d0397b36b116db46`)

The target is a 2022 research article in Frontiers in Psychology. It reports a questionnaire survey of mHealth users in China and extends the unified theory of acceptance and use of technology model with self-efficacy and privacy concerns as predictors of intention to adopt. The editorial metadata record receipt on 2022-05-16, acceptance on 2022-07-15, and publication on 2022-08-11. Section 3 states that a total of 386 valid questionnaires were retained, and Table 3 prints the demographic sample as N = 386. The canonical source is the PMC JATS XML record for PMC9403893, retrieved from the NCBI E-utilities efetch endpoint and hashed as listed above. The XML contains eight tables and four figures. The four figures were not used for any value in this audit, and no path coefficient or significance level was read from a figure image. The precheck recorded one supplementary item; it was not retrieved, and no value in this report depends on it.

## Audited Claims & Verbatim Quotes

The audit tested the printed values in four places: the sample size and its partitions (Tables 3 and 4), the confirmatory factor analysis fit reported in the Results text, the two structural model fits in Table 8, and the latent-variable correlation matrix in Table 7. The reliability and validity values in Table 6 were recomputed as derived quantities. The quotes below were extracted with the desk.py quote command and are verbatim from the XML.

- Sample size: "A total of 386 valid questionnaires were retained, with a valid rate of 70.6%."
- Confirmatory factor analysis: "the CFA model fitting index is χ 2 = 1274.863, d.f. = 474" (printed RMSEA = 0.066, sample of 386 implied by the sample statement above).
- Structural model before revision, Table 8: "Before correction 1487.573 480 3.099 0.799 0.766 0.898 0.899 0.074".
- Structural model after revision, Table 8: "After correction 692.082 286 2.42 0.872 0.843 0.943 0.944 0.061".
- Sex partition, Table 3: "Male 182 47.2" and "Female 204 52.8".
- Use-status partition, Table 4: "Used 297 76.9", "Used to use, not use anymore 40 10.4", and "Never used 49 12.7".
- Software statement for the structural model: "AMOS24.0 was used for the path analysis of the structural equation model."
- Discriminant validity statement: "the square root of AVE of other constructs was significantly larger than the correlation coefficient between this construct and other constructs."

## Deterministic Forensic Verification

Six checks were sealed: three RMSEA checks, two count-partition checks, and one positive-semidefinite check on the correlation matrix. Each check uses only printed values as inputs. The recomputed quantities are derived by the kernel or by hand from the printed inputs, and each is labelled as derived below.

| Check id | Kernel mode | Printed inputs | Recomputed (derived) | Printed value | Verdict |
|---|---|---|---|---|---|
| chk_cfa_33item_rmsea | sem_cfa_fit_consistency | chi2 1274.863, df 474, N 386 | RMSEA 0.06625 (N-1), 0.06616 (N) | 0.066 | REPRODUCED_CLEAN |
| chk_structural_before_rmsea | sem_cfa_fit_consistency | chi2 1487.573, df 480, N 386 | RMSEA 0.07384 (N-1), 0.07374 (N) | 0.074 | REPRODUCED_CLEAN |
| chk_structural_after_rmsea | sem_cfa_fit_consistency | chi2 692.082, df 286, N 386 | RMSEA 0.06073 (N-1), 0.06065 (N) | 0.061 | REPRODUCED_CLEAN |
| chk_t3_sex_partition | contingency | 182 + 204 = 386 | 47.1503 and 52.8497 | 47.2 and 52.8 | REPRODUCED_CLEAN |
| chk_t4_use_status_partition | contingency | 297 + 40 + 49 = 386 | 76.9430, 10.3627, 12.6943 | 76.9, 10.4, 12.7 | REPRODUCED_CLEAN |
| chk_t7_correlation_psd | correlation_matrix_forensics (psd_feasibility) | seven-by-seven off-diagonal values of Table 7 with unit diagonal | minimum eigenvalue 0.18075 | not printed | REPRODUCED_CLEAN |

The chi-square over degrees of freedom ratios were also recomputed. The CFA value is 2.6896 (derived), which rounds to the printed 2.690. The structural before value is 3.0991 (derived), which rounds to the printed 3.099. The structural after value is 2.4199 (derived), which rounds to the printed 2.42.

Table 6 values were recomputed as derived quantities and not counted as checks, because the kernel has no average-variance or composite-reliability mode. Average variance extracted equals the mean of squared standardized loadings, and composite reliability equals the squared sum of loadings divided by that quantity plus the sum of error variances. Recomputed AVE values are 0.6913 (EE), 0.5740 (PE), 0.5345 (SN), 0.7877 (PUB), 0.6964 (SE), 0.7263 (PC) and 0.6881 (IA), which agree with the printed three-decimal values of 0.691, 0.574, 0.535, 0.788, 0.696, 0.726 and 0.688 once each loading is allowed its printed rounding band of plus or minus 0.0005. Recomputed composite reliability values are 0.9179, 0.8706, 0.8487, 0.9174, 0.9195, 0.9298 and 0.9168 for EE, PE, SN, PUB, SE, PC and IA, which agree with the printed 0.918, 0.871, 0.849, 0.917, 0.920, 0.930 and 0.917 under the same propagation. The square-root-of-AVE diagonal entries of Table 7 were checked against the AVE rounding bands and all seven are consistent with them. The minimum and maximum standardized loadings in Table 6 (0.538 and 0.922) match the range stated in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The RMSEA recomputation uses the printed chi-square and degrees of freedom, with the sample size of 386 taken from the Table 3 header and the Section 3 sample statement. The kernel computes two denominators, N minus one and N, and both are reported. For each printed RMSEA, the sample size that would reproduce the printed value within its rounding band was also computed (derived). Half a unit in the third decimal place gives a band of plus or minus 0.0005 around each printed value.

For the confirmatory factor analysis, the printed RMSEA of 0.066 requires a band of 0.0655 to 0.0665. That band is reproduced for any sample size from 383.1 to 394.8 (derived). The sample size of 386 falls inside this range. For the structural model before revision, the printed 0.074 requires a band of 0.0735 to 0.0745, reproduced for sample sizes from 379.2 to 389.6 (derived). For the structural model after revision, the printed 0.061 requires a band of 0.0605 to 0.0615, reproduced for sample sizes from 376.4 to 388.9 (derived). Each range contains 386, so the printed RMSEA values are consistent with the stated sample under either denominator.

The counterfactual question for the contingency checks is whether the printed percentages would survive a different denominator. For the sex partition, a denominator of 386 gives 47.1503 and 52.8497. Both printed values reproduce under the denominator of 386 stated in the table header. For the use-status partition, the printed values 76.9, 10.4 and 12.7 also reproduce under a denominator of 386. This audit did not search other denominators for either partition.

The correlation matrix check treats the printed off-diagonal values as correlations and sets the diagonal to one. The diagonal entries printed in Table 7 are square roots of average variance extracted and were not used as correlations. The precheck pipeline flagged this table as non-positive-semidefinite, but that flag is a parsing artifact of the lower-triangular layout and is not reproduced when the rows are read with the diagonal in the final position. With the correct layout the minimum eigenvalue is 0.18075 (derived).

## Falsification Checks & Alternative Explanations

Several alternative explanations were considered for each check. The first is that the Results text describes the confirmatory factor analysis and Table 8 describes the structural model. The two sets of fit indices are therefore separate models, and the text values are not contradicted by Table 8. The CFA check uses the text values, and the two structural checks use Table 8 values.

The second alternative is that the RMSEA was computed with a different sample size than 386. Both the N minus one and N denominators reproduce every printed RMSEA, and the ranges given above show that the printed values are consistent with the stated sample under either denominator. A third alternative is a different chi-square scaling or correction. Table 8 prints chi-square and degrees of freedom directly, and the ratio column reproduces from them, so no separate correction was assumed.

The fourth alternative concerns the Table 5 percentages. The header of Table 5 reads "Perc of cases (N = 386)". The printed percentages for the multiple-response items reproduce with a denominator of 297 (the count of respondents who reported use in Table 4) for the Table 5 services and ways-of-use cases. The ways-of-use response percentages reproduce with a denominator of 633, which is the sum of the response counts once the Pharmaceutical e-commerce App row is read with its printed values of 12 and 1.9 percent. The reasons-for-not-using percentages reproduce with a denominator of 41 for the cases column and 90 for the response column. Neither 41 nor 297 equals the 386 stated in the header, and 41 does not match any count printed in Table 4, which lists 40 and 49 for the two non-use categories. These denominators are not disclosed in the paper. Because the mismatch disappears under the alternative denominators, it is reported here as a discrepancy and was not counted as a finding.

The fifth alternative concerns the discriminant validity statement. The text states that the square root of AVE of each construct exceeds its correlation with the other constructs. In Table 7, the correlation between performance expectancy and subjective norm is printed as 0.764. The printed square-root-of-AVE diagonal entries are 0.758 for performance expectancy and 0.731 for subjective norm, so this correlation exceeds both entries. The two rounding bands do not overlap with 0.764. This is a validity-criterion result rather than an arithmetic impossibility, so it was not counted as a kernel finding. It is reported here as a discrepancy between the statement in the text and the printed matrix. All other pairs in Table 7 satisfy the criterion on the printed values.

The sixth alternative is that the sample partitions in Tables 3 and 4 are not based on the same 386 respondents. Table 4 prints 297 users, 40 former users and 49 non-users, which sum to 386. The age, education and profession partitions of Table 3 also sum to 386 (161, 133, 84 and 8; 22, 49, 250 and 65; 132, 21, 88, 35, 58, 26, 15 and 11). These partitions were checked for sums and were not separately counted as contingency checks.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the six checks listed in the Deterministic Forensic Verification section, each of which has a printed input set and a recomputed value within its rounding band. The verdict does not assess the validity of the survey instrument, the sampling procedure, the choice of an extended UTAUT model, the handling of common method variance, or the causal reading of the path coefficients. The Harman single-factor test result and the path coefficients in Figures 3 and 4 were not recomputed. The figures were not read as data. The raw questionnaire responses and the AMOS input files were not available to this audit.

The sample size of 386 is taken from the printed text and table headers. The paper does not print the sample size next to the CFA or the structural model fit statistics, so the RMSEA checks assume that these fits used the full sample of 386 respondents. The ranges given in the counterfactual section show which alternative sample sizes would reproduce each printed value. Those ranges are derived and do not establish which sample size the authors used.

The discrepancies described in the falsification section are reported but not counted. They concern the denominator labels of Table 5, the undisclosed denominator of 41 in the reasons table, and the discriminant validity statement for one pair of constructs. Any future review of this article should read them from the source rather than from this summary. Within the scope described here, all printed values that were recomputed reproduce within rounding.
