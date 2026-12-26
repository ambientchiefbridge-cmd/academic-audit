# Audit Report: Borderline Personality Disorder Symptoms in College Students: The Complex Interplay between Alexithymia, Emotional Dysregulation and Rumination

- Work ID: `educ-pmc4922551`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0157294`
- PMCID: `PMC4922551`
- Journal: PLoS ONE (2016)

## Target Work & Canonical Source Anchors

- `pmc_pmc4922551` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4922551&retmode=xml` (SHA-256 as recorded in the source snapshot of this bundle)

The target is a cross-sectional survey of 2,261 students recruited from 28 Australian universities. Measures were the Borderline Symptom List (BSL-23), a behaviour checklist, the Ruminative Thought Style Questionnaire, the Toronto Alexithymia Scale and emotion-regulation scales. The analysis uses the PROCESS macro with 5,000 bootstrapped resamples and bias-corrected 95% confidence intervals, as the Methods state. The printed content used here is two tables with descriptive statistics, correlations and a regression, plus Results text.

The canonical source is the JATS XML of the article. Table 1 gives percentages of behaviours by group and gender, with a footnote giving the group sizes: 197 above the BPD cut-off and 2,064 below it. Table 2 gives means, SDs and correlations. Table 3 gives unstandardised coefficients, standard errors, bias-corrected intervals, R-squared and F. The supplementary dataset named in the Methods (a Figshare deposit) was not retrieved. No figure in the cached source was read.

## Audited Claims & Verbatim Quotes

The Results state that "Of the sample, 8.1% (n = 197) met the diagnostic cut-off for BPD", and that the cut-off group is "predominantly represented by females (77%, n = 150)". The Results also report "t (2013) = 2.86, p = .020" for a gender difference in BPD behaviours, and "t (2165) = 1.94, p = .052" for a gender difference in symptoms. In the Results, males with the disorder are described as "aggression 25%, self-harm 25%". Table 1 prints 27.3 for males above the cut-off engaging in self-harm.

The Methods state that the sample was "A sample of 2261 college students", with "1642 women, 616 men, and 3 gender neutral" participants. The Table 1 footnote gives "Participants (n = 2064) with mean score < 2 on BSL-23".

## Deterministic Forensic Verification

Six checks are sealed as failing kernel checks, and the overall verdict is FINDING_CONFIRMED.

1. Gender difference in BPD behaviours. The printed statistic t(2013) = 2.86 gives a two-tailed p of 0.0043 (derived). The printed p is .020. The check is nhst with test type t and df 2,013.
2. Prevalence of the BPD cut-off. 197 of 2,261 is 8.71% (derived), against the printed 8.1%. Checked with contingency, one cell, denominator 2,261.
3. Female share of the cut-off group. 150 of 197 is 76.14% (derived), against the printed 77%. Checked with contingency, denominator 197.
4. Males' self-harm. The Results text gives 25%; Table 1 prints 27.3. The difference is 2.3 points (derived). Checked with the matched mode of claim_consistency; the tolerance is 0.55 (derived).
5. Table 3, Age row. B = -.02 with SEB = .08 gives a 95% interval of about -.18 to .14 (derived), against the printed -.04 to -.01. The printed width implies a standard error near .008.
6. Table 3, Gender row. B = -.01 with SEB = .14 gives about -.28 to .26 (derived), against the printed -.37 to -.01. The printed width implies a standard error near .09, and the printed midpoint is -.19.

Rows run and sealed. Nhst on the printed t statistics: 2 run; one failing (sealed), one inside rounding (t = 1.94 at two decimals gives p between 0.0519 and 0.0531, derived, which includes the printed .052). Contingency on percentages in the Results: 2 run, both failing (sealed). Text against Table 1: 1 claim run (sealed). Table 3 rows, B and SEB against the interval: 13 run, 11 inside rounding and 2 failing (sealed). Sealed checks: 6. Other checks were listed in the inventory and left unsealed, as described below.

Results that reproduce within rounding are not sealed. The BPD sub-diagnostic share 22.5% (n = 509 of 2,261) reproduces to one decimal (derived 22.51%). The female share of the sub-diagnostic group, 72% of 509 (367 / 509 = 72.10%, derived), reproduces. The Table 1 self-harm figure for females (38.0) matches the text's 38%. The Table 1 values 12.2, 9.1, 4.7, 4.9, 43.9, 43.6, 52.2, 46.9 and 41.3, 33.4 match the Results text where the text gives them. The sample gender counts sum to the stated total (1,642 + 616 + 3 = 2,261, derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The percentage and p-value gaps are small in size. The BPD prevalence gap is 0.6 percentage points, and the printed 8.1% implies a count of about 183 (8.1% of 2,261 is 183.1, derived; 183 / 2,261 = 8.09%). The female share gap is 0.86 points, and the printed 77% implies 152 of 197 (152 / 197 = 77.16%, derived), against the printed 150. The gender difference gap is 0.016 in p (0.020 printed, 0.0043 derived), and the printed t gives p = .004. The self-harm gap is 2.3 points (27.3 in Table 1 against 25 in the text).

Rounding bounds. Each printed percentage has half a unit of rounding at its printed decimals: 0.05 for 8.1%, 0.5 for 77%, and 0.05 for 27.3%. The text value 25% carries 0.5. The matched check combines 0.5 and 0.05 into 0.55 (derived). The t statistic 2.86 has a half-unit of 0.005; over that range, the two-tailed p runs from about 0.0042 to 0.0044 (derived), still far from .020. The t = 1.94 p = .052 result is inside its range, and is not sealed.

What the gaps do not change. The significance decision for the gender difference at alpha .05 is the same under either p value, since both are below .05. The ordering of the behaviour prevalence by group is unchanged. The correlations and the symptom, rumination and alexithymia coefficients do not depend on any sealed value. Age and gender are covariates.

## Falsification Checks & Alternative Explanations

For the t test, the paper names no covariate adjustment for this comparison. An adjustment would change the printed t and not the mapping from t and df to p, so the mismatch is between two printed values. A one-tailed reading gives p = 0.0021 (derived), which also does not reproduce .020.

For the prevalence and female share checks, the paper states the group sizes, and the Table 1 footnote gives 2,064 below the cut-off, so 197 + 2,064 = 2,261 (derived). No missing-data footnote for the cut-off group was printed. A denominator of 195 would make 150 / 195 = 76.9%, which rounds to 77%, but the paper does not print a group of 195, so this reading was not adopted.

For the self-harm comparison, the aggression figure in the same sentence (25%) matches Table 1 (25.0), and the self-harm figure does not. No other printed row or column gives 25 for males above the cut-off in self-harm.

For the two Table 3 rows, the Methods name bias-corrected bootstrap intervals, which need not be symmetric about B. That does not close the gaps. The other 11 rows match B plus or minus 1.96 standard errors within rounding, so the table's intervals follow its standard errors. For Age, no 95% interval of width .03 fits a standard error of .08, and B/SEB of 0.25 does not fit the printed p < .05 star. For Gender, the printed interval has B at its upper end and a width of 2.6 standard errors, where 3.9 is expected. A dropped zero (.008) in the Age row would close that row; the paper does not state it.

Unsealed items, with the reason each is not sealed:

- Table 3 R-squared .33 and F = 47.53. The df are not printed. From R-squared .33 with 13 listed predictors and N = 2,261, F(13, 2,247) would be about 85 (derived, range 83 to 87). The model sample size is not stated for the bootstrapped model, so the df cannot be fixed. Listed as inconclusive.
- Table 2 correlation stars. Pairwise sample sizes are not printed, so the star thresholds cannot be tested against a stated N. Not sealed.
- Mediation and moderation results. Indirect effects and their bootstrap intervals are described in the Results but not printed in the cached tables. Not testable from the cached source.
- Table 1 cell percentages other than those quoted in the text. No cell counts are printed. Not sealed.

Rows run: 6 sealed checks plus about 12 text and table comparisons that reproduce or sit inside rounding. The verdict covers the printed values in the cached source only.

## Limitations & Scope of Verdict

The verdict covers printed arithmetic in the Results text and Tables 1 to 3. It does not test the bootstrap mediation analysis, which needs the raw data. The Figshare dataset named in the Methods was not retrieved, so no re-analysis of raw responses was possible. The findings concern printed values only. They do not establish how any value was produced. The six sealed items do not affect the paper's main conclusions, as stated in the headline note.
