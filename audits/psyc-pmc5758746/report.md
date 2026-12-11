# Audit Report: Do Lessons in Nature Boost Subsequent Classroom Engagement? Refueling Students in Flight

- Work ID: `psyc-pmc5758746`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2017.02253`
- PMCID: `PMC5758746`
- Journal: Frontiers in Psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc5758746` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5758746&retmode=xml` (SHA-256: `77a1238e7974d0acf002d02d6c62a1dffff4ef1ef59c9ab5effd4096fd3b0203`)

Kuo, Browning, and Penner (2018) evaluated whether outdoor lessons in nature affect subsequent indoor classroom engagement in two third-grade classrooms (ages 9 to 10 years) at a 300-student urban magnet school. Each teacher delivered 10 matched lesson pairs (one 40-minute lesson in nature with walking transitions, one 40-minute indoor lesson on the same topic during the same week), followed by a 20-minute indoor observation period. The design yielded 40 observation periods (20 per classroom, 20 per condition) and 20 paired mini-experiments. Four primary engagement measures (teacher ratings on a -2 to +2 scale, student peer/whole-class ratings on a 0 to 100 scale, blind-to-condition redirects tallied by an in-room observer, and blind-to-condition independent photo ratings on a -2 to +2 scale) were standardized within each classroom and averaged into a Composite Index of Classroom Engagement (CICE). According to the JATS XML history metadata, the manuscript was received on 2017-08-28, accepted on 2017-12-12 (106 days turnaround), and published electronically on 2018-01-04.

## Audited Claims & Verbatim Quotes

Eleven deterministic checks in `proof.json` anchor directly to the canonical JATS XML (`pmc_pmc5758746`) across the Methods (`sec[@id='s2']`), Results (`sec[@id='s3']`), Table 2 (`table-wrap[@id='T2']`), Table 3 (`table-wrap[@id='T3']`), Table 4 (`table-wrap[@id='T4']`), and front-matter publication history:

- Classroom-level descriptives (`table-wrap[@id='T2']`): "Teacher ratings (-2-+2) -2-2 0.70 1.34 0.55 1.23 Student ratings (0-100) 62-93 81.29 8.09 79.00 7.55 Redirects (tallied) 0-8 3.70 2.62 5.10 1.86 Independent photo ratings (-2-+2) -2-2 0.35 1.42 0.65 0.99 Composite index of classroom engagement -1.60-1.17 0.00 0.81 0.00 0.77".
- Correlation matrix across 40 periods (`table-wrap[@id='T3']`): "Teacher ratings (1) - 0.48 ** 0.54 ** 0.87 ** 0.92 ** Student ratings (2) - 0.25 0.32 * 0.63 ** Redirect (3) - 0.51 ** 0.70 ** Independent photo ratings (4) - 0.86 ** Composite index of classroom engagement (5) -".
- Paired condition comparisons (`table-wrap[@id='T4']`): "Redirects 3.10 5.70 -2.60 2.62 4.43 *** 19 0.84 b ... Composite index 0.40 -0.40 0.80 0.93 3.83 ** 19 0.81".
- Semester-half and per-classroom t-tests (`sec[@id='s3']`): "CICE scores for the next 5 weeks showed no significant difference, t (18) = -0.26, p = 0.80 ( M = 0.86, SD = 1.00 for the first 5 weeks; M = 0.74, SD = 0.91 for the next 5 weeks)" and "[ t (9) = 2.27, p = 0.049, for classroom a ; t (9) = 3.07, p = 0.01, for classroom b ]".

## Deterministic Forensic Verification

All 11 kernel checks executed against `pmc_pmc5758746` returned `REPRODUCED_CLEAN`:

1. `nhst_weeks_comparison`, `nhst_classroom_a_cice`, `nhst_classroom_b_cice`, and `nhst_table4_redirects` (`nhst`): Exact two-tailed p-values recomputed from the reported t-statistics and degrees of freedom match the published values without decision flips (`t(18) = -0.26` -> `p = 0.7978` vs. `0.80`; `t(9) = 2.27` -> `p = 0.0494` vs. `0.049`; `t(9) = 3.07` -> `p = 0.0134` vs. `0.01`; `t(19) = 4.43` -> `p = 0.000287` vs. `< 0.001`).
2. `grimmer_table2_classroom_a_teacher`, `grimmer_table2_classroom_b_redirects`, and `grimmer_table2_classroom_a_photo` (`grimmer`): Because each observation period received a single integer score from the teacher, observer, and photo rater (`N = 20` per classroom), exact integer-sum witnesses exist for all reported Table 2 means and standard deviations (`k = 14, sum_y2 = 44 -> SD = 1.3416` for Classroom A teacher ratings; `k = 102, sum_y2 = 586 -> SD = 1.8610` for Classroom B redirects; `k = 7, sum_y2 = 41 -> SD = 1.4244` for Classroom A photo ratings).
3. `subgroup_cice_weeks_conservation` (`table_ratio_and_subgroup`): Pooling the first 5 weeks (`n = 10, M = 0.86, SD = 1.00`) and next 5 weeks (`n = 10, M = 0.74, SD = 0.91`) reproduces the Table 4 overall CICE paired difference (`N = 20, M = 0.80`, pooled ANOVA SD feasible interval `[0.9274, 0.9378]` containing the reported `0.93`).
4. `correlation_matrix_table3_psd` (`correlation_matrix_forensics`): The 5x5 Pearson correlation matrix in Table 3 is strictly positive definite, with minimum eigenvalue `0.018064 > 0`.
5. `regression_table4_composite` (`regression_consistency`): For the Table 4 CICE paired difference (`M = 0.80, SD = 0.93, N = 20`), `SE = 0.93 / sqrt(20) = 0.207954`, yielding `t = 3.847` vs. reported `t = 3.83` (`df = 19`), consistent with two-decimal rounding of unrounded paired differences.
6. `editorial_timeline_check` (`editorial_and_cartel_forensics`): Publication chronology (`2017-08-28` received to `2017-12-12` accepted, `106` days; published `2018-01-04`) shows no date inversions or abnormal turnaround compression.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under two-decimal reporting precision (half-ULP `+-0.005` for means and standard deviations), small arithmetic offsets between derived statistics and summary tables fall inside standard rounding bounds. For example, in the semester-half comparison (`M1 = 0.86, SD1 = 1.00`; `M2 = 0.74, SD2 = 0.91`), computing the pooled two-sample t-statistic directly from the rounded two-decimal summaries yields `t = -0.281` (`p = 0.782`), whereas unrounded means and standard deviations inside `[0.855, 0.865]` and `[0.735, 0.745]` produce `t = -0.26` (`p = 0.798`). Similarly, in Table 4, integer GRIMMER witnesses for paired differences (`Teacher: k = 23, sum_y2 = 87 -> SD = 1.7852`; `Redirects: k = -52, sum_y2 = 266 -> SD = 2.6238`; `Photo: k = 24, sum_y2 = 80 -> SD = 1.6416`) yield `t = 2.881`, `4.432`, and `3.269`, reproducing the published t-values (`2.88`, `4.43`, `3.27`) to the hundredth place. Across Table 2 and Table 4, grand means across the classroom partition (`(0.70+0.55)/2 = 0.625`, `(3.70+5.10)/2 = 4.40`, `(0.35+0.65)/2 = 0.50`) also match the condition partition (`(1.20+0.05)/2 = 0.625`, `(3.10+5.70)/2 = 4.40`, `(1.10-0.10)/2 = 0.50`) exactly.

Outside the frequentist kernel checks, independent recalculation of the two-sided JZS Bayes factors (`r = sqrt(2)/2`) reproduced the published `BF01` values for Composite index (`0.030` vs. `1/33`), Redirects (`0.009` vs. `0.009`), Photo ratings (`0.091` vs. `0.091`), Teacher ratings (`0.189` vs. `0.18`), Student ratings (`2.341` vs. `2.33`), and Semester-half (`2.457` vs. `2.41`), while revealing a label transposition between Classroom A and Classroom B: `t(9) = 2.27` corresponds to `BF01 = 0.562` (reported `0.56` under Classroom B) and `t(9) = 3.07` corresponds to `BF01 = 0.203` (reported `0.20` under Classroom A).

## Falsification Checks & Alternative Explanations

Before concluding `REPRODUCED_CLEAN`, alternative sources of discrepancy were tested and ruled out:
- **Table 3 footnote typo**: Table 3 prints `*p < 0.5, **p < 0.01`. For `N = 40` (`df = 38`), `r = 0.25` (`p = 0.1198`) is unstarred whereas `r = 0.32` (`p = 0.0441`) carries `*`, confirming `*p < 0.5` is a typographical omission of `0` in `*p < 0.05` rather than an altered significance rule.
- **Within-classroom standardization in Table 3**: Implied correlations between an equal-weight composite of variables 1 through 4 and each component (`[0.917, 0.650, 0.730, 0.856]`) differ slightly from the reported Table 3 Composite row (`[0.92, 0.63, 0.70, 0.86]`) because CICE was standardized within each classroom (`n = 20`) prior to pooling (`N = 40`).
- **Editorial and reviewer citation balance**: Neither the handling editor (Meryem Yilmaz Soylu, 0 citations) nor individual reviewers (Ulrich Dettweiler, 3 of 54 references, `5.6%`; Eric Brymer, 0; Alexander Minnaert, 0) reach citation concentration thresholds.
- **Classroom A vs. B Bayes factor transposition**: Because both classroom paired t-tests are positive and statistically significant (`t(9) = 2.27, p = 0.049` and `t(9) = 3.07, p = 0.01`), swapping the prose labels `classroom a` and `classroom b` in the Bayes factor sentence is a benign clerical transposition that does not alter any frequentist inference or study conclusion.

## Limitations & Scope of Verdict

This audit verified internal mathematical, distributional, correlational, and editorial-timeline consistency from the canonical JATS XML (`pmc_pmc5758746`). Because raw period-level microdata spreadsheets, individual student ratings, and the three publisher-hosted supplementary blobs (`Presentation1.PDF`, `Table1.DOCX`, `Table2.DOCX`) and figure images were not included as local cached datasets in the source snapshot, raw-data re-execution (`reexecution_sandbox`) and image-level pixel inspection were outside the verified scope. Within the audited XML tables, text statistics, and publication metadata, all 11 deterministic kernel checks reproduced cleanly.
