# Audit Report: Psychological needs, self-efficacy, motivation, and resistance training outcomes in a 16-week barbell training program for adults

- Work ID: `psyc-pmc11404365`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2024.1439431`
- PMCID: `PMC11404365`
- Journal: Frontiers in Psychology (2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11404365` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11404365&retmode=xml` (SHA-256: `826e003cf1fd60622fd84f14b305dace687fb6ae721085f117f54074951a0d2e`)

The paper is a quasi-experimental pretest-posttest study of a 16-week barbell resistance training program. The text reports a convenience sample of 43 adults, of whom 36 completed the 16-week study. The psychological measures were analysed on the final sample of 43, and strength testing was completed by 27 participants at baseline and 29 at post-program. The JATS full text contains 10 tables and no figures. The cache holds no supplementary files, and the precheck found none.

A published correction is on record. A Crossref-linked corrigendum dated 2025-04-04 (PMC12007481) changes citations in the self-efficacy measure paragraph. The corrigendum states that the errors do not change the scientific conclusions. It does not address the statistics in Tables 4 through 10, so it is recorded in `prior_scrutiny` and is not treated as a correction of any value audited here.

The text refers to the t-test table as "Table 3" and to the regression table as "Table 4". In the JATS numbering those results are Table 4 and Table 5, so the cross-references are offset by one. This is noted and not counted.

## Audited Claims & Verbatim Quotes

Analysis method, from the data analysis paragraph: "Welch two sample t-tests were conducted for all measures of interests (e.g., psychological needs, self-efficacy, BREQ-3)."

Central result, from the Discussion: "The first key finding was a significant increase in participants' sense of competence from pre- to post-program."

Table 4 competence row, as printed: "Competence 5.06 ± 0.84 5.3 ± 0.73 1.479 79.83 0.017*"

Table 8 rows used as clean checks, as printed: "Weight management 4.24 ± 1.18 3.92 ± 1.21 -1.207 78.733 0.231", "Mood enhancement 5.12 ± 0.78 5.13 ± 0.85 0.036 77.497 0.971", and "Solitude 3.66 ± 1.33 3.73 ± 1.32 0.211 79.273 0.833".

Sample sizes, from the Participants section: "A convenience sample of 43 adults (M age = 45.09 ± 10.72) enrolled in Competitive Edge including 81.8% females (n = 35) and 18.2% males (n = 8) ... 36 adults completed the 16-week study."

Strength sample sizes, from the Results: "There were n = 27 participants who completed baseline strength testing and n = 29 who completed post-program strength testing."

## Deterministic Forensic Verification

Scope. The run recomputed two-sided p values from printed t statistics and degrees of freedom for the 13 rows of the Welch t-test table (Table 4) and the 8 rows of the REx subscale t-test table (Table 8). It checked the t = beta / SE identity for the 4 rows of the significant-predictor regression table (Table 5) and the 16 rows of the REx regression table (Table 9). It also checked the percentages in the participant education block of Table 2 and the implied sample sizes behind the F-test tables (Tables 6, 7, 10). Table 3 changes were compared with post minus pre means.

Results of the sealed checks. Four nhst checks were sealed. Check 1 is the Table 4 competence row. The printed t of 1.479 with 79.83 degrees of freedom gives a two-sided p of 0.1431 (rounding range 0.1429 to 0.1432 for t between 1.4785 and 1.4795). The printed p is 0.017, and the row is starred as significant. The printed and recomputed p values differ by 0.126, and the significance decision changes from significant to not significant at the 0.05 level. This row is sealed as a decision mismatch and is provisional, as the brief requires for a finding. Checks 2 to 4 are the Table 8 rows for weight management, mood enhancement, and solitude. Their recomputed two-sided p values are 0.2310, 0.9714, and 0.8334, against printed values of 0.231, 0.971, and 0.833, each inside the three-decimal rounding interval. These three are sealed as reproduced.

Rows run but not sealed. The remaining Table 4 rows (autonomy, relatedness, identified regulation, amotivation, intrinsic motivation, integrated, introjected, external regulation, SE-physical, SE-mastery, SE-resilience) were recomputed. Each recomputed p differs from the printed p by less than 0.003, and none changes the decision at 0.05. The largest gaps are about 0.002, at SE-mastery (recomputed 0.0191 against printed 0.021) and SE-resilience (recomputed 0.00575 against printed 0.007). These are near or outside the three-decimal rounding interval, but each is smaller than 0.2 point on the p scale and does not change the decision, so they are not counted. The Table 8 rows health concerns (recomputed 0.5061 against printed 0.505) and physical health (0.4893 against 0.488) are similar and are not counted for the same reason. Social (0.9833 against 0.982) and appearance (0.2718 against 0.271) are also not counted.

Regression identities. For Table 5 the printed t values equal the coefficient divided by its standard error within rounding (BPN competence 1.333 against 1.312, SE-mastery 1.056 against 1.020, BREQ identified 0.500 against 0.480, SE-resilience 0.579 against 0.599). For Table 9 all 16 printed t values equal the coefficient divided by its standard error within half-unit bounds. The regression degrees of freedom are not printed, so the regression p values in Table 5 can only be bounded; the implied degrees of freedom that reproduce the printed p values are about 40, 39, 59, and 48.

Muscular endurance models. Table 9 endurance p values match a t distribution with 4 degrees of freedom. At df 4 the recomputed two-sided p values are 0.1039, 0.0460, 0.2349, 0.1671, 0.2631, 0.0375, 0.2653, and 0.1958 for social, weight management, health concerns, appearance, mood, solitude, competition, and physical, against printed 0.103, 0.046, 0.234, 0.167, 0.263, 0.037, 0.265, and 0.195. The overall F-test for that model (adjusted R squared 0.634, p 0.115) is consistent with 8 predictors and 13 observations, which gives residual df 4 and an F-test p of 0.116. The text does not state the sample used for these models. This is an unstated model degrees-of-freedom issue, which the rules place outside the findings, so it is reported here and not counted. For the strength model (adjusted R squared 0.008, p 0.423), the printed statistics fit a sample of about 44, not the 27 or 29 strength participants.

Table 3 change column. The printed changes do not equal post minus pre means: 1RM hang clean 101.78 minus 99.28 is 2.50 against a printed change of 10.00, front squat 121.37 minus 116.2 is 5.17 against 11.31, deadlift 197.24 minus 198.2 is -0.96 against -0.26, and push-up reps 24.04 minus 20.1 is 3.94 against 4.3. The mean change is computed on paired participants, and the paired n is not printed (pre n 27, post n 29), so the difference cannot be tested and is not counted.

Table 2 education percentages. The female education counts implied by the printed percentages (1, 0, 1, 3, 15, 1, 12, 2) sum to 35, and each printed percentage lies within 0.09 point of its count divided by 35. The male percentages are exact multiples of one eighth. Neither block is counted.

Run totals. Rows recomputed: 13 Table 4 rows, 8 Table 8 rows, 4 Table 5 rows, 16 Table 9 rows, and the Table 2 education blocks. Rows sealed: 4 nhst checks (1 decision mismatch, 3 reproduced).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the decision change in the competence row. With 79.83 degrees of freedom, a two-sided p of 0.017 requires a t between about 2.426 and 2.449. The printed t of 1.479 does not reach that range. The t that would reproduce the printed p is therefore about 2.44, roughly 65 percent larger than the printed statistic.

The sensitivity check uses the printed means and standard deviations. The competence mean difference is 5.30 minus 5.06, or 0.24, with standard deviations 0.84 and 0.73. For Welch two-sample comparisons of 36, 40, and 43 participants per group, these summaries give t values of 1.294, 1.364, and 1.414. Those values sit close to the printed t of 1.479, and none is near 2.44. The printed p is therefore the value that disagrees with the rest of the row. Applying the rounding bounds on the printed means and standard deviations (plus or minus 0.005 each) raises the largest implied t to about 1.48 for 43 per group, still far from the 2.43 to 2.45 that a p of 0.017 requires.

Whether the paper's own decision would hold under any other single printed value is answered in the falsification section. The result that the printed t, df, and summary statistics are mutually consistent and the p is not is what the verdict rests on.

## Falsification Checks & Alternative Explanations

Degrees of freedom. The two-sided p for t equal to 1.479 is at least 0.139 for every degrees-of-freedom value, because 0.139 is the normal-distribution limit. At df 1 the value is 0.378 and at df 5 it is 0.199. No df reproduces 0.017.

Tails and corrections. The one-sided p at df 79.83 is 0.0715, which also does not reproduce 0.017. A multiplicity correction across the 13 rows would raise the p, not lower it, so no correction of that kind reproduces the printed value.

Typo in the t cell. If the t were a transcription slip for 2.479, the recomputed p would be 0.0153, which is still not 0.017, and the printed means and standard deviations do not support a t near 2.4. The brief treats a single-cell typo that other cells contradict as outside the findings. This discrepancy is not treated that way: a one-digit slip would not turn a p of 0.143 into a p of 0.017, and the mismatch changes the decision on the paper's first stated key finding. The orchestrator should review this classification.

Paired versus Welch design. The study measured the same people at two time points, but the methods state Welch two-sample tests. A paired test would give a different t and df. The finding concerns the test the paper reports. Had a paired test been run, the paper would need to say so, and the printed t would have to be recomputed from within-person differences, which are not printed.

Sample-size and df issues. The endurance regressions imply residual df 4 and the strength regression implies a sample near 44. Neither sample size is stated in the tables, and both are listed here as unstated model degrees of freedom. They are not counted as findings.

Discrepancies not counted. The Table 3 change column, the Table 2 education percentages, the Table 4 and Table 8 p values within about 0.003 of their rounding intervals, and the Table 5 and Table 9 regression p values with unprinted df are all recorded above and not counted.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on one printed row, the Table 4 competence row, and on the printed Welch test named in the Methods. The verdict does not address the design, the choice of Welch rather than paired tests, the measurement properties of the scales, or the causal claims in the Discussion.

No supplementary files were available, and no individual-level data were retrieved, so the sample sizes used in each analysis could not be confirmed. The regression tables do not print their n or df, so their p values are bounded and not sealed. The text cross-references to Tables 3 and 4 are offset from the JATS table numbering, and this is noted only.

Every derived number in this report was computed in a script from the printed values. No figure images were used, since the paper has no figures in the cache. The corrigendum was read from its public page and concerns citations only.
