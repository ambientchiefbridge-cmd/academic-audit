# Audit Report: Association Between Lifetime Hallucinogen Use and Valvular Heart Disease: Findings from the All of Us Research Program.

- Work ID: `nutr-pmc13220840`
- Track: `nutrition-epi`
- DOI: `10.1080/02791072.2026.2673845`
- PMCID: `PMC13220840`
- Journal: Journal of psychoactive drugs

## Target Work & Canonical Source Anchors

- `pmc_pmc13220840` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13220840&retmode=xml` (SHA-256: `5756c481ce0e922e78421941a32977bb163e6750f34b42fede588c4e726a776b`)

The target is a 2026 cross-sectional analysis of 286,842 adults in the NIH All of Us Research Program who completed the Lifestyle survey. Lifetime hallucinogen use was taken from a single survey item, and valvular heart disease (VHD) from electronic health record SNOMED codes. The main result is an adjusted odds ratio (aOR) of 1.08 for VHD with hallucinogen use, reported as 95% CI 1.01 to 1.55 with p = .017. The paper reports 37,919 users (13.2%) and 248,923 non-users. The canonical source is the JATS XML retrieved from PubMed Central. The single supplementary file, Supplemental Table S1, was not downloaded. The figure image was not read. Crossref and the precheck found no retraction, correction or public scrutiny notice for this article.

## Audited Claims & Verbatim Quotes

The audit tested the counts and percentages in Table 1, the unadjusted odds ratio in Table 2, and the centring of every ratio confidence interval in Tables 2 and 3 against its printed ratio. The headline claim appears in the abstract, the Results and the footnote to Table 3 in identical form: the final model gives aOR = 1.08, 95% CI 1.01 to 1.55, p = .017. The Table 3 footnote reads "was consistent in the full model (aOR = 1.08, 95% CI: 1.00–1.16, p = .044) and final model (aOR = 1.08, 95% CI: 1.01–1.55, p = .017)." The Methods state: "We reported adjusted odds ratios (aORs) with 95% confidence intervals (CIs) and corresponding p-values." They do not name the interval method (Wald, profile likelihood or bootstrap).

The sample flow was also checked. The text states 413,457 enrolled, 409,123 completing the Lifestyle survey (99.0%), 4,334 excluded, 9,755 excluded for congenital heart disease, rheumatic heart disease or Marfan syndrome, and 112,526 excluded for missing sociodemographic variables, leaving 286,842. These figures chain exactly.

## Deterministic Forensic Verification

The kernel check run is `table_ratio_and_subgroup` in `log_ratio_ci_midpoint` mode for the headline row (Table 3, hallucinogen use). The printed ratio is 1.08 and the printed interval is 1.01 to 1.55. The geometric midpoint of that interval is sqrt(1.01 x 1.55) = 1.251, and the rounding bounds give 1.246 to 1.256. The printed ratio lies far outside that range. Checked against the printed p-value, the interval is also inconsistent: with OR 1.08 and p = .017, the implied 95% interval is 1.014 to 1.150, and across the rounding bounds of the ratio and p it spans 1.14 to 1.16. The printed upper limit of 1.55 therefore cannot hold alongside the printed p-value. The check is sealed as `chk-1`. Its verdict is RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.

Table 1 was recomputed in full: 41 rows, each with three cells (total, no lifetime use, lifetime use), giving 123 percentage cells. Each cell was divided by its column n (286,842, 248,923 or 37,919) and rounded half-up to the printed decimal. All 123 reproduce. Every block of counts sums exactly to its column total (sex, race, marital status, income, insurance, education and each substance and condition row pair). The closest case is the 'Employed' row for lifetime users, 19,851 / 37,919 = 52.351%, which rounds to the printed 52.4 by 0.001 percentage points. It reproduces, and it is noted here because it sits at the rounding boundary.

The unadjusted hallucinogen odds ratio was recomputed from the Table 1 counts: 1,370 VHD cases among 37,919 users and 11,683 among 248,923 non-users. The OR is 0.761 with a Wald 95% CI of 0.719 to 0.806, which rounds to the printed 0.76 (0.72 to 0.81). The z statistic is -9.38, with p below .001, matching the printed value. This row reproduces.

Across Tables 2 and 3, 70 ratio rows were scanned (36 in Table 2, 34 in Table 3). Sixty-five lie within rounding tolerance of the centre of their printed interval. Five do not: the hallucinogen row in Table 3 (chk-1), and four small-group rows whose midpoints sit 0.01 to 0.02 from the printed ratio: Table 2 'Other' sex (1.33, 1.10 to 1.58, midpoint 1.318), Table 2 'Unknown' insurance (0.24, 0.14 to 0.36, midpoint 0.225), Table 3 'Other' sex (1.28, 1.04 to 1.55, midpoint 1.270) and Table 3 'Unknown' insurance (0.74, 0.45 to 1.15, midpoint 0.719).

Row counts: 123 Table 1 cells run, 123 pass; 70 ratio intervals compared, 65 centred within rounding, 4 off centre but inside the kernel tolerance, 1 sealed (chk-1); the unadjusted Table 2 row was recomputed and passes. Checks sealed: 1 (chk-1), which is the sole kernel run with a failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the upper limit were 1.15, the printed interval would be 1.01 to 1.15. Its geometric midpoint is 1.078, which rounds to the printed 1.08, and the implied p-value is about .02, consistent with the printed .017 at the rounding bounds. The full-model footnote gives an upper limit of 1.16, which is also consistent with the final model's ratio and p-value. Changing one digit, from "1.55" to "1.15", would close the check; the audit does not assert that this is the correct value, and it is derived rather than printed. Under the printed values, the midpoint is 1.251, so the gap to 1.08 is 0.171 on the ratio scale.

Sensitivity of the headline: the direction of the association (ratio above 1) and its statistical significance (interval excluding 1, p below .05) both hold under either reading, so the decision that the association is significant does not change. The width and upper bound of the reported interval do change, and the abstract reports that upper bound. The headline is therefore marked unclear. The text does not state which printed value is wrong.

## Falsification Checks & Alternative Explanations

Three alternatives were tested before the check was sealed. First, a profile-likelihood or exact interval would be asymmetric on the log scale, but at 1,370 VHD cases among 37,919 users the asymmetry is small, far too little to move a midpoint from 1.08 to 1.25. Second, a different ratio scale (for example a risk ratio) does not apply, because the paper reports odds ratios from logistic regression. Third, a rounding error in the printed limits cannot reach the discrepancy, because the geometric midpoint with the 0.005 rounding bounds on each limit stays between 1.246 and 1.256.

The four small-group rows do not fail the kernel, so they are not sealed. The kernel asks for an offset above 3% of the ratio (and above 0.0125) together with an offset of at least 0.35 standard errors on the log scale. None of the four meets both conditions; the largest, 0.24 (0.14 to 0.36), is offset by 0.28 standard errors. In all four the lower arm is the longer one on the log scale, which is the pattern a profile-likelihood interval gives for a small group; the interval method is not stated. In the hallucinogen row the upper arm is the longer one, by 0.361 to 0.067, so the same explanation does not fit it. The hallucinogen row is different: no asymmetric method at this sample size can produce a midpoint of 1.25 while the printed p-value is .017 and the lower limit is 1.01.

The paper states that it adjusted for sociodemographic variables and health conditions, and it reports a stepwise AIC selection that removed cannabis and other illicit substances from the final model. The Table 3 footnote reports both the full model (1.00 to 1.16, p = .044) and the final model (1.01 to 1.55, p = .017). The full-model interval passes the midpoint test, and its p-value is consistent with its interval within rounding. That is the main evidence that the final-model upper limit is the mis-printed value, but the audit does not know which value the authors intended.

The 112,526 participants excluded for missing sociodemographic variables are disclosed in the Methods and the Limitations. The exclusion is applied before modelling and is disclosed, so it changes the analytic sample but does not change how the printed interval is constructed from the model.

## Limitations & Scope of Verdict

The audit covers the cached JATS XML for PMC13220840. The supplementary file (Supplemental Table S1) was not downloaded, and the figure image was not read. The model-based quantities that the paper derives from R output, such as the full correlation structure and the AIC selection path, cannot be recomputed from the printed text. The audit therefore tests only printed counts, printed ratios, printed intervals and printed p-values.

The verdict is limited to one sealed finding: the printed 95% interval of the headline aOR is inconsistent with its printed ratio and p-value. The audit does not state whether the authors' conclusion is correct, and it does not assess the causal claims, the choice of confounders or the interpretation of the smoking result. Four small-group intervals are left unsealed because they are inside the kernel tolerance.
