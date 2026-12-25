# Audit Report: Distinct sub-second dopamine signaling in dorsolateral striatum measured by a genetically-encoded fluorescent sensor.

- Work ID: `ml-pmc10517008`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-023-41581-3`
- PMCID: `PMC10517008`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc10517008` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10517008&retmode=xml` (SHA-256: `804733c00f08046adfd4972b7144e9715cde9cab50b91275f11fcd5875deba37`)

The paper reports dLight fluorescence and fast-scan voltammetry (FSCV) measurements in mouse brain slices and in vivo fiber photometry. It has no data tables: its tables count is zero, and its six figures were not used for any value in this report. The statistics appear in the Results text, the figure legends and the Methods. Every value below is printed in the JATS XML, and every recomputed p value is derived by this audit from the printed t or F statistic and its printed degrees of freedom. The paper's statistics are unadjusted except where a legend names a correction (Bonferroni or Sidak), and those values were not tested.

Precheck recorded 6 figures, 3 supplements and 1 GitHub repository, and it raised no prior-scrutiny notice or retracted reference.

## Audited Claims & Verbatim Quotes

Quotes were taken with `desk quote`. The sealed checks use the following locators.

- Fig. 1c text: "one sample t-test at 100 µA, photometry t = 5.128, p = 0.0022, FSCV t = 2.512, p = 0.0458, df = 6". Legend: "one sample two-tailed t-test, n = 7".
- Fig. 5f–i text: "one-way ANOVA, F(2,27) = 14.93, p < 0.0001". Methods: "one-way ANOVA was used".
- Fig. 1e, f legend: "mixed two-way ANOVA, stim intensity effect p = 0.0003, F (2.043, 11.58) = 17.70, genotype effect p = 0.028, F (1, 7) = 7.630" and "mixed two-way ANOVA, stim intensity effect p < 0.0001, F (2.117, 23.28) = 23.42, genotype effect p = 0.0379, F (1, 14) = 5.257". Methods: "a mixed effects model was used (genotype and stimulation intensity factors)".
- Fig. 1h text: "t = 2.032; p = 0.076, df = 8". Legend: "n = 5, unpaired two-tailed t-test, p = 0.0766".
- Fig. 1i–j text: "* p < 0.05, t = 2.611, df = 12". Legend: "n = 7, two-tailed paired t-test p = 0.0472".

The sealed-check tally: 13 rows were run and 9 were sealed. Seven of the sealed rows reproduce and two (quinpirole and calcium) are findings. Four rows were run and not sealed; they are listed under the falsification section.

## Deterministic Forensic Verification

Each sealed row was run with the `nhst` kernel. Recomputed p values were rounded to the printed decimals. Rounding bounds were derived from the printed statistic plus or minus half a unit of its last printed decimal.

Value sources: every t, F, df and p value is printed in the JATS text or legends. Every recomputed p value, rounding bound and counterfactual t value is derived by this audit. No value was read off a figure image.

- Fig. 1c photometry, t(6) = 5.128: recomputed p = 0.002161. Bounds for t in [5.1275, 5.1285] give p in [0.002160, 0.002162]. Printed 0.0022 is reproduced. Pass.
- Fig. 1c FSCV, t(6) = 2.512: recomputed p = 0.045779. Bounds for t in [2.5115, 2.5125] give p in [0.045748, 0.045810]. The printed p 0.0458 holds for t below 2.51247, and the printed t lies inside that range. Pass.
- Fig. 5f–i decay constant, F(2,27) = 14.93: recomputed p = 4.30e-5, bounds [4.29e-5, 4.31e-5]. Printed p < 0.0001 is reproduced. Pass.
- Fig. 1e FSCV genotype, F(1,7) = 7.630: recomputed p = 0.028005, bounds [0.028002, 0.028009]. Printed p = 0.028 is reproduced at three decimals. Pass. The error df of 7 matches N - 2 for the printed group sizes (n = 5 and n = 4).
- Fig. 1f dLight genotype, F(1,14) = 5.257: recomputed p = 0.037862, bounds [0.037855, 0.037870]. Printed p = 0.0379 is reproduced. Pass.
- Fig. 1e FSCV stimulus intensity, F(2.043, 11.58) = 17.70: recomputed p = 0.000287. Printed p = 0.0003 is reproduced at four decimals. Pass. The non-integer df are printed in the legend and were used as printed.
- Fig. 1f dLight stimulus intensity, F(2.117, 23.28) = 23.42: recomputed p = 2.0e-6. Printed p < 0.0001 is reproduced. Pass.
- Fig. 1h quinpirole, t(8) = 2.032: recomputed p = 0.076619 (two-tailed). The legend's 0.0766 is reproduced. The text's 0.076 is not. Printed 0.076 means p in [0.0755, 0.0765), and the printed t gives p between 0.07656 and 0.07668, so the text value is outside its rounding range. Half-up rounding of 0.07662 gives 0.077, and the text value matches truncation rather than rounding. FINDING_CONFIRMED, tier 3, MINOR_NHST_DRIFT. The check was rerun with p_decimals = 3 as the printed text requires.
- Fig. 1i–j calcium, t = 2.611: the text prints df = 12, so recomputed p = 0.022760 (two-tailed; bounds [0.022739, 0.022781]). The legend prints a paired t-test with n = 7, which implies df = 6, and that gives p = 0.040067 (bounds [0.040040, 0.040094]). The printed p = 0.0472 is reproduced at neither df. The printed p = 0.0472 requires t = 2.211 at df 12 or t = 2.489 at df 6. FINDING_CONFIRMED, tier 2, MINOR_NHST_DRIFT. Both printed p values are below 0.05, so the significance decision is unchanged.

Rows run: 13. Rows sealed: 9. Seven reproduce; two are findings.

Rows run and not sealed:

- In vivo cocaine, frequency t = 4.887, df = 16, p < 0.001 (legend: unpaired, n = 6 mice, p = 0.0002). The recomputed p = 0.000164 is consistent with both printed values. The df of 16 does not match an unpaired comparison of two groups of 6 mice, which would give 10. The unit of analysis and the grouping are not stated, so the df is not tested.
- In vivo cocaine, amplitude t = 13.81, df = 16, p < 0.001 (legend p < 0.0001). The recomputed p is about 2.6e-10. Same df issue as the frequency row, so not sealed.
- In vivo decay constant, t = 4.730, df = 79 (text p < 0.001, legend p < 0.0001, n = 52 transients). The recomputed p = 9.7e-6 is consistent with both. A df of 79 implies 81 observations across two unpaired groups, but the group sizes are not stated.
- Fig. 5n two-way repeated-measures ANOVA, F(2,17) = 4.682. The recomputed p = 0.024000 equals the printed region x training interaction p = 0.0240, but the text does not say which effect the F belongs to, so it is not sealed.

Rows not testable and not sealed:

- Quinpirole, calcium or in vivo p values printed without a statistic: the Pavlovian paired t-tests (p < 0.0001, n = 20 mice), the in vivo cocaine p values (0.0002 and < 0.0001), the Fig. 5 two-way ANOVA p values (0.0202, 0.0268, 0.0075, p < 0.0001) and the cue and reward p values have no printed statistic to recompute.
- Adjusted p values: Bonferroni (*p = 0.01, ***p = 0.0005) and Sidak (NAc p < 0.0001, DMS p = 0.0197). The nhst kernel tests unadjusted p values only.

Sibling checks: no weighted mean, conservation or count-sum row was present, so the sibling-variable rule did not apply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the quinpirole row, the text p of 0.076 needs a t between 2.0330 and 2.0415 at df 8 (derived: t = 2.0330 gives p = 0.07650 and t = 2.0415 gives p = 0.07550). The printed t of 2.032 can be at most 2.0325 after rounding, which is 0.0005 below the lower end of that range. The printed t and the printed text p therefore disagree at the printed precision.

For the calcium row, the printed p of 0.0472 requires t = 2.211 at df 12 or t = 2.489 at df 6. The printed t of 2.611 would give one-tailed p of 0.0114 at df 12 and 0.0200 at df 6. The discrepancy is in the statistic-to-p mapping, not in the significance decision, since the two-tailed value is below 0.05 in every case.

Both findings are mismatches between printed values, and each is shown above with its derived counterpart. Neither changes the direction of any reported result. The mixed-model results and the stimulus-intensity effects in Fig. 1e and 1f, which carry the comparison between dLight and FSCV, reproduce in full.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives the paper does not rule out. The Fig. 1c, Fig. 5 and Fig. 1e–f checks reproduce under the printed df and the stated one- or two-way design, so no alternative was needed to clear them.

For the calcium finding, the alternatives were df 6 (the legend's paired n = 7) and df 12 (the text's printed df), and one-tailed versions of each. None reproduces p = 0.0472. Reaching 0.0472 from t = 2.611 needs df of about 5.05 (derived; 5.04 to 5.05 across the t rounding bounds). A Welch test on two groups of 7 cannot have df below 6, so no unequal-variance version of the stated groups reaches the legend value.

For the quinpirole finding, the alternatives were df 8 (the printed df, which equals two unpaired groups of 5) and the one-tailed value (0.0383). Neither reproduces 0.076. Only the legend p of 0.0766 agrees with the printed t.

The paper does not state which df or test produced the text t, or whether the text and the legend refer to the same analysis. The two printed values are reported as they stand, and no claim is made about how the discrepancy arose.

The in vivo df values (16 and 79) and the Fig. 5n attribution are the main unsealed items. Each depends on a design detail the paper does not state, so they are reported here and not sealed.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics that can be recomputed from the JATS text. Supplementary Fig. 1–4 and Supplementary Table S1 were not available for analysis, and the raw data are in a GitHub repository that was not read. Figure images were not used.

The verdict does not evaluate the scientific design, the sensor's sensitivity, or whether dLight and FSCV measure the same quantity. It does not judge the correctness of the cocaine or quinpirole interpretations. The two findings are limited to the printed t, df and p values and the rounding rules applied. They do not depend on any figure.

Two-tailed p values were used throughout, matching the legends where tails are stated. The F-test p values are upper-tail values from the F distribution with the printed df.
