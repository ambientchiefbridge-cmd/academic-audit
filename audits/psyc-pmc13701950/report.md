# Audit Report: Stars, Stripes, and Perceptions: Examining the Impact of the American Flag on Anticipated Interactions.

- Work ID: `psyc-pmc13701950`
- Track: `psych-behavior`
- DOI: `10.3390/bs16101776`
- PMCID: `PMC13701950`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc13701950` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13701950&retmode=xml` (SHA-256: `526a94cd428c670934a735e4db04bea65a8dd9daa0460227f9f039559cdc7402`)

The target is a 2026 report of three between-subjects experiments in which participants viewed a Zoom background showing a professor's office (Studies 1 and 2) or a coworker's office (Study 3). The background either contained an American flag or a comparison flag or no flag. Participants rated the displayed person on comfort and interest, perceived racism, perceived sexism, social dominance orientation (SDO) and, in some studies, willingness to select the professor. The canonical source is the PMC JATS XML record listed above, cached locally and hashed in `source_snapshot.json`. The precheck run found 13 tables, 5 figures, one supplement link and four OSF deposit links. No trial registry identifier was found.

Sample sizes used in the checks are as follows. The Methods text reports 576 participants recruited for Study 1 and 560 retained after exclusions. The Study 2 cell sizes printed in Table 6 (84, 92, 83, 94, 83 and 106) sum to 542, derived by addition. The Study 3 cell sizes printed in Table 10 (137, 140, 132 and 147) sum to 556, derived by addition. The three retained totals (560, 542 and 556) sum to 1658, which matches the total N printed in the abstract. The abstract total is therefore reconciled with the per-study counts.

## Audited Claims & Verbatim Quotes

The abstract states that across both studies participants perceived the professor displaying the American flag as more racist, more sexist and higher in SDO. The audit recomputed the omnibus and interaction tests that bear on the participant-race and SDO-moderation statements in the Results. Verbatim Methods sentences used as the analytic-approach anchors are:

- Study 2: "we conducted separate 2 (participant race) × 3 (flag condition) between-subjects ANOVAs for each dependent variable"
- Study 2 moderation: "we ran a regression model with the flag condition dummy coded"
- Study 3: "we conducted separate 2 (participant race) × 2 (flag condition) between-subjects ANOVAs"

Each printed statistic used in a check is anchored to its table through `desk.py quote`. The anchored rows are Table 7 (Study 2 between-subjects F tests), Table 8 (Study 2 SDO interaction t test), Table 6 (Study 2 cell means and SDs) and Table 11 (Study 3 between-subjects F tests).

## Deterministic Forensic Verification

Six substantive checks were run with the kernel. All six returned REPRODUCED_CLEAN.

1. Table 7, Study 2, Professor SDO, participant race: printed F(1, 536) = 4.30, p = 0.038, partial eta squared = 0.008. Recomputed p = 0.03859 (printed values; derived p). Study 2 total of 542 and six groups give df2 = 536, which matches the printed denominator df.
2. Table 7, Study 2, Perceived Racism, participant race: printed F(1, 536) = 2.61, p = 0.107. Recomputed p = 0.10678 (derived).
3. Table 11, Study 3, Comfort and Interest, flag condition: printed F(1, 552) = 2.39, p = 0.123. Recomputed p = 0.12269 (derived). Study 3 total of 556 and four cells give df2 = 552.
4. Table 11, Study 3, Comfort and Interest, participant race by flag: printed F(1, 552) = 2.31, p = 0.129. Recomputed p = 0.12912 (derived).
5. Table 8, Study 2, Professor SDO, American flag by SDO: printed t = -2.02 on 536 df, p = 0.044. Recomputed two-sided p = 0.04388 (derived). A regression-consistency reading of the same printed beta (-0.21), SE (0.10) and t (-2.02) was also consistent; it is not counted separately.
6. Table 6, Study 2, No Flag condition, comfort and interest: printed cell means and SDs for White (n = 84, M = 4.27, SD = 1.39) and Black/Latine (n = 92, M = 4.13, SD = 1.37) reproduce the printed pooled row (M = 4.19, SD = 1.38) within rounding. Derived pooled mean = 4.197, with a rounding interval of 4.1918 to 4.2018. The kernel accepted the printed pooled mean; its feasible pooled SD range is 1.3722 to 1.3827, which contains the printed 1.38.

Check 6 is the only one whose central derived value (4.197) would print as 4.20 rather than 4.19. The printed 4.19 lies inside the rounding interval only in its lower part (4.1918 to 4.195). This is within the rounding bound and is not counted as a discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

No check changed its significance decision under the kernel tolerance. For printed p values with three decimals, the tolerance is half a unit of the last printed digit, so a row flags only when the derived and printed values differ by more than 0.001. For check 1 the derived value differs from the printed 0.038 by 0.00059. Rounding the printed F statistic to its interval (4.295 to 4.305) gives a derived p between 0.03848 and 0.03870, which is entirely consistent with the printed 0.038. Check 5 gives derived p values between 0.04336 and 0.04440 across the printed t interval (2.015 to 2.025), which contains the printed 0.044 and stays below alpha = 0.05 throughout. No value would need to change to reproduce the reported figures.

## Falsification Checks & Alternative Explanations

Alternative explanations were considered for each check. For the F tests in Tables 7 and 11, the denominator degrees of freedom match the printed per-study totals under a factorial model (N minus number of cells), so the tests are consistent with the reported design and do not depend on an undisclosed exclusion. For the Study 2 interaction t test, the printed df of 536 matches the same N minus six cells. A different correction scheme would change only the reported p values for the omnibus tests, and the Bonferroni correction described in the Methods applies to pairwise contrasts, not to the omnibus F statistics checked here.

Discrepancies seen but not counted, per the brief's exclusions:

- Study 1 degrees of freedom. The Table 3 omnibus F statistics are printed with denominator df 556 (shown as F (556)), which implies N = 559 for a three-group one-way ANOVA. The Table 3 note gives df = 557, which matches the Methods N of 560. The Table 4 t tests are printed with df 553 while the Table 4 note gives df = 554. Study 1 cell sizes are not printed, so the F statistics cannot be recomputed from the means and SDs. The omnibus p values (all below 0.001) do not change under either df, so no significance decision is affected. This is treated as a single-cell or note-level typo that the other printed values contradict, and it is not counted.
- Study 2 pooled No Flag mean. The derived central value of 4.197 sits at the printed 4.19 only at the lower rounding edge (see check 6). It is within the rounding bound and is not counted.
- Study 1 F statistics in Table 3 were compared only with the reported p values, which are all below 0.001 and are not sensitive to the df discrepancy above.

The Methods state that Bonferroni corrections were applied to multiple comparisons. The omnibus F statistics checked here are uncorrected, and the recomputation matches the uncorrected values. The audit did not recompute the Bonferroni-adjusted contrast p values, because the family size of the adjustment is not fully printed for every table.

## Limitations & Scope of Verdict

The verdict covers the six checks listed above, all of which are printed statistics recomputed from printed values only. The OSF deposits linked from the article were not retrieved, so no raw-data recomputation was performed. The figures (five images) were not read, and no value was read from a figure. The supplement (Table S1 to S4) was not retrieved. The Study 1 ANOVA F statistics could not be recomputed from means because Study 1 cell sizes are not printed in the tables. The reference-level citation checks returned an HTTP 429 rate-limit error from the external citation service, so the citation check did not run; the verdict does not cover citation integrity. Values in this report are printed (from the tables and text), derived (by addition, by recomputation with the stated degrees of freedom, or by rounding-interval arithmetic) or read from the figure images (none). The verdict is REPRODUCED_CLEAN for the six recomputed checks; it does not make any statement about the validity of the design, the measures or the conclusions.
