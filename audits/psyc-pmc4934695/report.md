# Audit Report: How Large Is the Role of Emotion in Judgments of Moral Dilemmas?

- Work ID: `psyc-pmc4934695`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0154780`
- PMCID: `PMC4934695`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC4934695, cached under the repository's `.desk` directory and anchored in `source_snapshot.json` as `pmc_pmc4934695` (SHA-256 `f7f150ab8c17510e573e7f94c2586d88732dfba52d071a1515f3eea7693e16ab`). The paper reports three experiments on self-reported emotion (a PANAS-X subset) in response to moral dilemmas. Experiment 1 used 44 dilemmas from the standard battery with 261 retained participants. Experiment 2 was a norming study: 215 participants rated harm and graphicness for 44 standard-battery and 16 revised-battery vignettes, and its analyses are item-level one-way ANOVAs. Experiment 3 used 16 revised-battery dilemmas with 616 retained participants.

The audit covers only the inferential statistics printed in the text and Tables 2 and 3. No raw participant data are available in the cached source. The supplementary S1 File (instructions and scales) was not parsed. Figure values were not read from any image, and every number below is either printed in the paper or derived by the audit from printed values, as labelled.

## Audited Claims & Verbatim Quotes

The main quoted statements are the Experiment 2 harm and interaction tests, which both state the number of vignettes analysed. The text reads that the ratings were averaged "for each of the 44 vignettes in the standard battery" and "for the 16 vignettes in the revised battery". The harm test reads "F (1,43) = 25.80, p < .001", and the combined battery interaction reads "( F (1,59) = 10.19, p = .002, η 2 = .154)". These quotations are stored as verified `source_locator` entries in `proof.json`, extracted with `desk.py quote`.

The Experiment 3 quotations used as clean controls are "t (614) = 5.294, p < .001", "leaving 616 participants in the final analysis", "F (1, 873) = 10.61, p = .001", and "leaving 261 participants in the final analyses" from Experiment 1. Table 2 supplies the Experiment 1 Hostility interaction (F(1,259) = 32.6), and Table 3 supplies the Experiment 3 Hostility interaction (F(1,614) = 7.01, p = .008).

## Deterministic Forensic Verification

Six `nhst` tests were recomputed. Four are counted checks and returned REPRODUCED_CLEAN. Two Experiment 2 item-level tests were reviewed as candidate DF_SAMPLE_SIZE_MISMATCH findings and are reported below as uncounted discrepancies, for the reasons given in the falsification section.

The first uncounted test is the harm test, F(1,43) = 25.80, p < .001. The text states 44 vignettes in the standard battery. A two-group one-way ANOVA on 44 item means has residual df = 44 - 2 = 42. The printed df2 is 43. The recomputed p-value is 7.80e-06 at df2 = 43 and 8.22e-06 at df2 = 42. Both are below .001, so the stated decision is unaffected.

The second uncounted test is the combined battery interaction, F(1,59) = 10.19, p = .002. The stated vignette total is 44 + 16 = 60 (derived sum). A 2 x 2 between-item design has residual df = 60 - 4 = 56. The printed df2 is 59. The recomputed p-value is 0.00226 at df2 = 59 and 0.00232 at df2 = 56. Both round to .002, so the printed p-value is reproduced under either df.

The four clean checks are the Experiment 3 t-test t(614) = 5.294 (recomputed two-tailed p = 1.67e-07 against the printed bound .001), the Experiment 1 and 3 Hostility interactions F(1,259) = 32.6 (p = 3.09e-08 against the printed bound .001) and F(1,614) = 7.01 (p = 0.00831, which rounds to the printed .008), and the Experiment 3 comparison F(1,873) = 10.61 (p = 0.00117, which rounds to the printed .001). For the last check, the stated total of 877 is derived as 261 + 616. Each clean check's printed df matches N - 2 or N - 4 for the stated retained sample.

A pattern across the uncounted item-level tests is that the printed df2 equals the stated item count minus one in all three item-level analyses (43 = 44 - 1, 15 = 16 - 1, 59 = 60 - 1). The participant-level tests in Experiments 1 and 3 instead follow N - 2. This is a deterministic arithmetic observation, not a claim about how the analysis was run.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual for the uncounted item-level tests is the expected residual df. For the harm test, df2 = 42 is expected and 43 is printed. The p-value does not change across this range. For the revised-battery test F(1,15) = 3.98, p = .066, which is printed but was not run as a kernel check, the printed p matches df2 = 14 and not df2 = 15. At df2 = 14, the recomputed p-value is 0.06589 with F bounds 3.975 to 3.985 giving p between 0.06574 and 0.06604, which rounds to .066. At df2 = 15 the same F bounds give p between 0.06439 and 0.06469, which rounds to .064 or .065 and never .066. This revised-battery test is therefore the one place where the printed p-value is consistent only with the expected df.

For the Experiment 1 t-test, t(259) = -2.67 with p = .009 is printed. Across the printed rounding bounds of the statistic (2.665 to 2.675), the two-tailed p-value lies between 0.00795 and 0.00818, which rounds to .008. The printed .009 lies outside this interval. The kernel's drift threshold is 0.005, so this 0.0006 to 0.0014 gap is recorded as a discrepancy but not counted.

Derived effect-size checks were also computed. The Experiment 1 Hostility interaction share of the main effect is 28.6 percent on the F scale (32.6 / 114) and 28.4 percent on the eta-squared scale (0.031 / 0.109). The printed phrase "approximately 29%" matches. The printed ratio "approximately 3:1" corresponds to 3.50 on the F scale and 3.52 on the eta-squared scale, which is not counted. For Experiment 3, the Hostility interaction is 2.65 percent of the main effect on the eta-squared scale. Using the printed eta-squared rounding bounds (0.0025 to 0.0035 and 0.1125 to 0.1135) gives a range of 2.20 to 3.11 percent, so the printed "less than 3%" holds at the point estimate but not across the full bound. The corresponding ratio is 37.7, with bounds 32.1 to 45.4, which contains the printed "approximately 35:1".

Read-only confidence-interval checks were also recomputed. For Experiment 1, the printed 95 percent CI of the difference [.165 to 1.121] implies a standard error of 0.2427 and an implied t of 2.68 at the printed mean difference 0.65, with bounds 2.64 to 2.72 under the rounding of the two means. This is consistent with t = 2.67. For Experiment 3, the printed CI [.485 to 1.057] implies t = 5.29 (bounds 5.22 to 5.36), consistent with the printed 5.294.

## Falsification Checks & Alternative Explanations

The df discrepancy has benign explanations that the text does not exclude, so it is not counted as a finding. The printed df2 equals the item count minus one in all three item-level tests, and for the revised-battery test the printed p-value (.066) reproduces only at the expected df of 14, not at the printed 15. That pattern is consistent with p-values computed at the correct df and a df label written as N - 1, which is a transcription-level reporting issue. Other possibilities are a specification that is not a standard two-group ANOVA on item means, or an undescribed vignette. The analysis scripts and the item-level data are not in the cached source, so the audit cannot decide between these. No model adjustment or covariate is described, and the only exclusions reported are participant-level exclusions (215 retained). No reported significance decision changes under either df.

The Table 4 correlation markers were also compared with the footnote. The footnote assigns "**" to p < .001. At n = 616 (the Experiment 3 analysis sample), the printed gender correlation with moral judgment, r = -.180, gives a two-tailed p of about 7e-06, but the table marks it with a single asterisk. This marker discrepancy is recorded and not counted. The Hostility correlation -.108 is marked "*" and gives p = 0.0073 at n = 616, consistent with the footnote.

Several other printed values were checked and were consistent within rounding. The Experiment 1 correlation r = -.178 gives p = 0.0039 at n = 261, matching the printed .004. The Experiment 1 Cohen's d of .33 is consistent with the means and SDs (0.332 with bounds 0.327 to 0.337). The Experiment 3 d of .42 has a point value of 0.426, which rounds to .43, so the printed value is consistent only within the rounding bounds (0.420 to 0.432). The Experiment 2 item-level correlation r(42) = -.391 gives p = 0.0087, consistent with the printed .009. The text also prints one Hostility-harm confidence interval in reverse order ("[.38 to .16]") for r = .272; this is a formatting issue and is not counted.

The mediation analysis (indirect effect -.0295, bootstrap CI -.0846 to -.0017) was not recomputed, because bootstrap resampling requires the participant-level data, which are not available. The audit does not evaluate the mediation claim.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and rests on the four counted checks: the Experiment 3 t-test, the Experiment 1 and Experiment 3 Hostility interactions, and the pooled Experiment 1 versus 3 interaction. The Experiment 2 item-level df labels, the Experiment 1 t-test p-value drift and the Table 4 marker are recorded as discrepancies that were not counted. The audit does not assess the construct validity of the PANAS-X subscales, the adequacy of the revised-battery matching, the bootstrap mediation, or the correlational analyses that depend on participant-level data. Those analyses require data that are not in the cached source.