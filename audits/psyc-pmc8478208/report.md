# Audit Report: Effectiveness and costs associated with a lay counselor-delivered, brief problem-solving mental health intervention for adolescents in urban, low-income schools in India: 12-month outcomes of a randomized controlled trial.

- Work ID: `psyc-pmc8478208`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pmed.1003778`
- PMCID: `PMC8478208`
- Journal: PLoS Medicine (2021)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record, source id `pmc_pmc8478208`, with sha256 `b0aec668d2107fc3f6e38765ade52cd1c3bf62dff9bcc83d17bb63db1a726a51` as recorded in `source_snapshot.json`. The trial registry record NCT03630471 is cached as `ctgov_nct03630471`. It was read for context only, and no check in this bundle depends on it.

The study is a two-arm, individually randomised trial in six government schools in New Delhi. The paper reports 250 randomised participants, 125 per arm. The 12-month analysis is complete case: 95 control and 81 intervention participants contribute to the 12-month tables. The paper has three printed tables and two figures. Table 1 gives baseline counts and percentages, Table 2 gives 12-month and over-12-month outcomes, and Table 3 gives costs. The figures were not read for values, and every number in this report comes either from the printed tables and text or from a calculation described in the sections below.

## Audited Claims & Verbatim Quotes

The primary audited object is the Table 1 baseline block. Its footnote 1 states: "Denominator for each cell is number of participants in that arm, until otherwise specified." Footnote 2 states that primary caregiver data were "not collected for 14 participants (7 in each arm)" and that the denominator "for each row under this head is 118." Footnote 3 states that baseline SDQ details "were missing for one participant in the control arm."

The second audited object is the loss-to-follow-up (LTFU) sentence in the Results: "The LTFU rate was higher among participants in the intervention arm (44 out of 125 [35.2%]) than the control arm (30 out of 125 [24.0%]) ( p = 0.07)." The Methods state only that categorical comparisons were "compared using t tests or chi-squared tests, as appropriate."

A third sentence was examined and not counted: "LTFU was also higher among participants from grade 12 (25 out of 57 [43.9%]) compared to grade 11 or lower (49 out of 193 [25.4%]) ( p = 0.06)." Table 2 also prints the remission row as "57/95 (60.64%)" for control and "57/81 (70.37%)" for intervention. These are discussed in the verification section.

## Deterministic Forensic Verification

Rows run and sealed. The Table 1 count-sum reconciliations were run on all ten splits, namely sex, school grade, primary caregiver education, primary caregiver occupation, and SDQ chronicity index, each in both arms. The sibling rule was applied: every split was run, and none failed. The sex split gives identical counts in both arms (38 and 87), so it was sealed once. Nine checks were sealed with the `supplement_conservation` kernel in `denominator_conservation` mode. The caregiver splits use a main-text denominator of 125 with 7 declared exclusions, which gives the 118 printed in footnote 2. The SDQ chronicity control split uses 125 with 1 declared missing participant, which gives 124 and matches footnote 3. The printed percentages in these splits were recomputed by hand. They reproduce to one decimal under those denominators. Under 125 instead of 124, the control chronicity category of 41 would be 32.8% rather than the printed 33.1%.

One contingency check was run and sealed. The 2x2 table of LTFU by arm, with rows [44, 81] and [30, 95], gives a chi-squared test with Yates continuity correction of p = 0.0717, which rounds to the printed 0.07. The Fisher exact p is 0.0713, which also rounds to 0.07. The uncorrected chi-squared p is 0.0524, which does not match. The paper does not name the variant, so the check is recorded with the assumption that the printed p corresponds to a Yates-corrected or Fisher test.

Rows run and not counted. The LTFU comparison by school grade (25 of 57 against 49 of 193) was run with three standard variants. The uncorrected chi-squared p is 0.0073, the Yates p is 0.0118, and the Fisher exact p is 0.0126. None reproduces the printed p = 0.06. The printed percentages 43.9% and 25.4% do reproduce. The Methods do not name the test for this comparison, so under the desk rule for unnamed tests it is recorded here as a discrepancy and not as a sealed check. Because the printed p (0.06) and the recomputed p (about 0.01) fall on opposite sides of 0.05, this row is listed for human review.

Table 2 rows were recomputed by hand. The midpoints of the nine adjusted-mean-difference confidence intervals reproduce the printed estimates to two decimals. Wald p-values derived from each interval using the normal approximation are: SDQ Total at 12 months 0.052 (printed 0.05); YTP at 12 months 0.041 (printed 0.04); SDQ Total over 12 months 0.035 (printed 0.03); YTP over 12 months 0.0003 (printed less than 0.001); SDQ Impact 0.017 (printed 0.02); internalising 0.024 (printed 0.03); externalising 0.134 (printed 0.13); PSS-4 0.021 (printed 0.02); SWEMWBS 0.064 (printed 0.06). The internalising row sits at the rounding boundary and is discussed below. These rows were not sealed because Table 2 prints no standard error or test statistic, and a CI-containment-only check is not substantive under the desk rules.

The remission ratio 1.47 (0.73, 2.96) has a log-scale midpoint of 1.470, and its Wald p of 0.281 rounds to the printed 0.28. It was not sealed for the same reason.

Remission percentage not counted. The control remission entry 57/95 gives 60.00%, but the printed value is 60.64%. A miss of 0.64 points is outside the 0.005 half-unit rounding bound. Among integer denominators between 90 and 100, only 94 reproduces 60.64% from a numerator of 57 (57/94 = 60.638%). The intervention entry 57/81 = 70.37% does reproduce. The paper does not disclose a 94-participant remission analysis, so this mismatch disappears only under an undisclosed denominator. It is recorded here and not as a finding.

Table 3 arithmetic was recomputed by hand. Total cost (19,742 trial; 85,920 scale-up) equals setup plus implementation, and equals staff plus materials plus capital in both columns. The printed percentage shares (18%, 82%, 93%, 3%, 4%; 6%, 94%, 74%, 25%, 1%) reproduce from those totals. Per-school costs (3,290 and 4,296) equal total divided by 6 and 20. Per-student costs (3 and 4) and per-case costs (158 and 23) reproduce from the printed populations and the 125 and 3,780 case counts. These rows were not sealed because the kernel has no mode for monetary component sums.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows which printed values feed each sealed check and which values were recomputed without being sealed. The sealed checks depend only on printed counts and footnote-declared exclusions. The recomputed-only values are the LTFU grade test, the Table 2 p-values, the remission percentage, and the Table 3 arithmetic.

For the remission percentage, the only integer denominator that reproduces the printed 60.64% with a numerator of 57 is 94. Under the printed 95, the printed percentage would require a numerator of 57.6, which is not an integer. This is the counterfactual count the printed percentage implies.

For the LTFU grade comparison, the recomputed p-values range from 0.0073 to 0.0126 across the three variants. The printed value of 0.06 lies outside that range under every variant tested.

For the internalising row, the derived Wald p is 0.0240, and rounding each interval endpoint by plus or minus 0.005 gives a range of 0.0230 to 0.0251. Printed p = 0.03 requires a value in 0.025 to 0.035, so the printed value sits at the edge of what the rounded interval allows. The decision at alpha 0.05 is unchanged, so this row is not counted.

For the 12-month SDQ Total row, the derived Wald p ranges from 0.0513 to 0.0527. The printed 0.05 is consistent with that range by rounding, but the derived value is above 0.05, so the row sits on the significance threshold.

## Falsification Checks & Alternative Explanations

Alternative explanations for the sealed LTFU arm check were tested. The Yates-corrected and Fisher p-values both reproduce the printed 0.07. The uncorrected value of 0.052 does not. The check was therefore recorded under the stated assumption, and the uncorrected variant is noted here.

For Table 1, the footnote-declared denominators (118 for caregiver rows, 124 for control chronicity) are the basis for the sealed checks. They were not inferred from the subgroup sums. The printed percentages reproduce under those denominators and do not reproduce under 125 for the control chronicity row.

For the grade LTFU comparison, no alternative tested reproduces the printed p. The paper does not state which test was used for this comparison, so no benign alternative could be confirmed from the text. The listing here is the record of that uncertainty.

For the registry, the cached record NCT03630471 lists the primary outcomes at 6 weeks and the secondary outcomes at 12 weeks. The 12-month outcome analysed in this paper does not appear in the registered outcome list. The paper states that the 12-month follow-up "was a post hoc addition to the originally scheduled follow-up assessments." That statement is disclosed in the paper, so no registry divergence is counted.

Labeling discrepancies were noted and not counted. The text calls the remission estimate 1.47 an AMD, while the Table 2 column header is "AMD/AOR" and the estimate is an adjusted odds ratio. The text places the remission estimate under "over 12 months," while Table 2 places it under "At 12 months." The Cohen's d intervals in Table 2 cannot be reconciled with the AMD intervals on a single scale. For example, the 12-month SDQ Total AMD interval is 3.49 points wide, which implies a scale of about 6.2 points if d = 0.28, and that scale would make the d interval about 0.57 wide, not the printed 0.30. The method used to compute d is not described, so this is not counted.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on 10 sealed checks: nine Table 1 count-sum reconciliations and one 2x2 LTFU contingency check. It covers the printed tables and the LTFU sentence only. No raw data, statistical analysis plan, or supplementary material (for example the S2 Table and S7 Table cited in the text) was available to the audit, so the adjusted mean differences, adjusted odds ratios, and effect sizes in Table 2 were not recomputed from a model.

Three discrepancies are recorded and not counted: the control remission percentage (60.64% against 57/95), the LTFU grade p-value (0.06 against about 0.01), and the labeling and effect-size issues. The LTFU grade comparison is the item most in need of review, because its printed and recomputed p-values fall on opposite sides of 0.05, and the paper does not name the test used. Confirming that item would require the analysis code or the statistical analysis plan.

Table 2 p-values were compared with derived values only through a normal approximation of the printed intervals. Where a printed p and a derived p differ, the difference was checked against the rounding of the interval endpoints. Figures were not read, so no values are read off a figure image. The verdict does not address the clinical interpretation, the trial design, or the cost-effectiveness conclusions.
