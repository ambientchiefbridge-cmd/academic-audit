# Audit Report: Authentic Emotional Displays and Job Burnout Among Preschool Teachers: A Chain Mediation Model of Psychological Capital and Family-Work Conflict

- Work ID: `educ-pmc13113453`
- Track: `education-policy`
- DOI: `10.3390/bs16040483`
- PMCID: `PMC13113453`
- Journal: Behavioral sciences (Basel, Switzerland)

## Target Work & Canonical Source Anchors

- `pmc_pmc13113453` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13113453&retmode=xml` (SHA-256: `5a6f0e8c46a804b1102bd1a3f1435b074cd6573a554e35d1cbe753e4ff8bfd04`)

The article is a cross-sectional survey of 234 preschool teachers in Jiangxi Province, China (Section 2.1, data collected March to June 2023 per Section 2.2). It tests a chain mediation model in which authentic emotional displays relate to job burnout through psychological capital and family-to-work conflict, estimated with structural equation modeling in Mplus with full information maximum likelihood and bootstrapped intervals (Section 2.4). The checked material is Table 1 (means, standard deviations and bivariate correlations), Table 2 (fit of four models), Table 3 (bootstrapped effects), the factor-analysis statistic reported in Section 2.3.3, and the missing-data test in Section 2.4. Figure 1, which shows the standardized path coefficients, was not retrieved as an image, so the path values were checked only against the text and Table 3. No supplementary material is listed in the cached source.

## Audited Claims & Verbatim Quotes

The quotes below were extracted from the cached JATS XML. The source prints minus signs as hyphens, which the checks use as printed.

- Table 1 rows 2 to 7 (correlation block), quoted as one passage. It contains all 21 printed correlations.
- Table 1 footnote: "* p < 0.05, *** p < 0.001."
- Section 2.1: "Participants were 234 preschool teachers (94.4% female)."
- Section 2.3.3: "Confirmatory factor analysis indicated good model fit in the current sample, χ 2 (5) = 9.755, p < 0.001; CFI = 0.99; TLI = 0.98; RMSEA = 0.06; SRMR = 0.02."
- Section 2.4: "Little's Missing Completely at Random (MCAR) test revealed a non-significant result, χ 2 (139) = 160, p = 0.112."
- Table 2 rows for the parallel and pure-chain models, with the printed delta chi-square values (10.78 with df 1, p = 0.001; 38.24 with df 2, p < 0.001).

## Deterministic Forensic Verification

Twenty-five kernel checks were run in the bundle. Twenty-three reproduced and two did not match their printed p level.

- Table 1 correlations (21 checks, one per printed r, each as an `nhst` r-test at N = 234, df = 232, two-tailed): 20 match their printed star level. One does not: tenure with burnout, r = -0.14, is printed with no star, but its two-tailed p is 0.032 (one-tailed 0.016), which earns one star (p < 0.05). At N = 223, which would apply if 4.7% of respondents were missing, the p is 0.037. Allowing for the rounding of r (as small as 0.135), the printed cell matches only at N of 211 or fewer.
- Table 2 chi-square differences (2 checks): the parallel-model difference, 10.78 with df 1, gives p = 0.00103, which matches the printed 0.001. The pure-chain difference, 38.24 with df 2, gives p of about 5e-9, below the printed 0.001.
- Family-to-work conflict factor test (1 check): chi2(5) = 9.755 gives an upper-tail p of 0.083 (0.0822 to 0.0828 over rounding bounds of the statistic). The paper prints p < 0.001. This does not match. The stated conclusion of good fit is still supported, but the printed p is not reproduced.
- Little's MCAR test (1 check): the printed chi2(139) = 160 is an integer, so the true value lies between 159.5 and 160.5, giving p between 0.1024 and 0.1125. The printed p = 0.112 lies inside that range, so the test matches.

Structural model checks by hand (not kernel checks). Chi-square differences in Table 2 match the printed values (see above). The RMSEA values follow from the printed chi-square and df with N = 234: baseline 0.068, parallel 0.071, pure-chain 0.077, reversed 0.068, and the family-to-work CFA 0.064. All round to the printed 0.07, 0.07, 0.08, 0.07 and 0.06. The model df of 117 is reproduced under this specification: 18 observed variables give 171 moments; 54 free parameters come from 30 measurement and variance terms, 6 structural paths, 9 covariate paths to the three endogenous factors, and 9 covariances among exogenous terms.

Table 3 by hand. The total effect equals the direct effect plus the total indirect effect (0.09 + (-0.36) = -0.27). The specific indirect effects sum to the total indirect effect (-0.28 - 0.01 - 0.07 = -0.36). The printed shares are -0.28/-0.36 = 77.8%, -0.01/-0.36 = 2.8% and -0.07/-0.36 = 19.4%. The products of the standardized paths in Section 3.3 reproduce the specific effects to two decimals: 0.49 x -0.57 = -0.28, 0.49 x -0.35 x 0.40 = -0.07, and -0.02 x 0.40 = -0.01. The printed bootstrap intervals are asymmetric and could not be rebuilt, so no kernel check was run on them.

Count and percentage blocks by hand. The education shares (62.4%, 29.5%, 7.7%) sum to 99.6%, which is consistent with one unanswered case out of 234. The female share of 94.4% matches 221 of 234 (94.44%). The tenure mean of 1.43 with 56.0% tenured matches 131 tenured and 99 non-tenured respondents with four cases missing (n = 230): (131 + 2 x 99)/230 = 1.430. The complete-case mean would be 1.44. The rural and urban shares sum to 97.0%, and the head-teacher and assistant-teacher shares sum to 94.0%. Neither block prints a missing count or a total, so both are listed as unsealed below.

Inventory coverage: 47 entries. Every submitted check has an inventory entry with status pass or discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain as printed in Table 3 and Section 3.3. The specific indirect path through psychological capital carries about 78% of the total indirect effect. The serial path through psychological capital and family-to-work conflict carries about 19%. The path through family-to-work conflict alone is near zero.

For the tenure-burnout star, the sensitivity analysis is simple. The two-tailed p is 0.032 at N = 234 and 0.037 at N = 223. Over the rounding of r, the p at N = 234 runs from 0.027 to 0.039. The star would be absent only if N were 211 or fewer (196 or fewer at exactly r = -0.14), which would mean at least 23 respondents (9.8%) missing from this one correlation, against the 4.7% missing data the paper reports overall. For the factor-analysis statistic, the printed p would be below 0.001 only if the chi-square were at least 20.5 at df 5. No other df is printed for this model. The paper does not name a scaled or robust chi-square, so none was substituted.

The printed values and the derived values are labelled in each check's counterfactual summary. Printed values are the table and text entries. Derived values are the p-values, rounding bounds and ratios recomputed here.

## Falsification Checks & Alternative Explanations

The paper does not state whether the Table 1 correlations are one- or two-tailed. Two-tailed is the usual convention for Pearson correlations and was used for the checks. Both tails were computed. The tenure-burnout star is expected under either tail. For the correlation r = 0.11 (two rows), the one-tailed p is 0.047 and the two-tailed p is 0.093; the printed unstarred cell is consistent with the two-tailed convention only, and this is recorded rather than sealed.

A multiple-comparison correction does not explain the tenure-burnout cell. Under a Bonferroni correction over 21 correlations, the threshold is 0.0024. The printed family-to-work conflict and education correlation, r = 0.15 with p = 0.022, carries a single star, so the table does not apply a correction across its cells. The paper does not state any correction.

Sample size: the correlations use N = 234 from Section 2.1. The paper does not print a per-correlation n. Using N = 223 leaves both printed findings unchanged. The tenure-burnout finding depends on the sample size not falling to 211 or below for that pair, and the paper gives no sign that it does.

The factor-analysis finding does not depend on the sample size, because the chi-square test is stated with df 5 and the printed value is 9.755.

The reversed model in Table 2 has the same chi-square and df as the baseline. This is consistent with an equivalent-model reading and is not a finding.

## Limitations & Scope of Verdict

Sealed findings: two. Both print p or star levels that differ from the printed statistic under the paper's own stated tests and sample size. Neither affects the mediation estimates in Table 3, which use bootstrapped intervals rather than the printed p values.

Unsealed items, with reasons:

- Discussion (Section 4) states that the association "became nonsignificant" once psychological capital and family-to-work conflict were included. Table 3 gives the total effect as significant (CI [-0.49, -0.04]); the nonsignificant estimate is the direct effect (CI [-0.12, 0.29]), as Section 3.3 states. The sentence does not match the printed quantities, but no matched-quantity kernel check compares total and direct effects, so it is listed rather than sealed.
- Rural and urban shares (67.9% and 29.1%, sum 97.0%) and teaching-role shares (63.7% and 30.3%, sum 94.0%): the blocks can be left unanswered, and the paper prints no missing count or total for them.
- Table 3 bootstrap intervals: asymmetric and not reproducible from the printed standard errors.
- Figure 1 path values: the figure image was not retrieved.
- Harman single-factor test (19 components; first component 22.157%): needs the item correlation matrix, which is not printed.
- Ethics protocol dated 4 July 2025 against data collection March to June 2023 (Sections 2.2 and the IRB statement). This is a reading point, not a statistical quantity.
- The Methods describe the Maslach Burnout Inventory with a 1 to 5 rating scale, while the instrument's published response scale differs. This is a measurement description and was not checked against the instrument.
- Covariate coefficients other than teaching experience are not printed; their nonsignificance was not checked.

No supplementary material was retrieved. The verdict is limited to the printed tables, text and statistics of the cached JATS XML.
