# Audit Report: Gender gaps in achievement and participation in multiple introductory biology classrooms

- Work ID: `educ-pmc4152209`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-10-0204`
- PMCID: `PMC4152209`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc4152209` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4152209&retmode=xml` (SHA-256: `f7abf88606a98cedbfefb9ed4c25d0c8c4bf9f2d211fb4ec30687a4be86cdc91`)

Eddy, Brownell, and Wenderoth (2014) examined gender disparities in exam achievement (Study 1) and whole-class verbal participation (Study 2) across a three-course introductory biology sequence for science majors over a two-year period at a public R1 university. Study 1 analyzed `n = 7841` student-course observations from more than 5,000 enrolled students across 23 course offerings taught by 26 instructors, modeling standardized exam z-scores via linear mixed-effects models and AICc multimodel averaging. Study 2 coded 78 video recordings across three sessions for each of 18 qualifying instructors who had at least five whole-class verbal interactions and fewer than 20% unassignable speaker genders, partitioning interactions into spontaneous student questions (`n = 11` classrooms), volunteer responses (`n = 13` classrooms), and random-call responses (`n = 4` classrooms). The JATS XML header records standard review chronology (received 2013-10-28, revised 2014-05-20, accepted 2014-05-23, published 2014-09-02; 207-day turnaround) and a forward link to a subsequent erratum (`PMC4255359`, Winter 2014, p. 738).

## Audited Claims & Verbatim Quotes

In Study 2, the Methods section specifies individual two-tailed t-tests across instructors comparing observed female participation percentages against female enrollment percentages:

> "To explore the gender bias in each interaction type across all instructors, a two-tailed t test was performed across all the instructors for student questions, volunteer responses, and random call, individually. In addition a nonparametric Kruskal-Wallis analysis of variance was performed to determine whether instructor gender influenced female response rates."

In the Results for Study 2, the paper reports three t-tests and two Kruskal-Wallis chi-square tests:

> "Across 11 classrooms that had spontaneous student questions, there was not a significant difference (two tailed t test: p = 0.319) between the proportion of females enrolled in a class (58.7 ± 3.5% SD) and the proportion of questions asked by females (39.9 ± 22.5%)."

> "On the other hand, across the 13 classrooms in which there were volunteer responses, the number of responses attributed to females (36.7 ± 12.9%) was significantly lower (p = 0.042) than would be expected based on the number of females enrolled in each class (59.2 ± 3.6%)."

> "Unlike spontaneous student questions or volunteer responses, there were no significant gender differences in participation when participation was based on random call (p = 0.9). In this case 61.0 ± 0.04% of students in the class were female and 60.0 ± 11.8% of the participants in random call were female (Figure 3)."

> "We found no evidence that instructor gender moderated any of these participation patterns (volunteer: χ2 = 0.34, df = 1, p = 0.56; student questions: χ2 = 0, df = 1, p = 1)."

In Study 1, Table 2 reports model-averaged regression coefficients, standard errors, and p-values across 19 fixed-effect parameters, including:

> "Female -0.21 ± 0.04 <0.0001"

> "Latin@*Female 0.22 ± 0.10 0.026"

> "Female Student*Only Female Instructor(s) 0.10 ± 0.05 0.024"

## Deterministic Forensic Verification

All seven kernel checks in `proof.json` were executed deterministically against the SHA-256-verified JATS XML source:

1. **Spontaneous student questions two-tailed t-test (`chk_study2_spontaneous_ttest_p_mismatch`, `nhst`, `DECISION_P_MISMATCH`)**: From `n1 = 11` (`58.7 ± 3.5%`) and `n2 = 11` (`39.9 ± 22.5%`), the pooled-variance unpaired two-sample t-test yields `t(20) = 2.738292` and exact two-tailed `p = 0.012668` (`abs_p_delta = 0.306332`), crossing the `alpha = 0.05` significance threshold opposite to the reported non-significant `p = 0.319`.
2. **Volunteer responses two-tailed t-test (`chk_study2_volunteer_ttest_drift`, `nhst`, `MINOR_NHST_DRIFT`)**: From `n1 = 13` (`59.2 ± 3.6%`) and `n2 = 13` (`36.7 ± 12.9%`), the pooled-variance unpaired t-test yields `t(24) = 6.057303` and exact two-tailed `p = 2.96e-6` (`abs_p_delta = 0.041997`), compared with the reported `p = 0.042`. Both reported and recomputed p-values lie below `alpha = 0.05`, preserving the 0.05 threshold decision while drifting by more than four orders of magnitude.
3. **Random call participation t-test (`chk_study2_random_call_ttest`, `nhst`, `REPRODUCED_CLEAN`)**: For `n = 4` classrooms (`61.0%` enrolled vs `60.0 ± 11.8%` random call), `t(6) = 0.160357` yields `p = 0.8779` when interpreting the printed `0.04%` SD as a unit-scaled proportion (`4.0%`), or `t(6) = 0.169492` (`p = 0.8710`) using literal `0.04%`. Both round to the reported `p = 0.9`.
4. **Kruskal-Wallis instructor-gender moderation (`chk_study2_kw_volunteer`, `nhst`, `REPRODUCED_CLEAN`)**: `chi2 = 0.34, df = 1` yields exact `p = 0.559829` (reported `p = 0.56`), and `chi2 = 0, df = 1` yields `p = 1.0` (reported `p = 1`).
5. **Table 2 regression parameters (`chk_table2_female_main_effect`, `chk_table2_latin_female_interaction`, `nhst`, `REPRODUCED_CLEAN`)**: All 19 fixed-effect rows in Table 2 are consistent with `z = beta / SE` within two-decimal rounding bounds. For example, `Female` (`-0.21 ± 0.04`) gives `z = -5.25` (`p = 1.52e-7 < 0.0001`), and `Latin@*Female` (`0.22 ± 0.10`) gives `z = 2.20` (`p = 0.0278`, matching `0.026` within rounding).
6. **Editorial timeline (`chk_editorial_timeline`, `editorial_and_cartel_forensics`, `REPRODUCED_CLEAN`)**: Review chronology is monotonically ordered over 207 days, and 0 of 122 references cite handling editor Deborah Allen.

Three additional descriptive arithmetic discrepancies appear in the manuscript text and Table 1 without affecting the deterministic NHST kernels: (a) in `The Classes`, instructor structure shares (`33.3%` single-instructor, `66.7%` co-taught) and instructor-gender shares (`33.3%` male-only, `37.5%` mixed, `29.2%` female-only) correspond to integer counts out of `N = 24` (`8/24, 16/24` and `8/24, 9/24, 7/24`), whereas the text states `23` classes throughout; (b) in Table 1, Rank 5 reports `AICc = 18023.5` and `Delta_i = 1.95` even though `18023.5 - 18019.9 = 3.60` (and its Akaike weight `0.07` matches `Delta_i = 3.60`, not `1.95`), while Rank 4 duplicates `+ Ethn` and Rank 6 repeats Rank 3's formula; and (c) in Study 1 Results, multiplying `beta = -0.21` by `SD = 42.8` points yields `8.99` points (`2.2%` of 400), not the stated `"11 points (2.8%)"`, and reducing a gap from `11` to `7` points is a `36.4%` reduction (`47.6%` using `-0.21 + 0.10 = -0.11`), not `"reduced by 62%"` (`7/11 = 63.6%`; `0.16/0.26 = 61.5%`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Study 2 spontaneous student questions (`n = 11` classrooms), reproducing the reported `p = 0.319` at `df = 20` requires `|t| = 1.022`, which with the observed variance (`SE = 6.866%`) would correspond to a mean difference of `7.02%` rather than `18.8%` (`58.7% - 39.9%`), or conversely a pooled SD of `43.1%` rather than `16.1%` holding the `18.8%` mean difference fixed. For Study 2 volunteer responses (`n = 13` classrooms), reproducing `p = 0.042` at `df = 24` requires `|t| = 2.148`, corresponding to a mean difference of `7.98%` rather than `22.5%` (`59.2% - 36.7%`).

Because classroom participation and enrollment percentages are paired within the same classrooms, we evaluated sensitivity across the entire mathematically feasible correlation range `r in [-1, 1]` for paired differences `X - Y`. By the triangle inequality, `SD(X - Y) = sqrt(s1^2 + s2^2 - 2*r*s1*s2) <= s1 + s2`. For spontaneous questions, even at the extreme impossible boundary `r = -1`, `SD_diff <= 26.0%` and `SE_diff <= 7.839%`, forcing `|t| >= 2.398` (`df = 10`, `p <= 0.0374`). Under any non-negative correlation (`r >= 0`), `p <= 0.0209`. Thus no correlation structure can raise the two-tailed p-value near `0.319` or above `alpha = 0.05`.

## Falsification Checks & Alternative Explanations

We systematically tested benign statistical explanations for the `p = 0.319` spontaneous-question discrepancy:

- **Welch unequal-variance t-test**: Because the SD of spontaneous-question female share (`22.5%`) is more than six times the SD of enrollment female share (`3.5%`), Welch's approximation reduces degrees of freedom from `20` to `10.4837`, yielding `p = 0.020075`, which remains significant below `alpha = 0.05`.
- **One-sample t-test**: Testing the `n = 11` question proportions (`39.9 ± 22.5%`) against the mean enrollment benchmark (`58.7%`) yields `t(10) = -2.7712`, `p = 0.01972 < 0.05`.
- **Rounding tolerance**: Across the full one-decimal rounding box (`enrollment in [58.65, 58.75] ± [3.45, 3.55]`, `questions in [39.85, 39.95] ± [22.45, 22.55]`), minimum unpaired `t` is `2.7175` (`max p = 0.0133`), Welch `max p = 0.0208`, and worst-case paired `r = -1` minimum `|t|` is `2.3762` (`df = 10`, `max p = 0.0389 < 0.05`).
- **One-tailed vs. two-tailed testing**: One-tailed p-values are half of two-tailed p-values (`<= 0.0194`), moving further away from `0.319`.
- **Standard error vs. standard deviation mislabeling**: Interpreting `22.5%` as an SEM would imply `SD = 22.5 * sqrt(11) = 74.6%`. By the Bhatia-Davis inequality, any sample of `n = 11` values bounded in `[0%, 100%]` with mean `39.9%` has sample variance at most `(100 - 39.9) * (39.9 - 0) * (11 / 10) = 2637.79`, capping the maximum possible sample SD at `51.36%`. Thus `22.5%` cannot be an SEM.
- **Multiple-testing adjustment**: Methods declares no Bonferroni or Holm correction for the three interaction-type t-tests (and `p = 0.9` for random call is unadjusted). Even applying an unstated 3-test Bonferroni multiplier to `p = 0.0127` yields `0.0380 < 0.05`.
- **Table 2 borderline rounding**: We verified that Table 2's `Female Student*Only Female Instructor(s)` (`0.10 ± 0.05, p = 0.024`) and `Female Student*1 Female/1 Male Instructor` (`0.07 ± 0.04, p = 0.055`) fall inside their respective two-decimal rounding intervals (`p in [0.0196, 0.0841]` and `p in [0.0321, 0.1486]`) and therefore are not classified as discrepancies.

## Limitations & Scope of Verdict

This audit is restricted to the canonical JATS XML full text of `PMC4152209` and deterministic statistical recalculations from published summary parameters. Raw student-level exam records (`n = 7841`), mixed-effects model covariance matrices, classroom-level video coding logs, and the separate Winter 2014 correction notice (`PMC4255359`) were not deposited in the canonical XML or examined in a sandboxed dataset re-execution. In particular, for Study 2 (`n = 11` and `n = 13` classrooms), we bound paired t-test p-values across all mathematically admissible within-classroom correlations `r in [-1, 1]` rather than recomputing from raw classroom pairs; however, because the decision flip (`p <= 0.0389` vs. reported `p = 0.319`) holds unconditionally across every feasible correlation and rounding bound, the finding is invariant to the unobserved pairing correlation.
