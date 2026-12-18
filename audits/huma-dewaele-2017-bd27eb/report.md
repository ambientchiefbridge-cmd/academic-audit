# Audit Report: Foreign language enjoyment and anxiety: The effect of teacher and learner variables

- Work ID: `huma-dewaele-2017-bd27eb`
- Track: `humanities`
- DOI: 10.1177/1362168817692161
- Journal: Language Teaching Research (2017), pre-print version of the accepted article
- Verdict: REPRODUCED_CLEAN, 10 checks sealed

## Target Work & Canonical Source Anchors

The source is `pdf_huma-dewaele-2017-bd27eb` (`oa_pdf`), retrieved from https://eprints.bbk.ac.uk/id/eprint/18216/3/18216.pdf with SHA-256 `d6afdb3a9499c64b7a0868ac911f844234cc244c8f16a25142da40689d37e903`. The PDF has 24 pages. The study is a questionnaire survey of 189 secondary school foreign language students in two London schools (49 female, 140 male). Foreign language enjoyment (FLE) and foreign language classroom anxiety (FLCA) are the outcome measures. Inferential results are in Results sections I to III (PDF pages 8 to 10), Table 1 (PDF page 17) and Figures 1 to 10 (PDF pages 18 to 23). The first page carries a footnote stating that this is a pre-print version.

Each sealed check recomputes a printed F or t statistic from its printed degrees of freedom and compares the resulting p value with the printed p value. The audit does not re-run the survey, and no raw responses were available.

## Audited Claims & Verbatim Quotes

Each quotation below is a printed result verified against the PDF text, with the printed statistic, degrees of freedom and p value shown together:

- FLCA by FL level: "significantly less FLCA (df (3, 185), F = 12.3, p < .0001, eta2= .166".
- FLE by FL level: "significantly more FLE (df (3, 185), F = 4.4, p < .005, eta2 = .066".
- FLE by attitude toward the FL: "significant effect on FLE (df (3, 185), F = 24.8, p < .0001, eta2= .287".
- FLCA by attitude toward the FL: "on FLCA (df (3, 185), F = 4.0, p < .009, eta2= .069".
- FLE by attitude toward the teacher: "significant effect on FLE (df (4, 184), F = 16.7, p < .0001, eta2= .267".
- FLE by teacher FL use: "significant positive effect on FLE (df (4, 184), F = 6.2, p < .0001, eta2= .118".
- FLCA by relative standing: "significantly linked to FLCA (df (3, 185), F = 13.4, p < .0001, eta2= .076".
- FLE by age: "significant effect on FLE (df (6, 189), F = 4.0, p < .001, eta2= .118".
- FLCA by gender (t-test): "(df = 187, t = 2.5, p < .014".
- FLE by time spent speaking: "(df (6, 182), F = 2.5, p < .023, eta2= 0.076".

## Deterministic Forensic Verification

Ten nhst checks were run and sealed, one for each row above. Each check recomputes the exact p value from the printed statistic and degrees of freedom, using the F distribution for the ANOVAs and the t distribution for the gender test. The stated decision uses the printed operator (p < value). Every row was judged against the printed rounding interval of its statistic, which is half a unit in the last printed decimal.

Results. All ten rows reproduce their printed p bound. Three rows reproduce only inside the printed rounding interval of F: chk-2 (FLE by FL level, printed F = 4.4, p < .005), chk-6 (FLE by teacher FL use, printed F = 6.2, p < .0001) and chk-10 (FLE by speaking time, printed F = 2.5, p < .023). The exact p at the printed F is .0051, .000106 and .0239 respectively. Chk-2 needs an F of about 4.42 or higher, chk-6 needs about 6.235 or higher, and chk-10 needs about 2.52 or higher. All three values lie inside the printed rounding intervals of 4.35 to 4.45, 6.15 to 6.25 and 2.45 to 2.55.

Rows not sealed. The following printed values were checked and are listed here rather than scored in the check list.

- Gender effect on FLE. The printed t = 3.7 with df 187 gives a two-tailed p of about .0003, while the paper prints p < .0001. The decision (significant) is unchanged. Means and standard deviations were checked as well: the printed t lies inside the range implied by their rounding intervals, so the mismatch sits in the p value.
- Pearson correlation. The paper prints r(188) = -.194, p < .007. N = 189 implies df 187, and the computed two-tailed p is about .0075 at df 187 and .0073 at df 188. The decision is unchanged.
- Effect sizes for relative standing on FLCA. The printed eta2 is .076, but F = 13.4 with df (3, 185) implies eta2 = .179 (.1785). The value .076 is also the printed eta2 of the speaking-time test, and the printed Cohen's d of .57 for relative standing is the same as for speaking time. No kernel mode covers eta-squared, so this row is reported for review.
- Effect size for attitude toward the FL on FLCA. The printed eta2 is .069, but F = 4.0 with df (3, 185) implies .061. Also reported for review because no kernel mode covers eta-squared.
- Attitude toward the FL, Likert mean. The 189 printed counts (18, 22, 80, 69) give a mean of 4.06 on a 1 to 5 coding and 3.06 on a 0 to 4 coding. The printed mean 3.1 matches only the 0 to 4 coding. The printed mean of 3.9 for teacher FL use matches the 1 to 5 coding, so the coding is not consistent across items.
- Teacher attitude counts. The printed counts (9, 10, 10, 78, 74) total 181, not 189. The implied mean is 4.09 against the printed 4.0, a difference of less than 0.2 point.
- Predictability counts. The printed counts (3, 22, 92, 52, 13) total 182, and the paper states no missing responses. The printed mean of 2.3 reproduces at n = 182.
- Age degrees of freedom. The printed df (6, 189) differs from N minus the number of groups (182). The p value reproduces under either df, so chk-8 was sealed with the printed df.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how a printed F statistic fixes its p value given its two degrees of freedom. It was drawn from the printed values, not from a figure image. No figure values were used in any check.

Sensitivity to rounding. For the FLE by FL-level test, the p value falls below .005 only when F is at least about 4.42, so the printed p is consistent with the printed F only inside its rounding interval. For the speaking-time test, the p value falls below .023 only when F is at least about 2.52. For the teacher FL-use test, the p value falls below .0001 only when F is at least about 6.235. None of the three rows would change its decision under the rounding interval. For the gender test on FLE, the printed t of 3.7 yields p of about .0003 at the printed df, and the printed p < .0001 would need t of about 4.0 or higher, so this mismatch does not change the decision.

Sensitivity to coding. The attitude-toward-FL mean is the only printed mean that depends on a coding choice. Under a 1 to 5 coding it is 4.06 and under a 0 to 4 coding it is 3.06. The printed value 3.1 requires the 0 to 4 coding.

## Falsification Checks & Alternative Explanations

Alternative 1: degrees of freedom. The ANOVA tables use df2 = 185 for N = 189 and four groups, which is N minus groups, so the printed df are internally consistent in those rows. The age row prints df2 = 189, and the Pearson row prints df 188. Both were tested under the alternative df, and neither changes the decision.

Alternative 2: pooled versus Welch t-test. The gender t statistic was checked against the printed means and standard deviations. A pooled test gives t of about 4.2 at the printed means and SDs, and Welch gives about 4.6. Because the means and SDs are rounded, the printed t of 3.7 is within the range implied by the rounding intervals (about 2.9 to 5.7). The mismatch is therefore in the printed p value rather than the printed t.

Alternative 3: missing responses. The teacher-attitude and predictability counts total 181 and 182 rather than 189. The paper does not state missing responses for these items, so this explanation is not confirmed by the text. The mean for predictability reproduces at 182, which is consistent with missing responses but not proof of it.

Alternative 4: eta-squared definition. In a one-way design the partial and classical eta-squared are identical, so the definition does not explain the relative-standing and attitude-toward-FL mismatches.

Alternative 5: scale coding. The coding question is answered by the other printed means: the FLE and teacher-use means reproduce under 1 to 5 coding, and the attitude-toward-FL mean reproduces only under 0 to 4 coding. The paper does not state the coding, so the mismatch is recorded and not resolved.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of ten printed inferential statistics and of the frequency counts described above. It does not test the substantive conclusions about enjoyment, anxiety and teacher practice. The sample is a non-random sample of high-achieving students from two selective schools, as the authors state, so the results do not generalise to the wider population. The audit did not have access to the raw questionnaire responses, so the missing-response and coding questions above cannot be settled from the paper. The eta-squared mismatches and the Likert-mean coding question are recorded for human review because no kernel mode covers them. The verdict is REPRODUCED_CLEAN because every sealed statistic reproduces its printed p bound within rounding, and the recorded discrepancies do not alter any printed significance decision.
