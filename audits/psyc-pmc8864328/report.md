# Audit Report: Efficacy and safety of psilocybin-assisted treatment for major depressive disorder: Prospective 12-month follow-up

- Work ID: `psyc-pmc8864328`
- Track: `psych-behavior`
- DOI: `10.1177/02698811211073759`
- PMCID: `PMC8864328`
- Journal: Journal of psychopharmacology (Oxford, England)

## Target Work & Canonical Source Anchors

- `pmc_pmc8864328` (`jats_xml`): the PMC full-text XML for PMC8864328, retrieved as recorded in `source_snapshot.json`.

The target is a prospective 12-month follow-up of a randomized waitlist-control study of two psilocybin-assisted sessions for moderate to severe major depressive disorder at Johns Hopkins. Twenty-seven participants were randomized and 24 completed both sessions (13 immediate, 11 delayed). All 24 completed the long-term follow-up visits, according to the Results text. The primary outcome is the GRID-HAMD depression score, measured at baseline, 1 week, 4 weeks, and 3, 6 and 12 months. The paper also reports response and remission rates (Table 1) and Spearman correlations between acute session ratings and follow-up outcomes (Table 2). Footnote e of Table 2 states that only 20 of 24 participants completed the single-item session measures because of an error in the survey programming.

## Audited Claims & Verbatim Quotes

The statistics audited are the time-effect ANOVA on GRID-HAMD scores and the five asterisked Spearman correlations in Table 2 that are annotated p < .01 in the footnote.

- Time effect: "GRID-HAMD scores showed a significant effect of time (baseline and 5 post-treatment timepoints) ( F (4.4, 96.3) = 34.9, p < 0.001; η p 2 = .61)." The Methods state: "A repeated-measures analysis of variance was conducted with time (baseline, 1 week post-treatment, and 1, 3, 6, and 12 months post-treatment)."
- Correlations: "Data show Spearman's correlations (rs); bold font indicates p < .05 and asterisks indicate p < .01." The Methods state that the relationship between session measures and follow-up outcomes "were examined with Spearman's correlations."
- Sample for the single-item rows: "Only 20 of 24 participants completed these measures due to an error in the survey programming."

## Deterministic Forensic Verification

Rows run: six statistical rows. Rows sealed as checks: six (chk-1 to chk-6), each REPRODUCED_CLEAN. Rows not counted: the df pair (which reproduces, see item 3) and the p-direction typo listed below.

| Check | Row | Printed | Recomputed p | Result |
| --- | --- | --- | --- | --- |
| chk-1 | GRID-HAMD time effect | F(4.4, 96.3) = 34.9, p < 0.001 | 6.4 × 10^-19 | consistent |
| chk-2 | Personal Meaning, well-being, 4 weeks | rs = 0.70*, n = 20 | 0.00059 | consistent with p < .01 |
| chk-3 | Personal Meaning, GRID-HAMD, 4 weeks | rs = 0.67*, n = 20 | 0.00123 | consistent with p < .01 |
| chk-4 | Spiritual Significance, well-being, 4 weeks | rs = 0.67*, n = 20 | 0.00123 | consistent with p < .01 |
| chk-5 | Spiritual Significance, GRID-HAMD, 4 weeks | rs = 0.56*, n = 20 | 0.0094 to 0.0111 across rs in [0.555, 0.565] | consistent only for rs of at least 0.5614 |
| chk-6 | Spiritual Significance, well-being, 12 months | rs = 0.60*, n = 20 | 0.00516 | consistent with p < .01 |

The correlation checks use the Pearson t transformation with df = N - 2 = 18, which is the standard approximation for a Spearman coefficient at this sample size. The F check uses the printed df. Printed values, derived values and figure values are kept separate. The F values and the rs values are printed in the text and table. The recomputed p values are derived. The footnote thresholds (p < .05 bold, p < .01 asterisk) are printed. No value was read from a figure image.

Rows that did not reproduce, or that were not counted:

1. Table 1 percentages. Nine distinct percentages (71, 67, 79, 75, 88, 58, 54, 63, 83) each equal a whole count out of 24 (17, 16, 19, 18, 21, 14, 13, 15 and 20). Two of them (63% and 88%) fall on exact half counts (15/24 = 62.5 and 21/24 = 87.5) and match only under round-half-up. These were checked by hand. The kernel has no percentage-of-N mode for this layout, so they are not sealed as checks.
2. Participant percentages in the text. 67% female (16/24), 92% Caucasian (22/24), 88% prior antidepressant (21/24), 58% prior medication (14/24) and 25% prior psychedelic use (6/24) each reproduce as a whole count. Checked by hand, not sealed.
3. The degrees of freedom F(4.4, 96.3). The same sentence reports a test of condition (immediate vs delayed), so the model is a mixed ANOVA with 2 groups, and the uncorrected within-subject df are 5 and 5 x (24 - 2) = 110. A Greenhouse-type epsilon of about 0.8755 gives df1 = 4.38 and df2 = 96.31, which round to the printed 4.4 and 96.3. The printed df pair is therefore consistent with 24 participants in 2 groups. If the condition factor were ignored (error df 5 x 23 = 115), df2 of 96.3 would imply an epsilon of about 0.84, which does not match df1, so the two-group model is the reading the printed values support. The reported p is below 0.001 under every df in the rounding range.
4. The phrase "p > .001 at all timepoints" in the Results. This is probably a typo for p < .001. The paired-test p values are not printed. Not counted.

Near-threshold rows: chk-5 (rs = 0.56 with an asterisk) is the closest. At n = 20 the two-tailed p equals .01 at rs = 0.5614. The printed 0.56 is consistent with the asterisk only if the true value lies in the upper part of its rounding interval, between 0.5614 and 0.565. The check passes under that reading, so it is sealed as consistent. This pass also depends on the Pearson t approximation, which is the method many statistics packages use for Spearman p values. Under the exact permutation distribution of a Spearman coefficient at n = 20 without ties (derived here by Monte Carlo with 2,000,000 permutations), the two-tailed p is about 0.0112 at rs = 0.56 and about 0.0105 at rs = 0.565, and the .01 critical value is about 0.567. If the authors used exact p values, the asterisk on 0.56 would not be reproduced. The paper does not state which method was used, so chk-5 is the weakest of the sealed checks; the verdict does not depend on it, since chk-1 to chk-4 and chk-6 pass under either method (exact p about 0.0016 at rs = 0.67 and 0.0060 at rs = 0.60). chk-2 through chk-4 and chk-6 are well inside the threshold. The unmarked value 0.44 (6 months, GRID-HAMD) sits just below the two-tailed p = .05 critical value of 0.4438 at n = 20, so an unmarked 0.44 is consistent with non-significance only if its true value is below 0.4438. The bold markings cannot be checked from the text source.

If n were 24 instead of 20 (a benign alternative for the single-item rows, since footnote e is about completers), all five asterisked rows remain below p = .01 (for example rs = 0.56 gives p = 0.0044). The decisions do not change under that alternative.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sketches the paper's analysis path: acute session ratings (meaning, spiritual significance, insight, challenge, and the MEQ30) are correlated with follow-up well-being and GRID-HAMD change. It does not assert a causal effect and adds no printed value.

For the F check, the printed p is far below any threshold that could change under the rounding of F or the df. At df (4.4, 96.3), a p of 0.001 requires F of about 4.79, so the rounding interval of the printed 34.9 (plus or minus 0.05) cannot move the result across the printed threshold.

For the correlation checks, the sensitivity is set by the rounding of each rs value and the choice of n. For chk-5 the rounding interval [0.555, 0.565) includes the critical value 0.5614, so the conclusion depends on where the true value lies within the interval. No value of rs was asserted beyond what the printed decimal permits.

The unmarked 0.44 at 6 months is the counterfactual for the non-significance claim. If its true value were 0.4438 or higher, it would be significant at p < .05 and would be expected to carry a bold marker. The bold markers are not in the text source, so this is not resolved here.

## Falsification Checks & Alternative Explanations

Alternatives for the correlation checks: an n of 24 instead of 20 was tested and all five asterisked rows still fall below p = .01. The Pearson t transformation was used as the approximation for Spearman coefficients. For Spearman coefficients with ties, the exact distribution can differ slightly, but at these magnitudes the decision does not change. The Table 2 footnote states that the asterisk marks p < .01, which was used as the reported threshold.

Alternatives for the time-effect check: a Greenhouse-Geisser or Huynh-Feldt correction changes the df but not the conclusion, since p is far below 0.001 under every df in the rounding range. The Bonferroni correction stated in the Methods applies to the paired t tests, not to the omnibus F test. The df pair reproduces for 24 participants in the two-group mixed model, as described above.

Alternatives for the Table 2 MEQ30 row: the sample size is not stated, so the row was not sealed. If it had n = 24, the printed 0.71* would still be below .01, but the row was not tested because the n is not printed.

## Limitations & Scope of Verdict

The verdict covers six sealed rows: one ANOVA time-effect test and five asterisked Spearman correlations. The verdict does not cover the Table 1 percentages, the text percentages, the unmarked and bold correlation markings, the MEQ30 row, or the paired t tests (which are not printed). It makes no judgment about treatment efficacy, safety, the interpretation of the findings, or the design.

The online supplement (Table S1, Figures S1 and S2, and the CONSORT diagram) was referenced but not included in the source package. Results from the supplement were not read.

The reference-screening step of the precheck did not complete because the citation service returned HTTP 429. Zero of 36 extracted references were screened for retraction. The Crossref update list for the target DOI was empty, and no retraction or expression of concern was flagged for the target paper. The precheck found no PubPeer or other public scrutiny entries that required recording in the prior_scrutiny field.

The disclosed funding sources include a crowdfunding campaign and private foundations. The funding statement is recorded as printed. This audit did not assess conflicts of interest beyond reading the disclosure text.

The verdict is REPRODUCED_CLEAN for the six sealed rows. It is limited to the statistics printed in the Results text and Table 2, as recomputed from the printed values.
