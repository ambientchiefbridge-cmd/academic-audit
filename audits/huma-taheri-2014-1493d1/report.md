# Audit Report: Keeping your audience: Presenting a visitor engagement scale

- Work ID: `huma-taheri-2014-1493d1`
- Track: `humanities`
- DOI: `10.1016/j.tourman.2013.12.011`
- Journal: Tourism Management (2014)

## Target Work & Canonical Source Anchors

The target is the Tourism Management article by Taheri, Jafari and O'Gorman on a visitor engagement scale, DOI 10.1016/j.tourman.2013.12.011, OpenAlex W2048782028. The canonical source is the open-access PDF in the cache, 19 pages, which the precheck read as 8,671 words. The paper develops an eight-item engagement scale and tests a partial least squares (PLS) structural model on 625 visitors to Kelvingrove Museum in Glasgow. The audit used the printed tables (Tables 3 to 8) and the methods text on pages 7 and 8. Appendix 1 is interpretive text. Figure 1 is a conceptual model and was not measured. No figure value was read off an image.

The sample is stated as 625 visitors, collected in 2012, with all completed questionnaires included in the analysis. The motivation scale is analysed by principal component analysis with an eight-item solution split into reflective and recreational components. The PLS model reports standardized path coefficients with significance stars and no standard errors.

## Audited Claims & Verbatim Quotes

Methods, on the sample: "A final sample of 625 visitors was obtained in 2012. All completed questionnaires were included in the analysis."

Table 3, gender block: "Male 355 53.8% Female 270 43.2%."

Table 3, age block: "18-25 year old 97 15.5% 26-35 year old 175 28%" and "36-45 year old 221 35.4% 46-55 year old 92 14.7% 56 years old or older 40 6.4%."

Table 3, residence and education blocks: "Local 318 50.9% Non-local 307 49.1%" and "Basic qualifications 168 26.9% High school diploma 153 24.5% College certificates 64 10.2% University degree 240 38.4%."

Table 3, visiting-group block: "Alone 57 9.1% With children 91 14.6% With friends 309 49.4% With family 108 17.3% With an organized tour 60 9.6%."

Table 4, component 2 row: "Visiting the museum is a lot of fun: Self-enjoyment 5.61 1.00 0.745 0.567."

Table 5, recreational block: "MOT self-enjoyment 5.68(0.86) 0.773**."

## Deterministic Forensic Verification

Kernel checks run: ten. Sealed: ten. Five are contingency checks on Table 3 (one fails and four reproduce). Five are matched-value comparisons (all fail): two between Table 4 and Table 5, one within Table 4, and two between Table 5 and Table 6. The verdict is FINDING_CONFIRMED, with severity tier 2 (table arithmetic) and headline impact unclear.

Table 3, gender block (sealed as chk-t3-gender-pct, CONTINGENCY_MARGIN_IMPOSSIBILITY). The counts 355 and 270 sum to 625, which matches the stated sample. The printed male share is 53.8%. The exact share is 355 of 625, or 56.8% (derived). The printed female share, 43.2%, reproduces exactly (270 of 625). The printed percentages sum to 97.0, and the paper's only statement on missing data says all completed questionnaires were included. A single digit change closes the gap (56.8 becoming 53.8, the 6 changed to a 3), which the authors should check against the source counts. The count that reproduces 53.8% of 625 is 336 (derived; 336 of 625 is 53.76%). The denominator that reproduces 53.8% from 355 is about 660 (derived; 355 of 660 is 53.79%). Under the 660 denominator the female share would be 40.9%, not the printed 43.2%, so that alternative does not clear the check. The table has no footnote that explains the difference.

Table 3, age, residence, education and visiting-group blocks (sealed as chk-t3-age-pct, chk-t3-local-pct, chk-t3-education-pct and chk-t3-group-pct, REPRODUCED_CLEAN). Each block's counts sum to 625, and each printed percentage reproduces at its printed precision when divided by 625. The age block sums to 100.0 printed percent (for example 221 of 625 is 35.4%, derived). The residence block sums to 100.0 printed percent (318 of 625 is 50.9%). The education block sums to 100.0 (168 of 625 is 26.9%). The visiting-group block sums to 100.0 (60 of 625 is 9.6%). These four were the sibling variables of the gender block, and all were run; only the gender block failed.

Table 4 against Table 5, self-enjoyment mean (sealed as chk-t4t5-selfenjoy-mean, CLAIM_CONSISTENCY_MISMATCH). Table 4 prints a mean of 5.61 for the self-enjoyment item. Table 5 prints 5.68 for the same item. Both tables describe the same 625 visitors and the same seven-point scale. The difference is 0.07, which is well above the rounding tolerance of 0.01 at two decimals. The check is recorded as a discrepancy.

Table 4 against Table 5, self-enjoyment standard deviation (sealed as chk-t4t5-selfenjoy-sd, CLAIM_CONSISTENCY_MISMATCH). Table 4 prints an SD of 1.00. Table 5 prints 0.86. The difference is 0.14, against a tolerance of 0.01. The check is recorded as a discrepancy.

Other matched pairs, by hand (not sealed). Of the 16 mean and SD pairs for the eight items, seven means match Table 5 exactly, and six SDs match exactly. The self-expression SD reads 0.95 in Table 4 and 0.94 in Table 5. That difference of 0.01 equals the sum of two half-units, so it is inside tolerance but at its edge. Only the self-enjoyment pair differs beyond tolerance, and that pair is sealed.

Table 4, variance explained (sealed as chk-t4-eigenvalue-variance, CLAIM_CONSISTENCY_MISMATCH). In a principal component analysis of eight items, percent of variance equals the eigenvalue divided by eight. Component 1 (eigenvalue 3.712) gives 46.40% (derived), which matches the printed 46.397%. Component 2 prints an eigenvalue of 2.225 with 15.306% of variance, but 2.225 gives 27.8% (derived). An eigenvalue of 1.224 would give 15.306%. The check compares eigenvalue divided by percent across the two rows: 0.080 for component 1 and 0.145 for component 2.

Table 5, composite reliability and AVE. Table 5 notes its coefficients as non-standardized. Treating the printed recreational loadings (0.700, 0.764, 0.773, 0.862) as the basis, AVE is 0.604 (derived; printed 0.60) and composite reliability is 0.858 (derived; printed 0.74). For the reflective loadings (0.792, 0.778, 0.800, 0.710), AVE is 0.594 (derived; printed 0.57) and composite reliability is 0.854 (derived; printed 0.73). These derivations depend on which coefficient type was used, so they were not sealed.

Table 6, square roots of AVE (sealed as chk-t5t6-ave-diagonal-reflective and chk-t5t6-ave-diagonal-recreational, CLAIM_CONSISTENCY_MISMATCH). The paper states that the diagonal of Table 6 is the square root of AVE. The printed diagonal is 0.77 for reflective motivation and 0.75 for recreational motivation. The square roots of the printed AVE values are 0.755 for reflective (AVE 0.57) and 0.775 for recreational (AVE 0.60). Rounding allows 0.752 to 0.758 and 0.771 to 0.778, so neither diagonal value is reached. The two values appear to be interchanged. This comparison uses only printed AVE and diagonal values, so it does not depend on the loading type. Both diagonal values remain larger than the printed inter-construct correlations, so the discriminant validity decision is unchanged.

Cronbach alpha. Table 4 prints 0.720 and 0.745 for the two motivation components. Table 5 prints 0.80 for reflective and 0.79 for recreational. The methods text gives 0.81 for the full eight-item scale. The same scales therefore carry three different alpha values across the paper. The paper does not say whether each alpha is raw or standardized. The item SDs range from 0.86 to 1.49, so the two forms can differ, and Tables 4 and 5 come from different analysis steps. The values are therefore not a matched pair and were not sealed.

Table 5 significance stars. The Table 5 note defines one star at p < 0.10 and two stars at p < 0.05. Table 8 defines one star at p < 0.05. The results text states that all engagement items are statistically significant. Under the Table 5 note, the items with one star (Eng 4, Eng 7, Eng 8) are significant only at p < 0.10. This is a reporting mismatch, not a sealed check.

Table 7, Spearman correlations with asterisks. All eleven starred correlations are large enough to be significant with n = 625 (the approximate threshold is 0.08). The stars are not bound to a printed p, so no nhst check was sealed.

Rows run and sealed. Ten kernel checks run and sealed: five contingency checks (all five Table 3 variables, 18 category rows) and five matched checks (two for Table 4 against Table 5, one within Table 4, two for Table 5 against Table 6). Of the 16 mean and SD pairs between Table 4 and Table 5, two were sealed and 14 were checked by hand, and the derived values above were computed by hand.

Rows near a threshold: Table 3 age block 15.5% (derived 15.52%) and 35.4% (derived 35.36%) are inside rounding; Table 4 self-expression SD (0.95 against 0.94) sits at the edge of tolerance; the female share (43.2%) reproduces exactly, and the printed gender shares sum to 97.0 only because of the male share.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the Table 3 gender check: the counts give 56.8% male, the printed share is 53.8%, and the printed shares sum to 97.0%. The diagram also traces the Table 4 and Table 5 self-enjoyment comparison, where the mean and SD differ across the two tables.

Sensitivity. The gender check fails under the stated denominator (625). Under a denominator of 660 the male share reproduces (53.79%), but the female share does not (40.9% against 43.2%), so the mismatch is not explained by a different denominator. The count that reproduces 53.8% of 625 is 336. A male count of 336 with the printed female count of 270 gives 606, which is 19 short of the stated 625 and would need 19 unlisted respondents, which the paper rules out.

The matched comparisons use two decimals, so the rounding tolerance is 0.01 for each pair. The mean difference is 0.07 and the SD difference is 0.14. Both exceed the tolerance by a wide margin. For the pair to agree at two decimals, one printed mean would need to move to within 0.01 of the other: Table 4 at 5.67 to 5.69, or Table 5 at 5.60 to 5.62.

Values in this section are printed unless marked derived. The 625 total, the 355 and 270 counts, and the 53.8 and 43.2 shares are printed. The 56.8 share, the 336 and 660 implied values, the 0.07 and 0.14 differences, and the eigenvalue percentage of 27.8 are derived. No value was read from a figure.

## Falsification Checks & Alternative Explanations

For the gender finding, the main alternative is a different denominator, such as a count of valid responses excluding unreported gender. The paper rules this out by stating that all completed questionnaires were included. A second alternative is that the gender block was computed from a different subsample. The text describes no other subsample for Table 3, so the paper does not support this reading. A third alternative is a transposition error in the printed percentage, with 56.8% correct. The one-digit change from 56.8 to 53.8 is consistent with that alternative, and the paper should check the source count.

For the self-enjoyment mean and SD, the alternative is that Table 4 used the PCA-stage importance ratings and Table 5 used a different rating, such as the measurement-model transformation. The paper states both tables describe the same indicators but does not state a transformation, so the printed values are compared as printed. The section text gives a recreational scale mean of 5.32, and the four Table 4 item means average 5.325, while using 5.68 gives 5.34 (derived). The text therefore agrees with the Table 4 value. A second alternative is that the SD in Table 4 is a sample SD and the SD in Table 5 is a population SD. At n = 625 that choice changes an SD by about 0.08%, so it cannot explain 1.00 against 0.86, and the mean mismatch is unaffected by it.

For the component 2 eigenvalue, an oblique rotation can produce rotated sums of squares that differ from initial eigenvalues. Component 1 matches the initial definition, and the table gives no note that component 2 uses another one, so the two rows do not agree as printed.

The sample statement of 625 is consistent across the abstract, the methods text and Table 3. No alternative sample size is stated.

The other Table 3 blocks reproduce, which supports the reading that the gender block alone is affected. This does not rule out an error in another block that happens to reproduce, because each block was checked only against its own counts.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on six sealed checks: one contingency percentage, two matched descriptive values, one eigenvalue and variance pair, and two AVE square roots. The findings concern printed descriptive and measurement statistics. The PLS path coefficients in Table 8 were not recomputed, because the paper prints no standard errors or bootstrap intervals for them, and so the headline finding is unclear rather than affected or unaffected.

The audit covered the printed tables and the methods text on pages 7 to 8 and the PCA and measurement-model text on pages 9 to 11. It did not read the figures, the questionnaire, the raw data or the PLS software output. Several derived values (composite reliability, AVE from loadings and the alpha comparison) depend on coefficient or alpha types the paper does not fully state, and are reported as observations, not sealed findings.
