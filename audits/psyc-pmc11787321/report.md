# Audit Report: Me vs. the machine? Subjective evaluations of human- and AI-generated advice.

- Work ID: `psyc-pmc11787321`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-025-86623-6`
- PMCID: `PMC11787321`
- Journal: Scientific Reports

## Target Work & Canonical Source Anchors

The target is a report of five preregistered online experiments (Studies 1 to 5) comparing evaluations of advice written by humans and by ChatGPT, with a self-generated-advice comparison in Studies 4 and 5. The abstract prints N = 1,722. The per-study final analysed samples printed in the Methods are 283 (Study 1), 168 (Study 2), 527 (Study 3), 364 (Study 4) and 380 (Study 5).

The canonical source is the PMC JATS XML record for PMC11787321. The JATS record contains five tables and three figures. The precheck found one supplementary file, and the Supplementary Information statement refers to Supplemental Studies A and B. Neither supplement was retrieved for this audit, and no figure image was read or used for any value in this report.

## Audited Claims & Verbatim Quotes

The counted claims are four printed t-tests with their degrees of freedom. Three are topic-level one-sample t-tests from Table 1 (Study 1, comparison of mean preference with the 50-point no-preference point, n = 283, df = 282): Tech and software, Entertainment, and Relationships. The fourth is the Study 1 overall preference reported in the Results text, t(282) = 12.40 with p < .001.

The source locators for each check are stored in `proof.json`. The degrees of freedom token (282) is bound to the Study 1 text sentence, because the table itself does not print df. The Study 1 sample of 283 is printed in the Methods, which gives df = n - 1 = 282, matching the printed df.

## Deterministic Forensic Verification

Rows run through the nhst kernel: 4. Rows sealed: 4. Each check recomputes a two-sided p-value from the printed t statistic and df = 282 with `scipy` t-distribution arithmetic, then compares it with the printed p-value or inequality at the printed precision.

| Check | Printed | Recomputed two-sided p (derived) | Result |
|---|---|---|---|
| chk-1, Tech & Software | t = -2.50, p = .013 | 0.01299 | reproduces at three decimals |
| chk-2, Entertainment | t = 5.80, p < .001 | below 0.000001 | consistent with the inequality |
| chk-3, Relationships | t = 22.20, p < .001 | below 0.000001 | consistent with the inequality |
| chk-4, Study 1 overall | t(282) = 12.40, p < .001 | below 0.000001 | consistent with the inequality |

Rows near a threshold: none of the four counted rows sits near the 0.05 level. Under the rounding bounds of the printed t (plus or minus 0.005), the Tech row spans p 0.0128 to 0.0132 and still rounds to .013.

Derived consistency checks were also run on the other Table 1 rows, but they are not counted as sealed checks. Each printed mean, SD and CI midpoint was used to derive t from n = 283, and all ten derived t values reproduce the printed t within the rounding bounds of the printed means and SDs. The CI midpoints equal the printed means within 0.01. The printed Cohen's d values equal t divided by the square root of n within rounding, which is the paired-sample form of d.

Discrepancies seen but not counted. First, the Cooking and Recipes row prints t = 2.60 and p = .009. Recomputed from t(282), the two-sided p is 0.0098 at the printed t, and across the t rounding bounds it lies between 0.0097 and 0.0100, so it rounds to .010 and not .009. The significance decision at alpha 0.05 is unchanged. This is a p mismatch that does not change the decision, so it is recorded here only and not sealed as a check. Second, the Introduction gives N = 1,195 for the five studies. The final samples sum to 1,722, which matches the abstract, and 1,195 equals the sum of Studies 1, 2, 4 and 5 without Study 3. This is a count-only discrepancy and is not counted. Third, the Study 1 Cohen's d of 0.74 equals t divided by the square root of 283 (12.40 / 16.82 = 0.74), but the mean difference divided by the printed SD of 28.01 gives 0.46. The printed SD describes raw preference scores, so d = 0.74 is reproducible only in the paired-difference form and is not counted. Fourth, in Table 3 the printed mean differences are negative (for example -0.55 for Effectiveness) while the printed t values carry no sign. The absolute values were not sealed and no sign conclusion is drawn.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is the arithmetic link between a printed t statistic, its degrees of freedom and its printed p-value. For each counted row, the p-value that the printed t and df would produce is compared with the printed value. The counterfactual is the p-value implied by the printed t across its rounding range. For the Tech row that range is 0.0128 to 0.0132, and the printed .013 lies inside it. For the three inequality rows any recomputed p below 0.001 is consistent with the printed inequality.

The degrees of freedom are the only input that is not printed in the Table 1 row itself. The df of 282 is printed in the Study 1 text, and it equals the printed sample of 283 minus one, so no alternative df is supported by the paper. A different df would shift the Tech p-value only slightly at this sample size, and no alternative df reproduces the printed .013 more closely than 282 does.

Sensitivity of the Cooking row, which was not counted, is recorded above. Under any df between 280 and 300 the recomputed p remains about 0.0098 at the printed t, so the difference from the printed .009 does not depend on the df choice within that range.

## Falsification Checks & Alternative Explanations

The main benign alternative for a one-sample t-test is a two-sided versus one-sided tail choice. Each counted check uses two tails, which is the standard form for a test against the 50-point no-preference reference. A one-sided test would halve the p-value and would make the printed p-values of .013 and below 0.001 harder to reproduce for the Tech row, so the two-sided form is the one consistent with the printed numbers.

A second alternative is a different df, for example an error df from a model with extra terms. The Methods report a single-sample design with n = 283 for Study 1, which supports df = 282. No other df is printed for these rows.

Whole-row duplication was checked for Table 1. The ten topic rows differ in mean, SD, t and CI, so no copied row was found. The methods sentence cited in the falsification field (the preregistration statement that data collection, measurement and analysis follow the preregistration plan) appears in the Methods of Study 1.

## Limitations & Scope of Verdict

This verdict covers four printed t-tests recomputed from the printed t statistics and the printed df. It does not validate the preregistration, the participant screening, the measures, or the interpretations in the Discussion. Tables 2 to 5 were not sealed because their degrees of freedom are not printed. The supplement and the preregistration documents were not retrieved. The Cooking and Recipes p-value discrepancy, the N = 1,195 count discrepancy, and the Table 3 sign convention are recorded as uncounted discrepancies and do not enter the verdict.
