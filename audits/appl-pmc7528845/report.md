# Audit Report: Impact of the COVID-19 pandemic: Evidence from the U.S. restaurant industry.

- Work ID: `appl-pmc7528845`
- Track: `applied-econ`
- DOI: `10.1016/j.ijhm.2020.102702`
- PMCID: `PMC7528845`
- Journal: International journal of hospitality management

## Target Work & Canonical Source Anchors

- `pmc_pmc7528845` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7528845&retmode=xml` (SHA-256: `f784db5c6a463ef653e6d3ccee40cf3ad55ab73278fef47054858206499093d7`)

The paper (Song, Yeon and Lee, 2021) studies whether pre-pandemic firm characteristics moderate the effect of the weekly growth rate of U.S. COVID-19 cases on weekly stock returns of publicly traded U.S. restaurant firms, sampled from 3 January to 15 May 2020. Section 3.1 states that outliers and influential cases were removed and that 795 firm-week observations remain for the main analyses (2019 characteristics) and 797 for the 2017 to 2019 averages. Section 3.2 states that the coefficients were estimated by generalized estimating equations (GEE) with Newey-West standard errors. The source is the PMC JATS XML. Precheck found five tables, no figures, no supplement, no retraction or prior-scrutiny flag, and no NCT identifiers. The cached PDF was not used. Tables are flattened in the XML, so the audit relies on the printed cell text.

## Audited Claims & Verbatim Quotes

- Table 1 (`Table 1 ... RETURNS 795 -0.391 12.143 ... COVID-19 795 0.703 0.656 0.000 2.488`) prints N = 795 for every variable.
- Table 2 footnote: "Notes: *** p < 0.01, ** p < 0.05." The starred cells are the Pearson correlations of the 11 variables.
- Table 2 cells audited: FR with MNG (-0.094***), CASH with MNG (-0.116***), INT with MNG (-0.112***), LEV with DIV (0.110***).
- Abstract: "Employing 795 firm-year observations". Section 3.1: "795 firm-week observations". The count matches; the unit label does not.
- Section 4.1: the weekly growth rate "ranges from 0 to 2.488 along with a mean of 0.703", read in the text as "more than 70%" and "248.8%". Section 3.4 defines COVID-19 as a difference of logarithms.

## Deterministic Forensic Verification

Rows run: the 55 lower-triangle cells of Table 2 were inspected. One matrix-level check (positive semi-definiteness of the full 11 by 11 matrix at three decimals) and four cell-level significance checks were run. A sixth check compared the significance marker on one repeated coefficient. Rows sealed: 6 (chk-1 to chk-6), of which 5 reproduce and 1 does not. Each sealed significance check uses the printed N of 795 from Table 1, so df = N - 2 = 793, and the footnote bound p < 0.01 for the three-star symbol. Derived p-values with the rounding half-unit of r propagated: FR-MNG r = -0.094, p = 0.0080 (range 0.0077 to 0.0083), which sits near the threshold; CASH-MNG r = -0.116, p = 0.0011 (0.0010 to 0.0011); INT-MNG r = -0.112, p = 0.0016 (0.0015 to 0.0016); LEV-DIV r = 0.110, p = 0.0019 (0.0018 to 0.0020). All four reproduce the printed three-star label. The matrix is positive semi-definite within rounding.

Unstarred cells were computed by hand but not sealed. CASH-SIZE r = -0.066 gives p = 0.063 (0.061 to 0.065). SIZE-INST r = 0.059 gives p = 0.096 (0.094 to 0.099). INST-RETURNS r = 0.045 gives p = 0.205. These are consistent with the absence of a star. The kernel tests only a printed bound, and an unstarred cell carries no printed bound other than the 0.05 level implied by the footnote, so no sealed check was made for them.

Tables 3 to 5 print Newey-West standard errors, coefficients, stars, Wald chi-squared values and N, but no t statistics, p values or confidence intervals. A regression_consistency check would test nothing without a printed t statistic or confidence interval, and an nhst check needs a printed p. The star-to-p mapping for these models also depends on a degrees-of-freedom value that the paper does not state for GEE with Newey-West errors, so no coefficient star was sealed. The reconstruction in the last paragraph of this section is also not sealed.

One marker mismatch is sealed as chk-6. Table 3 model (1) prints the constant as "-3.312*", while Tables 4 and 5 print the same coefficient and the same standard error (1.333) as "-3.312 **". The three columns are the same model: N is 795 and the Wald chi-squared is 204.72 in each. The table notes define only *** and **. The derived ratio -3.312 / 1.333 = -2.48 gives a normal two-sided p near 0.013, which corresponds to the ** label. The value matches and the marker does not, so the matched comparison fails on the marker alone.

Implied OLS slopes were derived by inverting the Table 2 lower-triangle correlation matrix, scaling by the Table 1 standard deviations, and comparing with Table 3 model (1). Derived values: COVID-19 -4.109 against printed -5.028; SIZE 0.214 against 0.473; LEV 0.399 against 0.684; CASH 1.839 against 6.119; FR 0.291 against 0.775; INT 3.035 against 1.557; INST 0.034 against 0.060; MNG 0.012 against 0.022. These values assume that Table 2 uses the same 795 observations, that the printed coefficients are pooled OLS estimates, and that the working correlation of GEE is independence. None of the three is stated, so the mismatch is not a deterministic finding and was not sealed. The COVID-19 correlations in Table 2 are printed as 0.000 against every firm-level variable, which is also not stated or explained in the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a chain of three steps: the printed correlations and standard deviations determine implied OLS slopes, and those slopes are compared with the printed Table 3 coefficients. Rounding bounds were computed for the COVID-19 slope only. With the printed r = -0.222 (half-unit 0.0005), sd(RETURNS) = 12.143 and sd(COVID-19) = 0.656 (each with its half-unit), the implied slope lies between -4.122 and -4.097, which excludes the printed -5.028. Reproducing -5.028 under the same derivation would require r(RETURNS, COVID-19) = -0.272 in place of the printed -0.222, a derived value. Rounding bounds for the other slopes were not computed, so no bound is asserted for them.

The significance results are sensitive to the degrees of freedom. At df = 793 the FR-MNG r of -0.094 gives p = 0.0080, below the 0.01 bound. At df = 400 the same r gives p = 0.060, and at df = 200 it gives p = 0.18. The sealed significance checks therefore hold under the naive N - 2 basis used for Pearson correlations with the printed N. If the 795 firm-week observations are not independent, the effective df is smaller and the three-star labels would not hold for FR-MNG. This is stated as a limitation of those four checks.

## Falsification Checks & Alternative Explanations

- Estimator alternative: GEE with an exchangeable or autoregressive working correlation gives coefficients that differ from pooled OLS. The Table 3 mismatch is therefore consistent with a different estimator and does not establish an error. The paper does not state the working correlation.
- Sample alternative: Table 2 has no sample label. If it describes the 2017 to 2019 averages (797 observations) or a different subsample, the implied OLS values would change. The paper does not say which sample Table 2 uses.
- Degrees-of-freedom alternative: the sealed correlation checks use df = 793. A smaller effective df, from repeated firm observations, moves the FR-MNG star as shown above.
- Marker alternative (chk-6): a single star could mean a 10% level. The notes do not define it, and the printed standard error supports the ** label, so the mismatch between tables stands. It is a labelling difference on a constant term.
- Presentation alternative: the abstract's "firm-year" label against "firm-week" in Section 3.1 may be a labelling error. The number 795 is identical in both places, so no numerical discrepancy exists.
- Interpretation alternative: the text's "248.8%" for a log difference of 2.488 is a reading of the variable. Under the Section 3.4 definition, exp(2.488) - 1 is about 11.0, i.e. about 1,100 percent. This is a unit interpretation and not a kernel check, so it is reported here and not sealed.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on one tier 3 marker mismatch (chk-6), which does not affect the headline moderation results. The other five sealed checks reproduce: one positive semi-definiteness check on Table 2 and four significance checks on starred cells. The verdict does not cover the other cells of Tables 3 to 5, the choice of GEE or Newey-West, the sample definition, the outcome construction, or the COVID-19 zero correlations. No raw data, no replication code and no supplement were available in the cache. The regression tables were not verified against their estimator, because the paper does not state the working correlation, the degrees of freedom or the sample. The unsealed observations listed above are reported so that a reader can weigh them, and they are not part of the verdict.
