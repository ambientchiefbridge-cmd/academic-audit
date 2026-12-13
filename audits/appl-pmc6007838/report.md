# Audit Report: Geographic and sociodemographic variation of cardiovascular disease risk in India: A cross-sectional study of 797,540 adults.

- Work ID: `appl-pmc6007838`
- Track: `applied-econ`
- DOI: `10.1371/journal.pmed.1002581`
- PMCID: `PMC6007838`
- Journal: PLoS Medicine (2018)

## Target Work & Canonical Source Anchors

The target is a 2018 cross-sectional study of cardiovascular disease risk across Indian districts, using individual survey records and district-level wealth and urbanisation measures. The regression outputs are in Tables 3, 4, and 5, and the sample description is in Table 2.

The canonical source is the PMC JATS full-text XML, listed in the anchor block of the proof bundle with its SHA-256 digest. The full text contains five tables and eight figures. The figures were not read as data in this audit, and no value was taken from a figure image. The supplementary files that the precheck located were not retrieved, so no value from them is used.

The sample sizes used below are printed values: 420,691 females and 376,849 males in Table 2, and 419,478 females and 375,642 males in the regression column headers of Table 5. Derived values are labelled as derived.

## Audited Claims & Verbatim Quotes

Two kinds of printed values were recomputed. The first is the age-group block of Table 2, where each sex's nine age-group counts and their printed percentages were checked against the printed sex-specific sample size. The second is the p value of three coefficients whose 95% confidence intervals are printed: the urban district wealth quintile 3 coefficient in Table 3 (printed 2.10, interval -0.24 to 4.45, p = 0.079), the male all-covariates high-school coefficient in Table 5 (printed 0.54, interval 0.01 to 1.07, p = 0.047), and the female all-covariates above-high-school coefficient in Table 5 (printed -0.66, interval -1.42 to 0.10, p = 0.087).

The Table 2 footnote states that values are number (percent) unless otherwise indicated. The Table 3 note states that the model included random intercepts by district, and the Table 5 note states that standard errors were adjusted for clustering at the level of the primary sampling unit. Those statements define the estimation basis for the p values recomputed here.

Verbatim source locators for each counted cell are recorded in the proof bundle. The quote tool located each table row in the JATS XML.

## Deterministic Forensic Verification

Five checks were counted. Two are contingency checks on the Table 2 age-group blocks, and three are nhst checks on the regression p values.

For the female age-group block, the nine counts sum to 420,691, which equals the printed female sample size. Each printed percentage equals its count divided by 420,691, rounded to one decimal. For example, 72,262 is 17.2 percent. All nine reproduce.

For the male age-group block, the nine counts sum to 376,849, which equals the printed male sample size. All nine printed percentages reproduce at one decimal against that denominator. For example, 57,874 is 15.4 percent.

For the regression p values, the audit derived a z statistic from each printed coefficient and interval, using z = coefficient divided by (upper minus lower, over 2 times 1.96), and derived a two-sided normal p value. The derived p values are 0.0792 for the urban quintile 3 coefficient, 0.0458 for the male high-school coefficient, and 0.0887 for the female above-high-school coefficient. Over the rounding bounds of the printed coefficient and interval endpoints, these derived p values lie between 0.0779 and 0.0806, between 0.0419 and 0.0500, and between 0.0843 and 0.0933, respectively. Each interval contains the printed p value of 0.079, 0.047, and 0.087.

The check outcomes are recorded as reproduced within rounding. The sample-size reconciliation is also consistent. The Table 5 female analytic sample of 419,478 equals 420,691 minus the 1,199 missing education values and the 14 missing wealth values. The male analytic sample of 375,642 equals 376,849 minus 1,197 and 10. These reconciliations are derived from printed values and are not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the audit procedure. It contains no data.

For the three regression p values, the choice of the normal approximation over a t distribution matters only if the degrees of freedom are small. The degrees of freedom are not printed. The Table 3 model includes random intercepts by district, so its effective degrees of freedom depend on the number of districts, which is not printed. The normal approximation is therefore an assumption of this audit. For the urban quintile 3 row the derived p is 0.0792. The degrees of freedom are not printed, so a t-based p could differ from this value; no t-based value was computed. The significance decision at 0.05 is unchanged for the two Table 5 rows, whose derived p values are 0.0458 and 0.0887 and whose printed values are 0.047 and 0.087.

For the age-group blocks, the percentage check has no free choice of denominator. Each percentage was computed against the full sex-specific sample size, and all nine values per sex reproduce.

## Falsification Checks & Alternative Explanations

Each counted check carries a methods sentence that defines its basis. The two contingency checks carry the Table 2 footnote on number and percent. The three nhst checks carry the clustering statement or the random-intercept statement from the Table 3 and Table 5 notes.

Several discrepancies were observed and are recorded without being counted.

First, the urban-area percentage for males is printed as 32.2 percent for 121,112 of 376,849. The exact value is 32.14 percent, so the printed value lies 0.01 percentage points outside its rounding interval. This is below the 0.2 point threshold for a rounding discrepancy, and it is not counted.

Second, the educational attainment percentages in Table 2 match a denominator that excludes the missing educational-attainment values, not the full sample size. For the female below-primary row, 236,555 of 420,691 gives 56.23 percent, while 236,555 of 419,492 gives 56.39 percent, which matches the printed 56.4 percent. For the male below-primary row, 128,183 of 376,849 gives 34.01 percent, while 128,183 of 375,652 gives 34.12 percent, which matches the printed 34.1 percent. The female primary-school row, 50,585, gives 12.06 percent against the non-missing denominator, matching the printed 12.1 percent. The mismatch with the full denominator disappears under the non-missing denominator, and the table footnote does not state which denominator it uses. The discrepancy is therefore not counted.

Third, the male all-covariates above-high-school coefficient in Table 5 is printed as 1.09 with an interval whose closing parenthesis is missing, and its p value is printed as below 0.001. The derived p value is well below 0.001, so the value is consistent, and the missing bracket is a typographical issue that is not counted.

Fourth, the male count for the 55 to 59 years row is printed as 36074 without a thousands separator. This is a formatting issue and is not counted.

Other notes: the precheck found no trial registration identifiers, so no registry comparison was run, and the supplementary files were not used in any recomputation.

## Limitations & Scope of Verdict

The verdict covers five recomputable printed values: two age-group blocks in Table 2 and three p values in Tables 3 and 5. It does not evaluate the model specification, the choice of district-level wealth measure, the survey design, or the causal reading of the associations.

The p values were recomputed with the normal approximation, because the test statistic and degrees of freedom are not printed for those rows. The Table 3 and Table 4 coefficients were checked only for interval centring during screening, and they were not counted as checks. The other Table 2 percentage blocks, covering BMI, blood pressure, smoking, and treatment, were not counted as checks.

The figures were not read as data. The supplementary appendix containing the full socioeconomic-status-adjusted estimates was not retrieved. The verdict is limited to the five counted checks and states no conclusion about the study's findings.
