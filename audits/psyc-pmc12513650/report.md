# Audit Report: Contextual barriers to PrEP uptake and continuation among young Black gay and bisexual men who have sex with men living in the South.

- Work ID: `psyc-pmc12513650`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0334285`
- PMCID: `PMC12513650`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc12513650` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12513650&retmode=xml` (SHA-256: `6951d160d6913478e7e217f99efc8493efe99d93206de55caf1c5fb12bb07156`)

The target work is a cross-sectional survey of 305 young Black gay and bisexual men who have sex with men in Alabama, collected in 2019 and 2020. Table 1 reports the sample by never, previous and current PrEP use, with p-values from separate univariate multinomial logistic regression models. Table 2 reports crude and adjusted odds ratios for current and previous PrEP use relative to never use, and Table 3 reports PrEP willingness among the 219 never users. The sample has no registry record, and no supplementary tables were present in the cache.

The published sample sizes are 219 never users, 35 previous users and 51 current users, which sum to 305. The Methods say the adjusted models were built in stages and that variables without significant association were removed one at a time, with household income among those removed from the enabling model.

## Audited Claims & Verbatim Quotes

The audit recomputed the categorical p-values in Table 1, the joint Wald test for each row, because the table footnote states that these values come from univariate multinomial logistic regression. The household income row is the claim under test. The verbatim table row reads "Household Income † 0.0438", and the cell is bold, which the footnote defines as significance.

The Methods state: "Univariate multinomial logistic regression models were fit for current PrEP use and previous PrEP use, using never PrEP use as the reference to calculate crude odds ratios (OR)." The Table 1 footnote states: "P-values from separate univariate multinomial logistic regression models."

Two further rows were recomputed as clean comparisons. The verbatim rows read "Depression 0.0009" and "Condom Use † 0.0327".

The Results prose is also compared with Table 2 where a value is quoted. The text reports "provider trust [AOR (95% CI): 0.77 (0.67, 0.89)]", while the Table 2 column labelled AOR gives 0.85 (0.70, 1.02).

## Deterministic Forensic Verification

The audit fitted a univariate multinomial logistic model for each Table 1 characteristic, with the three PrEP groups as outcomes and never use as the reference. The fit used the complete cases for each row, and the joint Wald chi-square tests all predictor coefficients together. The likelihood-ratio statistic for a single categorical predictor equals the G-test on the same table. These statistics are derived from printed counts, not printed values.

Nine of the ten categorical rows reproduce under the Wald form, eight to printed precision and employment within 0.0001. Sexual identity gives Wald 2.592 on 2 degrees of freedom, p = 0.2736, printed 0.2736. Housing status gives p = 4.1 x 10 to the minus 6, printed as below 0.0001. Education gives p = 0.0032, printed 0.0032. Insurance gives p = 0.0379, printed 0.0379. Transportation gives p = 0.0410, printed 0.0410. Drug use gives p = 0.0629, printed 0.0629. Depression gives p = 0.00088, printed 0.0009. Condom use gives p = 0.0327, printed 0.0327. Employment gives p = 0.61658, printed 0.6167. The employment difference is 0.0001 and does not change any decision, so it is not counted.

The household income row does not reproduce. On 284 complete cases across four levels, the joint Wald chi-square on 6 degrees of freedom is 9.426, giving p = 0.151. The printed p is 0.0438, which is bold and therefore marked significant. The likelihood-ratio test gives p = 0.031, the Pearson chi-square gives p = 0.067, and the category midpoint score gives p = 0.030. Treating the 21 missing income responses as a fifth level on n = 305 gives Wald p = 0.308. An ordinal score gives p = 0.019, and no single coefficient or per-outcome joint test reproduces 0.0438. The row is therefore counted as a decision mismatch under the method the table footnote describes.

Check chk-1 (`nhst`, `chi2`, stat 9.4256, df 6) returns a recomputed p of 0.1510 against the printed 0.0438, which changes the decision at the 0.05 level. Checks chk-2 and chk-3 reproduce their printed values and are recorded as clean. The chi-square statistics passed to the kernel were derived from the fitted models, and this is disclosed here.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the analysis flow and the single row that fails. It is a schematic and carries no numerical content beyond the printed sample sizes.

The counterfactual for the household income row is the statistic that would reproduce the printed value. A chi-square of about 12.95 on 6 degrees of freedom gives p = 0.0438. The fitted Wald statistic is 9.43, which is well below that threshold. Under the Wald form the decision flips from significant to not significant.

The counterfactual for the two clean rows is the printed value itself. Depression gives 14.06 on 2 degrees of freedom and condom use gives 10.51 on 4 degrees of freedom, and both reproduce the printed p-values at the printed precision.

No counterfactual values were read from a figure image. Every number in this section is printed in a table or derived from the printed counts by the arithmetic stated above.

## Falsification Checks & Alternative Explanations

The main alternative explanation is that the household income p-value came from a different specification. The variants listed above were tested and none reproduces 0.0438. The Methods do not describe a different specification for this row, so the alternative is not supported by the text.

A second alternative is that the printed p-value was transcribed incorrectly. The row has no other printed test statistic, and the percentages in the row are consistent with the complete-case counts, so the row does not contain a contradicting cell that would indicate a typo. No single-digit change to the printed string reproduces 0.151 at the printed precision.

A third alternative is that the table footnote is inaccurate and a different test was used for this row only. The Wald form reproduces nine other rows exactly, while the likelihood-ratio form does not reproduce the condom row, which argues against a mixed test strategy.

The Methods also say that household income was removed from the enabling multivariable model for non-significance. That description is consistent with the recomputed Wald p-value and is not consistent with the bold marking in Table 1. The text does not discuss the Table 1 income result.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED and is provisional. It rests on one row of Table 1 and on the Wald form of the univariate model, which the paper's footnote describes but does not spell out in full. The audit did not reproduce the adjusted models in Table 2, which involve variables removed in stages and missing-data handling that the printed counts do not fully reveal. Table 3 was not recomputed because its adjusted willingness model is multivariable, and its caption sample of 219 differs from the 215 analysed in the text.

Several further discrepancies were observed but are not counted. The Results prose labels crude odds ratios as adjusted for previous PrEP users with perceived HIV risk, reported as 1.17 (1.04, 1.32), and for provider trust, reported as 0.77 (0.67, 0.89). The corresponding Table 2 adjusted values are 1.18 (1.05, 1.33) and 0.85 (0.70, 1.02). The provider trust statement therefore describes a crude association as adjusted, and the adjusted interval includes 1. This is a text-to-table characterization and is flagged for review, not counted as a defect check.

The Results text gives "friends" as AOR 1.33 (1.00, 1.52), while Table 2 gives AOR 1.33 (1.03, 1.72). The interval 1.00 to 1.52 is the crude current-use interval. This is a single-value transcription pattern and is not counted.

Table 2 shows the previous-use insurance odds ratio 3.20 (1.09, 9.43) without bold marking, although the interval excludes 1. A Wald p-value derived from the printed interval is about 0.035. This is flagged for review, not counted, because the bold marking is a printed decision marker that the kernel check does not take without a printed p-value.

The current-use intrinsic religiosity odds ratio cell in Table 2 is truncated to "0.89, 1.06)". The current-use friends odds ratio of 1.23 (1.00, 1.52) is bold with a lower limit printed as 1.00, which is within rounding of the 0.05 boundary, so it is not counted.

The Table 3 caption gives n = 219, while the text states that 215 never users were analysed. The table percentages for sexual identity in Table 1 imply a denominator of 218 in the never group, against the printed 219. These are sample-count presentation issues and are not counted.
