# Audit Report: Left-Behind Experiences and Cyberbullying Behavior in Chinese College Students: The Mediation of Sense of Security and the Moderation of Gender

- Work ID: `educ-pmc10740690`
- Track: `education-policy`
- DOI: `10.3390/bs13121001`
- PMCID: `PMC10740690`
- Journal: Behavioral sciences (Basel, Switzerland), published 2023-12-01

## Target Work & Canonical Source Anchors

- `pmc_pmc10740690` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10740690&retmode=xml` (SHA-256: `6bbbe568a960542de0fe18bff91828932dabc586a93ee83645d88a180a948358`)

The article is a cross-sectional questionnaire study of 1,079 analysed college students in China (553 with childhood left-behind experiences, 526 without; 455 males and 624 females; mean age 20.17). The analysed sample is 1,209 recruited students minus the answers excluded for irregularity, giving the printed recovery rate of 89.25%. The article reports a bootstrap mediation model (PROCESS Model 8) with sense of security as mediator and gender as moderator. The canonical source for this audit is the JATS XML of the article. The XML contains four tables and two figures. Figure images were not read as numerical sources. Supplementary files were not retrieved. The article states no trial registration, and no retraction or expression of concern appears in the cached record.

## Audited Claims & Verbatim Quotes

The audit covers the abstract and results statements that report counts, percentages, group means and standard deviations, t values, correlations, the Table 2 regression rows, the Table 3 indirect effects and the Table 4 gender-specific estimates. The following quotations were taken from the cached XML with the verification tool and are used as the anchors of the sealed checks.

Table 2, Model 2, interaction row: "Left-behind experience × Gender 0.12 0.62 5.18 *** 0.19 0.13 1.47". The same values are repeated in the Results text: "did not associate significantly with CB ( β = 0.13, t = 1.47, p > 0.05)".

Table 4, male row: "Sense of security male college students 0.003 0.006 [-0.007, 0.001]". The female row in the same table reads "Sense of security female college students 0.040 0.020 [0.001, 0.081]".

Table 4 method sentence in the Results text: "its 95% bootstrap confidence interval".

Table 1 correlations and footnote: "Sense of security 43.86 11.64 -0.21 ***", "Cyberbullying behavior 19.56 4.22 0.12 *** -0.09 **", and "*** p < 0.001, ** p < 0.01".

Group statistics in the Results text: "The total average CB score of college students with LBEs was 20.07 and the standard deviation was 5.04", "The total average CB score of college students without LBEs was 19.03 and the standard deviation was 3.04", "The total average score of college students with LBEs was 41.46 and the standard deviation was 11.68", and "The average score of college students without LBEs was 46.39 and the standard deviation was 11.07".

Sample composition: "The subjects included 553 (51.25%) with LBEs, and 526 (48.75%) without LBEs; 455 were males (42.17%), and 624 were females (57.83%)." The analysed n is given as "1079 valid data points were obtained."

Conclusions: "This study found that 46.47% of college students had LBEs".

## Deterministic Forensic Verification

Fifteen checks were sealed. Three are FINDING_CONFIRMED and twelve are REPRODUCED_CLEAN. The twelve clean checks are: two contingency checks on the sample composition, three weighted-mean conservation checks on the printed group means and standard deviations (LBE split of cyberbullying, LBE split of sense of security, gender split of cyberbullying), three Pearson correlation tests in Table 1, and four Table 2 regression rows that have both a printed SE and a printed t. Four further Table 2 rows, the Table 2 R-squared and F values, and the Table 3 totals were checked by hand and are listed below without being sealed.

Finding 1, Table 2, Model 2, interaction row (`chk-t2-interaction-cb-t`). The printed beta is 0.13 and the printed standard error is 0.19. Their ratio is 0.68 (derived), with rounding bounds of about 0.64 to 0.73. The printed t is 1.47. The printed t cannot be reproduced from the printed beta and SE under any rounding of the printed values. The two-tailed p is 0.14 for t = 1.47 and about 0.50 for t = 0.68 (derived with 1,073 residual df). Both exceed 0.05, so the printed non-significant reading is unaffected. The discrepancy is consistent with a one-digit change in the printed SE (0.09 would give a t between 1.32 and 1.59 over the rounding bounds), but the paper does not state this.

Finding 2, Table 4, male row (`chk-t4-male-estimate-in-ci`). The printed estimate of 0.003 lies 0.002 above the printed upper limit of 0.001. The estimate and the limit are both printed to three decimals, so rounding cannot close the gap of 0.002. The printed midpoint of the interval is -0.003 (derived). The printed SE of 0.006 implies a 95% width of about 0.024, against the printed width of 0.008, so the interval is also narrow relative to its printed SE. The female row is internally consistent: its midpoint is 0.041 against the printed 0.040, and its width of 0.080 implies an SE of about 0.020, which matches the printed SE.

Finding 3, share of students with left-behind experiences (`chk-lbe-share-conclusion`). The Conclusions say the study found that 46.47% of college students had LBEs. The Participants section prints 553 of 1,079, or 51.25%, for the same quantity. The gap is 4.78 points. The Results use 46.47% for something else, the incidence of cyberbullying among students with LBEs, so the Conclusions sentence probably carries the wrong percentage.

Clean checks, Table 1 correlations (`chk-r-lbe-sos`, `chk-r-lbe-cb`, `chk-r-sos-cb`). With N = 1,079 and df = 1,077, the two-tailed p values are below 0.001 for r = -0.21 (t = -7.05) and for r = 0.12 (t = 3.97), and 0.0031 for r = -0.09 (t = -2.97). These match the printed three, three and two stars. Rounding bounds on r keep each star level.

Clean checks, Table 2 rows (`chk-t2-m1-lbe-t`, `chk-t2-m1-interaction-t`, `chk-t2-m2-gender-t`, `chk-t2-m2-sos-t`). Each printed t is reproduced as beta divided by SE within the rounding bounds: -6.96 against a range of 6.23 to 7.55 for the Model 1 LBE row; 5.18 against 4.92 to 5.43 for the Model 1 interaction row; 4.35 against 4.08 to 5.00 for the Model 2 gender row; -1.99 against 1.57 to 2.60 for the Model 2 sense of security row. The Model 2 sense of security row has a two-tailed p of about 0.047, which matches its single star.

Clean checks, sample composition (`chk-lbe-split-percent`, `chk-gender-split-percent`). 553 + 526 = 1,079 and 455 + 624 = 1,079. The printed percentages reproduce at two decimals: 51.25, 48.75, 42.17 and 57.83.

Clean checks, group means and SDs (`chk-cb-by-lbe-conservation`, `chk-sos-by-lbe-conservation`, `chk-cb-by-gender-conservation`). The n-weighted means are 19.5630, 43.8633 and 19.5629, and each matches the printed overall mean (19.56, 43.86, 19.56) at two decimals. The pooled SDs from the printed group values are 4.2164, 11.6454 and 4.2197 with the sample denominator. Over the rounding range of each printed input the pooled SDs span 4.211 to 4.222, 11.639 to 11.651 and 4.214 to 4.225, so the printed 4.22, 11.64 and 4.22 are reproduced within rounding.

Sibling-variable runs. The cyberbullying table has two splits with printed n values, LBE and gender. Both were run and both pass. The student-cadre split of the same outcome (means 20.10 and 19.08, SDs 5.34 and 2.76) has no printed group n, so it could not be run. The student-cadre t of 3.89 cannot be checked for the same reason. No conservation failure was found in any sibling that could be run.

Rows checked by hand and not sealed. Table 2, Model 1 student cadre row (0.15/0.06 = 2.5 against printed 2.63; bounds 2.23 to 2.82), Model 1 gender row (-2.33 against -2.31), Model 2 student cadre row (-3.33 against -3.31; bounds 3.00 to 3.73), and Model 2 LBE row (3.33 against 3.30; bounds 3.00 to 3.73) are each inside their rounding bounds. Table 2 R-squared and F values were checked against the number of listed terms: Model 1 has four predictors and gives F(4, 1074) of about 23.35 from R-squared 0.08 (bounds 21.8 to 24.9), and Model 2 has five predictors and gives F(5, 1073) of about 11.29 from R-squared 0.05 (bounds 10.1 to 12.5), against the printed 10.40. Over the rounding bounds of R-squared (0.045 to 0.055) the F range is 10.1 to 12.5, which contains the printed 10.40. Table 3 totals reproduce: 0.20 + 0.03 = 0.23, and 0.03 / 0.23 = 13.04% (derived from printed values).

Gender-split t for cyberbullying (t = -4.63). The printed value is consistent with a Welch t-test (4.61 to 4.69 over the bounds) and not with a pooled-variance test (4.82). The paper states only "independently sampled t-test", so the test is not identified and the check was not sealed.

Incidence rates. 257 of 553 (46.47%) and 180 of 526 (34.22%) reproduce the printed incidence values. The counts are back-solved, not printed, so these are not sealed.

Simple slopes. The printed simple slopes for females (-0.67) and males (-0.05) differ by 0.62, which equals the printed interaction coefficient. This is consistent and was not sealed.

Recovery rate. 1,079 / 1,209 = 89.25% (derived), which matches the printed recovery rate.

Table 3 indirect effect (inconclusive, not sealed). The printed indirect effect of 0.03 is within rounding of the Table 2 product of the printed paths (-0.41 times -0.06 gives 0.0223 to 0.0270 over bounds, which overlaps the printed 0.025 to 0.035). The Table 4 female and male effects (0.040 and 0.003) combined with the printed sample shares (0.578 and 0.422) give a weighted average of 0.0239 to 0.0249 over the printed bounds, which falls just below the printed interval 0.025 to 0.035. The article does not state how the Table 3 indirect effect is aggregated across gender, so the discrepancy depends on an unstated quantity and is not sealed.

For the Table 2 rows checked by hand, the printed t values agree with the printed stars.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Finding 1, the counterfactual is the standard error. The printed t of 1.47 would hold if the SE were about 0.088 (0.13 / 1.47, derived). Both readings keep the interaction non-significant at 0.05.

For Finding 2, no single rounding change closes the gap. The estimate 0.003 would need to be at or below 0.001 for containment, and the printed three-decimal values cannot make that true. A sign or transcription change in the estimate would change the interval midpoint, but the paper prints the interval midpoint as -0.003 (derived). The male interval contains zero under either reading of the estimate.

For Finding 3, the sentence would agree with the sample description if it printed 51.25%. Its reading, that such experiences are common among Chinese college students, would not change.

For the Table 3 aggregation question, the two candidate values differ in the second decimal. Printed values can produce 0.03 under the product reading and cannot under the weighted-average reading. The paper does not say which is used.

The sensitivity of the headline depends on the female and male rows. Both female and male indirect effects are reported by the paper as female significant and male not significant. The female interval of 0.001 to 0.081 excludes zero, and the male interval of -0.007 to 0.001 includes zero under either sign of the printed estimate, so neither reading of the male row changes the contrast the paper draws between the genders.

## Falsification Checks & Alternative Explanations

Finding 1 was rerun under each benign alternative the paper does not rule out. The t value is the ratio of the coefficient to its standard error in any linear model, so degrees-of-freedom choices, multiple-testing corrections and averaging schemes do not change the ratio. The alternative that the paper uses a different scale for beta and SE was also considered: both are printed on the standardized scale in the Methods, so that alternative does not change the ratio either. The alternative of a transcription error in the printed SE is consistent with the data and is noted, but the paper does not state it, so it is not used to clear the finding.

Finding 2 was considered under the bias-corrected bootstrap that the Results describe for the mediation test in Table 3. A bias-corrected interval moves toward the estimate, not away from it, so it cannot explain an interval whose upper limit lies below the estimate. The printed interval width is also narrower than the width implied by the printed SE under a normal reference. The bootstrap draws are not published, so the interval could not be recomputed from source.

For Finding 3, the outside survey cited in the Introduction gives 46.92%, not 46.47%, and the Conclusions sentence says "this study found", so it cannot be a citation of that survey.

Alternative explanations for the sample composition and means were tested by the stated rules: the analysed n of 1,079 reproduces the printed percentages and weighted means, and the Results text states it as the analysed n, so the printed group n values are treated as complete-case counts. No footnote in the article describes a missing-data denominator for Table 2 or Table 4, and the Results text describes the analysed sample as the 1,079 valid answers.

The moderated-mediation design (PROCESS Model 8, standardized variables) was not rerun from raw data, because individual-level data are not published. The checks therefore test only the printed numbers.

## Limitations & Scope of Verdict

This verdict covers the numerical content of the cached JATS XML. It does not cover the questionnaire instruments, the sampling frame, the ethics approval, or the cross-sectional causal language, which were read but not tested. The verdict covers the tables and text figures printed in the article and recomputes them from printed values only. Individual-level data, the bootstrap draws and the supplementary files were not retrieved, so the Table 3 aggregation and the Table 4 interval method could not be tested directly.

The verdict is FINDING_CONFIRMED on two table entries and one sentence in the Conclusions. All three are classified as tier 2. The table entries do not change the significance reading the article reports for its rows, and the sentence does not change the reported association. The verdict does not assess whether the study's conclusions about gender and mediation are correct, which depends on the unrecomputed bootstrap analysis and the model specification. The student-cadre split and the Table 3 indirect effect remain unsealed for the reasons given above. Passing checks show that the printed values agree with each other under rounding; they do not establish that the underlying data or model are right.
