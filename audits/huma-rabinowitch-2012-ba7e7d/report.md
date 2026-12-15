# Audit Report: Long-term musical group interaction has a positive influence on empathy in children

- Work ID: `huma-rabinowitch-2012-ba7e7d`
- Track: `humanities`
- DOI: `10.1177/0305735612440609`
- PMCID: none (open-access PDF source)
- Journal: Psychology of Music

## Target Work & Canonical Source Anchors

The target is Rabinowitch, Cross and Burnard, "Long-term musical group interaction has a positive influence on empathy in children," Psychology of Music (2012), DOI 10.1177/0305735612440609. The canonical source is the open-access PDF recorded as `pdf_huma-rabinowitch-2012-ba7e7d` (SHA-256: `7e8fa054b9a0475aa7c6250ca7d0be50ae6db05f790559f47f11b064319a846a`). The PDF has 23 pages and about 6,650 words.

The design is a school-based, one-year comparison. Fifty-two children aged 8 to 11 from four UK primary schools were assigned within each school to a music group or a control group. The music group (23 children: 13 girls and 10 boys) took part in the musical group interaction program. The control group (29 children: 15 girls and 14 boys) comprised a games group (n = 8) and a general control group (n = 21). Three empathy measures were used: Matched Faces (score = correct matches / 12), Index of Empathy (correct responses / 22), and a Memory Task (correct selections / 4, with chance at 0.5, given only at the end). Verbal ability (similarities and vocabulary) was measured at both time points. Verbal data from one child were unavailable, so those analyses use 51 children.

The printed counts reconcile with the printed degrees of freedom. The 23 and 29 group sizes match the printed 28 girls and 24 boys. The games and general control subgroups (8 + 21 = 29) match the preliminary F(1,27). The verbal t-tests use df = 49 (51 children). The Matched Faces and Index ANOVAs use F(1,50) (52 children). The Memory Task t-test uses df = 50 (23 + 29 - 2). The precheck found no linked code repository and no deposited dataset, and the paper states that the MATLAB program is available on request. No per-child data were available to the audit.

## Audited Claims & Verbatim Quotes

Six printed inferential statistics were audited. Each fragment below is a verified quote from the PDF, limited to the numeric string, with its page in parentheses.

- Verbal ability, end of study, similarities: "t(49) = 1.11, p = .27" (p. 15).
- Matched Faces, phase main effect: "F(1,50) = 7.34, p = .009" (p. 16).
- Index of Empathy, phase main effect: "F(1,50) = 10.76, p = .002" (p. 16).
- Index of Empathy, phase by group interaction: "F(1,50) = 3.9, p = .054" (p. 16). The text describes it as marginal.
- Index of Empathy, music group, beginning versus end: "t(22) = 3.51, p < .01" (p. 16).
- Memory Task, music versus control at end: "t(50) = 3.21, p = .002" (p. 17), with means 0.79 and 0.53 and standard errors 0.05 and 0.06.

The methods statements that all t-tests were two-tailed (p. 15) and that the empathy measures were analysed by analysis of variance (p. 16) serve as the falsification anchors for each check.

## Deterministic Forensic Verification

Each check recomputes the p-value from the printed statistic and printed degrees of freedom only, using exact distributions. For t, the p-value is two-tailed. For F, it is the upper tail. Every printed value used is a printed value. No value was read off a figure image.

- F(1,50) = 7.34: recomputed p = 0.0092, which rounds to the printed .009. Reproduced.
- F(1,50) = 10.76: recomputed p = 0.0019, which rounds to the printed .002. Reproduced.
- F(1,50) = 3.9: recomputed p = 0.0538, which rounds to the printed .054. Reproduced. Neither value is below .05.
- t(22) = 3.51: recomputed two-tailed p = 0.0020, consistent with the printed p < .01. Reproduced.
- t(49) = 1.11: recomputed p = 0.2724, which rounds to the printed .27. Reproduced.
- t(50) = 3.21: recomputed p = 0.0023, which rounds to the printed .002. Reproduced.

Derived values, reported but not counted as checks. The Memory Task t was also recomputed from the printed means and standard errors. Standard deviations were derived as SEM times the square root of n, with n = 23 (music) and n = 29 (control). The pooled-variance two-sample t, with df = 50, gives t = 3.217 from the printed values. This differs from the printed 3.21 by 0.007. Across the rounding bounds of the four printed numbers (means 0.785 to 0.795 and 0.525 to 0.535; standard errors 0.045 to 0.055 and 0.055 to 0.065), the t ranges from 2.84 to 3.67, and the printed 3.21 lies inside that range. The printed df of 50 matches the pooled-variance value. The Memory Task means are consistent with integer counts. A mean of 0.79 is reproduced only by 73 correct of 92 for the music group, and a mean of 0.53 by 61 or 62 correct of 116 for the control group.

The Index paired t-tests cannot be recomputed from printed values, because the paired standard error depends on the within-child correlation, which is not printed. Given the printed standard errors, the t(22) value implies a within-child correlation of about 0.41. That figure is derived and was not checked.

The chi-square for instrument background, 2(1) = .82, p = .37, reproduces its p-value (recomputed p = 0.365). Its contingency table is not printed. A Pearson chi-square of 0.82 is reproduced only when 17 of 23 music children and 18 of 29 control children played an instrument. That split is derived from the printed 67 percent figure and an uncorrected test assumption, so it is not counted.

Discrepancy not counted: similarities at the start of the study, printed as "t(49) = 0.32, p = .97." The recomputed two-tailed p is 0.750. Both values are above .05, so the significance decision does not change. The discrepancy is recorded here and not counted as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check was flagged, so no counterfactual value is asserted. The sensitivity figures below show how far the printed inputs could move before a printed decision would change.

- Index phase by group interaction: F = 3.9 with rounding bounds of 3.85 to 3.95 gives a p-value between 0.052 and 0.055. The critical F at alpha .05 for df (1, 50) is 4.03, which lies outside those bounds. The printed non-significance at .05 is therefore robust to rounding of F.
- Index phase main effect: rounding bounds of 10.755 to 10.765 move the p-value only in the fourth decimal place, from 0.00189 to 0.00190.
- Verbal ability, similarities at the start: a two-tailed p of .97 at df 49 would require a t of about 0.04. The printed t of 0.32 gives p = 0.75. The gap is not a rounding effect.
- Index t(22) = 3.51 under a Bonferroni correction: the uncorrected p is 0.0020. Multiplying by any family size up to 5 keeps the value below .01 (0.0099). The paper does not state the family size.

## Falsification Checks & Alternative Explanations

- Tail convention: all t-tests are stated as two-tailed. A one-tailed reading would halve each t-test p-value. For t(22) = 3.51 the one-tailed p is 0.0010, which still satisfies p < .01, so the stated decision would not change.
- Degrees of freedom: the t and F degrees of freedom equal the sample sizes implied by the design text, so no alternative sample size is needed to explain them.
- Multiple comparisons: Bonferroni corrections are said to apply "where relevant," but the family size is not stated. The sensitivity bound above shows the printed t(22) result holds for family sizes up to 5.
- End-of-study group comparisons: the abstract-level statement that the music children scored higher than controls at the end of the study is supported by a printed test statistic only for the Memory Task. For Matched Faces (0.53 versus 0.48) and the Index of Empathy (0.72 versus 0.70), the paper prints the means but no test statistic. None was recomputed.
- Direction of change by measure: the discussion describes two of three measures as showing increases in the music groups "but not in control groups." The printed Matched Faces control means rise from 0.42 to 0.48, against a rise from 0.44 to 0.53 in the music group. The text reports a significant phase main effect and no phase by group statistic for that measure. For the Index of Empathy, the control change (0.68 to 0.70, t(28) = 0.98, p > .05) matches the discussion. The Matched Faces comparison is recorded as a discrepancy between the printed numbers and the summary sentence. It is not one of the kernel check types and is not counted.
- Interaction wording: the Index phase by group interaction (p = .054) is described as marginal. The group-specific conclusion rests on separate within-group tests. That reading is noted and not counted.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers six printed inferential statistics in the text, each recomputed from its printed statistic and degrees of freedom. The Memory Task t was also checked against printed means and standard errors, as a derived value that is not counted. No figure values were read. Figures 2 to 4 were not used for any number in this report, and the paper prints no table.

Not audited: the Matched Faces phase by group interaction (no statistic is printed), the group main effects, the paired Index t-tests beyond their printed p-values, the chi-square contingency table (not printed), and the chance-level claim for the Memory Task. Raw per-child data and the MATLAB program were not available.

The audit makes no judgment about the study's design, its sample of 52 children in one school year, or its conclusions about empathy. The verdict states only that the printed inferential statistics recompute from their printed inputs, except for the one discrepancy recorded above.
