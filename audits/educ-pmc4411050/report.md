# Audit Report: Using Social Network Methods to Test for Assortment of Prosociality among Korean High School Students

- Work ID: `educ-pmc4411050`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0125333`
- PMCID: `PMC4411050`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4411050` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4411050&retmode=xml` (SHA-256: `8c9f17f677f0bde51f15d65a5617500eab7c3b5bae9a1671ff1d6d799766471a`)

The paper reports a web survey of 238 students from one Korean high school (first and second grade, 2010) and a friendship network of 833 directed ties among them. It uses a 2x2 mixing matrix (Table 4), a chi-square test on that matrix, and two exponential random graph models (Tables 7 and 8). The audit used only the cached JATS full text. Every value cited below was read from a table or sentence in that text. No figure image was read, and the supplementary network file was not downloaded or analysed.

## Audited Claims & Verbatim Quotes

The Results section states that the mixing matrix chi-square test gives a significant result: "The chi-square goodness-of-fit test (χ 2 = 6.865, 1 d.f., p -value < 0.01) suggests that assortative mixing occurs". The Methods section names the test: "Lastly, we used a chi-square test for assortment."

Table 4 prints the observed counts with expected counts in parentheses: "216 (194.5)", "222 (208)", "199 (208)", and "196 (222.5)". The Methods paragraph describes the expected counts as "the product of three numbers: 1) proportion of subgroup where the friendship is named from, 2) proportion of subgroup where friendship is directed to, and 3) total number of friendship (833)."

Table 7 (ERGM model 1) prints the household income absolute-difference term as "- 0.083 0.036 0.021 **". Table 8 (ERGM model 2) prints the prosociality edge covariate as "0.211 0.044 <0.001 ***". The Methods paragraph describing the models reads: "we use exponential random graph models (ERGMs [ 19 - 23 ]) to identify variables that predict ties between individuals."

Table 3 and the text beneath it give the male and female prosociality means (3.14 with N = 101, and 3.059 with N = 137) and a total mean of 3.093 for N = 238. The text reports a two-sided t-test p-value of 0.336 for the sex difference.

## Deterministic Forensic Verification

Three checks were run and sealed. Each recomputed value is labelled below as printed (read from the paper), derived (computed here from printed values), or a rounding bound (computed here across the printed precision).

Check chk-1 (nhst, chi2) recomputes the upper-tail p from the printed statistic. Printed chi2 = 6.865 with 1 degree of freedom gives p = 0.0088. This is below the printed bound of 0.01, so the printed decision is reproduced. The statistic itself was also derived from the printed Table 4 counts. Using the printed expected values (194.5, 208, 208, 222.5) gives chi2 = 6.865. Using expected values computed from the group sizes (115/238 and 123/238) gives chi2 = 6.864. Both are within 0.001 of the printed value.

Check chk-2 (regression_consistency) uses the Table 7 household income absolute-difference coefficient, printed as -0.083 with standard error 0.036 and printed p = 0.021. The derived z is -2.306 and the derived two-sided normal p is 0.0211. Rounding the printed estimate and standard error across their last printed digit gives a p range of 0.0187 to 0.0238 (rounding bound). The printed 0.021 lies inside that range.

Check chk-3 (regression_consistency) uses the Table 8 prosociality edge covariate, printed as 0.211 with standard error 0.044. The derived z is 4.80 and the derived two-sided p is about 1.6e-6. The printed entry is "<0.001", which this derived value satisfies. No separate p comparison was asserted for this row.

Each check reproduces the printed value. None of the checks produced a discrepancy that counts as a finding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four cells of Table 4 with their printed and derived expected counts. The sensitivity question for chi-square is which expected-count scheme produces the printed statistic. The group-size scheme reproduces 6.865 (derived, see the value above). A different scheme would give a different statistic. An independence test on the same 2x2 table, using the row and column totals (438 and 395 out-ties; 415 and 418 in-ties), gives a derived chi2 of about 0.094. The paper describes its own expected-count scheme in the Methods section, so this difference was recorded and not counted as a finding.

For the ERGM rows, the derived p-values are sensitive to the printed precision of the estimate and standard error. For the Table 7 prosociality out-popularity term (printed 0.341 with standard error 0.199, printed p = 0.087), the rounding bound from the printed precision is p between 0.0854 and 0.0879. The printed 0.087 lies inside that range. No counterfactual value of the printed estimate was needed to reproduce a printed value.

The Table 3 sex-difference p-value is discussed in the Discrepancies section below, because it was not used as a check.

## Falsification Checks & Alternative Explanations

The chi-square check (chk-1) depends on the expected-count scheme described in the Methods. An alternative explanation for a different statistic would be a different null model, such as independence on the marginal totals. That alternative gives a derived chi2 of about 0.094, which is far from the printed 6.865. The printed statistic therefore matches the paper's stated null rather than the independence null.

The ERGM rows (chk-2 and chk-3) are Wald-type checks that use only the printed estimate and standard error. They do not test whether the ERGM was fitted correctly. The Methods section states that convergence and goodness-of-fit diagnostics were run and gives the supplementary figures, but those diagnostics were not reproduced.

Discrepancies that were seen but not counted:

- The sex-difference t-test (text, p = 0.336). From the printed male and female means and standard deviations, the derived two-sided p is 0.307 (Student) or 0.321 (Welch). Across the rounding range of the printed means and standard deviations, p lies between 0.275 and 0.355. The printed 0.336 lies inside that range, and the test type is not stated in the text, so this was not counted.
- The Table 4 chi-square uses expected counts derived from group sizes, while an independence test on the same table gives a much smaller statistic (see above). The paper states its null, so this was not counted.
- The text describes out-popularity by prosociality as significant in model 1. The printed p = 0.087 is marked with a single asterisk, which the table legend assigns to p < 0.1. This wording difference was not counted.
- The printed pooled prosociality mean (3.093) is consistent with the sex-specific means and sizes. The derived pooled mean is 3.093 with rounding bounds of 3.091 to 3.096.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, scoped to the three sealed checks. These checks recompute a chi-square statistic and two Wald-type coefficient rows from values printed in the article. They do not verify the ERGM estimates themselves, which depend on the friendship network data in the supplementary file. That file was not analysed, so the model fits, convergence, and goodness-of-fit results remain unverified. The verdict does not address the self-reported prosociality measure, the cross-sectional design, or whether the mechanism is social selection or social influence, all of which the paper itself states it cannot distinguish. The verdict makes no statement about the paper's broader interpretation.
