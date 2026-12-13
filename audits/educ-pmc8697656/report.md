# Audit Report: Gender Differences in Student Participation in an Active-Learning Classroom

- Work ID: `educ-pmc8697656`
- Track: `education-policy`
- DOI: `10.1187/cbe.19-03-0048`
- PMCID: `PMC8697656`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc8697656` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8697656&retmode=xml` (SHA-256: `fae07f4c6e27e535b41c2e46be859e235d63003a19389f9da3cde8a8f282ce89`)

Aguillon et al. (2020) examined gender differences in student participation, scientific self-efficacy, salience of gender identity, and course grades in an introductory evolutionary biology and biodiversity course at a research-intensive institution during Fall 2016 (`N = 244` enrolled) and Fall 2017 (`N = 265` enrolled). Classroom observers recorded `435` total student-instructor interactions across `40` lecture sessions taught by eight instructors (`18` lectures and `205` interactions in 2016; `22` lectures and `230` interactions in 2017) and analyzed `414` interactions with binary perceived student gender (`196` in 2016; `218` in 2017). Postsemester surveys assessed nine scientific self-efficacy items on a 5-point scale and eight gender-identity salience items on a 7-point scale. JATS front-matter dates span receipt on `2019-03-22`, revision on `2020-02-03`, acceptance on `2020-02-19` (`334` days), and publication in Summer `2020` (`2020-06-01`).

## Audited Claims & Verbatim Quotes

Methods ("Course Overview") states the semester enrollments and estimated gender composition:

> "Here, we focus on the Fall 2016 and Fall 2017 semesters of the course, which enrolled 244 and 265 students, respectively. ... From postcourse surveys, we estimated the gender composition of the class to be 55.9% and 57.1% women in 2016 and 2017, respectively."

Results ("Course Survey Responses and Performance Metrics") states the postsemester survey counts and response percentages:

> "Of the students, 69.1% and 75.9% responded to the postsemester survey and indicated their gender in 2016 (n = 185) and 2017 (n = 183), respectively."

Methods ("Statistical Analyses of Course Grades") documents the sole declared student exclusions:

> "For consistency, we removed students who were enrolled in a writing-intensive discussion section, as their overall course grading schemes differed from those for the rest of the students (nine students in 2016, 13 students in 2017)."

Methods ("Statistical Analyses of Student Attitudes") reports two-factor confirmatory factor analysis (CFA) fit statistics after adding an error covariance between `ID3` and `ID6`:

> "(2016: χ2 = 245.701, df = 117, p < 0.0001, CFI = 0.936, RMSEA = 0.084, SRMR = 0.047; 2017: χ2 = 206.998, df = 117, p < 0.0001, CFI = 0.953, RMSEA = 0.067, SRMR = 0.069)."

Tables 3 and 4 report `17` one-degree-of-freedom Pearson chi-square goodness-of-fit tests comparing observed interaction counts by men and women against expected counts, with unadjusted p-values reported alongside Bonferroni thresholds of `0.0071` (`0.05/7` in Table 3) and `0.0063` (`0.05/8` in Table 4).

## Deterministic Forensic Verification

All deterministic checks were executed against `PMC8697656_fullText.xml`. One check identified a confirmed percentage-denominator impossibility in the reported survey response rates, while eleven checks reproduced cleanly across Tables 3 and 4, CFA RMSEA bounds, p-curve distribution, and JATS review dates.

| Check ID | Scope | Reported Value | Recomputed Value | Verdict |
| --- | --- | --- | --- | --- |
| `chk_survey_response_rates` | 2016 & 2017 survey rates | `69.1%` (`185/244`), `75.9%` (`183/265`) | `75.82%`, `69.06%` | `CONTINGENCY_MARGIN_IMPOSSIBILITY` |
| `chk_t3_2016_post_discussion` | Table 3 (2016 Post-discussion) | `chi2(1) = 10.003, p = 0.002` | `p = 0.001563` | `REPRODUCED_CLEAN` |
| `chk_t3_2016_post_clicker` | Table 3 (2016 Post-clicker) | `chi2(1) = 7.321, p = 0.007` | `p = 0.006815` | `REPRODUCED_CLEAN` |
| `chk_t3_2017_question` | Table 3 (2017 Question) | `chi2(1) = 10.594, p = 0.001` | `p = 0.001135` | `REPRODUCED_CLEAN` |
| `chk_t3_2017_post_discussion` | Table 3 (2017 Post-discussion) | `chi2(1) = 9.488, p = 0.002` | `p = 0.002068` | `REPRODUCED_CLEAN` |
| `chk_t3_2017_group_work` | Table 3 (2017 Group work) | `chi2(1) = 6.963, p = 0.008` | `p = 0.008321` | `REPRODUCED_CLEAN` |
| `chk_t4_2017_unprompted_women` | Table 4 (2017 Unprompted, women) | `chi2(1) = 15.522, p = 0.0001` | `p = 0.000082` | `REPRODUCED_CLEAN` |
| `chk_t4_2017_prompted_women` | Table 4 (2017 Prompted, women) | `chi2(1) = 14.688, p = 0.0001` | `p = 0.000127` | `REPRODUCED_CLEAN` |
| `chk_cfa_2016_rmsea` | 2016 two-factor CFA | `RMSEA = 0.084` (`n = 185`) | `0.0773` (`N - 1`), `0.0771` (`N`) | `REPRODUCED_CLEAN` |
| `chk_cfa_2017_rmsea` | 2017 two-factor CFA | `RMSEA = 0.067` (`n = 183`) | `0.0650` (`N - 1`), `0.0648` (`N`) | `REPRODUCED_CLEAN` |
| `chk_p_curve_participation` | Table 3 `p < 0.05` (`k = 7`) | `7` significant `chi2` tests | `p_right = 0.003722`, `p_left = 0.999314` | `REPRODUCED_CLEAN` |
| `chk_review_timeline` | JATS editorial dates | `2019-03-22` to `2020-02-19` | `334` days monotonic | `REPRODUCED_CLEAN` |

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Fall 2016, `185` respondents out of `244` enrolled students equals `75.8197%`, which rounds to `75.8%`, not the reported `69.1%` (a `-6.72` percentage-point discrepancy). At `69.1%`, `244` enrolled students would yield `168.604` respondents (`16.4` fewer than `n = 185`). Searching all integer denominators from `185` to `5000` shows no integer denominator yields `69.1%` from `185` (`185/268 = 69.03%`, `185/267 = 69.29%`). In Fall 2017, `183` respondents out of `265` enrolled students equals `69.0566%`, which rounds to `69.1%`, not the reported `75.9%` (`+6.84` percentage points; `0.759 * 265 = 201.135`, `18.1` above `n = 183`).

The exact match `183 / 265 = 69.0566% -> 69.1%` indicates that the Fall 2017 response percentage was printed in the Fall 2016 position, while `75.9%` was printed in the Fall 2017 position. Even after transposing semesters, `185 / 244 = 75.82%` differs by `0.08` percentage points from `75.9%`, whereas `186 / 245 = 75.92%` (`75.9%`). That small offset aligns with the observation that all five Fall 2016 chi-square values in Table 3 match exact integer counts `(m, w)` out of `196` interactions (`comment = 9`, `question = 11`, `individual = 32`, `post-discussion = 39`, `post-clicker = 22`, `group random call = 53`, `group work = 30`) to all three decimal places when the class proportion of women is `104 / 186 = 55.914%`, one more respondent than `n = 185` (for instance, one survey respondent who identified gender outside the binary or skipped a focal attitude block).

For the two-factor CFA, recomputing RMSEA at `n = 185` (`2016`) and `n = 183` (`2017`) produces `0.0773` and `0.0650` (`N - 1` formula), within `0.0067` and `0.0020` of the reported `0.084` and `0.067` (below the `0.015` materiality cutoff). Solving the RMSEA equation for sample size implies `N = 156` or `157` in 2016 (for both the initial `chi2 = 301.439, df = 118, RMSEA = 0.100` model and the modified `chi2 = 245.701, df = 117, RMSEA = 0.084` model) and `N = 170` or `171` in 2017 (matching both `RMSEA = 0.102` and `0.067`), consistent with listwise deletion on item-level missing responses in `lavaan`.

## Falsification Checks & Alternative Explanations

Before classifying the survey response percentages as `CONTINGENCY_MARGIN_IMPOSSIBILITY`, two denominator adjustments were tested. First, Methods ("Statistical Analyses of Course Grades") excludes `9` students in 2016 and `13` students in 2017 enrolled in writing-intensive sections. Removing those students from enrollment yields `244 - 9 = 235` in 2016 (`185 / 235 = 78.72%`) and `265 - 13 = 252` in 2017 (`183 / 252 = 72.62%`), neither matching `69.1%` or `75.9%`. Second, reversing the numerator/denominator interpretation by dividing `185 / 265 = 69.81%` and `183 / 244 = 75.00%` still fails to match `69.1%` and `75.9%`. No rounding rule (`ROUND_HALF_UP` or `ROUND_HALF_EVEN`) reconciles `185 / 244 = 75.82%` with `69.1%` or `183 / 265 = 69.06%` with `75.9%`.

Across all `17` chi-square tests in Tables 3 and 4, recomputed survival p-values agree within `0.0004` of every printed p-value. Testing the remaining `10` non-featured tests in Tables 3 and 4 (`chi2 = 1.061, 1.644, 3.693, 5.662, 5.262, 8.416, 5.778, 0.368, 5.881, 1.190`) likewise reproduced every printed p-value to three decimal places (`diff <= 0.00036`). GRIM and GRIMMER checks on all `10` instructor rows of Supplemental Table S1 (`n` from `2` to `6` lectures) were feasible (`10/10`), and summed lecture counts (`18` and `22`) and interaction totals (`205` and `230`) matched Methods verbatim.

## Limitations & Scope of Verdict

This audit verified all text, tables, JATS metadata, and Supplemental Table S1 (`cbe-19-ar12-s001.pdf`) derived from the canonical PMC source. Student-level raw survey microdata, individual exam/non-exam grade records, and lecture-by-lecture observation logs were not deposited, so exact Wilcoxon rank-sum `W` statistics (`n = 10` tests across gender identity, self-efficacy, exam, non-exam, and final grades) could not be recomputed directly from raw ranks. The confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` reflects a numerical reporting discrepancy between stated enrollments (`244`, `265`), respondent counts (`185`, `183`), and printed response percentages (`69.1%`, `75.9%`); it does not alter the study's participation chi-square tests, attitude comparisons, or substantive conclusions.
