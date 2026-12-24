# Audit Report: Screen Exposure and Early Childhood Development in Resource-Limited Regions: Findings From a Population-Based Survey Study.

- Work ID: `appl-pmc12123236`
- Track: `applied-econ`
- DOI: `10.2196/68009`
- PMCID: `PMC12123236`
- Journal: Journal of medical Internet research

**Correction (2026-12-23):** this audit was first published as reproducing cleanly; nine printed values in Tables 5, 7, 9 and 10 that conflict with their own table are now sealed as confirmed findings. The earlier text also said that an undescribed test probably explained most Table 9 P values. That statement is replaced: many of them, including the depression value of .03, match once children with missing answers are counted as an extra category.

## Target Work & Canonical Source Anchors

The article is Xiao and colleagues (2025) in the Journal of Medical Internet Research. It reports a survey of 1052 children under three years old and their caregivers in rural China, with Bayley-based developmental outcomes for up to 818 children. The canonical source is the PMC JATS XML recorded in `source_snapshot.json`. All printed values below come from the article tables in that XML.

## Audited Claims & Verbatim Quotes

The Methods state: "Finally, we conducted a chi-square test analysis to explore the individual characteristics of children aged <3 years who are more prone to excessive screen exposure. All statistical analyses were performed using R (version 4.1.0; R Foundation for Statistical Computing)." Tables 3, 9 and 10 are therefore tested as chi-square tables. The two interval findings come from these table rows:

- Table 5: "Delay in cognition (n=818) 1.065 (0.535-2.118) 1.024 (0.730-1.438) .62 0.113 (0.814-1.567) 0.759 (0.437-1.321) .09"
- Table 7: "Delay in language (n=818) 1.290 (0.540-1.948) 1.007 (0.691-1.466) .52"

The Table 10 count finding comes from this passage, under a column headed "Frequency of screen exposure with interaction (n=553)": "Child’s age (mo) <.001 .20 <12 93 (90.29) 10 (9.71) 772 (96.02) 32 (3.98) ≥12 and <18 155 (84.24) 29 (15.76) 108 (58.70) 76 (41.30) ≥18 and <26 204 (74.18) 71 (25.82) 166 (61.25) 105 (38.75)"

## Deterministic Forensic Verification

Nine checks confirm a discrepancy.

1. Table 5, delay in cognition with under 15 minutes of educational content (`chk-t5-cognition-or-outside-ci`). The odds ratio 0.113 lies outside its own interval of 0.814 to 1.567.
2. Table 7, delay in language with a caregiver present less than half the time (`chk-t7-language-or-ci-asymmetry`). The odds ratio 1.290 is far from the log-scale midpoint, 1.026, of its interval 0.540 to 1.948.
3. Table 10, children under 12 months (`chk-t10-under12-count`). The row prints 772 and 32 children, or 804, against a stated n of 553. Table 9 lists only 315 children under 12 months in the whole sample. The printed counts give p below 0.001, and the table prints .20.
4. Table 10, interaction frequency (`chk-t10-interaction-n`). The child sex rows sum to 559, against the stated n of 553.
5. Five P values differ from chi-square on complete printed counts. In Table 9, child sex by screen time is printed as .66 (recomputed 0.93, or 1.00 with the Yates correction), firstborn by screen time as .65 (0.56 or 0.63), and firstborn by age of first exposure as .31 (0.317). In Table 10, firstborn by interaction is printed as .07 (0.053 or 0.065), and caregiver relationship by content duration as .09 (0.0965). None of these crosses the 0.05 level.

Five checks reproduce: the Table 3 P values for motor (<.001), cognition (.54) and language (.51), the Table 10 P value for child age by educational content (<.001), and the Table 9 P value for child sex by age of first exposure (.29).

## Counterfactual Mechanism & Sensitivity Analysis

![Printed values compared with recomputed values](diagrams/mechanism.svg)

An odds ratio of 1.13 would sit at the centre of the Table 5 interval. For Table 7, an interval centred on 1.290 with an upper limit of 1.948 would start near 0.854. Replacing 772 with 72 in Table 10 makes the row sum to 104, brings the column to 346 like the other complete rows, and gives p = 0.200, equal to the printed value. The percentages in that row, 96.02 and 3.98, were calculated from 772, so the slip is present in both the count and the percentages. These corrected values are derived by the audit and have not been confirmed by the authors.

## Falsification Checks & Alternative Explanations

Missing data were tested as an explanation for the P values. The group totals show how many children lack each answer. Adding those children as an extra category reproduces several printed values that the visible rows do not. For depression by daily screen time, the Yes and No rows alone give p = 0.126, while including the 15 children with no answer (11 and 4) gives 0.0345, which rounds to the printed .03. The article says that children whose caregivers had depressive symptoms "were more likely to have longer daily screen time". Readers should know that the printed P value matches a test that includes a missing-answer group, and that the comparison of Yes with No alone does not reach 0.05. The table does not mention this category. Because an explanation fits, the depression value is recorded here and is not sealed as an error.

That explanation cannot apply to the five sealed P values, because those rows have no missing children. Yates and Fisher versions were tried for each two-by-two table. For anxiety, stress and one caregiver sex value in Table 9, neither treatment of missing answers reproduces the printed number, and the outcome is listed as inconclusive. An asymmetric interval method could produce an off-centre odds ratio, but the article does not state one, and no method places a point estimate outside its interval as in Table 5.

## Limitations & Scope of Verdict

The findings concern printed table values. They do not alter the abstract's results on caregiver interaction, educational content or motor delay, whose regression models need individual-level data and were not refitted. The two supplementary Word files were not opened. The audit cannot determine whether the slips are confined to the published tables. It does not assess the survey design, the instruments or the causal interpretation.
