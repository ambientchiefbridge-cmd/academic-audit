# Audit Report: Direct versus Indirect Explicit Methods of Enhancing EFL Students' English Grammatical Competence: A Concept Checking-Based Consciousness-Raising Tasks Model

- Work ID: `educ-ej1076887`
- Track: `education-policy`
- Journal: English Language Teaching (Canadian Center of Science and Education), Vol. 6, No. 1
- Authors: Trang Thi Doan Dang; Huong Thu Nguyen

## Target Work & Canonical Source Anchors

The canonical source is the open-access PDF listed in the source snapshot as `pdf_educ-ej1076887`, retrieved from ERIC at `https://files.eric.ed.gov/fulltext/EJ1076887.pdf` and pinned by SHA-256 `d1fdf1e2b1ccf41174e5f4351ebdd38b75f5f0596aa0861cf30cab7e02b99a0f`. The PDF is ten pages and about 7,700 words. Its running header gives an online publication date of December 12, 2012, while the bundle metadata carries 2013-01-01 as the published date; the audit uses the PDF text.

The study is a quasi-experimental comparison of two grammar-teaching methods with eleventh-grade EFL students at one high school in Ho Chi Minh City. Ninety-four students in two intact classes of 47 each were compared. The experimental group received indirect explicit grammar instruction through consciousness-raising tasks, and the control group received direct explicit instruction. Instruments were a rule analysis test (RAT), a grammar test (GT), an oral test (OT), a delayed written test (WT), and a questionnaire. Table 1 reports independent-samples t-tests on the post-test scores, and the text reports correlations and questionnaire frequencies.

Two design descriptions in the paper do not match each other. The abstract describes students as "randomly assigned," while Section 2 describes two classes "selected" because their grades were relatively equal. This is recorded as a description and was not analysed further.

## Audited Claims & Verbatim Quotes

Table 1 on page 5 gives, for each test, the group size, mean, standard deviation, t, degrees of freedom and two-tailed significance. The RAT row reads "RAT Group 1(EG) 47 .767 .178 2.44 92 .016" against "Group 2 (CG) 47 .680 .169". The GT row reads "GT Group 1 47 .624 .178 .584 92 .561" against "Group 2 47 .602 .175". The OT row reads "OT Group 1 47 5.93 1.08 2.75 92 .007" against "Group 2 47 5.39 .783". The text states that the RAT difference is significant ("Sig. (2-tailed) value of .016"), that the GT difference is not (p = .561), and that the OT difference is significant (p = .007).

Two checks were run on the GT and OT rows. The GT check tests the printed t of 0.584 with 92 degrees of freedom against the printed p of .561. The OT check tests the printed t of 2.75 with 92 degrees of freedom against the printed p of .007. The methods statement used for both is "Independent Sample T-tests were first applied to analyze the statistical differences."

## Deterministic Forensic Verification

Two checks are counted and both are verified as clean. In check 1 (GT), the kernel recomputes a two-tailed p of 0.5606 from t = 0.584 and df = 92, which rounds to the printed .561. In check 2 (OT), the recomputed two-tailed p is 0.0072, which rounds to the printed .007. Both checks use the printed statistics only.

The RAT row was not counted. Its printed t of 2.44 gives a recomputed two-tailed p of 0.0166 at df = 92. The printed value .016 is therefore below the recomputed value at the third decimal, which is the pattern expected from truncation rather than rounding. The significance decision is the same either way, so the item is recorded here as a discrepancy and left out of the checks, as the rules require for mismatches that do not change the decision.

As a supporting recomputation not counted as a check, I derived each t from the printed means, standard deviations and group sizes using the pooled standard error for equal n = 47. Across the rounding ranges of the printed means and standard deviations, the RAT t falls between 2.27 and 2.59 (printed 2.44), the GT t between 0.575 and 0.633 (printed 0.584), and the OT t between 2.72 and 2.84 (printed 2.75). All three printed values lie inside their ranges. These summary-based ranges are wide because the standard deviations are printed to three decimals and the means differ by small amounts, so they support internal consistency and do not independently test the printed t values.

The correlations in Section 3.2 (for example RAT with GT, r = .513 in the experimental group) and the questionnaire percentages in Section 3.3 were not counted. No p-value is printed for the correlations, so they cannot be checked against a printed significance value. The questionnaire figures are printed without the counts that would allow a reconciliation.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the design as the paper describes it and marks which printed tests were checked. The paper's own design wording bears on the counterfactual: if the two classes were assigned as intact units rather than individually, the nominal df of 92 treats the 94 students as independent observations, which would make the reported p-values optimistic. The paper does not discuss clustering by class, and I did not re-estimate any test under a clustered model, so this is a stated limitation and not a computed correction.

Within the arithmetic, the sensitivity of the verdict to rounding is small. The printed GT p of .561 is reproduced for any t between 0.5827 and 0.5842, and the printed t of 0.584 lies inside that range. The printed OT p of .007 is reproduced for any t between 2.734 and 2.785, and the printed t of 2.75 lies inside that range.

A separate observation concerns the oral test means. If the OT score were an integer total across 47 students, a printed mean of 5.93 would require an integer sum between 278.48 and 278.95, and a printed mean of 5.39 would require an integer sum between 253.10 and 253.57. Neither interval contains an integer. The paper does not describe how the OT was scored, so this could reflect averaging or half-point scoring. The GRIM test was not run, because its required condition, a verified number of items per score, cannot be established from the paper.

## Falsification Checks & Alternative Explanations

The main alternative to the reported differences is that the groups differed before the intervention. The paper reports a pre-test and states that the two classes had relatively equal English grades, but it does not print pre-test statistics in Table 1, so baseline equivalence is not tested here. The third alternative is a clustering effect from intact classes, described above. A fourth is that the tests were not adjusted for multiple comparisons: three t-tests were run at alpha .05, and the paper does not apply a correction. Under a Bonferroni-type adjustment across three tests (threshold about .0167), the OT p-value of .007 stays below the threshold, while the recomputed RAT p of 0.0166 stays below it by a very small margin, so the RAT decision would not survive a small upward change in its t value. The paper does not state a correction, so the printed decisions are reported as printed.

The attitude section reports 59.6% favourable and 40.4% unfavourable responses among 47 students. Those percentages are consistent with integer counts of 28 and 19 out of 47, but the counts are not printed, so this was not counted as a reconciliation.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN covers only the two counted checks, the GT and OT t-tests in Table 1, and rests on printed statistics. It does not extend to the RAT row, whose printed p differs from the recomputed value at the third decimal and was recorded as a discrepancy, and it does not extend to the correlations, questionnaire results, or the written test. The paper's instruments, rubrics, raw scores, and the pre-test statistics are not available in the PDF, so no check of scoring or baseline equivalence was possible. The randomisation wording and the intact-class design are not reconciled in the text. The verdict makes no statement about the quality of the instruction method, and it is limited to the arithmetic of the printed tests.
