# Traditional, Cooperative, Constructivist, and Computer-Assisted Mathematics Teaching: A Meta-Analytic Comparison Regarding Student Success

## Target Work & Canonical Source Anchors

This audit covers Gokhan Bas and Zafer S. Kivilcim, "Traditional, cooperative, constructivist, and computer-assisted mathematics teaching: A meta-analytic comparison regarding student success," International Journal of Technology in Education, 4(3), 2021, pp. 464-490, DOI 10.46328/ijte.133. The source is the open-access PDF cached from the journal site. Its first page matches the work title and authors. The paper is a meta-analysis of 34 effect sizes (21 cooperative, 5 constructivist, 8 computer-assisted), with random- and fixed-effects tables (Tables 2 to 4), a subgroup comparison (Table 5), a funnel plot and a forest plot. Figures and the reference list were read as text only. No supplementary file was retrieved.

![Mechanism of the reported figures](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The central claim is that all three student-centred approaches improve maths achievement compared with traditional teaching. The overall estimates are Hedges g of 0.698 (cooperative), 0.831 (constructivist) and 0.788 (computer-assisted). The text reports each with its 95% confidence interval and states that the heterogeneity tests were significant, which the paper uses to justify a random-effects model. A subgroup test (Table 5) is then used to conclude that the three approaches do not differ.

The audit checked the study-characteristic percentages in the Results text, the heterogeneity statistics (Q with p values) in the text and Table 5, the fixed-effects Z values and confidence intervals in Tables 2 to 4, and the overall Z quoted in the text for computer-assisted teaching. Each quoted passage is stored as a source locator in the bundle.

The text describes 61.76% (21 of 34) as cooperative studies, 14.70% (5) as constructivist, 23.52% (8) as computer-assisted, 85.29% (29) as theses or dissertations and 14.70% (5) as journal articles. It gives Q(4) = 8.838 and Q(7) = 7.946, each with p < .001, and Z = 7.946 for the computer-assisted overall effect.

## Deterministic Forensic Verification

Thirteen checks were sealed: seven reproduced and six returned mismatches. Five checks are contingency checks on the study shares, three are chi-square checks on the Q statistics, one is a subgroup p-value check, three are regression-consistency checks on the fixed-effects Z and confidence intervals, and one is a claim-consistency check on the computer-assisted Z.

Reproduced (7): the cooperative share 21 / 34 = 61.76; the thesis share 29 / 34 = 85.29; Q(20) = 145.115 with p < .001; the subgroup Qb(2) = 0.099 with p = 0.952; and the fixed-effects Z, interval and standard error for all three approaches (Z = 12.438, 6.344 and 7.738 against ES / SE of 12.46, 6.34 and 7.73, within the rounding bounds of the printed SEs).

Mismatched (6): (1) Constructivist share, 5 / 34 = 14.7059, which rounds to 14.71, printed 14.70. (2) Computer-assisted share, 8 / 34 = 23.5294, which rounds to 23.53, printed 23.52. (3) Journal share, 5 / 34 = 14.7059, printed 14.70. (4) Q(4) = 8.838 with p < .001: the chi-square upper tail at 8.838 with 4 degrees of freedom is 0.065. (5) Q(7) = 7.946 with p < .001: the upper tail at 7.946 with 7 degrees of freedom is 0.337. (6) The text's overall Z for computer-assisted teaching, 7.946, against 7.738 in the fixed-effects row of Table 4.

Not sealed, with the reason: the I-squared values (no kernel mode recomputes I-squared from Q; see the next section for the recomputed values), the subgroup Qb in Table 5 (the weights used are not stated), the fail-safe N values, and the study-flow counts (explained or not exact).

## Counterfactual Mechanism & Sensitivity Analysis

The three share errors are truncations, not roundings. For each, the exact value rounds up at the printed precision: 14.7059 becomes 14.71 (printed 14.70), and 23.5294 becomes 23.53 (printed 23.52). The other printed shares round correctly, so the truncation applies to these two values only. Under denominator 34 the printed shares 61.76, 14.70 and 23.52 sum to 99.98 rather than 100.00. The paper states 34 studies after removal of 12 for missing data, so no other denominator is stated.

The heterogeneity p values change the paper's own decision rule. Under alpha .05, Q(4) = 8.838 gives p = 0.065 and Q(7) = 7.946 gives p = 0.337. Both sets would be classed as homogeneous under the rule the paper quotes, and the text uses the heterogeneity result to choose a random-effects model for those two approaches. The Q(20) = 145.115 result is unaffected. The estimates themselves do not depend on these p values, so the direction of the reported effects is unaffected.

Recomputed values that are not sealed: I-squared from the printed Q with (Q - df) / Q gives 86.22 for cooperative (printed 86.23), 54.74 for constructivist (printed 54.41), and 11.91 for computer-assisted (printed 11.55). The second and third differ from the printed values by more than the rounding of the printed Q. The subgroup Qb of 0.099 cannot be reproduced from fixed-effects weights and the printed SEs, which give Qb = 1.24 with p = 0.54; the text does not state the weights, so the value was not sealed.

The overall text estimate for the random-effects model is in question. The text says a random-effects model was used, but it quotes the fixed-effects estimates and intervals for all three approaches (0.698, 0.831, 0.788). The random-effects estimates in the tables are 0.845, 0.823 and 0.788. Which estimate the authors intend is not stated, so this was not sealed as a mismatch.

## Falsification Checks & Alternative Explanations

For each mismatch, the alternatives were checked. For the share errors, the alternative is a different denominator; the only stated denominator is 34, and no printed denominator reproduces the printed truncations. For the heterogeneity p values, the alternatives are a one-sided or two-sided test (a chi-square upper tail is one-sided by construction) and a different degrees-of-freedom convention; df equal to the number of effect sizes minus one (4 and 7) is the only fit for the stated k. For the Z value, the text does not name the model, but it quotes the fixed-effects estimate and interval, and the parallel sentences for cooperative and constructivist teaching quote 12.438 and 6.344, the fixed-effects Z values in Tables 2 and 3. Both printed Z values (fixed 7.738, random 7.235) differ from 7.946, and 7.946 is the Q printed in the same row, so the text appears to report a heterogeneity statistic labelled as Z. This is a labelling question as well as a value question.

The flow of studies in Figure 1 is explained by the text. The figure shows 42 studies after secondary screening and 12 removed for missing data (30), and the text states that four further studies were added from reference lists, giving 34. The figure does not show this addition. The phrases "over 300" and "over 270" are lower bounds with no exact value and were not tested.

The fail-safe N values (810.00000 and 141) cannot be recomputed. Rosenthal's and Orwin's methods need per-study p values, the mean effect of the missing studies and the criterion value, none of which is printed. The "810.00000" format is itself an anomaly in the printed text.

## Limitations & Scope of Verdict

The verdict covers the printed Results, Tables 2 to 5 and the text in the cached PDF. Tables were read from the PDF text layer, where column alignment in the study table (Table 1) is not preserved, so the study-characteristic counts were taken from the approach and publication-type labels in the text rather than from a parsed table. The meta-analytic inputs (per-study effect sizes and standard errors) are not printed, so the pooled estimates were not re-derived from the studies. The verdict is FINDING_CONFIRMED and provisional. The headline impact is marked unclear because the heterogeneity decisions bear on the model choice, which a reviewer should assess. The verdict does not assess the quality of the included studies or the appropriateness of the meta-analytic model.
