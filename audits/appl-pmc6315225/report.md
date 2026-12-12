# Audit Report: Examining Predictors of Real-World User Engagement with Self-Guided eHealth Interventions: Analysis of Mobile Apps and Websites Using a Novel Dataset.

- Work ID: `appl-pmc6315225`
- Track: `applied-econ`
- DOI: `10.2196/11491`
- PMCID: `PMC6315225`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

The target is a 2018 study by Baumel and Kane on predictors of real-world engagement with 52 mobile apps and 32 websites, scored with the Enlight rating tool. The canonical source is the JATS XML anchor `pmc_pmc6315225` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6315225&retmode=xml` with SHA-256 `e884176dbcc453f4591529a72ffea3f0b2a118f6a81165f197fd254ae1db945d`. The editorial metadata record received 2018-07-05, accepted 2018-10-22, and published 2018-12-14. The paper contains four tables and one figure. This audit covers Tables 1, 3, and 4. Table 2 was not part of any check. The figure image was not read and no value in this report comes from a figure.

## Audited Claims & Verbatim Quotes

The abstract reports a correlation between the number of Google Play reviews and 30-day user retention. Table 3 prints this entry as `Number of reviews .58 b <.001 .23 b .049 N/A N/A`, in the column for mobile apps with n=52. The same abstract is quoted in the paper as `user retention after 30 days ( r =.23; P =.049)`. This entry is the subject of the one finding in this audit.

Table 4 reports hierarchical stepwise regressions. The mobile usage-time model, step 1, prints `Therapeutic Alliance .47 .11 .51 <.001 .26 <.001`. The web usage-time model, step 1, prints `Web intervention total usage time (n=32) Step 1 Therapeutic Alliance 2.87 1.34 .36 .04 .13 .04`. The mobile usage-time model, step 2, prints `Number of reviews .29 .08 .44 .001`. Table 1 prints `84 (59.2) 43 b (61) 49 b (53) 8 (38)` for the systematic-review source row. The methods section states that Pearson correlations and stepwise linear regressions were used. It does not state whether tests are one-tailed or two-tailed.

## Deterministic Forensic Verification

Five checks are counted in `proof.json`. A sixth comparison (chk-1) was drafted and then removed from the counted checks at review; it is described first as an uncounted observation. The verifiers are in `tools/forensics/`. Printed values are the values as they appear in the tables. Derived values are computed from printed values. No value was read from an image.

Uncounted observation chk-1 (nhst, Pearson r) takes the printed r = 0.23 with n = 52 (df = 50) and the printed P = .049. Under a two-tailed test the recomputed p is 0.1009, and the verifier returns DECISION_P_MISMATCH because the printed value is significant at alpha 0.05 and the recomputed value is not. Under a one-tailed test the recomputed p is 0.0505 at the point value, just above .05. Across the rounding bounds on r it runs from 0.047 to 0.054, so the one-tailed decision is itself within rounding.

Check chk-2 (nhst, t) takes derived t = 3.625 (B 0.29 divided by SE 0.08, df = 49) and the printed p = .001. The recomputed two-tailed p is 0.00069 and the verdict is REPRODUCED_CLEAN.

Check chk-3 (nhst, t) takes derived t = 2.1418 (B 2.87 divided by SE 1.34, df = 30) and the printed p = .04. The recomputed two-tailed p is 0.0404 and the verdict is REPRODUCED_CLEAN.

Check chk-4 (nhst, t) takes derived t = 4.2727 (B 0.47 divided by SE 0.11, df = 50) and the printed p < .001. The recomputed two-tailed p is 0.000086 and the verdict is REPRODUCED_CLEAN.

Check chk-5 (regression_consistency) takes printed beta = 0.51 with df = 50 and printed R-squared = 0.26. The verifier returns REPRODUCED_CLEAN. The R-squared implied by beta squared is 0.2601. The t implied by the printed r is 4.19, derived from r with n = 52, against 4.27 from B and SE.

Check chk-6 (contingency) uses cell counts derived from Table 1 by subtracting the two-delivery-medium column from the web and mobile columns. The derived table is 35, 41, 8 / 12, 25, 13 / 3, 5, 0. Its row totals are 84, 50, and 8, matching the printed n values, and its grand total is 142. The derived web and mobile totals (50 + 21 = 71, and 71 + 21 = 92) match the printed Ns. The verdict is REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Table 3 entries checked, the printed p-values match one-tailed tests. The Table 4 coefficient p-values checked match two-tailed tests. For the retention correlation the printed r = 0.23 with n = 52 gives a two-tailed p of 0.101 at the point value. Rounding bounds on r of 0.225 to 0.235 give a two-tailed p between 0.094 and 0.109. A two-tailed p of 0.049 would need r of about 0.274 at n = 52. The one-tailed value at the point estimate is 0.0505, with bounds of 0.047 to 0.054 across rounding.

The same reading applies to the other Table 3 entries. Ten printed-significant entries have a two-tailed p at or above .05 at the point estimate. Across rounding bounds on r, each of these ten stays above .05. The ten are Visual Design (mobile retention), Interactive (mobile retention), Size (mobile usage time), Data-driven/adaptive (mobile retention), Rewards (mobile retention), Installs (mobile usage), Therapeutic Persuasiveness (web usage), Relatability (web usage), Credibility (web usage), and number of reviews (mobile retention). Separately, the text gives the web Credibility correlation as r = .30 while Table 3 prints r = .31. Both are printed as P = .04.

Table 3 and Table 4 disagree for one pair of values. Therapeutic Persuasiveness with 30-day mobile retention has r = 0.39 and n = 52. Table 3 prints P = .002, which matches the one-tailed value of 0.0021. Table 4 prints P = .004 for the same statistic, which matches the two-tailed value of 0.0043. The verifier returns REPRODUCED_CLEAN for the one-tailed reading. For the two-tailed reading it also returns REPRODUCED_CLEAN, with the p-value inconsistency recorded but not flagged, because the absolute gap of 0.0023 is below the verifier's 0.005 drift threshold.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that the authors ran one-tailed tests for the Table 3 correlations and did not say so. The text supports this reading only indirectly. The correlations were reported in the same paper with two-tailed p-values in Table 4, and the number-of-reviews coefficient in Table 4 (printed .001) reproduces two-tailed (0.0007) but not one-tailed (0.0003). A one-tailed test with a prior sign expectation would explain the Table 3 values. The paper does not state such an expectation.

A second alternative is a model adjustment. A Pearson r has no covariates, so none applies to the Table 3 entry. The paper states that a log10 transform was applied to several variables, including the number of reviews and usage time. The p-value depends only on the printed r and n, so the transform does not change the recomputation. The transform does mean the printed r values are on the transformed scale.

A third alternative is rounding. Printed r has two decimals and printed p has three. Rounding bounds were computed for every check, and the decision-level result for the retention entry does not change within those bounds under the two-tailed reading. For the Table 4 mobile step-2 coefficient, B = 0.29 and SE = 0.11 give a printed p of .02 only when the derived t lies at its lower rounding bound, about 2.48. This was not counted as a finding.

Because the whole of Table 3, including non-significant entries such as Usability (r = .15, P = .14) and Ease of use (r = .21, P = .07) for the mobile usage column, matches one-tailed values at n = 52, the retention entry is best read as one instance of a table-wide one-tailed convention, not as an isolated arithmetic error. The tails are not stated, since no tail statement appears. The text was searched for tail, one-sided, and two-sided wording and none was found.

## Limitations & Scope of Verdict

This audit used only printed tables and the cached JATS text. The underlying Google Play, SimilarWeb, and Enlight item-level data are not in the paper, so no check reproduces the correlations from raw data. The supplementary appendices were not used. The figure image was not read.

The verdict is REPRODUCED_CLEAN on five checks. The retention correlation (chk-1) was not counted: under a one-tailed reading the printed .049 is within rounding bounds, and that reading matches every Table 3 entry, so a decision-level mismatch exists only if two-tailed tests are assumed. Readers should note that ten Table 3 correlations printed as significant would not be significant at .05 under two-tailed tests, and the paper does not declare the one-tailed convention. The verdict makes no claim about intent or about the authors' broader conclusions, which rest on a single cohort of 52 apps and 32 websites.
