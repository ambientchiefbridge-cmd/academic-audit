# Audit Report: Understanding the Home Math Environment and Its Role in Predicting Parent Report of Children's Math Skills.

- Work ID: `psyc-pmc5179117`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0168227`
- PMCID: `PMC5179117`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC5179117, cached locally and pinned by SHA-256 `7a2ccc399277cd30fe7268566bbd9f08a590075fb874db9448c153dee4c4931b`. The article is an open-access psychology study by Hart, Ganley and Purpura in PLoS ONE. The printed final sample is 339 parents of children aged 3 to 8, recruited through Mechanical Turk after 16 of an initial 355 participants were dropped (both printed). The XML metadata give a received date of 2016-03-09, an acceptance date of 2016-10-31 and a publication date of 2016-12-22. The 236-day turnaround was derived from the first two dates and matches the value recorded in the metadata. The XML contains five tables and six figures.

Tables 1 through 4 were transcribed from the JATS markup. No figure image was opened, so no value in this report was read from a figure. Structural path coefficients, the Mplus output and the S1 data file were not used, because the supporting-information files were not retrieved into the cache. The precheck reference screen returned HTTP 429 from the external citation service, so no reference-level retraction result is reported here.

## Audited Claims & Verbatim Quotes

The audit covers four groups of printed statements. The first concerns the analytic sample. The text reads: "Therefore, the final sample size for analysis was n = 339." The second concerns item-level descriptive statistics in Table 1, where the row for "Identify names of written numbers" lists a mean of 4.16 and an SD of 1.50 under a response range of 1 to 6 (the Table 1 footnote reads "N = 339. Range of responses = 1-6."). The third concerns the correlation matrix in Table 4, whose footnote reads "In a bifactor model, the factors are set to be orthogonal." The fourth concerns model fit. The measurement model is reported as "χ 2 (627) = 1161.34", with "RMSEA = .050 (90% CI = .046 - .055)". The final structural model is reported as "χ 2 (391) = 827.19", with "RMSEA = .054 (90% CI = .052 - .063)". Table 2 contains the row "Bifactor: Direct, Indirect & Spatial", with chi-square 2542.20, df 777 and RMSEA .082.

## Deterministic Forensic Verification

Seven checks were run with the repository kernel. Every printed input is taken from the paper; every derived quantity is computed from those inputs by the kernel.

1. GRIMMER on "Identify names of written numbers" (printed mean 4.16, SD 1.50, n 339, scale 1 to 6). Integer score sums of 1409 to 1411 reproduce the printed mean. The sum 1409 gives an exact SD of 1.4963 (derived), which rounds to 1.50. Verdict: REPRODUCED_CLEAN.
2. GRIMMER on "Recite numbers in order" (printed mean 4.53, SD 1.52, n 339). Sums 1534 to 1537 reproduce the mean; sum 1534 gives an SD of 1.5157 (derived). Verdict: REPRODUCED_CLEAN.
3. GRIMMER on "Draw maps" (printed mean 2.85, SD 1.47, n 339). Sums 965 to 967 reproduce the mean; sum 965 gives an SD of 1.4656 (derived). Verdict: REPRODUCED_CLEAN.
4. Positive semi-definiteness of the 11 by 11 correlation matrix in Table 4, read at two decimals. The smallest eigenvalue is 0.4309 (derived), so no rounding box around the printed entries contains an infeasible matrix. The required perturbation is 0.000 (derived). Verdict: REPRODUCED_CLEAN.
5. RMSEA for the measurement model, from chi-square 1161.34, df 627 and N 339. The recomputed value is 0.05014 with denominator N, or 0.05021 with N-1 (both derived). The printed .050 differs by 0.00014. Verdict: REPRODUCED_CLEAN.
6. RMSEA for the final structural model, from chi-square 827.19, df 391 and N 339. The recomputed value is 0.05737 with denominator N, or 0.05745 with N-1 (both derived). The printed .054 differs by 0.00337, which is below the verifier's 0.015 materiality threshold. Verdict: REPRODUCED_CLEAN, with the discrepancy noted below.
7. RMSEA for the bifactor three-factor row of Table 2, from chi-square 2542.20, df 777 and N 339. The recomputed value is 0.08186 (derived), against a printed .082. Verdict: REPRODUCED_CLEAN.

Across the eight Table 2 rows, every printed RMSEA equals the N-denominator value rounded to three decimals (8 of 8, derived), while the N-1 denominator matches 5 of 8.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram compares each printed RMSEA with the value recomputed from the printed chi-square, degrees of freedom and sample size. The mechanism is RMSEA = sqrt((chi-square - df) / (df x N)). Rounding the printed chi-square to two decimals moves the RMSEA by less than 0.00001 (derived), so rounding of the chi-square does not account for the gap in the final structural model.

Sample-size sensitivity is the main open parameter. The text does not state the N used for each structural model, and Table 3 footnote reports n values of 339, 338, 333 and 315 for different variables. With chi-square 827.19 and df 391, the RMSEA is 0.05951 at N 315, 0.05788 at N 333 and 0.05737 at N 339 (all derived). None of these values equals the printed .054. Holding N at 339, a chi-square of about 777.5 with df 391 would reproduce .054, and holding the chi-square at 827.19, a df of 416 would reproduce it (both derived). Neither alternative is reported in the paper. The printed .054 also lies at the lower end of the printed 90% interval (.052 to .063), while the recomputed value 0.05737 is close to the interval midpoint of 0.0575 (derived).

## Falsification Checks & Alternative Explanations

Each check carries the methods sentence that defines its inputs. The GRIMMER checks rely on the statement that the final sample is n = 339. The correlation-matrix check relies on the statement that the bifactor factors are forced to be orthogonal, which is why the factor-to-factor entries in Table 4 are printed as .00. The RMSEA checks rely on the statement that model fit was evaluated with chi-square, RMSEA and related indices, and the structural checks rely on the statement that child and parent gender and child age were covariates.

Three benign explanations were considered for the structural-model gap. The first is a different sample size for that model, which the sensitivity analysis above covers and which does not reproduce .054. The second is a different chi-square scaling, such as a robust estimator, which would change the chi-square and not only the RMSEA; the Mplus code that would settle this is in the supporting information and was not available, so this explanation remains open. The third is a transcription difference in the point estimate, which cannot be tested from the printed text alone.

Several percentage-to-count pairs also do not agree with the stated sample size. The participant paragraph reports "66.34% female ( n = 235)". Under N = 339, 235 corresponds to 69.32% (derived), a difference of about 3 points. The paragraph also reports "6.30% (n = 22)", where 22 of 339 is 6.49% (derived). The parent-gender mean of 1.67 in Table 3 (n = 338) is also not consistent with 235 coded as female: if code 2 denotes female, as the child-gender mean of 1.55 is consistent with the 187 girls reported in the text under the same assumption (derived), then 235 of 338 would give a mean of 1.70 (derived). The coding of both variables is not stated in the paper, so this comparison is not counted. In Table 1, 20 of the 23 items in the final model have a printed percentage that equals an integer count out of 339 at two decimals (derived). The items "Identify names of written numbers" (6.20), "Recite numbers in order" (7.12) and "Draw plans for houses, forts, castles, or other buildings or layouts" (28.94) do not, and the nearest integer counts give 6.19, 7.08 and 28.91 (derived). These differences are small, and the denominators for those columns are not stated, so they are recorded as discrepancies rather than defects.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to seven checks: three item-level GRIMMER checks, one positive semi-definiteness check on Table 4, and three RMSEA recomputations. It does not verify the structural path coefficients, the explained-variance figures, the CFI, TLI or SRMR values, the parent math anxiety and ANS measures, or the raw data. None of these can be recomputed from the printed summaries alone, and the S1 data and Mplus files were not in the cache.

Four discrepancies are reported and not counted: the structural-model RMSEA point estimate (.054 against a recomputed 0.05737), the participant percentage of 66.34% against 69.32% for n = 235, the percentage of 6.30% against 6.49% for n = 22, and three Table 1 percentages that do not match an integer count out of 339. These discrepancies are for human review and do not change the verdict on the checks that were run. The audit scope excludes figure images, supplementary files and reference-level retraction screening. The verdict describes only the printed numbers in this article.
