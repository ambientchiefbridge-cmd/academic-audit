# Audit Report: The Effect of Self-Regulated Learning Strategies on Academic Achievement: A Meta-Analysis Study

- Work ID: `educ-ej1148778`
- Track: `education-policy`
- Journal: Eurasian Journal of Educational Research 69 (2017) 55-74 (Ergen and Kanadli)
- Source: open-access PDF (ERIC copy EJ1148778), 20 pages, 8,347 words

## Target Work & Canonical Source Anchors

The canonical source is the PDF `pdf_educ-ej1148778` (`https://files.eric.ed.gov/fulltext/EJ1148778.pdf`, SHA-256 `76350a9e4c75c8dc98ff41474ce9a3a8ab6ae84abd34b7bb4d5958ce5a28969c`, from `source_snapshot.json`). The printed DOI is 10.14689/ejer.2017.69.4. The paper is a random-effects meta-analysis of 21 Turkish studies (9 empirical and 12 relational designs). The text reports 770 individuals in the empirical studies and 4,583 in the relational studies, a total of 5,353 (printed 770 and 4,583; the total is derived). The headline quantity is a pooled Cohen's d of 0.859 (standard error 0.114; 95% interval 0.636 to 1.083), with Q = 740.77 on 20 degrees of freedom and I-squared 97.3 percent.

All numbers were read from the PDF text layer. Tables 1 to 3 were parsed from that layer. The forest plot (Figure 3), funnel plot (Figure 4), and flowcharts were not read as images, so nothing in this report depends on figure pixels.

## Audited Claims & Verbatim Quotes

Claim A, pooled random-effects estimate (page 8): "the common effect size was calculated as (d) 0.859 with 0.114 standard error and 95% confidence intervals of 1.083 and 0.636."

Claim B, fixed-effect row of Table 2 (page 8): fixed effect d 0.751, standard error 0.017, interval 0.718 to 0.784.

Claim C, heterogeneity (page 8): "The Q -value was calculated as 740.77 , with 20 degrees of freedom (df)." The I-squared value 97.30 is printed in the text and as 97.3 in Table 2.

Claim D, moderator tests (Table 3, page 10 and discussion on page 12): Qb values with degrees of freedom and p-values for self-regulation strategy (2.994, df 3, p 0.393), course type (4.182, df 3, p 0.242), school level (1.159, df 2, p 0.560), and study design (0.521, df 1, p 0.470).

Claim E, study counts (Table 1, page 7): "Thesis 6 28.57 Article 14 66.67 Assertion 1 4.76", with the course, design, school, and strategy blocks in the same table.

## Deterministic Forensic Verification

Candidate rows examined: 16. Sealed as kernel checks: 10. Listed without sealing: 6 (Table 1 course-type and strategy partitions, and Table 3 partitions for school level, strategy, course type, and study design, where the last two repeat Table 1). Released: 0. All 10 sealed checks returned REPRODUCED_CLEAN. The seal used these check types: `regression_consistency` (2 rows), `nhst` with chi-square tests (4 Table 3 Qb values, plus the heterogeneity Q), and `supplement_conservation` in denominator mode (3 Table 1 partitions: study type, research design, school level).

Pooled-effect intervals (Table 2). The random row (d 0.859, SE 0.114, interval 0.636 to 1.083) and the fixed row (d 0.751, SE 0.017, interval 0.718 to 0.784) were both checked for interval containment against the printed standard error with a normal multiplier of 1.96. Both passed at printed precision. A t multiplier with 20 degrees of freedom would give 0.621 to 1.097 for the random row, which does not match the printed interval, so the printed intervals use the normal approximation.

Heterogeneity. Q = 740.77 on df 20 gives a p-value below 10 to the minus 100 (derived). The printed p of 0.00 is consistent. I-squared = (740.77 - 20) / 740.77 = 97.30 percent (derived), matching the printed 97.3.

Moderator tests. Each printed Qb was converted to a chi-square p-value with the printed df. Derived p-values: 0.3926 (printed 0.393), 0.2425 (printed 0.242), 0.5602 (printed 0.560), 0.4704 (printed 0.470). All four reproduce at three decimals.

Study counts. Study type (6, 14, 1 summing to 21), research design (12, 9 summing to 21), and school level (4, 8, 1, 8 summing to 21) each reconcile to the total, and their printed percentages reproduce at two decimals.

Sibling runs for the Table 1 and Table 3 conservation checks, as the brief requires:
- Table 1 course type: 4 + 8 + 6 + 3 = 21 reconciles. Two printed percentages (19.04 and 14.28) are truncations of 19.05 and 14.29. This is the printed-truncation pattern, so the row is listed and not counted.
- Table 1 strategy: 11 + 10 + 2 + 4 = 27 against 21 studies. The paper does not state that a study can sit in several strategy categories, and the rows are not a partition of 21. This row fails the conservation test and is listed, not counted, and not treated as a finding.
- Table 3 school level: 4 + 8 + 8 = 20 against 21 in Table 1. See the falsification section.
- Table 3 course type (21) and study design (21) reconcile. Table 3 strategy (27) matches the Table 1 total.

Rows that miss or sit near a threshold: the random-effect upper bound (1.083) sits 0.0006 above the normal-approximation value (1.0824), and the strategy Qb p-value (0.39255 before rounding) sits at the rounding edge. Both were accepted by the kernel within printed precision. Subgroup interval midpoints in Table 3 agree with the printed effect sizes to within half a unit in the last place.

## Counterfactual Mechanism & Sensitivity Analysis

![Verification map](diagrams/mechanism.svg)

Sensitivity of the pooled interval. The printed numbers are consistent only with a standard error between about 0.1135 and 0.1145 under half-unit rounding of the effect and both bounds. The printed 0.114 lies in that feasible range (derived). A different standard error, for example 0.120, would move the printed bounds to about 0.624 and 1.094, which is not what the paper reports.

Sensitivity of the school-level moderator. If the school test had four groups (df 3), the chi-square p-value for Qb 1.159 would be 0.763 (derived), not the printed 0.560. The printed value is consistent with df 2, that is, three school levels. That is the same three-level structure that produces the Table 3 total of 20, so the moderator omitted one group. The omitted group is the single high-school study (Table 1, n = 1).

Counterfactual for the strategy total. If the strategy rows counted each study once, they would sum to 21. The printed 27 is only consistent with the printed percentages (40.74, 37.03, 7.41, 14.81) if the denominator is 27. The printed Table 3 k of 27 is also consistent with 27 coded assignments. The paper does not state a multi-coding rule, so this is recorded as a discrepancy and not counted.

## Falsification Checks & Alternative Explanations

Alternative explanation for the Table 3 school total. The printed k of 20 disappears if the one high-school study is excluded. The paper does not disclose that exclusion. The mismatch disappears under an exclusion the paper does not disclose, so it is recorded in this report only.

Alternative explanation for the strategy total. Multi-coding of studies across strategy categories would explain the sum of 27. This is a benign alternative the paper does not rule out, so the row is not used as a finding.

Text-table mismatches (listed, not counted; each is a single-cell or text typo that the table or the percentages contradict):
- Page 8 states motivational strategies as "14.81% (f=3)". Table 1 prints f=4, and 4/27 = 14.81 percent reproduces, while 3/27 = 11.11 percent does not.
- Page 8 states "66.67% (f=15) were articles". Table 1 prints 14 (14/21 = 66.67 percent). The text counts 6 + 15 + 1 = 22, which exceeds the 21 studies.
- Page 8 gives the chi-square critical value 31.410 "with 24 df". The value 31.410 is the 0.05 critical value for 20 df (derived). The 24-df critical value is 36.415 (derived). The text df is inconsistent with the value.
- Table 3 school level k = 20 against 21 in Table 1 (see above).
- Printed truncations: course percentages 19.04 and 14.28 and strategy 37.03 (exact values 19.05, 14.29, and 37.04).

Not recomputable from the printed values: Rosenthal's fail-safe N of 7,331 and Egger's intercept (B0 = 0.6996, two-tailed p 0.7576). Both need study-level effect sizes and standard errors, which the paper does not print. The Rosenthal threshold 5k + 10 = 115 for k = 21 is derived and matches the text.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 10 deterministic checks listed above and nothing else. It does not assess the coding of the 21 studies, the inclusion decisions, the quality of the primary studies, or the choice of a random-effects model, which the authors justify in the text. Study-level data were not available, so the moderator tests were checked from printed Qb values and degrees of freedom only. Figure images were not read. The text-level mismatches are reported in full above so that a reader can weigh them, but none of them changes a printed pooled estimate, interval, or moderator decision. The verdict is a statement about the printed numbers in this PDF text layer.
