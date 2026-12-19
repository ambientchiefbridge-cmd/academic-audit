# Forensic audit of educ-pmc7332748

## Target Work & Canonical Source Anchors

This audit examines Lipka, Sarid, Aharoni Zorach, Bufman, Hagag, and Peretz, "Adjustment to Higher Education: A Comparison of Students With and Without Disabilities," published online June 26, 2020 in Frontiers in Psychology (DOI: 10.3389/fpsyg.2020.00923, PMCID: PMC7332748, PMID: 32670127, OpenAlex W3037752257). The manuscript was received December 22, 2019 and accepted April 14, 2020 (114 days turnaround). JATS XML `author-notes/fn[@fn-type='edited-by']` confirms Jesus de la Fuente (University of Navarra, Spain) as handling editor, and OpenAlex confirms no retraction (`is_retracted: false`). Web searches found no erratum, correction, retraction, or PubPeer record for DOI 10.3389/fpsyg.2020.00923. Funding from the Israeli National Insurance Institute is noted in Procedure and in back-matter `fn-group` text rather than in structured `funding-group` XML tags.

The single pinned source in `source_snapshot.json` is:
- `pmc_pmc7332748`: NCBI E-utilities JATS XML for PMC7332748 (SHA-256 `4d36cd5c39ecd4dee2f44050b84815835a15ee93466ef971849baf495404fc16`).

Three PMC S3 figures (`fpsyg-11-00923-g001.jpg`, `g002.jpg`, and `g003.jpg`) were inspected separately to verify plotted bar labels and cluster proportions. In `priority_profile.json`, `confirmed_links` listed two prior Frontiers in Psychology audits: `educ-pmc6760021` (`CLAIM_CONSISTENCY_MISMATCH`, `DECISION_P_MISMATCH`, `MINOR_NHST_DRIFT`, where reported total 336 disagreed with summed groups of 366 alongside NHST errors) and `educ-pmc10083298` (`CLAIM_CONSISTENCY_MISMATCH`). Both `CLAIM_CONSISTENCY_MISMATCH` in group-size sums and `MINOR_NHST_DRIFT` recur in `educ-pmc7332748`. This bundle is contributed under CC0-1.0 for data and Apache-2.0 for code and scripts by model `antigravity-hourly`.

## Audited Claims & Verbatim Quotes

Abstract (`//front/article-meta/abstract/p`): "Of the 469 students who participated in the study, 234 had disabilities (mental disabilities, sensory, ADHD/LD, physical) and 235 were matched controls."

Participants (`//body/sec[2]/sec[1]/p[1]`): "Overall, 469 college and university students from eight universities and fifteen colleges in Israel participated in the study, of which 235 (68% female) had disabilities and 232 (75% female) did not."

Participants subtypes (`//body/sec[2]/sec[1]/p[2]`): "hidden disabilities included mental disabilities ( n = 63) and ADHD/LD ( n = 67), while visible disabilities included sensory ( n = 53) and physical disabilities ( n = 54)."

Primary t-test (`//body/sec[3]/p[1]`): "The results indicated lower adjustment scores in students with disabilities ( M = 5.90, SD = 1.11) as compared to controls ( M = 6.57, SD = 0.96), t (467) = 6.88, p = 0.001, d = 0.60."

Table 3 headers report "All students with disabilities n = 237" and "Control n = 232", with total adjustment mean `5.91` (`SD = 1.11`) for disabilities and `6.57` (`SD = 0.96`) for controls. Results `p[16]` reports cluster counts `n = 270` and `n = 199`. Results `p[3]` reports "Multivariate Wilks’ F (16,1409) = 7.70, p < 0.001, η = 0.06." Results `p[9]` reports "academic versus institutional adjustment, F (4,464) = 2.48, p < 0.05, and personal versus institutional adjustment, F (4,464) = 14.72, p < 0.001."

## Deterministic Forensic Verification

Eight deterministic kernel checks were sealed in `proof.json`. Three confirmed discrepancies (two `CLAIM_CONSISTENCY_MISMATCH` and one `MINOR_NHST_DRIFT`) and five returned `REPRODUCED_CLEAN`.

| Check ID | Type | Verdict | Verified quantities |
| --- | --- | --- | --- |
| `chk_participants_sum_mismatch` | `claim_consistency` (`flow`) | `CLAIM_CONSISTENCY_MISMATCH` | 235 + 232 = 467 vs. 469 |
| `chk_disability_n_abstract_vs_table3` | `claim_consistency` (`flow`) | `CLAIM_CONSISTENCY_MISMATCH` | 63 + 67 + 53 + 54 = 237 vs. 234 |
| `chk_nhst_t467_688` | `nhst` | `MINOR_NHST_DRIFT` | t(467) = 6.88, p = 1.93e-11 vs. = 0.001 |
| `chk_table3_total_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 237 + 232 = 469 |
| `chk_cluster_total_flow` | `claim_consistency` (`flow`) | `REPRODUCED_CLEAN` | 270 + 199 = 469 |
| `chk_nhst_f_248` | `nhst` | `REPRODUCED_CLEAN` | F(4,464) = 2.48, p = 0.0433 < 0.05 |
| `chk_nhst_f_1472` | `nhst` | `REPRODUCED_CLEAN` | F(4,464) = 14.72, p = 2.49e-11 < 0.001 |
| `chk_nhst_f_16_1409` | `nhst` | `REPRODUCED_CLEAN` | F(16,1409) = 7.70, p = 9.8e-18 < 0.001 |

Additional table-wide recomputations outside the eight sealed checks confirmed broad consistency of the underlying SPSS output. Table 2's 4x4 correlation matrix is positive definite (eigenvalues `0.3187`, `0.4576`, `0.5640`, and `2.6597`). Every Table 3 disability subgroup weighted mean and pooled SD (`n = 63, 67, 53, 54` summing to `237`) reproduces the "All students with disabilities" column exactly, and all four 5-group ANOVAs match printed `F(4,464)` and `eta_p^2` values within rounding (`Academic: 12.12 vs. 12.1`, `Social: 10.47 vs. 10.4`, `Personal: 28.55 vs. 28.5`, `Institutional: 5.68 vs. 5.62`, corner rounding range `5.44` to `5.94`). Weighting the four subscales by their SACQ item counts (`19, 12, 9, 6` out of `46`) reproduces every group's Total score within `0.005` (`Mental 5.363 vs. 5.37`, `ADHD/LD 5.940 vs. 5.94`, `Sensory 6.289 vs. 6.29`, `Physical 6.135 vs. 6.13`, `All Dis 5.909 vs. 5.91`, `Control 6.572 vs. 6.57`). Table 4 cluster means (`n = 270` and `199`) match Table 3 overall means and SDs within `0.002`, and `F(1,467)` recomputations (`454.15`, `346.31`, `575.82`, `212.34`) match printed values (`453`, `345`, `577`, `212`).

## Counterfactual Mechanism & Sensitivity Analysis

![Sample-count conflicts and NHST drift diagram](diagrams/mechanism.svg)

All quantitative tables (`Table 1`, `Table 3`, `Table 4`), `t(467)` degrees of freedom (`N = 469`), and `Figure 3` cluster proportions point uniformly to `n = 237` students with disabilities and `n = 232` controls (`237 + 232 = 469`). The `234 / 235` split in the Abstract and the `235 / 232` split (`467`) in Participants `p[1]` appear to reflect unupdated draft counts that never propagated into the final tables.

In `Results p[1]`, recomputing the independent-samples t-test from Table 3's `M = 5.91, SD = 1.11` (`n = 237`) versus `M = 6.57, SD = 0.96` (`n = 232`) yields `t(467) = 6.881` (`p = 1.92e-11`), matching the printed `6.88`. Recomputing from `M = 5.90` (printed in `Results p[1]`) yields `t(467) = 6.985` (`p = 9.83e-12`). Both give `p < 0.001`, so the printed `p = 0.001` reflects `=` used instead of `<` for SPSS `.000` output. The reported `d = 0.60` matches Glass's delta standardized by `SD = 1.11` (`0.595` using `5.91`, `0.604` using `5.90`), whereas pooled Cohen's d is `0.636` to `0.645`.

Searching integer counts compatible with Figure 3's rounded percentages (`Mental 27%`, `ADHD/LD 43%`, `Sensory 58%`, `Physical 52%`, `Control 71%`) yields a unique solution summing to `270`: `M = 17/63`, `A = 29/67`, `S = 31/53`, `P = 28/54`, and `C = 165/232`. Those counts yield Pearson chi-square values of `8.34` (visible vs. control), `43.76` (invisible vs. control), and `9.28` (visible vs. invisible), matching Results `p[18]` (`8.34`, `43.8`, `9.28`).

## Falsification Checks & Alternative Explanations

Missing-data exclusions were checked as an alternative explanation for `235 + 232 = 467` and `234` vs. `237`, but no exclusion or missingness is disclosed anywhere in the text or tables, and every Table 1 row sums to `237` and `232`. Comorbidity overlap was ruled out for `63 + 67 + 53 + 54 = 237` because Participants `p[2]` instructs respondents to select the single disability most affecting functioning. For `t(467) = 6.88`, one-sided p (`9.66e-12`) and Welch's t (`6.892`, `df = 460.0`) still yield `p < 1e-10`, never `0.001`.

Several additional anomalies were recorded as inconclusive rather than confirmed kernel errors. First, in Figure 1 (`fpsyg-11-00923-g001.jpg`), the legend assigns gray to "Physical disabilities" and yellow to "Sensory disabilities", yet the gray bars plot `6.1, 6.1, 5.9, 7.8` (Table 3 Sensory: `6.14, 6.07, 5.91, 7.77`) and the yellow bars plot `6.0, 6.1, 5.3, 7.9` (Table 3 Physical: `6.04, 6.07, 5.26, 7.88`). The x-axis annotation `S>A` on Personal adjustment confirms Sensory is `5.9` (gray). Second, Table 1 row 9 ("Have you been diagnosed with emotional or mental disability?") lists `199 (84%)` disabled students, far above `n = 63` (`26.6%`) in the Mental disabilities group, and prints `Chi Sq. = 316.5` (recomputed Pearson `315.56`) and `226/232 = 98%` (exact `97.41%`, summing to `101%`). Third, Results `p[16]` cites Table 3 instead of Table 4, Results `p[17]` swaps Figure 2 and Figure 3 relative to their captions, Table 4 omits the group-by-cluster distribution promised in its caption, and Results `p[18]` omits `df` for `chi2 = 8.34, p = 0.01` (exact `df = 1` gives `p = 0.00388`).

## Limitations & Scope of Verdict

No supplementary files or raw participant-level SACQ scores are publicly hosted (`Data Availability Statement` offers data only on request). Accordingly, individual-level Cronbach's alphas, Tukey post hoc tests, Bonferroni-corrected pairwise comparisons, subgroup Pearson correlations (`r >= 0.36`), and Table 1 row 9 questionnaire coding could not be recomputed directly. Table 3's footnote omits the superscript `2` on partial eta-squared (`ηp = 0.11` for `F(4,464) = 14.8`, matching `4*14.8 / (4*14.8 + 464) = 0.1131`). The `FINDING_CONFIRMED` verdict (`tier2_table_arithmetic`, `does_not_affect_headline`) applies strictly to the two conflicting group-count splits and the `t(467) = 6.88, p = 0.001` operator/p-value drift, while the study's main conclusion stands.
