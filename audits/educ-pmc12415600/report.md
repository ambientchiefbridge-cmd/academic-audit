# Audit Report: Student Perceptions on the Value of an Ideologically Aware Curriculum

- Work ID: `educ-pmc12415600`
- Track: `education-policy`
- DOI: `10.1187/cbe.24-05-0149`
- PMCID: `PMC12415600`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The article reports a convergent mixed-methods survey of undergraduate biology students, published 2025-09-01 in CBE life sciences education after receipt on 2024-05-20 and acceptance on 2025-05-16. The canonical source is the PMC JATS XML record (`pmc_pmc12415600`, `jats_xml`), fetched from the NCBI efetch endpoint and hashed as listed in the bundle metadata. The article body, Table 1 (demographics), Table 2 (qualitative codebook) and the figure captions were read from that record. Figures 1 to 3 are plots; their values are not printed in the text, so no figure value was read and none is used in any check.

The design is a survey of 1,122 responses collected in spring 2022 from 19 instructors at 14 institutions in nine states (Survey Dissemination). Quantitative analysis uses ANOVA with Tukey post-hoc tests for perceived importance of Ideological Awareness on a 1 to 10 scale. Qualitative coding covers benefits and downsides. The supplementary material (Supplemental Box S1, Supplemental Table S1 and the ordinal-regression results) was not retrieved, and the checks below rest on the article body only.

## Audited Claims & Verbatim Quotes

Table 1 block for first-generation status, verbatim from the JATS table: "First-generation status First-generation 226 25.4 Continuing generation 664 74.6". Its footnote reads "Percentages are given out of the total for each category."

Table 1 gender block, verbatim: "Gender Man 260 28.7 Woman 613 67.8 TGNC 31 3.4". The Results text gives "our sample included men (28.8%) and TGNC students (3.4%)".

RQ1 F statistics, verbatim: "F (2,857) = 24.04, p < 0.001", "F (2,802) = 15.75, p < 0.01", and "F (4,793) = 0.36, p = 0.84". The Methods state "We compared mean differences via the ANOVA function in the car package".

RQ3 time-away share, verbatim: "students reported concern that Ideological Awareness may take away time from class (15.9% of student responses)". The Discussion states "it took time away from core biology content (15% of student responses)".

Survey Dissemination, verbatim: "resulted in 1,122 responses taken from across 19 instructors at 14 institutions in nine states, namely Alabama ( n = 544), California ( n = 147), Ohio ( n = 91), Georgia ( n = 84), Massachusetts ( n = 76), North Carolina ( n = 62), Michigan ( n = 31), Texas ( n = 25), and Virginia ( n = 16)." The same paragraph adds "the n may vary, as we allowed partially complete responses to be used where appropriate."

## Deterministic Forensic Verification

The bundle holds 5 submitted checks: 4 REPRODUCED_CLEAN and 1 discrepancy check. All are counted from the verified `checks` list and each has a matching inventory entry.

Percentage rows: 18 rows in Table 1 were recomputed from the printed counts, across five blocks. 17 reproduce at the printed precision and 1 (Gender, Man) does not. The two first-generation rows, a two-group block whose total 890 is the sum of two printed counts and so can be bound, were sealed in one contingency check (`chk-firstgen-percent`, pass). Percentage rows sealed: 2.

Statistic rows: 3 F statistics were recomputed with exact F distribution p values. All three reproduce (`chk-f-gender`, `chk-f-major`, `chk-f-interaction`) and are sealed as REPRODUCED_CLEAN. Derived p values are 6.9e-11, 2.0e-7 and 0.837; the printed inequalities and the printed 0.84 hold.

Text-to-text and text-to-table comparisons: the RQ3 time-away share (15.9%) and the Discussion share (15%) describe the same response set and endpoint, and cannot both be roundings of one count. Sealed as `chk-time-away-text-vs-discussion` (CLAIM_CONSISTENCY_MISMATCH). Under the printed 1,122 responses, 178 gives 15.87 (rounds to 15.9) and 168 gives 14.97 (rounds to 15.0); the two windows do not overlap.

State counts, not sealed: the nine printed state counts sum to 1,076 (derived), 46 short of the printed 1,122. The next sentence of the same paragraph says that "for individual summaries or statistical tests, the n may vary, as we allowed partially complete responses". Responses without a usable state would account for the gap, so it is not a deterministic error.

Not sealed: the Gender Man row (see the next section), the Tukey pairwise means (no kernel mode tests additivity; the three gender differences cannot all hold with the printed order), and the percentages printed without counts in RQ2 and RQ3.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Gender row. Printed: Man 28.7. Recomputed: 260/904 = 28.76 (derived), which rounds to 28.8. The printed Woman value 67.8 fits only a denominator of 904 (613/904 = 67.81, derived), and the printed TGNC value 3.4 fits 899 to 925. Man at 28.7 fits 905 to 907 only. No single denominator reproduces all three printed values. The footnote says the percentages are out of the category total, which the sum of the printed counts, 904, matches. A denominator of 903, which a count of 259 for men would give, is inconsistent with the Woman row (613/903 = 67.88, derived, which would print 67.9). The printed 28.7 differs from 28.8 by one unit in the last digit, and the Results text prints 28.8%. The row is not sealed because the total of three counts cannot be carried by a two-operand binding.

Sensitivity of the time-away discrepancy. The two printed values differ by 0.9 percentage points. The combined rounding half-units are 0.05 (one decimal) and 0.5 (no decimal), so the gap exceeds the tolerance by a wide margin. Under the printed total, the Discussion value would correspond to 168 responses rather than 178.

State counts. The gap is 46 responses, 4.1% of 1,122 (derived). Other blocks in the paper fall short of 1,122 by more, for example 904 responses with a printed gender and 890 with a printed first-generation status, which fits the stated use of partial responses.

Tukey additivity. Using men as the base, TGNC minus women equals 0.83 minus 1.87, which is -1.04 (derived). The printed magnitude is 1.03, but the printed direction (TGNC higher) is contradicted. The major differences are additive within rounding: 1.01 minus 0.68 gives 0.33, and the rounding interval 0.32 to 0.34 contains the printed 0.34.

## Falsification Checks & Alternative Explanations

Time-away share. Alternative 1: different denominators. Any single denominator changes both values alike, and the windows for 15.9 at one decimal (15.85 to 15.95) and for 15 at zero decimals (14.5 to 15.5) do not overlap, so one count cannot print as both. Alternative 2: a different subset. The paper gives both values for the same endpoint and uses the phrase "of student responses" for both; it states no different subset.

State counts. The paper allows n to vary with partially complete responses. It does not print how many responses lack a state, so the explanation is supported by the text but cannot be confirmed to the exact count. The item is recorded as inconclusive.

Gender row. Alternative 1: the footnote's category total differs from the sum of printed counts. The printed counts sum to 904 and the footnote states the base is the category total, so 905 to 907 would need an unprinted count. Alternative 2: rounding of the counts. Counts are printed as exact integers, so no rounding slack applies to them.

Tukey differences. Alternative 1: the magnitudes are absolute values and the ordering in the text is loose. The text and Figure 1A caption place TGNC highest, so the magnitudes cannot be absolute values without contradicting that order. This remains unsealed because no kernel mode tests pairwise additivity.

F tests. The df1 values are printed in each statistic (2, 2 and 4), as are the df2 values. An F test is upper-tail, so the kernel setting is recorded as two tails and has no effect on these p values. The Methods state that the p values for the five omnibus tests (gender, major, race/ethnicity, first-generation status and course standing) were corrected with a Bonferroni correction. The kernel reproduces unadjusted p values, so the sealed checks were also tested against a five-fold Bonferroni adjustment: 5 times 6.9e-11 and 5 times 2.0e-7 remain below 0.001 and 0.01, so the printed inequalities hold under either form. The interaction test is not one of the five omnibus tests, and its printed 0.84 matches the unadjusted value 0.837; a five-fold adjustment would give 1, so that value is reproduced as unadjusted.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on one discrepancy, judged not to affect the headline: a text-to-text mismatch in the share of student responses citing lost class time. It is descriptive and does not touch the gender, major, or first-generation statistics that carry the RQ1 conclusions.

The supplement was not retrieved, so any supplementary count, table or regression could settle the state-count gap or the Gender row. Figures 1 to 3 are plots without printed values; no value was read from them. The instructor comparisons in the Discussion depend on Beatty et al. (2023), which was not audited, so the instructor percentages and the magnitude mismatch ratios were not checked.

Verdict scope: the checks test internal arithmetic and the consistency of printed numbers within this article only. They do not test the survey instrument, the coding reliability (the article reports initial agreement of 59.2%), the sampling frame, or the causal reading of subgroup differences.
