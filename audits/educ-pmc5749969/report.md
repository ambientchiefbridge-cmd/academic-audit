# Audit Report: Measurement Instrument for Scientific Teaching (MIST): A Tool to Measure the Frequencies of Research-Based Teaching Practices in Undergraduate Science Courses

- Work ID: `educ-pmc5749969`
- Track: `education-policy`
- DOI: `10.1187/cbe.17-02-0033`
- PMCID: `PMC5749969`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc5749969` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5749969&retmode=xml` (SHA-256: `7129744160a2bdac1c8a332221da3db42025a0b095c6f56dce9ea9f66b3409a7`)

The target paper (Durham, Knight and Couch, CBE Life Sciences Education, published 2017-01-01 per the JATS record) describes a 49-item student-report instrument for the frequency of Scientific Teaching practices. The paper reports 7,767 complete student responses from 87 courses at nine institutions during 2015 to 2016, and it reports exploratory and confirmatory factor analyses, reliability coefficients, and an 18-item short form. The canonical source is the PMC JATS full text retrieved from the NCBI eutils endpoint; the SHA-256 above is the hash recorded at retrieval.

The design is a survey validation study with no experimental manipulation. Table 1 (demographics), Table 2 (item statistics and loadings), Table 3 (subcategory loadings and alphas), Table 4 (short-form loadings) and Table 5 (short-form correlations) are printed in the article. Most inferential content is either factor-analytic output or reliability output, which cannot be recomputed without the item-level covariance matrix. The only printed inferential tests that can be recomputed from printed values are three between-course comparisons reported in the Results.

## Audited Claims & Verbatim Quotes

Claim 1 (Summer Institute comparison). The paper states that "Figure 3A , SI participants, mean = 53.8 ± 1.6 SE; non-SI participants, mean = 47.0 ± 1.3 SE; t = 3.07, df = 84, p = 0.003, effect size as Cohen’s d = 0.71)."

Claim 2 (course level comparison). The paper states "( Figure 3B , lower division, mean = 49.5 ± 1.4 SE; upper division, mean = 48.6 ± 1.8 SE; t = 0.39, df = 85, p = 0.70)."

Claim 3 (course size correlation). The paper states "( Figure 3C , r = -0.05, p = 0.65)."

Claim 4 (in-class activity). The Results state that "students reported engaging in nonlecture activities for an average of 48% of class time (Q1) and working in groups for an average of 42% of class time (Q16)." Table 2 gives a mean normalized score of 0.45 for Q1 and 0.42 for Q16.

Claim 5 (instructor sensitivity). The Results state that "Items with the highest normalized responses included instructor sensitivity to socially controversial issues (Q26), students stating interests and asking questions in class (Q29), and exam alignment".

## Deterministic Forensic Verification

Rows run: three nhst rows. Two are sealed as substantive checks (chk-1 and chk-2). The third, a course-size correlation, is recomputed here but not sealed, because the kernel requires an explicit residual degrees-of-freedom input (N minus 2), and the sample size of 87 is printed only in the Methods and Table 1 rather than in the sentence the check binds to. Each row recomputes a two-tailed p from a printed t (or r) and its degrees of freedom, then rounds to the printed precision.

Row chk-1 (t = 3.07, df 84, printed p = 0.003). Recomputed two-tailed p = 0.00288 (derived). Over the printed-t rounding band (3.065 to 3.075) the p runs from 0.00284 to 0.00293, which rounds to 0.003 throughout. A one-tailed reading gives p = 0.00144, which would print as 0.001, so the printed value reproduces only under the two-tailed reading. The df of 84 implies 86 units; the Methods state that MIST scores are computed per course, and Table 1 lists 87 courses. Using df 85 instead gives p = 0.00287, which also rounds to 0.003.

Row chk-2 (t = 0.39, df 85, printed p = 0.70). Recomputed two-tailed p = 0.6975 (derived). Over the printed-t rounding band (0.385 to 0.395) the p runs from 0.6938 to 0.7012. This row sits near a rounding threshold: the lower end of the band crosses the 0.695 boundary, so the match to 0.70 holds only for t values within the band that are near the printed 0.39. Using df 84 gives p = 0.6975, the same result at printed precision.

Row chk-3, not sealed (r = -0.05, n = 87, printed p = 0.65). Recomputed two-tailed p = 0.6456 from t = -0.462 with 85 degrees of freedom (derived; n = 87 is the course count in Table 1, not printed as the r sample size). Over the printed-r rounding band (-0.055 to -0.045) the p runs from 0.613 to 0.679, a wide band. This row is also near a threshold: the printed 0.65 is reproduced only for r values near the printed -0.05. Using n = 86 gives p = 0.6475, which also rounds to 0.65.

Table 1 count reconciliations were run by hand as a denominator check and are not counted as separate checks. Institutions by Carnegie class (5, 3, 1 of 9), enrollment (2, 1, 3, 3 of 9), discipline (79, 8 of 87), course enrollment (18, 28, 41 of 87), course level (46, 41 of 87), class year (1542, 2080, 2233, 1694, 218 of 7767), gender (4788, 2873, 18, 88 of 7767) and ethnicity (1224, 6543 of 7767) each sum to their printed totals, and every printed percentage reproduces at its printed precision. No sibling variable in Table 1 fails.

Additional consistency test (not a separate sealed row). The Summer Institute comparison was also tested for internal consistency between its printed t, its printed effect size, and its printed means and standard errors. The Figure 3 legend prints the group sizes as 28 SI and 58 non-SI courses, which sum to 86 and give df = 86 - 2 = 84, matching the printed df. Reading each standard error as a course-level standard error (SD = SE x sqrt(n)) and using a pooled-variance t, the printed values (53.8, 47.0, 1.6, 1.3) give t = 3.12 and d = 0.72 (derived). Scanning every combination of means and standard errors inside their printed rounding bounds (plus or minus 0.05) gives t from 2.97 to 3.29 and d from 0.68 to 0.76 (derived), and 748 of the 14,641 grid combinations reproduce both t = 3.07 and d = 0.71 at printed precision; one example is means 53.75 and 46.95 with standard errors 1.56 and 1.34, which gives t = 3.071 and d = 0.707 (derived). The printed t, d, means and standard errors are therefore mutually consistent under a pooled t. A Welch-form t computed from the printed standard errors would be 3.30 (derived), so the printed t matches the pooled form rather than the Welch form.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the two sealed rows and the unsealed course-size row. Every printed p value reproduces at its printed precision under the two-tailed reading and the printed df or n. The sensitivity analysis asks what would change a decision. Across the rounding bounds of the printed t and r values, every recomputed p stays on the same side of 0.05, so no significance decision changes. The Summer Institute p stays below 0.01 across its whole rounding band (0.00284 to 0.00293), so that decision is also unchanged.

The Summer Institute pairing of t and effect size is sensitive only to the rounding of the printed means and standard errors. With the Figure 3 legend group sizes of 28 and 58, the pooled-form t spans 2.97 to 3.29 across those rounding bounds, and the printed 3.07 and 0.71 fall inside the reachable region. The df of 84 is explained by the 86 courses named in that legend; one of the 87 courses in Table 1 is not assigned to either SI group in the legend, and the paper does not say why. The course-level comparison has a related point: the Figure 3 legend gives 48 lower-division and 39 upper-division courses, while Table 1 gives 46 and 41. Both splits sum to 87, so df 85 is unaffected, and the pooled t from the printed means and standard errors is 0.401 with the legend split and 0.399 with the Table 1 split (derived), both consistent with the printed 0.39 within its rounding.

## Falsification Checks & Alternative Explanations

Alternative 1: the printed p values could come from a different test form. Under the two-tailed pooled t, the printed p values for both sealed rows reproduce, and the course-size p reproduces once n = 87 is assumed. Under the one-tailed reading, the Summer Institute p would be 0.00144, which does not match the printed 0.003. This is the reason the two-tailed reading is used in the sealed rows.

Alternative 2: the printed df could reflect a different unit count. Using 87 units (df 85) moves the Summer Institute p from 0.00288 to 0.00287, no change at printed precision. The course-level comparison is unaffected because its df already equals 85 for 87 courses.

Alternative 3: the correlation sample size could differ from 87. Using n = 86 moves the course-size p from 0.6456 to 0.6475, still rounding to 0.65.

Discrepancies seen but not counted, listed for the reviewer.

First, the Results say that instructor sensitivity to socially controversial issues (Q26) is among the items with the highest normalized responses. Table 2 gives Q26 a mean normalized score of 0.29, which ranks 7th from the lowest of 48 items. The highest mean in Table 2 is 0.79 (Q13). The claim contradicts the printed table and is not a kernel check, so it is listed here and not sealed.

Second, the Results name Q18, Q20 and Q41 as among the lowest implementation levels. Table 2 gives Q18 a mean of 0.18, which is among the lowest, but Q20 has a mean of 0.40 and Q41 has a mean of 0.59 (rank 37 from the lowest of 48). The five lowest means in Table 2 are Q40 (0.16), Q17 (0.18), Q18 (0.18), Q21 (0.27) and Q35 (0.28). Q40 is not mentioned in the text.

Third, the Results state that students spent an average of 48% of class time in nonlecture activities (Q1). Table 2 gives a mean normalized score of 0.45 for Q1. The Q16 group-work figure reconciles (42% and 0.42). The 48% figure may be a course-level average while Table 2 uses all individual student responses, but the paper does not say so, so the gap is not counted as a reconciled difference.

Fourth, the Figure 3 legend course-level split (48 lower-division, 39 upper-division) differs from the Table 1 split (46 and 41). The totals agree at 87, so the chk-2 degrees of freedom and p are unaffected.

## Limitations & Scope of Verdict

The verdict covers two sealed between-course significance tests and the Table 1 denominators. It does not cover the exploratory or confirmatory factor analyses, the Cronbach alphas in Tables 2 and 3, the RMSEA, CFI, TLI and SRMR fit indices, the Table 5 correlations, the Table 4 loadings, or the means and distributions shown only in Figures 1 to 4. Those values need the item-level covariance matrix or the figure data, neither of which is printed in the article, so they cannot be recomputed deterministically here.

The Methods do not name the test used for the between-course comparisons. The check is therefore based on the printed statistic type (t or r) and the printed degrees of freedom or count, not on a stated test. The unit of analysis is taken from the Methods statement that MIST scores are computed per course. The supplementary materials were not audited, including the Supplemental Material 2 factor loadings and the Supplemental Material 3 item distributions.

The verdict REPRODUCED_CLEAN is limited to the two sealed rows. It does not endorse the text statements listed under the discrepancies above, and those statements are reported for the reader to verify against Table 2.

Row count: three rows run and two sealed. Near-threshold rows: chk-2 and the unsealed course-size row. Rows that miss: none of the sealed rows miss at printed precision, and the Summer Institute effect-size and t pairing reproduces under a pooled t with the legend group sizes.
