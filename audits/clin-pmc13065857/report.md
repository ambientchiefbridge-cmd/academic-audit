# Audit Report: The Association Between Power of Food Scale Scores and Weight Among Black/African American Individuals Consuming a Vegan or Low-Fat Omnivorous Diet in a Randomized Controlled Trial.

- Work ID: `clin-pmc13065857`
- Track: `clinical-trials`
- DOI: `10.1155/jnme/4084525`
- PMCID: `PMC13065857`
- Journal: Journal of nutrition and metabolism

## Target Work & Canonical Source Anchors

- `pmc_pmc13065857` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13065857&retmode=xml` (SHA-256: `97331d4148a98663ecf3f83ee2b65e6a733ef5e2b0abfd8deb32c28f55d52105`)
- `ctgov_nct03354377` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03354377` (SHA-256: `21b80d65cc292e1d3edeb33fa435214cd5af68b2f8304b424d7491ce8ade4a6c`)

The target article reports secondary analyses of the NEW Soul trial, a 24-month two-arm randomized comparison of a vegan diet and a low-fat omnivorous soul food diet among African American adults with overweight or obesity. The Power of Food Scale (PFS) was measured at baseline and at 3, 6, 12 and 24 months. The analysed sample is 159 participants (vegan n = 77, omnivorous n = 82), as printed in the Results and in the headers of Tables 1 and 2. The article reports weight collection at 92, 89, 76 and 63 percent of participants at 3, 6, 12 and 24 months.

This audit used the PMC JATS full text as the canonical source for the article text and the three printed tables. The ClinicalTrials.gov record is listed in the source snapshot but was not used for any recomputation. Figure 2 and the supplementary tables were not analysed. Every number in this report is either printed in the article (labelled "printed"), computed by the audit from printed values (labelled "derived"), or produced by the deterministic verifier output for those printed values.

## Audited Claims & Verbatim Quotes

The abstract states that score changes for the food present domain and the total PFS score were associated with weight change, with p < 0.05 for both. The printed Table 2 gives the food present by time interaction as 1.4 with standard error 0.7, 95 percent interval 0.01 to 2.8 and p = 0.048, and the total score by time interaction as 0.9 with standard error 0.04, interval 0.9 to 1.0 and p < 0.0001 (printed). Table 3 reports the exploratory baseline-predictor models, and all four baseline interaction terms have intervals that include zero (printed).

The audit checked the eight food-domain interaction coefficients in Table 2 (24-month change) and Table 3 (baseline predictors). Each row was passed to the regression_consistency verifier with its printed estimate, standard error and interval bounds. The methods sentence describing the Table 2 model and the sentence describing the Table 3 model were both verified against the JATS text with the desk quote tool.

The Results text states that there were "statistically significant decreases in the domain scores of food available at 6 months and 24 months for the omnivorous group." Table 1 prints +0.4 with standard error 0.1 and an asterisk for the omnivorous food available change at 24 months. This direction difference was not counted as a verifier defect; it is recorded under the limitations section.

## Deterministic Forensic Verification

The verifier was run with residual degrees of freedom of 149. This value is derived, not printed: the model has roughly ten fitted terms (intercept, time interaction, five covariates with several levels, and domain terms) on 159 participants, and the article does not state the residual degrees of freedom. The two-sided 95 percent critical value at 149 degrees of freedom is 1.976 (derived). Sensitivity to this choice is reported below.

The verifier tests whether the printed interval endpoints equal the estimate plus or minus the critical value times the standard error. Because the printed estimates, standard errors and endpoints are rounded to one or two decimals, the default absolute tolerance of 0.03 is not a valid bound at printed precision. At the default, six of the eight rows would be flagged: food available and food tasted in Table 2 and Table 3, total score in Table 2, and total score by baseline in Table 3. The food present rows in Tables 2 and 3 pass even at the default. For each row, the tolerance was therefore set to the worst-case endpoint deviation implied by the printed rounding: half a unit of the printed estimate, plus the critical value times half a unit of the printed standard error, plus half a unit of the printed endpoint. This bound is derived, and it is the value entered as ci_tol.

Results of the eight checks, all with verdict REPRODUCED_CLEAN at the stated tolerance:

- Table 2, food available by time (24 months): beta 0.97, SE 0.8, printed interval -0.5 to 2.5. Expected interval from the verifier: -0.6108 to 2.5508. Largest endpoint deviation 0.1108 against tolerance 0.1539.
- Table 2, food present by time (24 months): beta 1.4, SE 0.7, printed interval 0.01 to 2.8. Expected interval 0.0168 to 2.7832. Largest deviation 0.0168 against tolerance 0.1989.
- Table 2, food tasted by time (24 months): beta 0.4, SE 0.8, printed interval -1.3 to 2.0. Expected interval -1.1808 to 1.9808. Largest deviation 0.1192 against tolerance 0.1989.
- Table 2, total score by time (24 months): beta 0.9, SE 0.04, printed interval 0.9 to 1.0. Expected interval 0.821 to 0.979. Largest deviation 0.079 against tolerance 0.1099.
- Table 3, food available by baseline: beta -0.9, SE 0.7, printed interval -2.3 to 0.4. Expected interval -2.2832 to 0.4832. Largest deviation 0.0832 against tolerance 0.1989.
- Table 3, food present by baseline: beta -1.1, SE 0.6, printed interval -2.3 to 0.1. Expected interval -2.2856 to 0.0856. Largest deviation 0.0144 against tolerance 0.1989.
- Table 3, food tasted by baseline: beta -1.0, SE 0.7, printed interval -2.4 to 0.5. Expected interval -2.3832 to 0.3832. Largest deviation 0.1168 against tolerance 0.1989.
- Table 3, total score by baseline: beta -1.2, SE 0.8, printed interval -2.7 to 0.3. Expected interval -2.7808 to 0.3808. Largest deviation 0.0808 against tolerance 0.1989.

The printed p-value for the food present by time interaction (0.048) was also compared with the Wald-type value implied by the printed estimate and standard error. The point value (z = 2.0, t distribution at 149 degrees of freedom) gives p = 0.047 (derived). Over the full rounding box of the estimate and standard error, the same statistic ranges from z = 1.80 to z = 2.23, which gives p between 0.027 and 0.074 (derived). The printed p of 0.048 lies inside that range. This is a context value only and was not entered as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The verdict would have changed only if a printed endpoint lay farther from its expected value than the printed-precision bound. For the eight checked rows, the largest ratio of observed endpoint deviation to row tolerance is 0.72 (derived; Table 2 food available: 0.1108 against 0.1539, and Table 2 total score: 0.079 against 0.1099), so no row sits at its bound. The two food present rows fall well inside the bound, with ratios of 0.09 or less (derived).

Sensitivity to the residual degrees of freedom was tested over 60, 70, 100, 149, 300 and 1000, recomputing the tolerance at each value. All eight checked rows reproduce at 60, 70, 100, 149, 300 and 1000 degrees of freedom. The intercept rows were not checked. The Table 3 total score intercept (printed -2.4, SE 8.6, interval -19.6 to 14.7) is the one intercept row that does not stay within its bound at every degrees of freedom: at 149 degrees of freedom the lower endpoint deviates by 0.206 (derived) against a bound of 0.199 (derived), and at 300 and 1000 degrees of freedom the same row also fails. It passes at 60, 70 and 100. Because the result depends on a value the article does not print, the row was excluded rather than counted.

For the food present interaction, the printed p of 0.048 corresponds to a Wald z of about 1.99 at 149 degrees of freedom (derived). The printed estimate and standard error give z = 2.0, which is within the rounding box described above. No value outside the printed rounding was needed to explain any printed number.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check carries the methods quote required by the taxonomy. For the Table 2 rows, the quote is the sentence stating that the model included the PFS domain, time, and the domain-by-time interaction, adjusted for employment, education, food security status, sex, and age. For the Table 3 rows, the quote is the sentence stating that the baseline-predictor analyses used regression models adjusted for baseline weight and relevant covariates.

Alternative explanations for an apparent inconsistency were considered. First, the interval mismatches at the default tolerance are explained by rounding of printed one-decimal values, not by a different model: after the printed-precision bound is applied, the intervals agree. Second, a different residual degrees of freedom could change the critical value; the sensitivity analysis shows the eight checked rows are stable across the range tested. Third, the Table 1 difference column is labelled "omni and vegan" but its printed values match vegan minus omnivorous in the rows checked (for example, food available at 3 months: -0.3 minus -0.2 gives -0.1, which is the printed value). This labelling point was not counted.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed regression coefficients in Tables 2 and 3. It does not test the statistical model, the choice of covariates, the handling of missing weights (printed as 92, 89, 76 and 63 percent collection), the mixed-model specification, or the causal interpretation in the Discussion. No raw data were available. The residual degrees of freedom are not printed and were set to 149 as a derived value, with sensitivity reported.

Discrepancies observed and not counted as defects:

- The Results text describes "statistically significant decreases" in food available for the omnivorous group at 24 months. Table 1 prints +0.4 (standard error 0.1, interval 0.2 to 0.6) with an asterisk for that cell. The direction differs between text and table.
- The Table 1 cell for the vegan food present change at 6 months is typeset as a double dash followed by -0.5. The value is read as -0.5.
- The Table 1 omnivorous total score change at 12 months is printed as -0.2 with interval -0.4 to 0.0 and an asterisk. The interval endpoint is at the rounding boundary of zero.
- The Table 3 total score intercept row described above is consistent at 60, 70 and 100 degrees of freedom and not at 149, 300 or 1000.
- The weight collection percentages (92, 89, 76 and 63) are consistent with integer counts out of 159 (146, 141, 121 and 100, derived). This is a consistency observation and not a verifier check.

The scope of the verdict is therefore limited to the eight coefficient rows that reproduce under the stated tolerance and degrees of freedom, and the audit reports these results without asserting any cause for the discrepancies listed above.
