# Patient characteristics associated with frequent telehealth utilization in 2022

![Mechanism of the three-group comparison](diagrams/mechanism.svg)

This audit covers the two tables and the Results text of the short communication by Marshall and colleagues on frequent telehealth use at a national virtual integrated practice. The checks recompute only quantities the paper prints: group sizes, percentages, group means, the significance markers in Table 1, and the diagnosis shares in Table 2. The regression coefficients, the model specification, and the results marked "data not shown" cannot be recomputed from the published text.

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full-text XML for PMC11388715 (source id pmc_pmc11388715), retrieved from NCBI eutils and recorded in source_snapshot.json with SHA-256 12e936722edec1bcb2753a2a79e85be961d802ac299bc58f427896835c004044. The published article is in Preventive Medicine Reports under DOI 10.1016/j.pmedr.2024.102871. The study is a cross-sectional comparison of 17,941 commercially insured adults aged 18 or older who had at least one video visit in 2022 at one national virtual integrated medical and behavioral health practice. Visits were grouped as one visit (minimal use, N = 8,284), two to four visits (some use, N = 6,358), and five or more visits (frequent use, N = 3,299). Precheck found two tables, no figures, one supplement file, and no trial registration identifiers. The Methods state that group comparisons used unpaired, two-tailed t-tests and that frequent use was modelled with ordinary least squares.

## Audited Claims & Verbatim Quotes

The Methods state the test family used for the unadjusted comparisons. The quote is taken from the verified JATS source: "We performed unpaired, two-tailed t-tests to assess unadjusted differences between the patient groups." The Methods also state the threshold: "We considered statistically significant findings to have a p-value of less than 0.05."

The Results text claims that frequent users were less likely to live in a mental health professional shortage area, with the wording "less likely to live in mental HPSAs (18.5 % vs. 20.5 %, p < 0.05)." This is a printed p-value claim and is checked as chk-1.

Table 1 prints a significance marker for the sex comparison between minimal and frequent use, with male share 38.7 % against 27.7 %, marked "***" for p < 0.01. This printed marker is checked as chk-2.

Table 1 prints overall and group means for age: 39.6 (overall), 40.4 (minimal use), 39.7 (some use), and 37.2 (frequent use). These are checked as chk-3. Table 1 also prints urban shares of 68.2 % (overall), 67.3 % (minimal use), 68.4 % (some use), and 70.0 % (frequent use), checked as chk-4.

The Results text states that approximately 73.5 % of frequent-user visits were for chronic conditions. Table 2 prints 58.9 % chronic-only and 14.6 % both acute and chronic for that group, and the two sum to 73.5. The text also gives 54.3 % as the combined share of the five most common frequent-user diagnoses; the five printed Table 2 shares (24.9, 10.4, 9.6, 4.8, 4.6) sum to 54.3.

## Deterministic Forensic Verification

Four checks were run through the forensic kernel. Each reproduced its printed claim.

chk-1 (nhst, t test). The mental HPSA proportions 20.5 % and 18.5 % with group sizes 8,284 and 3,299 give a pooled unpaired t statistic of 2.43 on 11,581 degrees of freedom. The recomputed two-tailed p-value is 0.015, with rounding bounds of 0.011 to 0.021 obtained from the printed one-decimal percentages. Both ends of the range fall below the 0.05 threshold printed in the text. Verdict: REPRODUCED_CLEAN.

chk-2 (nhst, t test). The male proportions 38.7 % and 27.7 % with the same group sizes give a pooled t statistic of 11.16 on 11,581 degrees of freedom, with a recomputed two-tailed p-value below 0.001. This is consistent with the printed *** marker. Verdict: REPRODUCED_CLEAN.

chk-3 (table_ratio_and_subgroup, subgroup weighted mean). Weighting the three group means for age by their group sizes gives an implied overall mean of 39.56, which lies within the rounding interval of the printed 39.6 (half-unit bound 0.05). Verdict: REPRODUCED_CLEAN.

chk-4 (table_ratio_and_subgroup, subgroup weighted mean). Weighting the three urban shares by group size gives an implied overall share of 68.19, which lies within the rounding interval of the printed 68.2. Verdict: REPRODUCED_CLEAN.

Several arithmetic relations were also checked directly and not submitted as tool checks. The three group sizes sum to 17,941. Their shares of the total are 46.17 %, 35.44 %, and 18.39 %, which round to the printed 46.2 %, 35.4 %, and 18.4 %. The top-five diagnosis shares for minimal and some use sum to 35.7 % and 31.4 %, matching the text's 36 % and 31 %. The text's 91.1 % non-Hispanic share equals 100 minus the printed 8.92 % Hispanic share, rounded.

Values in this report are classified as follows. Printed values are the group sizes, percentages, means, markers, and diagnosis shares. Derived values are the weighted means, the t statistics, the p-values, the rounding bounds, and the sums. No value in this report was read from a figure, since the paper contains no figures.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows how the three groups are formed and which comparisons the printed markers refer to. Two sensitivity checks were run on the same printed values.

For the mental HPSA comparison, using an unpooled standard error instead of the pooled one gives z = 2.47 and p = 0.013, so the conclusion that the difference is below 0.05 does not depend on the choice of variance estimator.

For the visits-outside-the-practice row of Table 1, the printed values are 1.70 with dispersion 0.04 for minimal use and 1.87 with dispersion 0.061 for frequent use. The table labels these dispersions "SD." If they are read as standard errors, the difference of 0.17 gives z = 2.33 and p = 0.020, with rounding bounds of 0.010 to 0.036. If they are read as standard deviations, the same difference gives z of about 148. Neither reading is consistent with the absence of a significance marker on that row. This is recorded as a discrepancy in the next section and is not counted as a finding.

## Falsification Checks & Alternative Explanations

The most plausible alternative explanation for the matches above is that the paper's t-tests on binary indicators were run with a variance estimator different from the pooled form used here. The unpooled sensitivity result shows that the mental HPSA conclusion is unchanged under that alternative. No counter-explanation was found for the group-mean and share checks, because the weighted means reproduce the overall column within rounding.

The following discrepancies were observed and not counted.

1. Table 1, number of visits outside the practice. No significance marker is printed for minimal versus frequent use (1.70 versus 1.87) or for some versus frequent use. Under the standard-error reading, the minimal-versus-frequent comparison gives p = 0.020. It is not counted because the paper prints no p-value and no explicit significance statement for that row, so a decision mismatch would depend on reading a blank marker as a claim.
2. The Results text gives the white share for minimal use as 78.2 %, while Table 1 prints 78.29 %, which rounds to 78.3 %. The gap is 0.04 points, which is under the 0.2-point threshold, so it is not counted.
3. The Results text gives 17.1 % for chronic visits among minimal users. Table 2 components 10.3 % (chronic only) and 6.9 % (both) sum to 17.2 %, but their rounding interval is 17.10 to 17.30, so 17.1 is consistent.
4. The row labels in Table 1 say "SD," but the dispersions behave like standard errors. For age, 0.09 times the square root of 17,941 is about 12, which is the scale expected for a standard deviation of age. The Results text repeats the label as "SD±0.09."
5. The Some-use value for visits outside the practice is printed as "1.75 + 0.09" where the table uses "±" elsewhere, and the frequent-use value is printed to three decimals. These are typographic.

## Limitations & Scope of Verdict

The verdict covers only the printed quantities listed above. The regression results, the adjusted coefficients and their confidence intervals, the cohort exclusions of 230 individuals, the HCC subsample, and the "data not shown" statements cannot be recomputed from the published text, and no statement is made about them. The supplement was not examined, and the ICD-10 category mapping is held there. The reference check returned an HTTP 429 response during precheck, so no citation-level checks were run. The t statistics for the binary indicators use the pooled Student form, which is the paper's named test; a different variance convention would shift the statistics slightly and would not change the conclusions above. The verdict makes no statement about causal interpretation, policy, or the representativeness of the sample, which the paper itself describes as limited to one practice.
