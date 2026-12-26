# Audit Report: Pilot Randomised Trial of Calibrated Formula Volumes to Optimise Growth in Infants at Risk for Overweight: The Califormula Randomised Clinical Trial.

- Work ID: `clin-pmc13433827`
- Track: `clinical-trials`
- DOI: `10.1111/ijpo.70141`
- PMCID: `PMC13433827`
- Journal: Pediatric obesity

## Target Work & Canonical Source Anchors

- `pmc_pmc13433827` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13433827&retmode=xml` (SHA-256: `8a1d75d100816e4b0645b495d2164a5f74e5acfcf0838d450e358804bdc5684b`)
- `ctgov_nct05104073` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05104073` (SHA-256: `2806717dc68f549bd0e245196279d15ce31b390394fdf6722e94ede1ddbe5e5a`)


The target is a 2026 pilot randomised trial of calibrated formula feeding guidance in exclusively formula-fed infants whose mothers had a pre-pregnancy BMI of 25 or more. The article reports 60 enrolled infants, 29 randomised to intervention and 31 to control, and a primary outcome of conditional weight gain between birth and 6 months. The registry record for NCT05104073, read from the ClinicalTrials.gov API, lists the same primary outcome, a time frame of birth to 6 months, and an actual enrolment of 60. Figure 1 (flow diagram), Figure 2 (distribution of weight-gain scores), the CONSORT checklist (Data S1) and the per-arm denominators of Table 3 were not retrieved or examined. Every number below comes from the JATS full text of the article, from the registry record, or from a computation shown in this report.

## Audited Claims & Verbatim Quotes

The audit examined the abstract, the results text, Table 1 (baseline characteristics), Table 2 (infants with weight-for-length at or above the 75th percentile), and the primary and secondary outcome statements. Quotations used in the sealed checks include the following.

- Table 1, race, intervention column: "Other 5 (17.3)".
- Table 1, maternal education, intervention column: "Some high school 1 (3.5)" and "High school graduate 18 (62.0)".
- Table 1, insurance type: "Medicaid 16 (55.1)" and "None 1 (3.5)".
- Table 1, pre-pregnancy BMI category: "20 (69.0) 20 (64.5)" for the 30 or greater row.
- Results text: "Mean (SD) maternal age at delivery was 29.2 (5.2) years, and 36 (66.7%) had pre-pregnancy BMI of 30 or greater."
- Results text: "Mean (SD) maternal age at delivery was 29.2 (5.2) years" (the group values are in Table 1).
- Results text: "4 of 22 (22.2%) of intervention group participants were overweight compared with 2 of 25 (8%) controls (p = 0.18)."

## Deterministic Forensic Verification

Thirty checks were sealed. Nineteen reproduce: seventeen contingency checks on the categorical rows of Table 1, the Table 2 counts and p values, and the sex counts in the first results paragraph, plus two subgroup weighted-mean checks for gestational age (38.8 (0.9)) and birthweight (3683 (321)). Eleven do not reproduce. Each failing row or statement is a separate sealed check, and cells in a failing block that reproduce were kept in the same check.

Table 1 percentages. The printed percentages were recomputed from the printed counts and the group sizes of 29 (intervention) and 31 (control). Race, intervention, "Other": 5/29 = 17.24%, which rounds to 17.2, not 17.3. Maternal education, intervention, "Some high school": 1/29 = 3.45% (exact 3.448), which rounds to 3.4, not 3.5. Maternal education, "High school graduate": 18/29 = 62.07%, which rounds to 62.1, not 62.0 (intervention), and 12/31 = 38.71%, which rounds to 38.7, not 38.6 (control). Insurance, intervention, "Medicaid": 16/29 = 55.17%, which rounds to 55.2, not 55.1. Insurance, intervention, "None": 1/29 = 3.4, not 3.5.

Count and percentage in the abstract and results. The printed BMI rows are 20 mothers in the intervention arm and 20 in the control arm, a total of 40. The results text prints 36 mothers with BMI of 30 or greater. Thirty-six of 60 is 60.0%, not the printed 66.7%, while 40 of 60 is 66.7%. The percentage therefore matches the table total and the count in the text does not. Two checks are sealed on this sentence: the percentage check (36 of 60 against 66.7%) and the count-sum check (flow mode, parts 20 and 20, reported total 36).

Maternal age. Table 1 prints mean 28.1 (SD 4.6) for 29 intervention mothers and 30.1 (SD 4.6) for 31 control mothers. The pooled mean is 29.14, with rounding bounds from 29.08 to 29.18, which is consistent with the printed 29.2, so the mean check passes. The pooled standard deviation, computed from the group standard deviations and means with the usual pooled formula, is 4.67, with rounding bounds from 4.61 to 4.73. The printed 5.2 does not reproduce, so the subgroup check on the standard deviation is sealed as a failure.

Overweight at 6 months, a secondary outcome. "4 of 22 (22.2%)": 4/22 = 18.18%, which rounds to 18.2, not 22.2. The printed 22.2% equals 4/18. The printed p value of 0.18 does not reproduce against the stated 4 of 22 and 2 of 25 (Pearson chi-square p = 0.297; Yates 0.545; Fisher exact 0.398; likelihood-ratio 0.294). Both the percentage and the p value are sealed against the stated denominator of 22.

Multiparous mothers. The text prints 79.3%. No whole number of mothers out of 60 gives that value: 47 gives 78.3% and 48 gives 80.0%. The Table 1 parity rows give 20 and 27 mothers with parity of 2 or more, a total of 47.

Reproduced checks. Table 2 p values reproduce with the uncorrected Pearson chi-square test that the paper names: month 1, p = 0.914 (printed 0.91); month 2, p = 0.0477 (printed 0.048); month 4, p = 0.708 (printed 0.71). Every Table 2 percentage reproduces. The non-responder cells of each Table 2 row were derived as the printed group size minus the printed count, and each derivation is bound to its printed operands.

Counts reported: 30 sealed checks; 19 reproduced; 11 failed. The eleven failures comprise nine printed percentages (17.3, 3.5, 62.0, 38.6, 55.1, 3.5, 66.7, 22.2 and 79.3; 62.0 and 38.6 share one check), one p value (0.18), one count of mothers (36 against 40), and one standard deviation (5.2 against about 4.7). The BMI sentence and the overweight sentence each account for two of the failures, because each prints two statistics that fail separately.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For each failing percentage, every integer denominator from the count up to 200 was tested for whether it rounds to the printed value. For 5, 1, 18, 12 and 16 no integer denominator works, so the printed value cannot come from the printed counts. For 36 at 66.7%, the only denominator is 54, which would require six mothers without a BMI value. Table 1 prints no missing BMI data, and its BMI rows sum to the group sizes of 29 and 31, so 54 is not supported. For 4 at 22.2%, the denominator is 18. That value equals the number of intervention infants who completed the 6-month visit (29 randomised minus 11 who did not complete), but the text states 22, so both checks remain findings against the stated denominator.

If the text count were 40 rather than 36, the count-sum check would close, and if the text denominator were 18 rather than 22, the percentage and p checks would close. Neither change would alter the primary outcome.

Sensitivity of the headline result. The primary outcome, conditional weight gain between birth and 6 months (intervention mean 0.27, 95% CI -0.20 to 0.75; control mean -0.12, 95% CI -0.62 to 0.37; p = 0.25), is not among the sealed checks. The midpoints of the printed intervals are 0.275 and -0.125, which agree with the printed means within the rounding of the bounds, and each mean lies inside its own interval. Using the printed interval bounds, the standard errors implied by the interval half-widths (df 58 assumed; the df are not printed) give a two-sided p between 0.23 and 0.26, which contains the printed 0.25. This is not a sealed check because the test statistic is not printed.

Two failing checks concern overweight at 6 months, a secondary outcome. With 4 of 22 the Pearson p is 0.30 and with 4 of 18 it is 0.18, so the comparison is non-significant under either denominator. The other failing checks concern baseline descriptions. None enters the primary weight-gain comparison, so the impact on the headline finding is recorded as does_not_affect_headline.

## Falsification Checks & Alternative Explanations

Alternative denominators. For each failing percentage, the block total, the arm total and the whole sample (60) were each tried as the denominator. Only the values noted above reproduce, and each of those alternatives is either unsupported by the table or, for 4 of 18, not the number the text states. No footnote in the article explains a different denominator for these rows.

Alternative tests. The Table 2 p values name the chi-squared test. The Methods name the same test for all comparisons of proportions, so it applies to the failing 4 of 22 comparison. The Yates, Fisher and likelihood-ratio forms were also computed, and none rounds to 0.18. Only the 4 of 18 denominator reproduces 0.18 under the Pearson test.

Missing data. Table 1 prints no missing values for the categorical rows. The withdrawals (17 in total, of which 7 had growth faltering) are described in the text and are not printed by arm as counts in Table 1, so the BMI and education rows are treated as complete at 29 and 31.

Weighted-mean conservation sibling check. Table 1 has no printed overall column. Its continuous rows (birthweight percentile, birth length, gestational weight gain, maternal age) have no overall values in the table itself. The overall values in the text were checked for maternal age, gestational age and birthweight. Gestational age and birthweight reproduce; maternal age fails on the standard deviation only. No sibling split was dropped.

Pre-pregnancy BMI between-group p value. The printed p = 0.03 for the mean difference (35.1 (7.2) against 31.7 (4.2)) reproduces as a Welch test (t = 2.22, df about 44.5, p = 0.032) and as a pooled test (t = 2.25, df 58, p = 0.028). Both round to 0.03. The test statistic is derived from the means and SDs and is not printed, so it is not sealed.

Registry. The registry record lists the same primary outcome and time frame and an actual enrolment of 60. No divergence was found, and no registry check was sealed.

## Limitations & Scope of Verdict

The verdict covers the JATS full text and the cached registry record only. Figures, the CONSORT checklist and the supplement were not examined. Table 3 gives an arm-level n only for the combined before-6-month row (43); the arm sizes behind its p values are not printed, so its comparisons were not tested.

Results not sealed. (1) Primary and secondary weight-gain p values (0.25 and 0.22): no test statistic or degrees of freedom is printed; the CI-derived range is given above. (2) Withdrawal percentages 37.9% and 19.4% with p = 0.11: the arm counts 11 and 6 are not printed. By hand, 11/29 = 37.9%, 6/31 = 19.4%, and the Pearson p is 0.111. (3) The 28.3% withdrawal figure is printed as "Seventeen (28.3%)", a number in words, which cannot be bound; 17 of 60 = 28.3% by hand. (4) Six-month weight-for-length means, 0.73 +/- 0.57 against 0.65 +/- 0.38, with printed p = 0.81: the arm sizes for these means are not printed. With 22 and 25 infants, a Welch test gives t = 0.56 (p = 0.58) and a pooled test gives p = 0.57, so the printed value does not reproduce at those sizes, but the n is not printed and the check is not sealed. (5) Text ranges for the proportion with weight-for-length at or above the 75th percentile, 20.7% to 61.1% (intervention) and 34.4% to 64.0% (control), do not match any printed row of Table 2, which gives 25% to 56% (intervention) and 35% to 52% (control). The text value 61.1% equals 11/18, while the Table 2 row for 18 infants prints 10 (56%). The time points and populations behind the text range are not identifiable, so no matched check was sealed. (6) Table 3 p values (for example 0.001 for daily feeds before 6 months): the arm-level n is not printed.

The verdict is FINDING_CONFIRMED on the eleven sealed failures listed above. It states only whether the printed numbers reproduce from one another. It does not assess whether the underlying data are accurate, and it does not address the primary outcome, which is not among the failing checks.
