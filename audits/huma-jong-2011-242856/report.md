# Audit Report: Fluency Training in the ESL Classroom: An Experimental Study of Fluency Development and Proceduralization

- Work ID: `huma-jong-2011-242856`
- Track: `humanities`
- DOI: `10.1111/j.1467-9922.2010.00620.x`
- PMCID: none (open-access author pre-print)
- Journal: Language Learning

## Target Work & Canonical Source Anchors

The canonical source is the open-access author pre-print PDF hosted by the VU Research Portal (`pdf_huma-jong-2011-242856`, `oa_pdf`, SHA-256 `82d68b41f97dd402a1b4958b0b34e4d2411d1a6bccc11b6208fee0cd4b6cbf55`). The paper reports a 2011 experimental study in which students of English as a second language gave three training sessions of 4/3/2 minute speeches, with two-minute speeches at pre-test, immediate post-test and delayed post-test. The table footnotes print the group sizes as Repetition n = 10, Repetition-II n = 5 and No Repetition n = 9, which sum to 24. The printed error degrees of freedom in the pre-/post-test F tests, F(4, 42) and F(2, 42), are consistent with three groups and 24 students (2 x (24 - 3) = 42). The training analyses collapse Repetition and Repetition-II to n = 15 and compare them with n = 9, which also totals 24. These sample sizes are derived from the printed footnotes and degrees of freedom, not from a printed total.

The audit refers only to the pre-print text. The published Language Learning version was not in the cache and was not compared, so a difference between the two versions cannot be excluded.

## Audited Claims & Verbatim Quotes

The paper makes two groups of statistical claims. The first concerns the pre-/post-test data, where the paper reports that fluency gains show proceduralization for the Repetition and Repetition-II groups. The second concerns the training-session data, where the paper reports multivariate effects of delivery and of delivery by condition on four fluency measures. The primary claim for this audit is the articulation-rate result in the training data. The quote below is taken from the preprint text as extracted by `desk.py quote`:

> "interaction between delivery and condition (F(6, 86) = 6.549, p = .000, partial η2 = .324; F(6, 86) = 1.943, p = .035, partial η2 = .156, respectively)"

The paper's statistical analysis section states the method and the decision rule: "General linear model (GLM) analyses with repeated measures were used to analyze the fluency data", "multivariate GLMs were used with the three sessions (Session A, B, C) as measures", "A series of post-hoc two-tailed t-tests was performed", and "The alpha level for all statistical tests was set at .05."

## Deterministic Forensic Verification

Fourteen printed test statistics were extracted from the Results text. Each F or t statistic, its printed degrees of freedom and its printed p-value were entered into the nhst check. The kernel recomputed the two-tailed p-value from the statistic and degrees of freedom and compared it with the printed p at the printed number of decimals. Rows run: 14. Rows sealed: 13, all REPRODUCED_CLEAN. The fourteenth row, F(6, 86) = 1.943, is described below and in the falsification section; it was removed from the sealed checks at review because its printed values are internally inconsistent in a way that points to a transcription slip rather than to a deterministic p-value error. The recomputed p-values were produced with scipy 1.18.1 (F tests by the survival function of the F distribution, t tests by two times the survival function of the t distribution).

| Printed test | Printed p | Recomputed p | Result |
|---|---|---|---|
| F(4, 42) = 3.897 | .009 | 0.00884 | REPRODUCED_CLEAN |
| F(4, 42) = 2.563 | .052 | 0.05216 | REPRODUCED_CLEAN |
| F(2, 42) = 7.232 | .002 | 0.00200 | REPRODUCED_CLEAN |
| F(6, 86) = 6.039 | .000 | 0.00003 | REPRODUCED_CLEAN |
| F(6, 86) = 3.628 | .003 | 0.00295 | REPRODUCED_CLEAN |
| F(6, 86) = 4.329 | .001 | 0.00073 | REPRODUCED_CLEAN |
| F(6, 86) = 6.516 | .000 | 0.00001 | REPRODUCED_CLEAN |
| F(6, 86) = 2.633 | .022 | 0.02159 | REPRODUCED_CLEAN |
| F(6, 86) = 6.549 | .000 | 0.00001 | REPRODUCED_CLEAN |
| F(6, 86) = 1.943 | .035 | 0.08290 | not sealed (see text) |
| t(9) = 3.647 | .005 | 0.00534 | REPRODUCED_CLEAN |
| t(9) = 2.932 | .017 | 0.01670 | REPRODUCED_CLEAN |
| t(4) = 3.189 | .033 | 0.03325 | REPRODUCED_CLEAN |
| t(8) = 2.255 | .054 | 0.05414 | REPRODUCED_CLEAN |

The F(6, 86) = 1.943 row is the only one whose recomputed p falls on the other side of the paper's stated alpha of .05: the printed p is .035 and the p recomputed from the printed F and df is .083. The printed F, degrees of freedom and p are all printed values, and the recomputed p is derived from them.

The partial eta-squared values were also compared with the univariate formula, partial eta-squared = F x df1 / (F x df1 + df2). The eight pre-/post-test and training-session values with F statistics other than 1.943 and 6.549 reproduce to within .001. For F(6, 86) = 1.943 the formula gives .119, while the paper prints .156. For F(6, 86) = 6.549 the formula gives .314, while the paper prints .324. For a Wilks-type multivariate test with s = 2, as implied by F(6, 86), partial eta-squared equals 1 minus the square root of Wilks' lambda, and that quantity converts to F by the same formula, which is why the other eight values reproduce. Partial eta-squared has no kernel check in this repository, so these two values are reported here and are not sealed. They matter for the 1.943 row because they show that the articulation-rate sentence is the one place where the printed F, p and effect size do not agree with each other.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the single failed computation. With the printed F = 1.943 and df = (6, 86), the p-value is .083 and not .035. The printed p of .035 corresponds to F = 2.388 at the same degrees of freedom, which was found by root-finding on the F survival function. The printed partial eta-squared of .156 corresponds to F = 2.649 under the univariate formula, and that F gives p = .021. The printed p and the printed partial eta-squared therefore point to two different F values, 2.39 and 2.65, and neither is the printed 1.943. No single-digit substitution in the printed F gives a p-value within .0005 of .035 at df = (6, 86). The nearest single-digit variants give p = .075 (1.993) and p = .012 (2.943), and neither is within the rounding range of the printed value.

Rounding bounds: a printed F of 1.943 can lie between 1.9425 and 1.9435, and across that range the recomputed p lies between .08282 and .08298. Rounding of the printed F therefore cannot move the p-value to .035. The degrees of freedom are printed, so they are read rather than derived.

No figure image was used. All numbers in this section are printed values from the text, derived values computed from them, or the rounding bounds computed above.

## Falsification Checks & Alternative Explanations

The kernel's mismatch on the F(6, 86) = 1.943 row was tested against the benign alternatives that the paper does not rule out, as the audit rules require. Three alternatives were run.

First, integer degrees of freedom. For F = 1.943, every integer pair with df1 from 1 to 11 and df2 from 1 to 199 was evaluated. No pair gives a p-value within .0005 of .035. Over df2 values from 80 to 92 at df1 = 6, p ranges from .0821 to .0839, so the mismatch does not depend on the exact printed df2.

Second, a Greenhouse-Geisser-type correction, which scales both degrees of freedom by a factor epsilon. For epsilon from 0.5 to 1.0, p ranges from .1369 down to .0829. Corrections of this kind raise the p-value, not lower it, and none reaches .035.

Third, a single-digit typo in the printed F value. Every single-digit substitution in the printed F was evaluated. None gives a p-value within .0005 of .035 at df = (6, 86). The variant 2.943 gives p = .012 and 1.993 gives p = .075, and neither matches the printed p.

None of these three alternatives reproduces the printed p from the printed F. A fourth alternative was considered at review: a transcription slip in the printed F itself, by more than one digit. The printed partial eta-squared of .156 implies F = 2.65 and p = .021, the printed p of .035 implies F = 2.39, and the paper states that the univariate interaction tests were significant in Sessions A and C. Two of the three printed values in the sentence, and the univariate results that follow it, therefore place the interaction below .05, and only the printed F places it above. The same sentence also carries a second effect-size inconsistency (6.549 with .324, where the F implies .314), which again points to a slip in that sentence's F values. Because the pre-print cannot show which printed value is wrong, and the most consistent reading leaves the significance decision unchanged, the row is recorded here as an unresolved internal inconsistency and is not sealed as a p-value finding. The paper names its test family: it states that the training analyses were multivariate GLMs with repeated measures and that all tests used alpha = .05. It does not name the multivariate approximation, such as Wilks or Pillai, that generated the printed F and degrees of freedom. The printed F and df are therefore taken as the paper's approximate test. If the authors used a different approximation for this particular test, the printed F or df would have to differ from the values shown, and the pre-print cannot show that. This limitation applies to every multivariate row in the paper.

The remaining 13 checks are clean on their printed decisions. Their p-values match the printed values at three decimals, and the two near-threshold rows, F(4, 42) = 2.563 with p = .052 and t(8) = 2.255 with p = .054, also match and fall on the same side of .05 as printed. The t(4) = 3.189 row with p = .033 also matches and sits close to the threshold.

Discrepancies seen but not counted: the partial eta-squared values described in the Deterministic Forensic Verification section, for F(6, 86) = 1.943 and F(6, 86) = 6.549. Table 7 correlation significance markers were not checked because the PDF text layer does not bind them reliably to rows and columns. Tables 2 to 6 and 8 were not checked for the same reason.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on 13 sealed nhst checks. The articulation-rate interaction, reported as F(6, 86) = 1.943 with p = .035 and partial eta-squared .156, is internally inconsistent: the printed F gives p = .083, while the printed p and effect size point to F values of 2.39 and 2.65. It is described in this report and is not sealed, because the pre-print cannot show which value is mistyped. A reader should not take the printed F of 1.943 at face value. This verdict applies to the pre-print text only, and the published version may differ.

The audit did not check the descriptive tables, which the PDF text layer scrambled, the Table 7 correlation significance markers, or any supplement, since none was provided. The audit also does not judge the study design, the choice of multivariate approximation, or the conclusions drawn from the data beyond the printed statistics. The articulation-rate inconsistency concerns a speed measure that the paper describes as unrelated to proceduralization, so it does not bear on the paper's proceduralization conclusions. Thirteen clean checks support the statistical reporting in the rest of the paper, and they do not establish the correctness of any value that was not checked.
