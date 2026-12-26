# Audit Report: Neocortical localization and thalamocortical modulation of neuronal hyperexcitability contribute to Fragile X Syndrome.

- Work ID: `ml-pmc9095835`
- Track: `ml-compbio`
- DOI: `10.1038/s42003-022-03395-9`
- PMCID: `PMC9095835`
- Journal: Communications biology

## Target Work & Canonical Source Anchors

- `pmc_pmc9095835` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9095835&retmode=xml` (SHA-256: `54637a62a515469a3ce3541fdcf97a2f526cb5e7a979732927b68f769763dfd2`)

The paper is a case-control EEG study. It compares 70 people with Fragile X Syndrome (FXS) with 71 controls. Its printed analyses are a demographic and clinical table (Table 1, with independent Student t tests and Bonferroni-adjusted p values), a table of regional and band-specific differences in log relative power with false discovery rate asterisks (Table 2), and F-tests from mixed-model analyses of peak alpha frequency, relative power and cross-frequency coupling. The supplementary material (three supplementary files) was not retrieved, so no statement in this report depends on it.

## Audited Claims & Verbatim Quotes

The F-tests were located in the results text with the verified quote tool. Each quote is paired with its printed statistic, degrees of freedom and p value in the verification section. Table 1 was located as a single table block and its rows were read cell by cell. The sex row reads: FXS, female 32 and male 38; controls, female 30 and male 41; statistic 0.17; p 0.72; adjusted p 0.72.

The verified quotes used for the sealed checks are:

- Peak alpha frequency: "significantly reduced in FXS with a significant group x sex interaction effect ( F 1,137 = 5.597; p = 0.02)".
- Three-way peak alpha frequency interaction: "A three-way interaction was present ( F 3,4354 = 4.303; p = 0.005)".
- Group by node: "a significant interaction effect between group and node (group x node; F 67,9378 = 1.44, p = 0.01)".
- Group, sex, band and region: "( F 78,66587 = 1.64, p < 0.001)".
- RSN linear predictor: "( F 30,66811 = 2.21, p < 0.001; Fig. 3b )".
- Gamma-1 cross-frequency coupling: "( F 134,28217 = 1.93, p < 0.0001)".
- Lower-band by group by RSN: "( F 10,28589 = 3.02, p < 0.001)".

The Table 1 sex row was recomputed but not sealed, for the reason given in the verification section.

## Deterministic Forensic Verification

Seven F-tests were checked with the F-distribution upper tail. Each check takes the printed F, its two printed degrees of freedom and the printed p, and recomputes the upper-tail probability. All seven reproduce at the printed precision. Each printed p is a bound or a rounded value, and the recomputed values are:

- F(1,137) = 5.597: p = 0.0194 (derived), printed 0.02.
- F(3,4354) = 4.303: p = 0.00488 (derived), printed 0.005.
- F(67,9378) = 1.44: p = 0.0110 (derived), printed 0.01.
- F(78,66587) = 1.64: p = 0.00032 (derived), printed below 0.001.
- F(30,66811) = 2.21: p = 0.00015 (derived), printed below 0.001.
- F(134,28217) = 1.93: p = 6.9e-10 (derived), printed below 0.0001.
- F(10,28589) = 3.02: p = 0.00080 (derived), printed below 0.001.

The Table 1 sex row was recomputed and is not sealed. The printed counts give a 2x2 table with row totals 70 and 71 (derived, matching the group sizes). The printed statistic of 0.17 matches the uncorrected Pearson chi-square of 0.171 on this table (derived), although the column is headed t and the footnote names only independent Student t tests. The printed p is 0.72. The derived p values are 0.68 for the uncorrected chi-square and the likelihood-ratio chi-square, 0.81 with the Yates correction, 0.74 for Fisher's exact test, 0.68 for a t test on the 0/1 coded variable, and 0.87 for a t of 0.17 with 139 degrees of freedom. None of these rounds to 0.72. A Pearson chi-square with a simulated p value would print the same uncorrected statistic and a p that varies around 0.74; with 2,000 simulated tables its standard error is about 0.01, so 0.72 is a possible result. The paper does not name the test for this row, so the mismatch depends on an unstated method and is not a deterministic defect.

Several other printed values could not be sealed. The t cells for Age, FSIQ and WJ-III read <0.001 rather than a t statistic. The printed numeric t values are smaller in size than the Student t that the printed means and SDs give with the full groups of 70 and 71: NVIQ -12.56 against -14.33, VIQ -10.45 against -11.84, SCQ 9.94 against 12.09, ADAMS-Anxiety 6.37 against 7.61, and ADAMS-OCD 5.12 against 5.85 (all second values derived). The number of participants with each measure is not printed, and smaller groups would lower t, so these rows are unsealed. The Age row's adjusted p (0.70) is twice its unadjusted p (0.35), while the Sex row's adjusted p equals its unadjusted p. The number of comparisons behind the Bonferroni column is not printed, so this is unsealed.

The correlation paragraphs print r values with a number in parentheses, read here as degrees of freedom. The one exact unadjusted p, r(62) = 0.39 with p = 0.002, agrees with the two-tailed value of 0.0014 (0.0012 to 0.0017 over the rounding of r, derived). One range, r(22) = 0.36 to 0.57 with p ≤ 0.05 for abnormal speech, has a lower end whose two-tailed p is 0.084 and whose one-tailed p is 0.042 (derived). The paper does not state the tails of its correlation tests, so this is unsealed. Two range limits are printed without a decimal point (−42 and −66) and were not tested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the unsealed sex row, the printed p of 0.72 would need a chi-square of about 0.128 (derived) with one degree of freedom, against the printed 0.17. No conventional reading makes the sex comparison significant: every derived p lies between 0.68 and 0.87, so the choice of test does not change the reading that the groups are matched on sex.

The sensitivity of the F-test checks was bounded by rounding. For F(67,9378) = 1.44, the statistic can lie between 1.435 and 1.445 (derived), which gives p between 0.0107 and 0.0113 (derived). Both round to the printed 0.01. For the other six F-tests the printed p is either a rounded value with a margin wider than the rounding of the statistic, or a bound, so rounding does not change any decision.

The F-tests carry the group comparisons of peak alpha frequency, relative power and coupling, and all seven reproduce.

## Falsification Checks & Alternative Explanations

The F-test checks were run with the upper tail of the F distribution and the printed degrees of freedom. The methods section states that power was computed with "an omnibus F-test with an alpha of 0.05", which matches the test family used for the reported F values. Alternative explanations were considered for each item.

For the sex row, the printed counts reproduce the group sizes, so a count error would have to be compensated elsewhere. The remaining explanations are a test the paper does not name, such as a simulated p value, or a slip in the printed p. The paper does not say which, so the text cannot separate them.

For the F-tests, the large denominator degrees of freedom (for example 66,587) reflect repeated observations across nodes and bands. The recomputed p values depend on those degrees of freedom being the ones the authors used. The printed degrees of freedom were used as printed, and no alternative degrees of freedom were tested. This means the F-test checks confirm internal consistency of each printed triple, not the appropriateness of the model.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on seven sealed checks. It covers the seven F-tests, the items with a complete set of printed numbers that a deterministic kernel can recompute. The verdict does not assess the mixed-model specification, the choice of cluster permutation thresholds, the source localization, or the correlation analyses, which are only partly checkable from the printed text. The supplementary files were not retrieved. Table 2 gives mean differences without standard errors, so its asterisks cannot be recomputed. The t cells for several Table 1 rows contain a p-value string rather than a statistic, so those rows cannot be tested. Four of the seven F-tests print p only as an upper bound, so they are weaker checks than the three with a rounded p. The verdict is limited to internal consistency of the printed statistics. It does not say that every printed value is correct, and the unsealed rows above remain open.
