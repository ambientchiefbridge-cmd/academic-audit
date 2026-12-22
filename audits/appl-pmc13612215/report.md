# Audit Report: Comparison of obecabtagene autoleucel versus an external control arm in adult patients with relapsed/refractory B-cell acute lymphoblastic leukemia.

- Work ID: `appl-pmc13612215`
- Track: `applied-econ`
- DOI: `10.1038/s41375-026-03045-7`
- PMCID: `PMC13612215`
- Journal: Leukemia

## Target Work & Canonical Source Anchors

- `pmc_pmc13612215` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13612215&retmode=xml` (SHA-256: `d7c46f763d4173c79b06c6d610b339993a9fb6ecd947a3b763cdf142f34637fe`)

The paper reports a single-arm trial (FELIX) of obecabtagene autoleucel in adults with relapsed or refractory B-cell acute lymphoblastic leukemia, compared with two external control arms (ECA1 and ECA2) built from historical trials and matched by propensity score. The intent-to-treat (ITT) comparison has 107 patients in each arm. The modified intent-to-treat (mITT) comparison has 84 in each arm. The primary endpoint is overall remission rate (ORR). Methods name Fisher's exact test for the ORR difference, and an odds ratio from a logistic regression with treatment as the only covariate. Precheck found three tables, three figures, one supplement, two registry identifiers (NCT02935257 and NCT04404660), and no retraction notices.

Printed values are copied from the JATS XML. Derived values are computed in this audit from printed values, including whole-number counts back-solved from printed percentages. No value in this report was read off a figure image.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 2 efficacy rows: ORR for FELIX and each control (67.3 and 51.4 in ITT; 79.8 and 54.8 in mITT), the rate difference (15.9 and 25.0), the odds ratio with 95% CI (1.9 with 1.1 to 3.4; 3.3 with 1.6 to 6.5), and the p values (0.0257 and 0.0009). Table 1 baseline percentages and Table 3 safety percentages were also checked against their printed denominators.

The Methods quotes used in the falsification fields come from the tool output stored in `proof.json`. The Table 2 quote is stored as the source locator for both entered checks.

## Deterministic Forensic Verification

Rows run: 10 groups (two OR and p checks entered; the derived ORR counts and rate differences; Table 1 male and Hispanic/Latino percentages; Table 1 ECOG count sums; Table 3 percentages). Rows entered as checks: 2. Both pass. Rows run but not entered: 8 groups, listed below with the reason.

Entered checks (kernel `table_ratio_and_subgroup`, mode `log_ratio_ci_midpoint`, reported p with p_operator "="):

- ITT, OR 1.9 (1.1 to 3.4), p = 0.0257: REPRODUCED_CLEAN. The printed CI is symmetric on the log scale with a midpoint of 1.934, inside the rounding band of the printed OR. The Wald p implied by the printed CI is 0.02577, which rounds to the printed 0.0257.
- mITT, OR 3.3 (1.6 to 6.5), p = 0.0009: REPRODUCED_CLEAN. The printed CI has a log-scale midpoint of 3.225. The Wald p implied by the printed CI is 0.00084. That differs from the printed 0.0009 by one rounding unit at four decimals. The printed value matches the Fisher p (0.00092), which the table footnote names as the test for the ORR rate difference, so the pass is recorded with the Fisher reading stated.

Recomputed, not entered as checks:

- Whole-number counts. The printed percentages reproduce from 72/107 (67.3%), 55/107 (51.4%), 67/84 (79.8%), and 46/84 (54.8%). Within each denominator, the adjacent counts (71 and 73 out of 107; 54 and 56 out of 107; 66 and 68 out of 84; 45 and 47 out of 84) give percentages that do not round to the printed values. The counts are therefore fixed by the printed percentages. They are derived, not printed, so the kernel could not bind them to source tokens and no contingency check was entered.
- From the back-solved counts, the derived ITT OR is 1.945, the derived Wald CI is 1.12 to 3.38, and the derived Fisher two-sided p is 0.02570. The derived mITT OR is 3.256, the derived Wald CI is 1.64 to 6.45, and the derived Fisher p is 0.00092.
- Rate differences: 67.3 minus 51.4 gives 15.9, and 79.8 minus 54.8 gives 25.0. Both match the printed values. The rate-difference CIs (2.3 to 28.8 and 9.4 to 38.6) were not recomputed because the CI method is not named.
- Table 1, male and Hispanic/Latino percentages: all 16 printed pairs reproduce from the printed counts and denominators (112, 415, 107, 94, and 84).
- Table 1, ECOG categories: the category counts sum to the printed denominators in each column (for example 39 + 72 + 0 + 1 = 112 for the FELIX ITT pre-matching column, and 37 + 69 + 0 + 1 = 107 for the FELIX ITT post-matching column). These are count-only sums and were not entered as checks.
- Table 3: all 16 printed count and percentage pairs reproduce with denominator 84.

Not recomputed: Kaplan-Meier OS and EFS estimates (individual-level records are not in the source), and the Table 2 rate-difference CIs (method not named).

Rows near a threshold: the derived ITT OR (1.945) sits near the upper rounding edge of 1.95. The mITT Wald p (0.00084) and printed p (0.0009) differ by one rounding unit, as described above. No discrepancy beyond rounding was found in the items that were recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a back-solve from printed percentages to whole counts, then an odds ratio and a Fisher test on those counts. With denominators of 107 and 84, each whole count moves the percentage by roughly 0.9 to 1.2 points, so one printed decimal fixes the count. Changing the printed ITT ORR for FELIX from 67.3 to 66.3 or 68.3 would change the implied count from 72 to 71 or 73, and the odds ratio from 1.945 to about 1.7 or 2.2. The printed values therefore leave little room for an alternative count. The OR remains the printed value only with the printed counts.

The printed values, the derived counts and the derived tests agree at the printed precision. A change to any single printed percentage by one decimal would produce a different derived OR outside the printed rounding band, which is why the check is informative about the printed numbers themselves.

## Falsification Checks & Alternative Explanations

- Wald versus Fisher for the mITT p. The printed mITT p (0.0009) matches the Fisher value (0.00092), not the Wald value implied by the printed CI (0.00084). The table footnote names Fisher for the ORR difference, so the Fisher reading is the one the paper states. Both values are far below 0.05, so the significance decision does not change.
- Logistic regression versus the 2 by 2 table. A logistic model with one binary covariate reproduces the cross-product odds ratio and a Wald interval on the log scale. The derived values agree with the printed OR and CI at one decimal, which is consistent with the Methods statement.
- Denominator. The Table 2 comparison uses post-matching analysis groups (107 and 84 per arm). The pre-matching external control count (415) does not enter the printed ORR or OR, and it was not substituted.
- Rate-difference CI method. The printed CIs for the rate differences could follow several methods. Because the method is not named, they were not recomputed and are not treated as checked.
- Survival estimates. The OS and EFS curves depend on individual-level data and censoring rules that are not printed. They were not tested.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the two Table 2 odds-ratio and p-value rows, at printed precision. The audit recomputes printed arithmetic only. It uses no individual-level records, no supplement, and no registry comparison. It does not assess propensity matching, confounding, the choice of historical controls, or the comparability of the external arms, and nothing in this report is a judgment on trial validity. The verdict covers the items named above and no others.
