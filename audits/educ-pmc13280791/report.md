# Audit Report: Latent profiles of AI literacy among K-12 students: predictors and links to self-regulated learning

- Work ID: `educ-pmc13280791`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2026.1834851`
- PMCID: `PMC13280791`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC13280791, retrieved through the NCBI efetch endpoint (SHA-256 `d15eb5fddfce9dbc1b0f17e81cc7773954bb4e3e796674ec9d3115ddb022eec1`, recorded in `source_snapshot.json`). The PDF was not retrieved, and no supplement is attached to the cached record.

The article reports a cross-sectional survey of 11,020 Chinese K-12 students (March to June 2025) and a latent profile analysis with four AI-literacy profiles. The profiles are sized 1,174 (Profile 1), 7,540 (Profile 2), 1,584 (Profile 3) and 722 (Profile 4), which sum to the printed final sample of 11,020. The paper then fits a multinomial R3STEP model of profile membership on gender, only-child status, school stage, family SES, AI-use frequency, parental mediation and school AI support, and compares self-regulated learning (SRL) across profiles with BCH estimates.

The article carries a correction note stating that the changes do not affect the scientific content. This audit used the cached XML as published in the record and did not compare it with the earlier version.

## Audited Claims & Verbatim Quotes

The claims that carry printed numbers are the profile sizes and shares in the Results, the Profile 4 share given again in the Discussion, the odds ratios and stars in Table 4, the correlations in Table 1, the F statistics in Table 3, and the BCH comparisons in Table 5. Each sealed check quotes its source sentence or table row from the cached XML, and the bundle's `proof.json` holds those quotes verbatim.

The Results give "Profile 1: Foundational-Limited ( n = 1,174; 10.65%)", "Profile 2: Moderate-Stable ( n = 7,540; 68.42%)", "Profile 3: Advanced-Developing ( n =1,584; 14.37%)" and "Profile 4: High-Excellence ( n =722; 6.5%)". The Discussion states that "only a small proportion (6.3%) belongs to the High-Excellence Profile", and the Methods state that "The final sample comprised 11,020 valid responses". Table 4 prints the Gender row as "-0.992 * 0.137 0.371" under the High-excellence column, and its footnote reads "*** p < 0.001; ** p < 0.01; * p < 0.05". The Results text reads "Female students had significantly lower odds of belonging to the High-Excellence Profile (OR=0.371, p < 0.001)."

The Results also give a second value for the smallest class: the cluster-size sentence in the RQ1 paragraph states "smallest = 6.6%". Both that value and the Profile 4 description of 6.5% refer to the same 722 cases.

## Deterministic Forensic Verification

Four checks were sealed. One is a passing contingency check (REPRODUCED_CLEAN) covering three profile shares. The other three are discrepancies: two contingency rows for the Profile 4 share, and one nhst row for the Table 4 gender coefficient.

The passing check recomputes 1,174, 7,540 and 1,584 divided by 11,020, giving 10.6534%, 68.4211% and 14.3739%. Each matches its printed value at the printed two decimals. These values are derived from printed counts and the printed N.

The first Profile 4 discrepancy is the Results share of 6.5%. The printed count 722 over 11,020 gives 6.5517%, which rounds to 6.6% at one decimal under both half-up and half-even rounding. The printed 6.5% is therefore outside the half-unit interval. The kernel verdict is CONTINGENCY_MARGIN_IMPOSSIBILITY, with a tier 3 minor-rounding severity. The Results give 6.6% elsewhere for the same class.

The second Profile 4 discrepancy is the Discussion share of 6.3%, which sits 0.25 percentage points below the value the count gives. The kernel verdict is again CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 2 table arithmetic.

The third discrepancy is the Table 4 star. The nhst row uses z = B / SE = -0.992 / 0.137 = -7.2409 (derived, with B and SE bound to the printed table row). The recomputed two-sided normal p is 4.5e-13. The footnote defines one star as p < 0.05 and two stars as p < 0.01, so one star asserts p of at least 0.01. The row is encoded as reported_p 0.01 with the operator >= and returns MINOR_NHST_DRIFT. The printed star is therefore below the level the coefficient supports. The Results text states p < 0.001 for the same coefficient, so the table star disagrees with both the z-value and the text.

Of the four kernel rows run, one passed and three were sealed as discrepancies. In addition, all 21 Table 4 coefficient rows were recomputed by hand (z = B/SE and exp(B) against the printed OR). Every row except the gender High-excellence row matches its printed star and OR at the printed precision. The 15 correlations in Table 1 were recomputed by hand with df = 11,018, and all 15 give p < 0.001, consistent with their three stars. These 15 correlations were not sealed as kernel rows because the degrees-of-freedom binding needs N = 11,020 without a thousands separator, which the binding arithmetic cannot read.

Other values were recomputed and not sealed. Table 3 F statistics do not follow from the printed profile means, SDs and n values. A one-way ANOVA on those summary statistics gives F = 9,085 (KU), 15,558 (UA), 6,879 (EC) and 1,804 (AE), against printed 12,256.05, 19,785.89, 25,256.01 and 17,568.21. The repository's kernel set has no check that reproduces a one-way F from summary statistics, so these rows are listed as inconclusive. Table 2 AIC values are smaller than the negative of twice the printed log-likelihood in all five rows, which a positive parameter penalty cannot produce. No kernel covers that relation, so it is listed as inconclusive as well.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The Profile 4 discrepancies depend only on the printed count of 722 and the printed N of 11,020. For the Results value of 6.5% to be the exact share, the denominator would have to lie between about 11,023 and 11,194. For the Discussion value of 6.3%, it would have to lie between about 11,370 and 11,552. Neither range is stated in the paper, and the printed final sample is 11,020, so neither is a plausible benign denominator. No other denominator the paper names reproduces either printed share: the 11,020 valid responses and the sum of the four profile counts are the same number.

The Table 4 star discrepancy depends on the reported standard error. Rounding B and SE by half a unit in their third decimal keeps |z| between 7.21 and 7.27, so the two-sided p remains far below 0.001 under every rounding of the printed values (derived). A one-sided test would give a p below 0.001 as well. The only way the printed single star could be correct is if the paper used a different standard error for this coefficient, which the paper does not state.

The three discrepancies are each small in size. None of them changes the profile sizes, the ordering of the four profile means, the sign or the significance of the predictor coefficients that the Results discuss, or the claim that Moderate-Stable is the largest profile.

## Falsification Checks & Alternative Explanations

For the passing profile-share check, the methods quote confirms that the final sample was 11,020 valid responses after screening. That is the denominator used in every recomputation.

For the two Profile 4 discrepancies, the table-footnote check finds no footnote on the profile split. The Methods describe exclusions for more than 30% missing data, obvious response patterns and failed attention checks, but do not give a missing-data count for the profile split. The paper's own Results text uses 6.6% for the same smallest class, so the 6.5% and 6.3% values are not explained by any denominator the paper states.

For the Table 4 star, the model is the three-step R3STEP multinomial logistic model described in the Methods, with robust standard errors from the MLR estimator and no multiplicity correction named. The z is a Wald statistic from the printed coefficient and SE, so the recomputed p is the model-based p for that coefficient. The paper states no one-sided test, so two-sided is used; the one-sided result is also below 0.001.

Two alternatives remain that the paper does not rule out and that this audit could not rerun. The first is a different standard error for the Gender High-excellence coefficient, which would require the fitted model output. The second is a star convention that prints one star for a p below 0.001 (not stated in the footnote). Under the footnote as printed, the table star is inconsistent with the z-value.

## Limitations & Scope of Verdict

The verdict covers the cached JATS XML only. The PDF was not retrieved, and the figures (including the posterior-probability ranges quoted for Profiles 1 to 4) were not read from images, so no statement is made about them.

The sealed checks cover the profile shares in the Results and Discussion and the Table 4 gender star. The fifteen Table 1 correlations and the 21 Table 4 coefficient rows were recomputed by hand but not sealed as kernel rows, for the reasons stated above. The Table 3 F statistics, the Table 2 AIC and proportion values, the Table 5 BCH comparisons and the composite AI-literacy mean (3.164) are listed as inconclusive. The Table 5 means are model-based BCH estimates rather than raw means, and the composite is not defined in the text. The profile-weighted average of the four dimension means gives 3.144 against the printed 3.164, which the composite definition may explain.

The findings are arithmetic discrepancies in the printed values. They are not a judgement about the quality of the study, its measures or its conclusions. The verdict is FINDING_CONFIRMED, with all discrepancies assessed as not affecting the headline result.
