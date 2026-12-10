# Audit Report: Narcissistic Self-Regulation and Norm Framing in Everyday Playground Encounters: Appraisal Processes in a Community-Based Experimental Study of Young Parents.

- Work ID: `psyc-pmc13205783`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph23050577`
- PMCID: `PMC13205783`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The audited work is a community-based online experiment on young parents' reactions to a playground norm-framing scenario, published in the International Journal of Environmental Research and Public Health in 2026. The paper reports 776 participants randomly assigned within gender strata to a recognition-based or a status-challenging condition (398 and 378 participants), and models narcissistic admiration and rivalry as moderators. The automated precheck scanned four null-hypothesis tests in the full text and flagged none; it also found no figure reuse, language-model residue, or review-timeline anomalies. No clinical-trial registration is cited. All values below were read from the PubMed Central JATS XML record identified by the anchor listed here.

- `pmc_pmc13205783` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13205783&retmode=xml` (SHA-256: `f979365b9578759cb1a706734e13816c05c69f72b676285d02866ddf14c4ceee`)

## Audited Claims & Verbatim Quotes

Table 3 compares the two conditions on nine measures with two-tailed independent-samples t tests, stating t(774) and p for each. The rows examined are: Narcissistic Admiration, 3.49 (SD 0.79) versus 3.50 (SD 0.83), t = -0.17, p = 0.865; Narcissistic Rivalry, 2.07 (0.75) versus 2.08 (0.76), t = -0.27, p = 0.787; Recognition-Based Preferences, 4.28 (0.81) versus 4.16 (0.84), t = 1.88, p = 0.060; and Entitlement-Based Preferences, 2.74 (0.95) versus 2.96 (0.99), t = -3.21, p = 0.001. The table note states that group differences were tested using two-tailed independent-samples t tests.

Table 1 gives cell sizes by participant gender and condition: men 196 and 193, women 202 and 185, with column headers of 389 men, 387 women, and a total sample of N = 776. The Methods text states that the final analytic sample consisted of 776 participants, 49.9 percent women, with n = 398 in the recognition-based condition, and that assignment was randomized 1:1 within gender strata.

## Deterministic Forensic Verification

Checks 1 to 4 use the `nhst` kernel on the printed t statistic with df = 774 and two tails. The recomputed p-values are 0.8651 for admiration, 0.7872 for rivalry, 0.0605 for recognition-based preferences, and 0.0014 for entitlement-based preferences. The first two match the printed values at three decimals, the third matches the printed 0.060 to the stated precision, and the fourth rounds to the printed 0.001. The kernel verdict for all four is a clean reproduction.

As a separate derived step, the t statistics were recomputed from the printed means, SDs, and group sizes with a pooled-variance t test. This gives -0.172 for admiration, -0.184 for rivalry, 2.026 for recognition-based preferences, and -3.159 for entitlement-based preferences. These recomputed values are derived here and are not printed in the paper.

Check 5 uses the `contingency` kernel on Table 1. The four cell sizes sum to 389 men and 387 women, to 398 and 378 by condition, and to 776 overall, and 387 of 776 is 49.87 percent, which agrees with the stated 49.9 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed means and SDs are rounded to two decimals, so each can move by up to 0.005. Recomputing the pooled t statistic at all sixteen corner combinations of those rounding bounds gives these ranges: -0.35 to 0.00 for admiration, -0.37 to 0.00 for rivalry, 1.85 to 2.21 for recognition-based preferences, and -3.32 to -3.00 for entitlement-based preferences. The printed t statistics of -0.17, -0.27, 1.88, and -3.21 each lie inside their range. The printed value of 1.88 for recognition-based preferences sits near the lower edge of its range, so it is attainable only if the rounded inputs lie close to their lower bounds. This audit cannot distinguish that case from a small difference in how the statistic was computed, such as an unrounded input, and treats the printed value as consistent but loosely constrained.

For the printed p-values, the sensitivity is rounding in the printed t. For entitlement-based preferences, absolute t values of 3.205 and 3.215 give p-values of 0.00141 and 0.00136, so the printed 0.001 is stable. For recognition-based preferences, t values of 1.875 and 1.885 give p-values of 0.0612 and 0.0598, so the printed 0.060 lies inside the range implied by rounding of the printed t.

## Falsification Checks & Alternative Explanations

The table note was read to confirm the test type. It states two-tailed independent-samples t tests, which matches the two-tailed kernel setting and the df of 774 (776 participants minus two groups). The pooled and Welch versions of the t statistic differ by less than 0.02 for the four rows examined, so the choice between them does not change any comparison. The Table 1 footnotes and the Methods text contain no missing-data statement that would change the group sizes.

One further observation falls outside the kernel checks and is not part of the verdict. The Condition by Admiration interaction on perceived recognition is printed with B = -0.02, SE = 0.03, and p = 0.427 in Tables 4, 5, 7, and 8. In Table 6 the same coefficient is printed with p = 0.0427. Rounding of B and SE allows an absolute ratio between about 0.43 and 1.00, which corresponds to two-tailed p-values between about 0.32 and 0.67, so the value 0.427 is consistent with the coefficient and the value 0.0427 is not. The paper's text states that admiration did not moderate this pathway, which agrees with 0.427. This audit does not determine the origin of the difference between the two printed values.

## Limitations & Scope of Verdict

This audit covers five printed numeric relationships in one article. It does not re-analyze participant-level data, which were not part of the reviewed source set. The conditional process models in Tables 4 to 8 were not recomputed, because they depend on correlations and variances that are not printed. The bootstrap intervals, the index of moderated mediation, and the randomization procedure were not tested. The verdict of reproduced clean means only that the specific values listed above are internally consistent as printed, with the sensitivity limits stated above, and it makes no claim about any other part of the paper.
