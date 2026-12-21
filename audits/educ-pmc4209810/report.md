# Sex, reading enjoyment and lower-track grades: forensic audit of educ-pmc4209810

## Target Work & Canonical Source Anchors

The audited paper is Mol and Jolles (2014), "Reading enjoyment amongst non-leisure readers can affect achievement in secondary school," Frontiers in Psychology, DOI 10.3389/fpsyg.2014.01214, PubMed Central PMC4209810. The canonical source is the PMC JATS full text recorded in source_snapshot.json. Every verbatim quote in proof.json was produced with the desk.py quote command against that file, so each source_locator is Gate-A verified.

The study surveys 1,071 Dutch seventh graders. Students are split into a lower pre-vocational track (n = 375) and a higher pre-academic track (n = 696). Within the non-leisure readers, a GLM univariate ANCOVA on standardized school grades is run separately for each track. Figure 1 is a plotted image. Its values were not read from the image, and no figure-derived number appears in this report. Derived numbers below were computed in Python from printed counts, percentages and F or chi-square statistics, and each is labelled as derived.

![Mechanism of the sex main effect discrepancy](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The central claim checked is the lower-track ANCOVA result for the sex main effect. The paper reports F(1,283) = 3.97 with p = 0.053 and states that the sex main effect, along with the reading-enjoyment and imagery main effects, was not significant. This is check chk-1 in proof.json, and its verbatim source_locator is the sentence that contains those three terms.

The other printed claims checked are the overall lower-track model, F(6,283) = 10.74 with p below 0.001; the sex-by-enjoyment interaction, F(1,283) = 6.41 with p = 0.012, which the text reports as significant and which is the basis of the claim that girls who enjoy reading score higher; and the higher-track ANCOVA terms, F(6,393) = 6.44, F(1,393) = 13.40, F(1,393) = 4.92 and F(1,393) = 8.75. Each of these has its own check and locator. The Table 1 and Table 2 and 3 chi-square statistics that support the prevalence and sex-distribution claims are also checked. The methods statement that the ANCOVA tested the main effects and the two sex interactions is quoted in each F-check's methods field.

## Deterministic Forensic Verification

Rows run: 29 printed statistics. These are 13 F-tests from the two ANCOVA results sections and 16 chi-square tests from Table 1, the in-text prevalence and sex comparisons, and the Table 3 imagery-by-enjoyment comparisons. Rows sealed: 13 checks, comprising 11 nhst checks (one DECISION_P_MISMATCH and ten REPRODUCED_CLEAN) and 2 contingency checks (both REPRODUCED_CLEAN, using the printed totals of Table 3 for the lower and higher tracks). The other 16 rows are not sealed. Two are F-rows (1.41 and 3.48) described in the discrepancy list below. Fourteen are chi-square rows whose cell counts are sums of printed Table 1 or Table 2 entries or of printed percentages, so no printed cell count exists to bind to the source.

Finding chk-1. The F-value of 3.97 with 1 and 283 degrees of freedom gives a two-sided p of 0.0473 (derived; the range across the rounding interval of F, 3.965 to 3.975, is 0.0471 to 0.0474). The printed p is 0.053. At alpha 0.05 the printed and recomputed decisions differ: the printed value is not significant and the recomputed value is significant. Solving the F-distribution at 283 degrees of freedom, the printed p would correspond to an F of about 3.78 (derived), a difference of roughly 0.19 from the printed statistic that rounding does not explain.

Clean F-checks. Ten F-rows reproduce within printed rounding: F(6,283) = 10.74, F(1,283) = 0.53, F(1,283) = 42.60, F(1,283) = 6.41, F(6,393) = 6.44, F(1,393) = 13.40, F(1,393) = 4.92, F(1,393) = 8.75, F(1,393) = 0.07, and F(1,393) = 0.01. Each recomputed p falls inside the printed precision for its p-value, using the F value at two-decimal precision.

Clean chi-square checks. All sixteen chi-square rows reproduce using the uncorrected Pearson statistic from the counts. Two of them (the Table 3 totals for the lower and higher tracks) are sealed. The other fourteen are not sealed, because their counts are derived rather than printed. The paper does not name the test. The uncorrected form was selected because it reproduces the printed p in every row; the Yates-corrected and Fisher variants were not used. The printed counts were recovered from the text and from the printed percentages and group sizes. Table 1 percentages reproduce from those counts: for example 127 of 375 is 33.9 percent, 148 of 696 is 21.3 percent, 45 of 375 is 12.0 percent, 46 of 696 is 6.6 percent, 188 of 375 is 50.1 percent and 360 of 696 is 51.7 percent (all derived). Table 2 and Table 3 row and column totals reproduce as well: the non-leisure subgroups sum to 302 (lower) and 470 (higher), which equal 375 minus 73 and 696 minus 226.

Rows near a threshold. The chi-square of 9.11 for mental imagery by track gives a derived p of 0.0025 against a printed 0.003; the difference of 0.00046 is inside the half-unit at three decimals but close to it. The F-test of 8.75 gives a derived p of 0.00328 against a printed 0.003, a difference of 0.00028, inside the half-unit. The F-test of 0.01 with printed p of 0.938 gives a derived p of 0.920 at the stated F, but the F value is printed to two decimals; across its rounding interval (0.005 to 0.015) the derived p runs from 0.903 to 0.944, which contains the printed value. The precheck tool flagged the 6.41 and 8.75 rows as drift, but both reproduce at printed precision and are sealed as clean.

Discrepancies seen but not counted. (1) F(1,283) = 1.41 with printed p = 0.235: the derived p across the F rounding interval is 0.2352 to 0.2369, so the printed value sits 0.0002 below the lower bound. It does not change the decision and is not sealed. (2) F(1,393) = 3.48 with printed p = 0.059: the derived p across the rounding interval is 0.0627 to 0.0630. The printed value misses by about 0.004, but both values are non-significant, so the decision does not change and the row is not sealed. (3) The text gives 944 teachers' grade records (88.1 percent), but the four grade-available subgroup counts (136, 224, 330 and 256) sum to 946, and the t-test degrees of freedom of 944 imply 946 observations. This is a single printed total that the other numbers contradict, and it is not counted. (4) The lower and higher mean grades (-0.15 and 0.09, SDs 0.96 and 1.01) are reported with t(944) = -3.76. If the grade-available n's are taken as 360 and 586 (derived from the subgroup counts), the rounding span of the printed means gives t of about -3.47 to -3.77, which contains -3.76. The grade-available n per track is not printed, so this is not sealed as a kernel check.

Weighted-mean and conservation checks were not run because the paper reports no raw weighted or subgroup means that could be conserved against a total.

## Counterfactual Mechanism & Sensitivity Analysis

The counterfactual of interest is the printed p for the sex main effect. If that p were the value the printed F and degrees of freedom imply, about 0.047 (derived), the sex main effect in the lower track would be significant at alpha 0.05, and the Results sentence that lists it among the non-significant main effects would not match its own statistic. The reported decision for that term changes; the printed value of the statistic does not.

The reproduced claims do not depend on that term. The sex-by-enjoyment interaction (F(1,283) = 6.41, p = 0.012), which the paper uses for its lower-track statement about girls, reproduces within rounding. The higher-track reading-enjoyment main effect (F(1,393) = 4.92, p = 0.027) and the higher-track sex main effect (F(1,393) = 13.40) also reproduce. The counterfactual summary for the headline is therefore that the one decision in question affects a secondary main effect, not the interaction-based claims.

The mechanism diagram shows the chain: printed F and degrees of freedom produce a recomputed p, the printed p is compared with it, and the significance decision at 0.05 is taken from the printed value. Only the sex main-effect row breaks at the final comparison.

## Falsification Checks & Alternative Explanations

Other error degrees of freedom. The Results sentence and the model describe a six-term ANCOVA with an intercept, so the error degrees of freedom of 283 follow from the stated 290 students with grades (290 minus 7). Scanning error degrees of freedom from 150 to 283, no value gives a p for F = 3.97 within 0.0006 of 0.053 (derived). The overall-model F(6,283) and the other F-rows with 283 error degrees of freedom are consistent with the same denominator.

Multiplicity correction. The paper states no correction. A Bonferroni adjustment across the six model terms would give a p of about 0.28, not 0.053 (derived). No correction the paper does not rule out reproduces the printed value.

Tailedness. An F-test with one numerator degree of freedom is two-sided by construction, so no one-sided alternative applies.

Sum-of-squares type. For a given F and degrees of freedom, the p-value does not depend on whether Type I or Type III sums of squares produced the F. The mismatch therefore does not come from the sum-of-squares choice.

Transcription. The printed p could be a transcription of another value. The audit cannot determine which value was intended and reports only the mismatch between the printed F, its degrees of freedom and the printed p.

Taken together, no benign alternative the paper leaves open reproduces the printed p of 0.053, so chk-1 remains a recorded mismatch.

## Limitations & Scope of Verdict

The verdict rests on deterministic recomputation from printed statistics, counts and percentages. No raw data were available, no figure was read from an image, and the choice of covariates and model specification was taken as stated by the paper. The overall verdict is FINDING_CONFIRMED on one check, which the routine treats as provisional. Its headline impact is recorded as does_not_affect_headline because the abstract's claims concern reading enjoyment and the sex-by-enjoyment interaction, which reproduce. The verdict does not assess causal interpretation, survey design, or whether the authors' conclusions follow from the data. The chi-square tests are assumed to be uncorrected Pearson tests, which matches every printed p in the sealed rows but is not stated by the paper. Derived counts were recovered from printed percentages and group sizes, and where a count was derived the derivation is shown above.
