# Audit Report: Health Behaviors Are Moralized When Perceived to Cause Harm.

- Work ID: `psyc-pmc13507489`
- Track: `psych-behavior`
- DOI: `10.1177/01461672251372823`
- PMCID: `PMC13507489`
- Journal: Personality & social psychology bulletin

## Target Work & Canonical Source Anchors

- `pmc_pmc13507489` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13507489&retmode=xml` (SHA-256: `af096b12741727fe8ceaa526459db49ccb32109a54bb3052f70c15d3e635eabc`)

The target is a five-study report on whether health behaviors become moralized when they are perceived to cause interpersonal harm. Study 1 developed a 15-item harm scale on 498 retained participants. Study 2 regressed moralization of health in general on perceived harm (N = 700 retained). Study 3 repeated the regression for eight specific behaviors (N = 196). Studies 4 and 5 were vignette experiments with 196 and 282 retained participants. The JATS record lists a received date of 2025-05-22 and a published date of 2025-11-03, and it names OSF deposits for each study. The paper has five tables and four figures.

The audit used the cached full-text XML only. The OSF deposits were not fetched, so no raw-data recomputation was attempted, and the figures were not used. No value in this report was read off a figure image. Each number below is marked as printed in the paper, derived by the stated arithmetic from printed numbers, or both.

## Audited Claims & Verbatim Quotes

Three null or near-null results from the Study 4 and Study 5 ANOVAs were recomputed with the deterministic NHST kernel:

- Study 4, disgust main effect: "F (1, 192) = 0.48, p = .489".
- Study 5, consequence main effect: "F (1, 278) = 2.76, p = .098".
- Study 5, act-type main effect: "F (1, 278) = 1.44, p = .23".

The methods quote for the Study 4 design is "A 2 (Harm: high versus low) × 2 (Disgust: high versus low) factorial ANOVA". The methods quote for the Study 5 design is "2 (Time: pre, post) × 2 (Action: commission, omision) × 2 (Consequence: harm-causing, harm-preventing) mixed ANOVA"; the source spells "omision" as printed.

Other printed values cited in the discrepancy list were extracted with the quote tool. They include "t (554) = -18.48, p < .001, M diff = -1.77, 95% CI [-1.97, -1.59]", "F (1, 275) = 50.29, p < .001", "108 men, 83 women, 4 nonbinary", "( M = 5.44), others ( M = 4.59), and the group ( M = 5.32)", "b = 0.52 ( β = 0.41), SE = 0.11, 95% CI [0.29, 0.74]", "b = 0.08 ( β = 0.06), SE = 0.04, 95% CI [-0.01, 0.16], p = .085", "perceived harm alone accounted for about 86% of the total indirect effect", "t (83) = 5.22, p < .001, M diff = 0.37, 95% CI [0.23, 0.52]", "η² = .004", and "to obtain 80% power to detect small effects of r = .10".

## Deterministic Forensic Verification

Rows run: nine NHST rows from the precheck candidate list (five of them printed as p < .001), 17 numeric p values in Table 2 and 18 numeric p values in Table 3 recomputed from printed b and SE, three Study 1 variance proportions, three Study 4 mediation rows, the Study 4 and Study 5 partial eta-squared values, and the printed group counts. Rows sealed: three, all REPRODUCED_CLEAN.

Sealed checks (printed values, then derived values):

- chk-1, F(1, 192) = 0.48, p = .489 (printed). The derived p at the exact F is 0.4893. Across the printed rounding interval of F (0.475 to 0.485), the derived p runs from 0.4870 to 0.4915, which overlaps the printed p bound of 0.4885 to 0.4895. Reproduces.
- chk-2, F(1, 278) = 2.76, p = .098 (printed). The derived p at the exact F is 0.0978. Across the F rounding interval (2.755 to 2.765), the derived p runs from 0.0975 to 0.0981, which lies inside the printed bound. Reproduces.
- chk-3, F(1, 278) = 1.44, p = .23 (printed). The derived p at the exact F is 0.2312. Across the F rounding interval (1.435 to 1.445), the derived p runs from 0.2304 to 0.2320, inside the printed two-decimal bound of 0.225 to 0.235. Reproduces.

Rows run and not sealed:

- Study 4 interaction, F(1, 192) = 1.15, p = .284. The derived p at the exact F is 0.2849. Across the printed F rounding interval (1.145 to 1.155), the derived p runs from 0.2839 to 0.2859, which overlaps the printed bound of 0.2835 to 0.2845. The row is consistent once the rounding of F is included, so it was not sealed as a separate check.
- Five rows printed as p < .001: t(83) = 5.22, F(1, 192) = 98.01, F(1, 278) = 28.23, F(1, 275) = 50.29, and t(554) = -18.48. The derived p values (for example 1.3e-06 for t(83) and about 1e-11 for F(1, 275)) are all below .001. A printed inequality tests only one side, so these were not sealed. The t(554) row is discussed below because its df is inconsistent with the stated sample.
- Table 2 (Study 2, 19 predictors, df 680). All 17 numeric p values reproduce within the bounds implied by the printed b and SE. Age (printed 0.00 and 0.00) and the interpersonal row (printed < .001) were not tested. These rows print no t value and no CI, so under the brief they are not substantive and were not sealed.
- Table 3 (Study 3, three predictors per regression, df 192). All 18 numeric p values reproduce within the same kind of bounds. Not sealed for the same reason.
- Table 1 (Study 1). Eigenvalue divided by 21 items gives 0.172, 0.190, and 0.161, which print as .17, .19, and .16. Reproduces. Not sealed.
- Study 4 mediation. The printed indirect effects add to the printed total: 0.44 + 0.08 = 0.52 in b and 0.35 + 0.06 = 0.41 in beta. Reproduces. Not sealed, since the CIs are bootstrapped.
- Group counts. Study 1 (240 + 237 + 21 = 498), Study 2 (339 + 338 + 23 = 700), Study 3 (95 + 98 + 3 = 196), and Study 5 (151 + 123 + 8 = 282) sum to the printed N. Study 4 does not (108 + 83 + 4 = 195; see the discrepancy list).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row the mechanism is the same. The printed F and its degrees of freedom determine a p value through the F distribution, and the printed p is reproduced when that p falls inside the printed p bound. The diagram shows this path. Because F is itself printed to two decimals, the sensitivity range was computed by sweeping F across its rounding interval and recording the resulting p range. For all three sealed rows that range overlaps the printed p bound, so the result does not depend on the unrounded F.

For the Study 4 interaction the counterfactual is explicit. A printed partial eta-squared of .004 at df (1, 192) corresponds to F = .004 x 192 / (1 - .004), about 0.77. The printed F is 1.15, and the partial eta-squared derived from it is 0.0060. The printed value of .004 therefore does not follow from the printed F under the partial definition that the paper's other two eta-squared values match (.34 for harm and .002 for disgust).

Sensitivity thresholds follow the kernel tolerance for p values printed to three decimals: half a unit is 0.0005, so a row would flag only when derived and printed values differ by more than 0.001. The Study 4 interaction p differs from the derived value by 0.0009, inside that tolerance. The Study 4 interaction eta-squared differs by 0.00195, which is above that tolerance but below the 0.2-point line in the brief's non-finding rule, so it is recorded and not counted.

## Falsification Checks & Alternative Explanations

Each sealed check assumes that the printed F was computed from the stated design with the stated error df. The discrepancies below were checked against the paper's own text. None is counted as a finding under the brief's non-finding rules, and each has a possible benign explanation.

1. Study 5 manipulation check, t(554) = -18.48. The printed df of 554 exceeds N - 2 = 280 for a two-group comparison of 282 retained participants. At df 280 the p value is still far below .001. The printed CI lower limit of -1.97 lies about 0.001 beyond the value that the printed t and mean difference allow (maximum 1.9641 at df 280, 1.9637 at df 554). The df is treated as a single-cell typo contradicted by the stated sample size.
2. Study 5 Consequence x Time, F(1, 275) = 50.29. The time main effect in the same mixed ANOVA has df2 = 278, which equals N - 4 for four between-subject cells. The 275 value is consistent with either a typo or an undisclosed exclusion of three participants. The p value is below .001 either way.
3. Study 4 group counts. The printed gender counts sum to 195 while 196 participants are reported as retained. One participant is unaccounted for in the text. No percentages or table cells are printed that would resolve it.
4. Study 4 interaction eta-squared, printed .004. The derived partial eta-squared is 0.0060 (see the sensitivity section). The derived value lies about 0.14 points beyond the printed rounding interval and 0.195 points from the printed value, below the 0.2-point line. The paper may have used a different eta-squared definition for this row.
5. Study 4 interaction p, printed .284. Derived 0.2849 at the exact F; the printed F rounding interval reproduces it (see Deterministic Forensic Verification). Listed for completeness.
6. Study 1 subscale means, printed 5.44 (personal), 4.59 (interpersonal), and 5.32 (collective). These equal the means over all seven items per subscale in Table 1 (5.437, 4.591, and 5.320). The text describes the final scales as three 5-item subscales, and the means over the five retained items are 5.63, 4.26, and 5.35. The printed means match a denominator the paper does not describe for the final scales, so the mismatch disappears under the seven-item pool. Not counted; a reader should check whether the means were computed before item removal.
7. Study 2 power statement. The paper says N = 720 gives 80% power to detect r = .10 at alpha .05, two-tailed. The Fisher-z power for a bivariate correlation at n = 720 is about 0.77, and about 783 participants are needed for 80%. The reported analysis is a 19-predictor regression, so the paper's power basis may differ. Not counted; noted as uncertain.
8. Study 4 disgust indirect effect, printed b = 0.08, SE = 0.04, p = .085. The derived p from the printed b and SE is about .046 at face value. Across the rounding intervals of b and SE the derived p runs from about .015 to .096, so .085 is inside the bound. The paper uses bootstrapped CIs, which this audit cannot reproduce. Not counted.
9. Study 4 share of the indirect effect, printed "about 86%". The printed values give 0.44 / 0.52 = 84.6% in b and 0.35 / 0.41 = 85.4% in beta. Across the rounding intervals the share runs from 82.9% to 86.4%, so 86% sits at the top of that range. Not counted.
10. Study 5 paired-t CI, printed [0.23, 0.52]. Derived from t = 5.22 and a mean difference of 0.37 at df 83, the interval is about [0.229, 0.511]. The printed upper limit is reachable only near the top of the rounding range (derived bound 0.504 to 0.518; rounding to 0.52 needs at least 0.515). Not counted; CI containment is not substantive.
11. Table 2 coefficients whose face-value p differs from the printed p (Income: .134 against .246; Neuroticism: .318 against .250; Extraversion: .046 against .059). All three fall inside the bounds implied by the rounded b and SE, which are coarse (SE printed to two decimals).

Alternative explanations: the Table 2 and Table 3 df assume listwise deletion and one intercept; a different df or a robust SE would shift the p values, though the printed values already sit inside the rounding bounds. Sphericity corrections in the mixed ANOVA would change the within-subject df; the printed df of 278 agree with no correction.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN rests on three sealed NHST recomputations. Each uses only the printed F statistic, its degrees of freedom, and its printed p value. The audit did not examine raw data, the OSF deposits, preregistrations, analysis code, or the four figures, and it read no value off a figure. The verdict does not address the causal interpretation, the mediation model, the bootstrapped confidence intervals, the choice of covariates, or whether the samples support the generalizations drawn.

The items in the falsification section are arithmetic and reporting points that the brief's non-finding rules exclude from the verdict. They are recorded so that a reader can check them against the paper directly; none is asserted as an error in the published work. Of the eleven items, the Study 5 df, the Study 4 group count, and the Study 1 denominator are the ones a reader is most likely to want to confirm against the source.
