# Audit Report: What does plasma CRP tell us about peripheral and central inflammation in depression?

- Work ID: `psyc-pmc6291384`
- Track: `psych-behavior`
- DOI: `10.1038/s41380-018-0096-3`
- PMCID: `PMC6291384`
- Journal: Molecular psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc6291384` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6291384&retmode=xml` (SHA-256: `d0bbbb8f0717de9f27089b704a0003218bb2015ebff4c146f114274b6461b56f`)

The article reports a cross-sectional study of medically stable, currently unmedicated adult outpatients with major depressive disorder. Plasma was collected from 89 participants and cerebrospinal fluid (CSF) from 73 of them. The design measured high-sensitivity CRP in plasma and CSF, interleukin-6, tumour necrosis factor, interleukin-1beta, and their soluble receptors or antagonists in both compartments, and related these to depressive symptom scales. The analyses are Pearson or Spearman correlations (Table 2), a general linear model comparing patients with high (>3 mg/L, n=18) and low (<=3 mg/L, n=55) plasma CRP, principal components analysis of CSF markers, and logistic regression for high anhedonia.

The audit used the JATS full text deposited in PubMed Central. The two tables and the running text were read in full from the XML; figure images were not examined. The supplementary tables (Supplementary Tables 1 to 4) and supplementary figures (Supplementary Figures 1 to 3) were not retrieved, so any statement that depends on them is not tested here.

## Audited Claims & Verbatim Quotes

The claims tested are the printed p-values and effect statistics in the Results, and each cell of Table 2. Seven checks failed recomputation and are sealed. Each quote below is verbatim from the JATS source.

1. Results, cytokine Z scores: "in both plasma (F(1,82)=7.10, p<0.001) and CSF (F(1,64)=2.87, p=0.016; Figure 2a,c )".
2. Results, anhedonia: "higher plasma CRP also predicted high anhedonia by logistic regression (OR=1.49; 95%CI=1.07,2.87; p=0.044)".
3. Table 2, plasma-by-CSF block, IL-1beta row: "IL-1β 0.003 † (0.878) −0.056 † (0.640)".
4. Table 2, plasma-by-CSF block, IL-1ra row: "0.235 † (0.056)".
5. Table 2, CSF-by-CSF block, IL-6sr row: "0.218 (0.070)".
6. Table 2, CSF-by-CSF block, sTNFR2 row: "0.249 (0.038)".

The stated degrees of freedom for the n=73 sample come from the Results sentence "there was a strong correlation between plasma CRP and CSF CRP (r=0.855, df=71, p<0.001)". The Methods state that associations were "assessed using Pearson’s r or Spearman correlation coefficient where indicated", and the Table 2 footnote marks Spearman coefficients with a dagger: "† Spearman’s rho."

## Deterministic Forensic Verification

Statistics were recomputed with two-tailed p-values from the printed statistic and the printed or stated degrees of freedom. Correlation p-values used the t transformation with n-2 degrees of freedom. F p-values used the F survival function with df1 = 1. The p-values were compared with the printed value after allowing half a unit of the last printed digit, and the printed statistic was also varied by half a unit of its own last digit.

Table 2 was run cell by cell. It holds 91 cells: 21 in the plasma block (n=89), 49 in the plasma-by-CSF block, and 21 in the CSF block, all with the n=73 or n=89 stated in the block headers. Of these, 84 reproduce their printed p within rounding at the printed n. Seven do not: four are sealed as failures and three reproduce only at a smaller sample size that the Methods allow (listed under falsification). The cells with printed p between 0.040 and 0.060 that reproduce are: CSF IL-6sr by plasma CRP 0.232 (0.048), CSF sTNFR2 by plasma IL-6sr 0.238 (0.043), CSF IL-1ra by plasma TNF 0.230 (0.051), and plasma TNF by IL-1beta 0.217 (0.041). CSF sTNFR2 by CSF TNF 0.233 (0.049) is also near the threshold; it is listed under unsealed cells.

The text statistics run were nine, and all nine reproduce within printed precision. Five are sealed as clean checks: t(71) = -0.216, p = 0.829 (recomputed 0.8296); F(1,72) = 4.34, p = 0.041 (0.0408); F(1,45) = 4.90, p = 0.032 (0.0320); Spearman rho = 0.265 with df 56, p = 0.044 (0.0444); and OR = 1.75 (1.03 to 2.98), p = 0.040 (Wald p 0.039, range 0.037 to 0.041). Four are not sealed: r = 0.40 with df 44, p = 0.006 (0.0059), because the text does not name Pearson or Spearman for it; r = -0.009, p = 0.942, because no sample size is printed for that coefficient (n=73 gives 0.936 to 0.943); the component variances 31.86 + 26.42 + 18.74 = 77.02%, which is an arithmetic sum rather than a test; and r = 0.855 with df 71, which supplies the df used for the n=73 sample.

Table 1 count and percentage items were five and all reproduce at N=89: males 31 gives 34.8%, printed 35; Caucasian 38 gives 42.7%, printed 43; African American 51 gives 57.3%, printed 57; 38 + 51 = 89; ATQR 33 gives 37.1%, printed 37.1. The Caucasian and African American rows, which together sum to N, are sealed as one clean contingency check. The male and ATQR rows print a single group count each, so a rectangular contingency table cannot be formed from them; they are recorded here and not sealed. Means and standard deviations cannot be recomputed from the printed summaries.

Thirteen checks are sealed: seven discrepancies, listed below, and six clean checks (five text statistics and the Table 1 race row). The discrepancies are listed with the verdict code returned by the kernel.

- `chk-f-1-82-p-lt-0001`: F(1,82) = 7.10 with printed p < 0.001. Recomputed p = 0.00928. Verdict MINOR_NHST_DRIFT. Does not affect the headline; tier 2.
- `chk-f-1-64-p-0016`: F(1,64) = 2.87 with printed p = 0.016. Recomputed p = 0.0951. Verdict DECISION_P_MISMATCH. Does not affect the headline; tier 2.
- `chk-or-1-49-ci-midpoint`: OR = 1.49, 95% CI 1.07 to 2.87, printed p = 0.044. Log-scale midpoint 1.752. Verdict RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY. Headline impact unclear; tier 1.
- `chk-table2-il1b-csfcrp-rho`: r = 0.003, df 71, printed p = 0.878. Recomputed p = 0.980. Verdict MINOR_NHST_DRIFT. Does not affect the headline; tier 3.
- `chk-table2-il1ra-csfstnfr2-rho`: r = 0.235, df 71, printed p = 0.056. Recomputed p = 0.0454. Verdict DECISION_P_MISMATCH. Does not affect the headline; tier 2.
- `chk-table2-csf-il6sr-il6`: r = 0.218, df 71, printed p = 0.070. Recomputed p = 0.0639. Verdict MINOR_NHST_DRIFT. Does not affect the headline; tier 3.
- `chk-table2-csf-stnfr2-il6`: r = 0.249, df 71, printed p = 0.038. Recomputed p = 0.0336. Verdict MINOR_NHST_DRIFT. Does not affect the headline; tier 3.

The two F checks and the odds-ratio check are the only sealed failures that bear on a claim in the Results or Discussion. None of the three statistics is cited in the abstract. The odds ratio supports a Discussion statement, so its headline impact is recorded as unclear. The F tests are recorded as not affecting the headline, because a misprinted numerator df is the likely cause (see the next section). The four Table 2 checks concern cells the text does not cite.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the F test with df (1,64), the printed p of 0.016 would be reproduced by F = 6.12. For the F test with df (1,82), the printed bound p < 0.001 would be reproduced by F = 11.65. These are the values the printed p-values imply; the printed F values are 2.87 and 7.10.

The most likely source of both F mismatches is the numerator df. The paper measures six cytokines and receptors or antagonists in each compartment. With 6 numerator df, F(6,82) = 7.10 gives p = 0.000004, and F(6,64) = 2.87 gives p = 0.0154 (0.0152 to 0.0155 over the rounding of F). Both match the printed p < 0.001 and p = 0.016 within rounding, and 82 equals 89 - 6 - 1. That pattern is what a multivariate test of six markers would print. The paper prints df1 = 1 in both places and does not describe a multivariate test, so the printed statistics are inconsistent as published, but the group differences may well stand.

With the printed numerator df of 1, no denominator degrees of freedom reproduces either F p-value. For F = 2.87 with one numerator degree of freedom, the recomputed p ranges from 0.151 at df2 = 5 down to 0.0902 as df2 grows without limit, and equals 0.0951 at df2 = 64. For F = 7.10, the recomputed p ranges from 0.0077 as df2 grows without limit to 0.0093 at df2 = 82. The minimum over all denominator degrees of freedom therefore stays above the printed value in both cases.

For the odds ratio, the printed interval (1.07, 2.87) is centred on 1.752 on the log scale, not on 1.49. Read as a Wald interval, the standard error is 0.2517 and the implied two-sided p is 0.113 (range 0.108 to 0.119 over the printed rounding). Substituting the log-midpoint ratio 1.75 gives p = 0.026. The printed p of 0.044 is not the value implied by the interval under either ratio.

For the four sealed correlations, the value of r that reproduces the printed p at n=73 is 0.018 for the CSF IL-1beta by plasma CRP cell (printed r 0.003), 0.225 for the CSF IL-1ra by plasma sTNFR2 cell (printed r 0.235), 0.213 for the CSF IL-6sr by IL-6 cell (printed r 0.218), and 0.243 for the CSF sTNFR2 by IL-6 cell (printed r 0.249). The first implies a very different coefficient from the one printed; the other three imply coefficients within about 0.01 of the printed values.

## Falsification Checks & Alternative Explanations

Alternatives were tested on each sealed check. One reproduces printed values: a numerator df of 6 in place of the printed 1 for the two F tests, described above. It contradicts the printed df, so the two checks stay sealed as reporting errors. No alternative tested reproduces the other five.

- Denominator degrees of freedom. For the F tests at the printed df1 of 1, every df2 was considered and none reproduces the printed p (above). The text gives group sizes of 18 and 55, a total of 73, which for a two-group model implies df2 of 71, while the printed df2 values are 82 and 64. The df mismatch is recorded, and it fits the six-marker reading above better than a single-outcome comparison.
- Pairwise exclusions in Table 2. The Methods state that extreme values were excluded, and the Results give the counts, with one CSF value each excluded for IL-6, IL-1beta, IL-6sr and sTNFR2, and two for CRP and IL-1ra. For the sealed CSF-by-CSF cells (IL-6sr by IL-6 and sTNFR2 by IL-6), the sample size can be 71, 72 or 73, and the p values at those sizes are 0.0672 to 0.0684, 0.0652 to 0.0665 and 0.0633 to 0.0645 for the first cell, and 0.0359 to 0.0367, 0.0346 to 0.0353 and 0.0333 to 0.0340 for the second. The printed p-values are reproduced only at n = 70, which needs a third excluded value that is not stated, so they are sealed.
- CSF IL-1ra by plasma sTNFR2. Two CSF IL-1ra values and no plasma sTNFR2 values are stated as excluded, so the admissible sample sizes are 71 to 73, with recomputed p of 0.0485, 0.0469 and 0.0454. None reproduces 0.056, which would need n near 67.
- Spearman versus Pearson. The Table 2 footnote names Spearman’s rho for daggered cells. The recomputation applies the same t-based formula to both. An exact rank-based p-value was not computed for the Spearman cells; this is the one assumption on which the two sealed Spearman cells rest. For r = 0.003, any rank method gives p close to 1.
- Tails. Both tails are stated in the Methods: "Tests of significance were two-tailed, conducted in IBM SPSS Statistics 24". The F values are one-sided by construction, and the recomputation uses that form.
- Multiple-comparison correction. The Methods apply the Benjamini-Hochberg procedure to the correlations. A correction raises the p-value, so it cannot turn 0.095 into 0.016 or 0.0454 into 0.056.
- Covariate-adjusted models. The text states that the F comparisons were run "with and without covariates" and that significance "remained significant when controlling for clinical covariates". The adjusted models are not printed with their statistics, so they cannot be tested. The unadjusted F values printed alongside them still fail at their printed df.
- Mplus-style z for the odds ratio. The z from (OR - 1)/(OR x ln(U/L)/3.92) gives z = 1.31 and p = 0.191. The paper names IBM SPSS, not Mplus, so this form is not the stated method, and it also does not reproduce 0.044.

Unsealed cells and statements, with the reason each is not sealed:

- Table 2, CSF IL-6sr by CSF TNF (printed r 0.131, p 0.274), CSF sTNFR2 by CSF TNF (printed r 0.233, p 0.049) and CSF IL-1ra by CSF TNF (printed r 0.111, p 0.358). Recomputed p at n=73 is 0.269, 0.047 and 0.350. Each printed p is reproduced at a sample size implied by the stated exclusions (n=72, 72 and 71 respectively), so the result depends on a pairwise sample size that is not printed.
- Behavioural correlations in the Results, which print no sample size: r = 0.255, p = 0.033 (n=73 gives 0.030; n=70 gives 0.033); r = 0.250, p = 0.037 (n=73 gives 0.033; n=70 gives 0.037); r = 0.266, p = 0.026, described as a regression coefficient with no df (n=70 gives 0.026); r = 0.236, p = 0.045 (n=73 gives 0.044 to 0.045, consistent); r = 0.301, p = 0.010 (n=73 gives 0.0097, consistent); r = 0.349, p = 0.002 (regression; no df printed). The first three are consistent with n=70 and not with n=73, but the sample size is not printed, so they are not sealed.
- Plasma CRP by CSF CRP with df 84 for the immunoturbidometric versus electrochemiluminescence comparison (r = 0.950). Df 84 implies 86 pairs, against 89 plasma participants. The pairwise exclusions are not stated for this comparison, so it is not sealed.
- Text sentence "CRP in CSF ... (r=0.297 to 0.442, all p<0.01)". Table 2 prints p = 0.011 for r = 0.297. This is a wording-level difference between a summary and a table cell and is not sealed.
- Text sentence on TNF and IL-1ra correlations, "all r=0.232 to 0.522". Table 2 prints TNF by sTNFR2 at r = 0.554 and TNF by IL-1beta at r = 0.217 (p = 0.041). The summary range does not cover these cells. Not sealed, for the same reason.
- Table 2, CSF TNF row: the value -0.209 (0.076) appears twice, for CSF TNF by plasma TNF and CSF TNF by plasma IL-1beta. Both reproduce at n=73. The repetition is noted as a possible copying issue; it is not a failed check.
- Table 2, CSF IL-6 by plasma IL-1ra prints "0.067 † 0.574" without parentheses around the p-value. The value is read as p = 0.574, which reproduces.
- Table 1, CSF sTNFR2 is printed as 0.119 ± 0.597, a standard deviation more than five times the mean. The label "L-1β" is printed for CSF IL-1beta. Means and standard deviations are not recomputable, so these are recorded only.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of seven sealed discrepancies. The overall headline impact is recorded as unclear because of the odds-ratio check. It is limited to recomputation of printed statistics from the JATS text. No raw data, supplementary tables or figure images were available, and the figure-based statements were not tested. The row and column orientation of the plasma-by-CSF block in Table 2 was taken from the printed headers (rows are CSF markers, columns are plasma markers), since the table text in the source is partly flattened. The sample size for each Table 2 cell is taken as printed in the block header, and the exclusions described in the Methods are used only to bound the alternatives.

The check set is limited to the deterministic statistics that the kernel can test. Statements about study design, measurement validity, confounding and causal interpretation are outside scope. Neither the adjusted models nor the sex-stratified analyses could be recomputed from printed values, so those statements are not tested.

Checks: thirteen sealed, seven discrepancies and six clean. Table 2: 91 cells run, 84 reproduced, 4 sealed as discrepancies, 3 unsealed. Text: nine statistics run, nine reproduced, five sealed clean. Table 1: five items run, five reproduced, one sealed clean. Inventory entries: 34.
