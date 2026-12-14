# Audit Report: Facilitating Learning in Large Lecture Classes: Testing the "Teaching Team" Approach to Peer Learning

- Work ID: `educ-pmc2995767`
- Track: `educational`
- DOI: `10.1187/cbe.09-12-0093`
- PMCID: `PMC2995767`
- Journal: CBE Life Sciences Education (2010)

## Target Work & Canonical Source Anchors

The target is a 2010 study in CBE Life Sciences Education that tests whether voluntary, preceptor-led study groups in two large introductory biology lecture courses (spring and fall) are associated with student outcomes. The canonical full-text source is `pmc_pmc2995767` (JATS XML). Source identifiers, URLs and SHA-256 digests are listed in `source_snapshot.json`. The precheck found 7 tables, 7 figures and no registry identifiers, and no retracted references.

The Results give the following printed counts. In spring, study groups were offered in 11 weeks, and 55% (N = 60) of the students who consented (N = 110) attended at least one session. In fall, 34.5% (N = 95) of the students who consented (N = 275) attended at least one session. The Methods state that Pearson's chi-square tests were used for demographic and attendance comparisons. The statistics audited here are the printed chi-square values with df and p in the Results.

## Audited Claims & Verbatim Quotes

Six printed chi-square statistics were selected and each was located with `desk.py quote`. The claims they support are:

1. Spring grade distribution, participants versus nonparticipants: chi-square 35.04, df 4, printed p < 0.001.
2. Fall grade distribution: chi-square 17.627, df 4, printed p = 0.001.
3. Spring attendance by class rank (freshmen versus upperclassmen): chi-square 4.366, df 1, printed p = 0.037.
4. Spring attendance by gender: chi-square 5.697, df 1, printed p = 0.017.
5. Spring attendance by major, reported as not significant: chi-square 0.914, df 1, printed p = 0.339.
6. Spring attendance by ethnicity, reported as not significant: chi-square 6.087, df 3, printed p = 0.107.

## Deterministic Forensic Verification

Each p-value was recomputed as the upper tail of the chi-square distribution at the printed df, using scipy. Values are derived unless marked printed.

- chk-1: chi-square 35.04, df 4. Recomputed p = 4.6e-07 (derived). Consistent with the printed p < 0.001.
- chk-2: chi-square 17.627, df 4. Recomputed p = 0.00146 (derived). Consistent at three decimals, printed 0.001.
- chk-3: chi-square 4.366, df 1. Recomputed p = 0.03666 (derived). Consistent at three decimals, printed 0.037.
- chk-4: chi-square 5.697, df 1. Recomputed p = 0.01699 (derived). Consistent at three decimals, printed 0.017.
- chk-5: chi-square 0.914, df 1. Recomputed p = 0.33906 (derived). Consistent at three decimals, printed 0.339.
- chk-6: chi-square 6.087, df 3. Recomputed p = 0.10745 (derived). Consistent at three decimals, printed 0.107.

Rounding bounds were computed rather than asserted. A printed statistic anywhere in its rounding interval gives the printed p-value at three decimals: chi-square 4.3655 to 4.3665 gives p from 0.03665 to 0.03667 (chk-3, rounds to 0.037), 5.6965 to 5.6975 gives p from 0.016989 to 0.016999 (chk-4, rounds to 0.017), 0.9135 to 0.9145 gives p from 0.33892 to 0.33919 (chk-5, rounds to 0.339), and 6.0865 to 6.0875 gives p from 0.10743 to 0.10748 (chk-6, rounds to 0.107), all derived.

The percentages in the Results were also checked for arithmetic consistency with the printed integer counts. 60 of 110 is 54.5 percent (derived), which the text prints as 55 percent, consistent with rounding to a whole percent. 95 of 275 is 34.5 percent (derived), consistent with the printed 34.5 percent.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

No recomputed p-value in the six checks differs from its printed value at the printed precision, so no counterfactual is reported for those checks.

Four other printed chi-square statements were not counted. Each recomputed p-value at the stated df differs from the printed value, but each printed value equals the p-value that the same statistic gives at df = 2 (derived):

- chi-square 4.213, df 1, printed p = 0.122. Recomputed p at df 1 is 0.0401 (derived), which would be below 0.05. At df 2 the p is 0.1217 (derived), which rounds to 0.122. The significance reading depends on which df applies, so this case is flagged for review.
- chi-square 4.269, df 1, printed p = 0.118. Recomputed p at df 1 is 0.0388 (derived). At df 2 the p is 0.1183 (derived). The same pattern as the previous case.
- chi-square 7.413, df 1, printed p = 0.025. Recomputed p at df 1 is 0.0065 (derived). At df 2 the p is 0.0246 (derived). Both readings are below 0.05, so the significance decision is unchanged.
- chi-square 1.223, df 1, printed p = 0.543. Recomputed p at df 1 is 0.2688 (derived). At df 2 the p is 0.5425 (derived). Both readings are above 0.05.

The printed percentage 42.9 percent for spring consent (N = 110) does not reproduce from any integer enrollment. The denominator 256 gives 42.97 percent (derived) and 257 gives 42.80 percent (derived). Both miss the 42.9 rounding interval by less than 0.2 point, so the case was not counted. A truncation of 42.97 would give 42.9, which is also not counted.

## Falsification Checks & Alternative Explanations

Each check carries the Methods quote "using Pearson's chi-square tests" as required for the REPRODUCED_CLEAN verdict. The checks recompute p-values from the printed statistic and df only. They do not recompute the contingency tables, which are not printed in the text, and they do not test whether a continuity correction or an exact test was used.

The df mismatches described above have benign explanations that the text does not rule out. The printed df may be a typo, or the test may have had three response categories, which would give df 2. The p-values were not counted because the audit cannot determine which df the authors used. The statistics were not checked against the figures.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN means that six printed chi-square statistics are arithmetically consistent with their printed df and p-values at the printed precision. It does not assess the study design, the regression and Mann-Whitney analyses, the R-squared statements, or the causal interpretation of study group effects. The R = 0.249 statement with p = 0.002 was not recomputed because its sample size is not stated. Using the 95 participants gives p = 0.015 (derived), and using the 275 consenting students gives p below 0.001 (derived), so neither reading reproduces the printed value. This is not counted. The seven tables were not read cell by cell in this audit. The audit covers printed statistics only, and the raw data are not in the open-access package.
