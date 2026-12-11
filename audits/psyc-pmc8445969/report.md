# Audit Report: Deep saliency models learn low-, mid-, and high-level features to predict scene attention.

- Work ID: `psyc-pmc8445969`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-021-97879-z`
- PMCID: `PMC8445969`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc8445969` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8445969&retmode=xml` (SHA-256: `cf36c7943e8c7a032380ca39062b790dfb2b070cd419528ce4985a47f2716b55`)

The target study is a psychology paper that compares three deep saliency models (MSI-Net, DeepGaze II, and SAM-ResNet) against eye-movement fixations. The canonical source is the PMC JATS XML cached for this audit. The precheck reported four tables, six figures, one funding group, and a data deposit at OSF. The editorial metadata record a received date of 2021-04-13, an accepted date of 2021-08-31, and a published date of 2021-09-16, which gives a turnaround of 140 days. The precheck reported no supplement files and no registered trial identifiers. The citation integrity lookup returned an HTTP 400 error and checked zero references, so its zero retracted-reference count is not a result and no citation-level check was counted.

## Audited Claims & Verbatim Quotes

The methods state how the Table 1 models were fitted. The verbatim text reads: "We examined each deep saliency model separately by fitting a separate logistic general linear mixed effects (GLME) model for each deep saliency model." This sentence is used as the methods anchor for every check in this bundle.

Table 1 is titled "Logistic general linear mixed effects model results for each deep saliency model: MSI-Net, DeepGaze II, and SAM-ResNet." The three intercept rows audited here are quoted from the table body. The MSI-Net intercept row reads "MSI-Net Intercept 0.40 [0.31 0.50] 0.05 8.05 < 0.001***". The DeepGaze II intercept row reads "DeepGaze II Intercept - 0.11 [-0.25 0.02] 0.07 - 1.69 0.09". The SAM-ResNet intercept row reads "SAM-ResNet Intercept 0.66 [0.58 0.75] 0.04 15.54 < 0.001***". Each quote was extracted with the desk quote command, so the source locators in proof.json point to the Table 1 element of the cached XML. Every number in this paragraph is printed in the source table.

## Deterministic Forensic Verification

The verification uses four checks. Three are regression_consistency checks on the intercept rows of Table 1. The fourth is an nhst check on the DeepGaze II intercept. For each regression check the coefficient is the printed beta, and the standard error is implied from the printed z statistic as the absolute value of beta divided by z. The implied standard error is then used to compute the expected 95% interval with t critical values at 100000 degrees of freedom, which approximates the Wald z interval. The tolerance for comparing the expected interval with the printed interval is set to 0.03 on the absolute scale.

For the MSI-Net intercept, the implied standard error is 0.04969, derived from 0.40 divided by 8.05. The expected interval is 0.3026 to 0.4974, derived from 0.40 plus or minus 1.96 times 0.04969. The printed interval is 0.31 to 0.50. The lower deviation is 0.0074 and the upper deviation is 0.0026, both derived. The check reproduces.

For the DeepGaze II intercept, the implied standard error is 0.06509, derived from 0.11 divided by 1.69. The expected interval is -0.2376 to 0.0176, derived. The printed interval is -0.25 to 0.02. The lower deviation is 0.0124 and the upper deviation is 0.0024. The check reproduces. The printed standard error of 0.07 is consistent with the implied value only at the low edge of its rounding interval, which is 0.065 to 0.075. The nhst check uses the printed z of -1.69 and the printed p of 0.09. The two-tailed p value from the normal distribution is 0.0910, derived. Rounding the z statistic over its printed half-unit range of 0.005 gives p between 0.0901 and 0.0920, derived, which rounds to the printed 0.09. The check reproduces.

For the SAM-ResNet intercept, the implied standard error is 0.04247, derived from 0.66 divided by 15.54. The expected interval is 0.5768 to 0.7432, derived. The printed interval is 0.58 to 0.75. The lower deviation is 0.0032 and the upper deviation is 0.0068. The check reproduces.

As a bound on the rounding of the printed values, I varied each printed beta, z statistic, and interval endpoint by its half unit of the last printed digit over a grid. The largest deviation between the expected and printed lower bound was 0.0162 for MSI-Net, 0.0286 for DeepGaze II, and 0.0126 for SAM-ResNet. The largest upper deviation was 0.0139, 0.0086, and 0.0174 for the same three rows. The worst case across the three rows is 0.0286, which sits just under the 0.03 tolerance. The tolerance therefore does not reject any row that is consistent with the printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed beta and z statistic to implied standard error, then to expected interval, then to the comparison with the printed interval. The counterfactual question is which printed value would have to change for a check to fail. For the DeepGaze II intercept, the printed interval would have to differ from the expected lower bound by more than 0.03 to be rejected under the tolerance. The largest rounding-consistent deviation is 0.0286, so a printed lower bound of about -0.2376 minus 0.03, or about -0.2676, would be needed to fail the check. This is a derived threshold and not a printed value.

For the z statistic, the ratio of printed beta to printed standard error gives values that differ from the printed z statistics. For MSI-Net the ratio is 8.0 against a printed z of 8.05. For DeepGaze II the ratio is -1.571 against a printed z of -1.69. For SAM-ResNet the ratio is 16.5 against a printed z of 15.54. Each ratio is derived from printed values. The ranges that remain consistent after rounding the beta and standard error are 7.182 to 9.0, -1.769 to -1.4, and 14.556 to 19.0. All three printed z statistics fall inside those ranges, so the difference between ratio and z is attributable to rounding of the printed standard errors. The regression checks in proof.json use the z statistic and not the ratio, so this difference does not enter the verdict.

The p value check is sensitive to the printed z value. A z statistic of 1.685 gives a two-tailed p of 0.0920, and a z statistic of 1.695 gives 0.0901. Both values round to 0.09, so the printed decision is stable across the printed precision.

## Falsification Checks & Alternative Explanations

Each check in proof.json carries a methods_quote falsification field that points to the GLME sentence quoted above. The methods sentence establishes that the Table 1 statistics come from logistic mixed-effects models. It does not state how the z statistics, standard errors, or intervals were computed, and it does not state degrees of freedom. The normal approximation used by the audit is therefore an assumption, and a different test would produce a different p value.

The most plausible benign alternative is that the printed standard errors were rounded before the z statistics were computed. This explains the ratio differences described above. A second alternative is that the intervals were computed from profile likelihood rather than Wald approximations. The printed intervals are close to the Wald intervals derived from the printed z statistics, so this alternative does not produce a visible discrepancy at the printed precision. A third alternative is that the software reported z statistics computed on unrounded coefficients. This is again consistent with the rounding bounds above.

The audit did not check the other rows of Table 1, the rows of Tables 2 through 4, or the interaction terms. A single row of Table 2, the Meaning row, was spot-checked by hand. Its expected interval at printed precision is 0.3258 to 0.3342, derived, against a printed interval of 0.33 to 0.34. This is within the 0.03 tolerance but was not included as a check, so it is not counted in the verdict.

## Limitations & Scope of Verdict

The verdict covers four recomputations on three intercept rows and one p value in Table 1. It does not cover the model estimates, the choice of predictors, the random-effects structure, the sample composition, or the eye-movement dataset. The OSF data deposit was not retrieved, and no supplementary files were found by the precheck. No values were read off figure images. Every number in this report is either printed in the cached Table 1 XML, derived by arithmetic on printed values, or a rounding bound computed by the grid procedure described above.

The degrees of freedom used for the interval computation were set to 100000 to approximate Wald z intervals. This is an analyst choice, not a printed value. The sensitivity of the outcome to this choice was not separately computed.

The verdict is REPRODUCED_CLEAN for the four checks. It is not a statement about the scientific conclusions of the paper, the adequacy of the model specification, or the replicability of the saliency comparisons. The audit describes what the printed numbers permit to be recomputed, and the printed numbers agree with one another within rounding for the rows checked.
