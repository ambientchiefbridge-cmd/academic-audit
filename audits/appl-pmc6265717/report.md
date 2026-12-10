# Audit Report: Effect of Caregiver's Mental Health on Early Childhood Development across Different Rural Communities in China.

- Work ID: `appl-pmc6265717`
- Track: `applied-econ`
- DOI: `10.3390/ijerph15112341`
- PMCID: `PMC6265717`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

- `pmc_pmc6265717` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6265717&retmode=xml` (SHA-256 recorded in the sealed manifest)

The target is a 2018 article by Siqi Zhang and co-authors on caregiver depression, anxiety, and stress and the development of children aged 6 to 30 months in four subpopulations of rural China: western rural communities, resettlement migration communities, central rural communities, and migrant communities. The canonical source is the PMC JATS XML cached for this audit. The editorial metadata give a received date of 2018-09-27, an acceptance date of 2018-10-16, and a publication date of 2018-10-23. The sample contains 2514 children. Table 1 gives the observation counts for the five data sets as 1712, 349, 129, 124 and 200, which sum to 2514. No supplementary files, clinical trial identifiers, or code repositories were found by the precheck. The precheck's reference-level check returned HTTP 429 and checked zero references, so no reference-level verdict was produced.

## Audited Claims & Verbatim Quotes

Three full-sample statistics were selected for recomputation from the subgroup columns of Tables 2 and 3.

1. Table 2, child age in months: "Age 16.04 14.57 16.50 17.42 15.90".
2. Table 3, cognitive delay (at least one standard deviation below the mean): "Cognitive delay 0.48 0.53 0.50 0.47 0.42".
3. Table 3, caregiver depression on the DASS-21 scale: "Depression 0.25 0.23 0.26 0.28 0.23".

The table notes state the weighting rule: "We used sampling weights to calculate the summary statistics for each observation." The stated weights are 0.46 for western rural communities, 0.28 for resettlement migration communities, 8.4 for central rural communities, and 2.35 for migrant communities.

## Deterministic Forensic Verification

Three checks were run with the subgroup weighted-mean kernel, and all three returned REPRODUCED_CLEAN.

- chk-1 (age, with the pooled-SD identity): the weighted subgroup mean is 16.038 against the printed 16.04, and the feasible pooled SD range is 6.533 to 6.545 against the printed 6.53.
- chk-2 (cognitive delay): the weighted subgroup mean is 0.484 against the printed 0.48, inside the rounding tolerance.
- chk-3 (depression): the weighted subgroup mean is 0.251 against the printed 0.25, inside the rounding tolerance.

The subgroup kernel does not accept survey-style weights directly, so the subgroup counts were derived first. Each observation count was multiplied by its stated sampling weight, which gives about 948, 36, 1042 and 470. These were rescaled to integers summing to 2514 (955, 36, 1049 and 474) so that the verifier's sample-size identity holds. The rescaling is a derived input and is disclosed here.

Two further derived checks agree with the printed design. The observation counts give shares of 82.0, 5.1, 4.9 and 8.0 percent, which match the stated sample shares of 82, 5, 5 and 8 percent. The stated weights reproduce as the ratio of population share to sample share, for example 37.7 divided by 82 gives 0.46 and 42.0 divided by 5 gives 8.4.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values are the means, proportions, SDs, and counts in Tables 1 to 3 as they appear in the canonical XML. Derived values are computed from those printed values. No value was read off a figure, and the paper contains no figure images.

The printed full-sample values depend on the stated weights. Without weights the implied values would differ materially: the unweighted age mean would be 14.92 (derived), against the printed 16.04, and the unweighted cognitive-delay proportion would be 0.517 (derived), against the printed 0.48. The reproduction therefore supports the reading that the full-sample columns are population-weighted, as the table notes say. The rounding tolerance of the age check is about 0.01 years, and the printed pooled SD of 6.53 sits at the lower edge of the feasible range, so the SD identity is a narrow pass.

Two discrepancies were seen and were not counted toward the verdict. First, the Results text states that social-emotional delay among children in the four subpopulations is "53-58%", but Table 3 gives 0.58, 0.65, 0.53 and 0.39, so the resettlement value of 65 percent falls outside the stated range. No check type in the catalogue covers a text-to-table range claim, so this is reported for the reviewer. Second, the four stated population shares (37.7, 1.4, 42.0 and 18.8 percent) sum to 99.9 percent, a rounding gap that is immaterial to the weights. The regression tables (Tables 5 to 8) report OLS coefficients with clustered standard errors and star levels rounded to two decimals. At that precision, the star levels cannot be tested against the coefficients and standard errors, so no check was run on them.

## Falsification Checks & Alternative Explanations

Each check cites the note that describes the weighting, which is the method the paper states for its summary statistics. The main alternative explanation for a mismatch would be that the full-sample columns use unweighted data. The unweighted recomputations above show that this alternative would produce values far from the printed ones, so it is not the reading that the printed columns support. A second alternative is that the subgroup SDs are unweighted while the full-sample SD is weighted. The age check passes the pooled-SD identity under the stated weights, which argues against a material difference, although the margin is narrow.

The social-emotional range discrepancy has a plausible explanation as a drafting error in the text, since the table values are internally consistent with the full-sample column. That explanation is not verifiable from the paper alone. The regression tables could not be tested against star levels because the printed precision is too coarse for that test to discriminate.

## Limitations & Scope of Verdict

The verdict covers three recomputations of full-sample means and proportions from printed subgroup values, using the weights stated in the table notes. It does not cover re-estimation of the OLS models in Tables 5 to 8, which would require the microdata. It does not cover the causal interpretation of the coefficients, the choice of controls, or the Bayley scoring procedure. The reference list was not checked because the citation service returned HTTP 429. The verdict is scoped to the printed values and the stated weighting. The two discrepancies above are reported without a finding, and the social-emotional range statement is flagged for the reviewer.
