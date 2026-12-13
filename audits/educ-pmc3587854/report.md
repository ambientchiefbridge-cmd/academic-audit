# Audit Report: Figure facts: encouraging undergraduates to take a data-centered approach to reading primary literature

- Work ID: `educ-pmc3587854`
- Track: `education-policy`
- DOI: `10.1187/cbe.11-07-0057`
- PMCID: `PMC3587854`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3587854` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3587854&retmode=xml` (SHA-256: `52bfa569d31e51c7ab33b375351caad6e3043e172e68e46162476db1dfe9797e`)

Round and Campbell (2013) evaluated the Figure Facts reading template in an upper-level undergraduate Cellular and Molecular Neuroscience course (BIO 333) at Davidson College across two semesters: 14 students in Spring 2011 and 16 students in Spring 2012. In Spring 2012, the authors measured time spent examining figures and margin notations (weeks 1 and 15) and administered three ungraded 30-minute data-interpretation skills tests (weeks 1, 9, and 15) scored from −14 to +5, alongside a single-sitting comparison cohort of 15 students in Fall 2012 Stem Cell Biology who had completed the prerequisite BIO 111 course. Anonymous attitude surveys on a 5-point Likert scale were collected across both cohorts (`n = 29` after omitting one absent student). Canonical JATS metadata records receipt on 2011-07-14, revision and acceptance on 2012-10-24 (468 days turnaround) under Monitoring Editor Vivian Siegel, and Spring 2013 publication.

## Audited Claims & Verbatim Quotes

All six parametric hypothesis tests, the three significant primary outcomes, and the JATS review chronology were extracted directly from `pmc_pmc3587854`:

- **Week 9 vs. Week 15 data-interpretation skills test (`chk_nhst_skills_w9_w15`)**:
  > "analyzed eight primary research papers in detail, the average score improved significantly ( t (14) = 4.22, p < 0.001) to +1. By week 15, students’ performance trended upward to +2, but the difference between week 9 and week 15 was not statistically significant ( t (1) = 0.94, p = 0.36)."
- **Time-on-task figure attention (`chk_nhst_time_on_task`)**:
  > "increase in the percent time spent interpreting data figures was statistically significant ( t (13) = 5.5, p < 0.001). Figure 2. Students spent more time examining data figures after using Figure Facts for 15 weeks... Error bars, SEM; ***, p < 0.001 by paired t test; week 1: n = 14; week 15: n = 16. Two students were omitted from the week 1 analysis due to incorrect completion of the assessment."
- **Handwritten margin notations (`chk_nhst_figure_notations`)**:
  > "the printed figure panels, whereas in week 15, students marked 38% of the figure panels ( t (15) = 4.4, p < 0.001)."
- **Control group skills test comparisons (`chk_nhst_control_1v2`, `chk_nhst_control_1v3`)**:
  > "order in one sitting showed no significant improvement between the first and second test ( t (13) = 0.18, p = 0.86) or the first and third test ( t (13) = 1.94, p = 0.08)."
- **Analytical method and cohort anchors**:
  > "performance was tracked using anonymous identification numbers, and data were analyzed using paired t tests. We also administered the skills tests to a control group of 15 Davidson students who had"
  > "participation rate for the three-part assessment was 100%, with some student scores and opinions omitted due to absence from class or incorrect completion of the assignment."

## Deterministic Forensic Verification

Running the deterministic `nhst`, `evidential_fragility`, and `editorial_and_cartel_forensics` kernels against the anchored claims yielded one confirmed numerical inconsistency and seven clean reproductions:

1. **Week 9 vs. Week 15 skills test (`chk_nhst_skills_w9_w15`)**: For `t = 0.94` with `df = 1`, the exact two-tailed Student's *t* p-value is `0.51968299`, which deviates from the reported `p = 0.36` by `0.15968299` (well beyond the 2-decimal rounding tolerance of `0.01`). Neither `0.36` nor `0.5197` crosses `alpha = 0.05`, so the statistical inference of non-significance is unchanged (`MINOR_NHST_DRIFT`).
2. **Week 1 vs. Week 9 skills test (`chk_nhst_skills_w1_w9`)**: For `t(14) = 4.22`, the exact two-tailed p-value is `0.00085660`, consistent with `p < 0.001` (`REPRODUCED_CLEAN`).
3. **Time-on-task (`chk_nhst_time_on_task`)**: For `t(13) = 5.5` (reflecting 14 complete pairs after the two declared week-1 omissions), the exact two-tailed p-value is `0.00010215`, consistent with `p < 0.001` (`REPRODUCED_CLEAN`).
4. **Margin notations (`chk_nhst_figure_notations`)**: For `t(15) = 4.4` (all 16 Spring 2012 students), the exact two-tailed p-value is `0.00051691`, consistent with `p < 0.001` (`REPRODUCED_CLEAN`).
5. **Control group test 1 vs. test 2 (`chk_nhst_control_1v2`)**: For `t(13) = 0.18`, the exact two-tailed p-value is `0.85992808`, rounding to `0.86` (`REPRODUCED_CLEAN`).
6. **Control group test 1 vs. test 3 (`chk_nhst_control_1v3`)**: For `t(13) = 1.94`, the exact two-tailed p-value is `0.07438653`, within the 2-decimal tolerance (`0.005613 <= 0.01`) of `0.08` (`REPRODUCED_CLEAN`).
7. **P-curve across primary endpoints (`chk_evidential_fragility_pcurve`)**: Combining `t(13) = 5.5`, `t(15) = 4.4`, and `t(14) = 4.22` (median exact `p = 0.000517`) shows strong right-skew (`p_right_skew = 4.553e-05`), zero values in `(0.025, 0.05]`, and no evidence of left-skewed clustering (`p_left_skew = 0.99999572`) or underpowered 33%-power failure (`p_inadequate_33 = 0.9996268`).
8. **Editorial chronology (`chk_editorial_timeline`)**: Receipt (`2011-07-14`), revision/acceptance (`2012-10-24`), and publication (`2013-01-01`) span 468 days with no timeline inversions (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under the stated paired *t*-test on the Spring 2012 cohort (`n = 16`), degrees of freedom equal `n_pairs - 1`. In week 1 versus week 9, the paper reports `df = 14` (`15` complete pairs, consistent with one student absent). For week 9 versus week 15, holding `t = 0.94` fixed and varying the degrees of freedom shows the exact mechanism behind the printed tuple:

- At the printed `df = 1` (which would imply only 2 paired students out of 16), two-tailed `p = 0.519683` and one-tailed `p = 0.259841`.
- At `df = 13` (14 pairs), two-tailed `p = 0.364357`, which rounds to `0.36`.
- At `df = 14` (15 pairs, matching week 1 vs. week 9), two-tailed `p = 0.363154`, which rounds to `0.36`.
- At `df = 15` (all 16 pairs), two-tailed `p = 0.362110`, which rounds to `0.36`.

Because every `df` from 13 to 15 reproduces `p = 0.36` to two decimal places when `t = 0.94`, the observable discrepancy is most parsimoniously explained by a missing second digit in `t(1)` (for example, `t(14)` or `t(15)` printed as `t(1)`).

## Falsification Checks & Alternative Explanations

We systematically evaluated benign explanations for both candidate NHST discrepancies identified during pre-screening:

- **Input-statistic rounding on `t(1) = 0.94, p = 0.36`**: Across the entire two-decimal rounding interval `t in [0.935, 0.945)` at `df = 1`, two-tailed `p` spans `[0.5179, 0.5214]` and one-tailed `p` spans `[0.2590, 0.2607]`. Neither tail comes within `0.10` of `0.36`, ruling out rounding or tailedness. Multiple-testing adjustments (Bonferroni or Holm) would increase `p` above `0.52` rather than reduce it to `0.36`.
- **Input-statistic rounding on control `t(13) = 1.94, p = 0.08`**: Although literal evaluation at `t = 1.94` yields `p = 0.074387` (`0.07` at 2 decimals), automated pre-screening flagged this test only because it defaulted to 3-decimal p-value tolerance (`0.0005`). Evaluating at the reported 2-decimal precision (`p_decimals = 2`) yields `REPRODUCED_CLEAN`, and any unrounded statistic in `[1.9350, 1.93536]` rounds to `1.94` while producing an exact two-tailed p-value in `[0.075001, 0.075049]`, which rounds cleanly to `0.08`. We therefore retain this test as clean rather than classifying it as an error.
- **Survey percentages and Figure 4 caption**: The Figure 4 caption reports `*, p = 0.035; ***, p < 0.001; n = 29` without printing the underlying test statistics, so those two p-values cannot be independently recomputed from JATS XML alone. Midsemester prose percentages (`80%`, `90%`, `60%`) appear rounded to the nearest 10% (whereas `38%` corresponds to `11/29 = 37.93%`).

## Limitations & Scope of Verdict

This audit is bounded strictly to the canonical PMC JATS XML full text (`pmc_pmc3587854`). Student-level raw scores, pre/post survey distributions, and the supplementary PDF (`supp_12.1.39_CombinedSupMats1.pdf`) were not re-analyzed at the individual-observation level, and the Figure 4 Likert-item test statistics underlying `p = 0.035` and `p < 0.001` are not printed in the text. Within the auditable text, five of six reported *t*-tests, the primary outcome *p*-curve, and the editorial timeline reproduce cleanly, while the printed week 9 versus week 15 statistic (`t(1) = 0.94, p = 0.36`) contains a localized degrees-of-freedom / p-value discrepancy that does not alter the paper's non-significant conclusion at `alpha = 0.05`.
