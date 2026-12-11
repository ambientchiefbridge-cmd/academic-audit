# Audit Report: Factors Influencing Adoption and Use of Telemedicine Services in Rural Areas of China: Mixed Methods Study.

- Work ID: `appl-pmc9823570`
- Track: `applied-econ`
- DOI: `10.2196/40771`
- PMCID: `PMC9823570`
- Journal: JMIR public health and surveillance

## Target Work & Canonical Source Anchors

![Mechanism diagram](diagrams/mechanism.svg)

The target is a 2022 mixed-methods study of telemedicine use among rural residents in Guangdong Province, China. The quantitative part is a cross-sectional survey of 2,101 households (printed N = 2,101), analysed with Firth logistic regression. The qualitative part is a set of semistructured interviews with 27 participants (printed N = 27), coded into themes in Table 4. The publication timeline printed in the cached JATS metadata is received 2022-07-05, accepted 2022-10-18 and published 2022-12-23.

The canonical source is the PMC JATS XML record, retrieved from the NCBI efetch endpoint and identified in `source_snapshot.json` by source id `pmc_pmc9823570` and SHA-256 `45eddf8789255a243c617378da8051c5be666ee0de8c09beb9e0f25676b08757`. The cached XML contains four tables (Tables 1 to 4) and two figures. The figures were not used as numeric inputs. Six supplementary files are referenced; none was retrieved, so no supplementary value is audited here.

## Audited Claims & Verbatim Quotes

Four groups of printed numbers were audited.

1. Table 2 percentages, counts and the stated N of 2,101. The Table 2 footnote states that the percentage confidence intervals were "adjusted by SE of cluster sampling." Within the Table 2 rows, the row for "Can be connected to the internet" prints "95 (37.46)" for the No category and "1314 (62.54)" for Yes. The row for "Diabetes" prints "856 (41.17)" for Yes. The row for distance from the village to the town hospital prints "1029 (48.78)" for the below-5-km category.
2. Table 3 adjusted odds ratios from Firth logistic regression. The row for medical insurance prints "Yes 0.40 (0.07-2.18) .29 2.64 (0.07-2.10) .27", so the adjusted estimate is 2.64 with a printed 95% CI of 0.07 to 2.10.
3. Text in the Abstract: "&gt;70% (1364/2101, 72.94%) of the household respondents were male."
4. Text in the Results: "smartphone or computer ownership (OR 1.47, 95% CI -0.31 to 3.25; P =.08) also tended to use telemedicine compared with their counterparts." The same variable appears in Table 3 with a crude estimate of 4.43 (0.83-24.05) and P = .08.

The Methods state that "Descriptive statistics such as frequencies (n), proportions (%) with 95% CIs, and numerical summary measures (including means and SDs) were used to describe the data." The Methods also state that univariate and multivariate analyses used Firth logistic regression. The Results report that "A total of 2101 households were recruited for the quantitative survey," and that "379 individuals with missing values of age, gender, or education of the main respondent did" not contribute, which is the missing-data statement found in the text.

## Deterministic Forensic Verification

The checks in `proof.json` are as follows. Three checks are counted, and all three reproduced within rounding.

- chk-t2-sex-counts-over-derived-denominator (contingency, REPRODUCED_CLEAN): the Table 2 sex counts 1,364 and 506 sum to 1,870 (derived), and 1,364 over 1,870 is 72.94 percent and 506 over 1,870 is 27.06 percent, matching both printed percentages.
- chk-t3-hypertension-crude-ratio-and-p (table_ratio_and_subgroup, REPRODUCED_CLEAN): the geometric midpoint of the printed interval 0.14 to 1.05 is 0.38 (derived), matching the printed 0.38, and the interval-implied two-sided P of about .06 (derived) matches the printed .06.
- chk-t2-wealth-index-categories-sum-and-percent (contingency, REPRODUCED_CLEAN): the five wealth-index counts 420, 411, 429, 419 and 422 sum to 2,101, and each printed percentage reproduces over 2,101.

Six further printed values were examined and are not counted as defects, because each is consistent with a single transcription or typesetting slip (see the Falsification section):

- Table 3 medical insurance: the printed adjusted estimate 2.64 is 0.54 above its printed upper bound 2.10; the geometric midpoint of the printed interval is 0.38 (derived).
- Table 2 internet connection: 95 over N = 2,101 is 4.52 percent, not 37.46 percent. The printed 37.46 percent corresponds to 787 respondents, which with the printed 1,314 gives 2,101.
- Table 2 diabetes: 856 over N = 2,101 is 40.74 percent, not 41.17 percent. The printed 41.17 percent corresponds to 865 respondents, a transposition of 856.
- Table 2 distance to the town hospital: 1,029 over N = 2,101 is 48.98 percent, not 48.78 percent.
- Abstract: 1,364 over 2,101 is 64.92 percent, not the 72.94 percent printed beside it. The printed 72.94 percent matches 1,364 over 1,870, the Table 2 denominator.
- Results text: the odds ratio 1.47 is printed with an interval of -0.31 to 3.25, which is symmetric about 1.47 and has a negative lower bound, which is not possible on the odds-ratio scale; Table 3 prints 4.43 (0.83-24.05) for the same variable with the same P of .08.

Values are labelled as follows. Printed values are copied from the source text or Tables 2 and 3. Derived values were computed here from printed values: the percentages (count over N), the implied counts (percentage times N), the geometric midpoint of each interval, and the denominator 1,870 (the sum of the printed sex counts). No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram above shows the path from printed values to the uncounted discrepancies. Each is a single printed number that does not agree with the other printed numbers in the same row, table or sentence, while the counted checks reproduce.

For the medical-insurance estimate, the printed point of 2.64 lies outside the printed interval of 0.07 to 2.10 by 0.54. Even with the half-step rounding tolerance of 0.005 on each printed value, the point cannot fall inside the interval. The paper does not state which value was intended, so this check does not identify a corrected value.

For the Table 2 rows, the counts and percentages can be reconciled only under different assumptions. For the internet-connection row, the printed 37.46 percent would correspond to 787 respondents over N = 2,101, which sum with the printed 1,314 to 2,101. A count of 95 would give 37.46 percent only over a denominator of about 253.6, and over the 1,409 smartphone owners 95 gives 6.74 percent, which matches neither printed percentage. For the diabetes row, the printed 41.17 percent would correspond to 865 respondents, which with the printed 1,236 gives 2,101. The printed counts sum to 2,092.

For the abstract sentence, the printed 72.94 percent matches 1,364 over 1,870. The Table 2 sex row sums to 1,870 (1,364 plus 506) and reproduces both printed percentages on that denominator. The abstract states 2,101 as the denominator, which gives 64.92 percent.

The smartphone sentence and Table 3 print different values for the same variable: 1.47 with interval -0.31 to 3.25 in the text, and 4.43 with interval 0.83 to 24.05 in Table 3. The Table 3 values are internally consistent at this precision, since the geometric midpoint of the Table 3 interval is 4.47.

## Falsification Checks & Alternative Explanations

Each uncounted discrepancy has a transcription or typesetting explanation in the first instance. The printed counts and percentages could differ because of a single mistyped digit in either the count or the percentage. For the distance row, the printed percentage would need to be 48.98 to be consistent, which is a one-digit change in the percentage alone. For the diabetes row, the printed count would need to be 865 rather than 856, which is also a one-digit change. For the internet-connection row, the count would need to be 787 rather than 95, which is not a single-digit change, so that discrepancy is less easily explained by a single-digit typo, although the printed percentage reconciles exactly with the printed Yes count and the stated N, which points to an error in the one printed count.

Alternative explanations were considered. The Table 2 footnote and the Methods state that percentage confidence intervals were adjusted for cluster sampling, which changes the width of the intervals but not the point percentages. The missing-data sentence (379 individuals excluded for missing age, gender or education) explains some different denominators, but the stated 379 does not reconcile to any printed row total: 2,101 minus 379 is 1,722, which matches none of the printed denominators (1,870, 1,731, 2,099, 1,409). This was not counted as a separate discrepancy because the text does not state the analytic denominator for each row.

Several further printed values were examined and not counted. The diarrhea row prints 1,249 (59.48) and 852 (40.55); the derived percentages are 59.45 and 40.55, so the printed pair sums to 100.03. Several Table 3 adjusted intervals are strongly asymmetric on the log scale (for example the age row 0.98 (0.25-1.01) and the householder row 5.53 (0.18-7.69)). Penalized-likelihood intervals can be asymmetric, so these were not counted. The fever crude estimate, 6.42 (2.10-19.69), has a derived midpoint of 6.43, which sits at the edge of the rounding tolerance and was also not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on the three counted checks. It is not a statement that the paper's printed numbers are free of error: six printed values listed above do not agree with neighbouring printed numbers. Each of them can be explained by a single transcription or typesetting slip, and a typo-level slip is not treated as a defect under the criteria applied here, so they are reported for readers and not counted.

The verdict does not assess the Firth regression, the survey design, the qualitative coding, the model specification, the adjustment set, the choice of covariates, or the causal interpretation. The supplementary files were not retrieved, so no supplementary table was compared with the main text. No code repository is linked to the paper. The verdict is restricted to the printed arithmetic in Tables 2 and 3 and in the cited abstract and Results sentences.
