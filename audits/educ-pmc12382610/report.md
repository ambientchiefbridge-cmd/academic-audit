# Audit Report: Adopting Generative AI in Future Classrooms: A Study of Preservice Teachers' Intentions and Influencing Factors

- Work ID: `educ-pmc12382610`
- Track: `education-policy`
- DOI: `10.3390/bs15081040`
- PMCID: `PMC12382610`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

The audited article is an open-access study of 56 preservice teachers at one U.S. university who completed a 1.5-hour activity with the Khanmigo tool and then a 17-item post-survey. The survey covers seven constructs (perceived usefulness, perceived ease of use, self-efficacy, perceived enjoyment, perceived cyber risk, personal innovativeness in IT, and behavioral intention). The analysis is a PLS-SEM structural model fitted in SmartPLS 4.1.1.2 with 5000 bootstrap resamples. The canonical source is the PMC JATS record, `pmc_pmc12382610` (`jats_xml`), with SHA-256 `a8c8593183d5f0c1e47f44a290a3a9a6c85b784dd9b35147fe172622cc6adc71`. No PDF was used. The three figures in the record were not read, and no value in this report comes from a figure image. Every printed value below is either copied from a table or text of the article, or derived by the audit tools or by hand from printed values.

## Audited Claims & Verbatim Quotes

Table 1 prints "Female 45 80.4%" and "Male 12 21.4%" under the header "Demographic characteristics of participants (n = 56)". Section 3.1 states "we recruited 56 PTs". Table 5 prints the path SE → PU as "0.293 0.295 0.106 2.763 [0.070, 0.490] 0.006 Yes". Section 4.3 states "Among the 14 hypothesized paths, 7 were statistically supported at the 0.05 significance level." Table 5 marks six paths "Yes" (H5, H6, H9, H10, H12, H14). Section 4.2 states "The AVE values for all constructs ranged from 0.573 to 0.850", and Table 3 prints the PEU row as loadings 0.834, 0.835, 0.796 with alpha 0.749, rho_A 0.749, CR 0.804 and AVE 0.582. Section 4.3 reports R-squared values of 54.8% (BI), 54.0% (PU), 23.2% (PEU) and 19.5% (PE). Table 4 prints the Fornell-Larcker correlations below the diagonal and HTMT values above it.

## Deterministic Forensic Verification

Twenty-four checks are sealed. Five are findings and nineteen reproduce. The findings are the Table 1 gender counts, the Table 1 percentage for Canva/Grammarly, the ChatGPT share in the text, the number of supported paths in the text, and the average variance extracted (AVE) for perceived ease of use. The clean checks are four other Table 1 rows, three OLS reconstructions from the Table 4 correlations, eleven Table 5 rows and the AVE for perceived usefulness.

H2, H3 and H4 are not sealed. Their coefficients are negative and the printed T statistics carry no sign. They reproduce by hand once the sign is carried over. The PE reconstruction has a single predictor and was also done by hand, as were the Table 7 indirect effects.

The Table 1 gender row fails. The counts 45 and 12 sum to 57 against a stated n of 56 (discrepancy +1). The five sibling variables all sum to 56 (race 49 + 4 + 3; program 35 + 10 + 5 + 3 + 3; prior field experience 43 + 13; prior AI use 55 + 1; AI tools 50 + 4 + 2), so none of them fails the count check. The first four also reproduce their printed percentages.

In the AI tools rows, 4 of 56 is 7.1%, but the table prints 5.4% for "Canva/Grammarly", and the text repeats 5.4%. A share of 5.4% matches 3 of 56. The three printed AI-tool percentages sum to 98.3%. The text also states 90% for ChatGPT use, where the table prints 50 of 56, or 89.3%, which rounds to 89%.

Section 4.3 says "7 were statistically supported at the 0.05 significance level". Table 5 marks six paths as supported: H5, H6, H9, H10, H12 and H14. The text then names the same six.

The OLS reconstructions reproduce. Using the Table 4 correlations at three decimals (n = 56, rounding box of plus or minus 0.0005), the closed-form standardized coefficients and R-squared values fall inside the feasible intervals for every printed value. For BI, the reconstructed coefficients are PIIT -0.1246 [-0.1260, -0.1232], PCR 0.1627 [0.1608, 0.1646], PEU 0.2115 [0.2094, 0.2137], PU 0.4082 [0.4057, 0.4106] and PE 0.1680 [0.1652, 0.1708]; R-squared is 0.5476 [0.5461, 0.5492] against a printed 0.548. For PU, the coefficients are PIIT -0.0652, SE 0.2922, PEU 0.2482, PCR 0.0019 (interval [-0.0002, 0.0039]) and PE 0.4194; R-squared is 0.5397 [0.5383, 0.5411] against a printed 0.540. For PEU, the coefficients are PIIT -0.0083 and SE 0.4833, with R-squared 0.2324 [0.2319, 0.2329] against a printed 0.232. For PE, the only predictor is PEU; its coefficient 0.441 squared gives R-squared 0.1945, which rounds to 19.4%. The printed 19.5% is reached only at the upper edge of the rounding box for the coefficient (about 0.4410 to 0.4415). This was checked by hand, not by the kernel.

The Table 5 rows reproduce. For each row, the kernel compared the printed coefficient divided by its bootstrap standard deviation with the printed T statistic, and the normal two-sided p with the printed p, under rounding bounds. The eleven rows with positive coefficients (H1, H5 to H14) are sealed and pass. The printed T statistics are unsigned, so for H2, H3 and H4 the sign of the coefficient was carried onto T in the hand check; without that convention those rows would fail the ratio test as printed. With that convention all three pass, but they are not sealed because the input-binding gate cannot bind a negative printed token to the signed statistic. Table 7 indirect effects were recomputed by hand as products of Table 5 coefficients. SE → PU total indirect is 0.248 x 0.483 + 0.483 x 0.441 x 0.419 = 0.209 (printed 0.209); PEU → PE → PU is 0.441 x 0.419 = 0.185 (printed 0.185); SE → PEU → PE is 0.483 x 0.441 = 0.213 (printed 0.213); PEU → BI total indirect is 0.2507 (printed 0.251); SE → BI total indirect is 0.3425 (printed 0.342); SE → PU → BI is 0.293 x 0.408 = 0.1195 (printed 0.119).

Table 3 is only partly reproducible. For six constructs (PU, SE, PE, PCR, PIIT, BI) the average variance extracted from the three-decimal loadings and the composite reliability both reproduce within the printed precision: PU AVE 0.5728 (printed 0.573) and CR 0.8002 (0.800); BI AVE 0.7064 (0.706) and CR 0.8783 (0.878); PIIT AVE 0.8028 (0.803) and CR 0.8906 (0.891). The PEU row does not reproduce, and it is sealed as a finding. AVE is the mean of the squared loadings. The loadings give AVE 0.6755 against a printed 0.582, and CR 0.8619 against a printed 0.804. The printed Fornell-Larcker diagonal for PEU, 0.763, is the square root of the printed 0.582, so the discriminant table is internally consistent with the printed AVE but not with the printed loadings. Which value is wrong cannot be determined from the article.

The Fornell-Larcker diagonal reproduces for all seven constructs, and each diagonal value exceeds that construct's correlations with the others. The HTMT values cannot be recomputed from the printed correlation table because they need item-level correlations. The VIF values in Table 2 are all below the stated threshold of 3.3 (largest 1.907 for PU).

Other differences between passages were recorded without a verdict because they turn on wording or on which sample a value describes. The abstract states that PEU significantly predicted BI. That holds for the total indirect effect of PEU on BI (0.251, p = 0.005, Table 7), but the direct path PEU to BI is not significant (H11, p = 0.075). Section 4.2 cites "the upper triangle of Table 3" for HTMT values, which are printed in Table 4. The pilot alpha values in Section 3.3 (PU 0.74, PEU 0.77, SE 0.71, PE 0.78, PCR 0.71, PIIT 0.75, BI 0.79) differ from the Table 3 alphas (0.727, 0.749, 0.699, 0.824, 0.715, 0.755, 0.793), and the text does not say which sample the Table 3 values come from. The SE alpha in Table 3 is 0.699, below the 0.70 minimum that Section 4.2 says all constructs meet. The hypothesized sign of PCR effects is negative (H7, H8), but Table 5 prints positive coefficients (0.002 and 0.163); the text describes PCR as an obstacle, and the printed sign does not match that description.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 1 gender row, the counterfactual values were computed directly. Keeping the printed percentages fixed, the denominator is 56: 45/56 = 80.36% and 12/56 = 21.43%, both matching the printed 80.4% and 21.4%. Under a denominator of 57, the same counts give 78.95% and 21.05%, which do not match. The printed percentages therefore exclude 57 as the denominator. The count that would close the sum is Female 44 (44/56 = 78.6%) with Male 12, or Male 11 (11/56 = 19.6%) with Female 45. Neither value is printed. The printed 80.4% implies 45, so the defect cannot be resolved by a single change that also keeps the printed percentages.

The Table 5 rows have a sensitivity check of the significance decision. For H9 (PEU → PU, p = 0.047 printed), the rounding bounds on the printed T of 1.99 (plus or minus 0.005) give two-sided normal p values between 0.046 and 0.047, so the 0.05 decision does not change within the printed precision. For H5 (p = 0.006), H12 (p = 0.003) and H14 (p = 0.003), the bounds do not approach 0.05. For H11 (p = 0.075), the bounds give 0.0747 to 0.0748, so the non-significance decision does not change either.

The headline conclusions of the article rest on the path coefficients, which reproduce. The Table 1 defect does not enter any path estimate, because the structural model is computed from the latent-variable correlation matrix. The defect therefore does not change any path estimate printed in Table 5.

## Falsification Checks & Alternative Explanations

Gender denominator. Two reruns clear the sum under alternative inputs, and both are reported here. Rerunning with a denominator of 57 gives a clean result, but the article states n = 56 in Table 1 and in Section 3.1, and the printed percentages reject 57 as shown above. Rerunning with one declared missing or excluded case also gives a clean result. The article declares no missing, excluded or withdrawn participants, and the value 1 was inferred from the sum, so this rerun tests nothing and is not counted as a clearance. The gap remains a defect on the article's own terms.

The reconstructed coefficients are standardized, and the printed Table 4 contains no standard deviations. The reconstruction matches the printed coefficients as standardized values, so an unstandardized reading is not needed to explain them. The rounding box used is the half-unit of the printed decimals, which is the kernel's stated tolerance.

For Table 5, the normal reference for the bootstrap T statistic is an assumption, since the article does not state the reference distribution. The sign convention for H2, H3 and H4 is also an assumption; it is applied only in the hand checks for those three rows, which are not sealed.

For the PEU row of Table 3, rounding of the loadings moves the computed AVE by less than 0.001, so it cannot explain a gap of 0.093. The formula is confirmed by the other six constructs. A transcription error in one loading, or errors in both the AVE and reliability cells, could produce this pattern. As an illustration, a third loading of 0.595 in place of 0.796 would reproduce both printed values. The article does not say which cell is wrong.

For the AI tools row, a different denominator does not help, because 4 of 56 is the only reading that fits the table title, and the other two percentages in the block reproduce with 56.

For the count of supported paths, Section 4.5 reports a further significant path from PEU to BI in a separate classic model. That model is not among the 14 hypothesized paths, so it does not supply the seventh.

## Limitations & Scope of Verdict

Twenty-four checks are sealed: five findings and nineteen that reproduce. The findings concern participant descriptions, one reliability row and a count in the text. None of them changes a path coefficient, so they are marked as not affecting the headline finding. Scope is the PMC JATS text and tables only. The article's raw data are stated to be available only on request, so no data-level reruns were possible. The record has no supplement (precheck counted none), so no supplement was examined. Figures were not read. The power analyses, the HTMT values, the f-squared values in Table 6 (which need reduced-model R-squared values that are not printed) and the classic TAM model in Section 4.5 were not recomputed. The PE reconstruction could not be run through the kernel. The differences in reliability values between the pilot text and Table 3 are described here without a verdict. The report describes printed values and computed results only.
