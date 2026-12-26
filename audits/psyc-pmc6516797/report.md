# Audit Report: Social interaction in augmented reality.

- Work ID: `psyc-pmc6516797`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0216290`
- PMCID: `PMC6516797`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- Design: three studies of augmented reality (AR) social effects, using a Microsoft HoloLens and an embodied agent. Study 1 is a 2 x 2 anagram study (social context by difficulty) with 60 recruited and 54 analysed participants and four trials per participant. Study 2 is a seat-choice study with 56 participants in two conditions. Study 3 is a dyadic study with 102 participants in 51 dyads.
- Canonical source: the PMC JATS XML for PMC6516797 (`pmc_pmc6516797`), with the SHA-256 anchor listed above. No registry record applies (the precheck found no trial registration).
- Not retrieved: the Supporting Information files (anagram list, the agent introduction protocol, the Study 3 questionnaire appendix). Figures 3 to 6 and their underlying plotted values were not used for any check.
- Printed in the source: all counts, means, SDs, t, F, b and p values quoted below. Derived by the audit: column and row sums of Table 2, the exact binomial p-values, Welch and Holm recomputations, and the F-distribution p-values at 46 and 50 error degrees of freedom.

## Audited Claims & Verbatim Quotes

The central Study 1 claim, quoted from the Results: "The interaction effect between social context and anagram difficulty was significant, ( F (1, 46) = 11.84, p < .01, d = 0.88)." The between-subjects analysis uses first trials only; the Methods state "an ANOVA was performed with the R programming language, version 3.5.1" for that analysis. Table 2 prints the first-trial counts as "1st 6.79 (2.19), 14 8.79 (1.97), 14 4.23 (2.13), 13 2.54 (2.07), 13".

The Results also state "After these exclusions, the data from 54 participants (28 female, 26 male) was analyzed," and the Design states that "Each condition appeared at each of the four serial positions equally across participants" and that a within-subjects analysis was run "over all four trials."

The Study 3 claim, quoted from the General discussion: "participants wearing headsets felt significantly less connected to their partners" (IOS, b = -.42, t (49) = 2.09, p = .04).

## Deterministic Forensic Verification

Nine checks were sealed; the verdict is FINDING_CONFIRMED because one of them, the Table 2 count check, fails.

- chk-1, contingency on Table 2 (rows are trials 1 to 4; columns are Easy/Alone, Easy/Social, Hard/Alone, Hard/Social). Each condition is performed once by each analysed participant, so every column and every trial row should total 54. The printed counts give column totals of 54, 54, 56 and 53, and trial-row totals of 54, 54, 55 and 54. The Hard/Alone column total of 56 exceeds the 54 analysed participants and cannot be produced by missing data, which only lowers counts. The table has no footnote and no missing-data note for these cells. Severity: table arithmetic. Unsealed alternative: none fits all failures (a single transposed digit cannot close both the column and row sums).
- chk-2, chk-3 and chk-4, nhst on the between-subjects F tests, each with 1 and 46 df: reproduced. The recomputed p values are 0.0012 for F = 11.84 (printed p < .01), 0.691 for F = 0.16 (printed .69) and below 0.0001 for F = 63.23 (printed p < .001). The error df of 46 is discussed under the unsealed rows.
- chk-5 (Study 3, social presence headset effect, t(49) = 2.38, p = .02): reproduced (two-tailed p = 0.0212).
- chk-6 (serial order effect, t(158) = 2.03, p = 0.04): reproduced (two-tailed p = 0.0440).
- chk-7 (within-subjects manipulation check, t(158) = -11.66, p < 0.001): reproduced (p = 4.6e-23).
- chk-8 (within-subjects social context effect, t(158) = -0.17, p = 0.87): reproduced at two decimals (p = 0.8652).

Rows run and not sealed:

- Error df of the between-subjects ANOVA. A model with only social context, difficulty and their interaction, fitted to 54 participants, has 54 - 4 = 50 error df (derived), and the Levene test on the four groups prints F(3, 50). The ANOVA prints 46. The paper says only that "an ANOVA was performed" and does not list the model terms. Eight fitted cells, for example one further two-level factor crossed with the design, would give 54 - 8 = 46. A plain two-factor ANOVA rebuilt from the first-trial means and SDs in the table gives F values of about 59.8 for difficulty, 0.07 to 0.15 for social context (depending on how the unequal cells are weighted) and 10.5 for the interaction (derived), not the printed 63.23, 0.16 and 11.84, which also points to a larger model. The df therefore depends on an unstated model and is not a finding.
- Table 1 post-hoc t-test, easy anagrams: t(25.71) = 2.54 with printed p = 0.03. The Welch t and df reproduce from the printed means and SDs, but the two-tailed p is 0.0175 (rounds to 0.02). A Holm correction over the two post-hoc tests gives 0.035 (rounds to 0.03) and 0.050 for the second test, which reproduces both printed values. No correction is stated, so the result depends on an unstated method and is listed as unsealed.
- chk-9, nhst on the Table 1 post-hoc t-test, hard anagrams: t(23.98) = -2.06 with printed p = 0.05. Reproduced: the two-tailed p is 0.0504 and the printed-precision interval includes 0.05.
- Study 2 binomial tests (Table 3). Zero of 27 headset participants sat on the agent's chair (exact two-sided p = 1.5e-8, consistent with p < .001). Eight of 29 no-headset participants sat on the agent's chair; 21 of 29 sat away from it (exact two-sided p = 0.0241, consistent with .02). Head orientation, 25 of 27 facing the agent (exact two-sided p = 5.6e-6), is consistent with p < .001. The binomial test is not a kernel check type, so these rows are listed as inconclusive.
- Study 3 IOS and social presence effects for the non-headset condition and the interaction terms (for example b = .85, t(49) = 2.17, p = .03). Two-tailed p-values for the printed t statistics reproduce at 49 df (for example IOS headset effect t(49) = 2.09 gives 0.042), but they were not sealed beyond the checks listed above.
- Table 4 means and SDs: no test is computed from them and no mean is recomputed.
- Sex and group sizes (Study 1: 60 recruited, 32 female and 28 male; 54 analysed, 28 female and 26 male; Study 2: 56, 40 female and 16 male; Study 3: 102, 54 female and 48 male; 51 dyads). The totals and the sex splits add correctly, and the 25 + 25 + 26 + 26 = 102 Study 3 cell counts are consistent with 51 dyads.

Counts for this bundle: 9 checks sealed (1 FINDING, 8 REPRODUCED_CLEAN). Nine printed t and F statistics in Study 1 and Study 3 were run: eight sealed, one (the easy-anagram post-hoc t) unsealed. The Table 2 counts and the four Study 2 binomial rows were also reviewed; two binomial p-values are inconclusive because no kernel type covers them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the between-subjects model had 50 error df instead of 46, the three p values would be 0.0012, 0.691 and below 0.0001 (derived), and no printed decision would change.

For chk-1, no single count change closes both the column and row sums. The Hard/Alone column total must fall by 2, the Hard/Social column total must rise by 1, and the trial-3 row total must fall by 1; one cell change moves one row total and one column total by the same amount, so it cannot satisfy all three. The sum of all printed cells is 217, against 216 expected (4 trials x 54). A single digit error therefore cannot explain the table.

For the unsealed Table 1 post-hoc p-value, the rounding bounds of the printed p are [0.025, 0.035) and the uncorrected two-tailed value of 0.0175 lies outside them. A Holm-corrected value of 0.03496 lies inside them. That correction is unstated, which is the sole reason the row remains unsealed.

## Falsification Checks & Alternative Explanations

- Error df of the between-subjects ANOVA. The first-trial counts sum to 54 and the Results state 54 analysed, so an exclusion of four participants is not supported. An additional model term is not described either, but it is not ruled out, so the 46 df is recorded as an unstated-model question and not as a finding.
- Missing trials as an explanation for Table 2. Missing data can only lower a count. The Hard/Alone column (56) and the trial-3 row (55) are above 54, so missing trials cannot explain them.
- Table 2 totals against a different denominator. A denominator of 56 for Hard/Alone would match that column but contradicts the 54 analysed participants and the trial-1 totals. A denominator of 54 for every column fails in the Hard/Alone and Hard/Social columns, as recorded above.
- Correction for the post-hoc tests. The Holm alternative reproduces both printed p-values, so the easy-anagram p = 0.03 is not treated as a finding; the method is not stated.
- Binomial tests. Two-sided and one-sided exact binomial forms were both computed; the printed p = .02 for 21 of 29 agrees with the two-sided form (0.0241) and the one-sided form (0.012) would print .01.
- Cell means against the total. The overall score mean of 5.92 matches the unweighted average of the 16 printed cell means (5.92). That is consistent with 54 participants in each condition, which the printed Table 2 counts do not show.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict rests on one check, the Table 2 count margins, which is classed as table arithmetic. The headline social-context interaction uses first trials only. Those counts sum to 54 and the printed p value reproduces, so the finding is recorded as not affecting the headline. The within-subjects estimates use all four trials, and the paper gives no note that reconciles the later counts with 54 participants.

The verdict does not cover the Study 2 binomial tests or the Study 3 interaction and non-headset effects beyond the sealed t-tests, and it does not assess the study's conclusions about social facilitation or nonverbal behavior. Supporting Information was not retrieved. Precheck found no retraction, expression of concern or prior public scrutiny flag for the cited references (retracted_refs = 0).
