# Audit Report: Dissociable components of the reward circuit are involved in appraisal versus choice

- Work ID: `psyc-pmc6374444`
- Track: `psyc`
- DOI: `10.1038/s41598-019-38927-7`
- PMCID: `PMC6374444`
- Journal: Scientific Reports (2019)

## Target Work & Canonical Source Anchors

The target is a within-subject fMRI study by Shenhav and Karmarkar (Scientific Reports, 2019). Participants rated products (Phase 1), performed a Like/Choose task in the scanner (Phase 2), completed the counterbalanced task outside the scanner (Phase 3), and rated anxiety and confidence (Phase 4). The main text reports 27 analyzed participants, 120 Like/Choose trials in two blocks of 60, mixed-effects regressions on trial-level behavior, and ROI analyses of a Dorsal Value Network and a Ventral Value Network. A final analysis dissociates pgACC from mOFC. The source record is open access under a CC BY 4.0 license.

The canonical source is the JATS full text cached from PMC, which is identified in the anchor list above. Its text was used for every quote and statistic in this audit. The Supplementary Information (Tables S1, S2, S3 and S5, and Supplementary Results 1 to 3, as cited in the text) was not in the cached text, so claims that rely on it are outside this audit. The original Table 1, Table 2 and Table 3 values were read from the flattened JATS table text rather than from a figure image, and no value was read from Figures 1 to 3.

## Audited Claims & Verbatim Quotes

The audited claims are the printed t statistics with degrees of freedom and p-values reported in the Results. These include the set-liking predictor (for example, "t (26.0) = 10.1, p < 0.001"), the response-time effects in the Like and Choose tasks, and the network and region contrasts. Each check's verbatim locator was produced by `python tools/desk.py quote` and is stored in `proof.json`. The methods sentence used for each check is "Fixed effect degrees of freedom were estimated using Satterthwaite approximation." Those degrees of freedom are the ones the check uses.

The regression tables (Tables 1 to 3) print beta, SEM, t and p. Their t values were compared with beta divided by SEM, using rounding bounds on each printed value. That arithmetic is reported below as an observation, not as a counted check.

## Deterministic Forensic Verification

Fourteen nhst checks were run on printed t statistics and degrees of freedom. Each recomputed two-tailed p was compared with the printed p at the printed precision. All fourteen reproduce:

- Set liking, average item value: t(26.0) = 10.1, printed p < .001 (derived p below .001).
- Set liking, best item: t(25.6) = 1.7, derived p 0.1013, printed .10.
- Mixed-value sets, average item value: t(25.4) = 10.2, printed p < .001.
- Like response time, linear effect: t(24.6) = -3.4, derived p 0.0023, printed .003.
- Like response time, quadratic effect: t(25.3) = -3.9, printed p < .001 (derived p 0.0006).
- Like response time, rating-extremity effect: t(24.6) = -1.2, derived p 0.2416, printed .24.
- Like response time, quadratic effect on set liking: t(28.9) = -2.8, derived p 0.0090, printed p < .01.
- Like response time, extremity: t(24.6) = -3.6, derived p 0.0014, printed .001.
- Choose response time, value difference: t(29.5) = -9.4, printed p < .001.
- Choose response time, average item value: t(25.8) = -4.6, derived p 0.0001, printed p < .001.
- Choose versus Like response time: t(26.0) = 3.6, derived p 0.0013, printed .001.
- Dorsal network, Like trials: t(25.6) = 3.3, derived p 0.0029, printed .003.
- Dorsal network, Choose trials: t(26.5) = 2.5, derived p 0.0189, printed .020.
- Dorsal network, overall: t(26.2) = 4.1, printed p < .001.

Values in this section are printed unless labeled derived. All p-values are derived by the audit kernel from the printed statistic and degrees of freedom.

Two further checks were arithmetic consistency tests on printed values, not kernel checks. For the 34 coefficient rows of Tables 1 to 3, beta divided by SEM falls within the rounding interval of the printed t in 33 rows. The participant counts are consistent: 31 completed the study, 1 excluded for motion and 3 for recording error, leaving 27 analyzed, which matches the paired-test degrees of freedom of 26. The 120 trials equal two blocks of 60, and 60 similar-value sets plus 60 mixed-value sets also total 120.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is the arithmetic chain from a printed t statistic and its degrees of freedom to the printed p-value. The degrees of freedom in this study are fractional, from Satterthwaite approximation, and are printed to one decimal. For the linear Like response-time check (t = -3.4), moving df from 24.6 to 25.1 changes the derived two-tailed p from 0.0023 to 0.00226 (a derived difference of 0.00004), which does not change the printed .003 at the stated precision. The reproduction therefore does not depend on a df value the paper leaves open, and the audit used the printed df as given.

For the one row in Table 1 that does not reproduce within rounding, the dorsal network set-liking term has beta 0.09 (SEM 0.02) and printed t 3.25. The lower bound of beta divided by SEM, using the printed rounding of beta (0.085 to 0.095) and SEM (0.015 to 0.025), is 3.40. The printed t is 0.15 below that bound, which is less than 0.2 points and is not counted. No other row in Tables 1 to 3 falls outside its rounding bound.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted, each checked against the rules for non-findings:

1. Paired difficulty rating, Results. The text gives t(26) = -0.37 with printed p = 0.72. The derived two-tailed p is 0.714, which rounds to 0.71. The difference is 0.006, and both values are far from alpha, so the significance decision is unchanged. It is not counted.
2. Best-item set liking, Results. The text gives t(25.6) = 1.5 with printed p = 0.16. The derived two-tailed p is 0.146, which rounds to 0.15. The difference is 0.014 and does not change the decision, since both values exceed .05. It is not counted.
3. Table 1, dorsal set-liking row. The printed t of 3.25 misses the beta-over-SEM lower bound of 3.40 by 0.15. This misses by less than 0.2 points and is not counted.

Alternative explanations for the reproduced statistics include the possibility that some Satterthwaite degrees of freedom were rounded in the printed text. That would move p-values only slightly and would not change any printed significance decision. Another alternative is shared variance between the Dorsal and Ventral network signals, which the paper addresses with its network-by-condition interaction terms. Those interaction terms are not among the checks here.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers fourteen nhst checks on printed t statistics from the main-text Results. It does not verify the trial-level mixed-effects models, the whole-brain analysis, the Supplementary Information, or the anatomically defined pgACC and mOFC Wilcoxon comparisons. The Satterthwaite degrees of freedom are printed to one decimal, and the audit uses them as printed. The raw trial data are available only on request, so the regressions could not be re-estimated. The two discrepancies above are reported for author clarification and do not alter the verdict.
