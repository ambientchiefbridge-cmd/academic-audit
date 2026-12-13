# Audit Report: "It just feels right": Perceptions of the effects of community connectedness among trans individuals

- Work ID: `psyc-pmc7535036`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0240295`
- PMCID: `PMC7535036`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7535036` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7535036&retmode=xml` (SHA-256: `9c2eb0c0db2c493d6cb6b9388327637163f64e8e840bef82f08267049459ea84`)

The target is a 2020 mixed-methods paper by Bowling, Barker, Gunn and Lace on trans individuals' perceptions of community connectedness. The paper reports semi-structured interviews with 20 participants and a cross-sectional online survey with 60 participants. The quantitative component fits a latent-variable model in which seven ordered survey items form a latent perceived-discrimination construct, and that construct is used as a covariate in regressions on self-rated physical health (Q8) and mental health (Q9). The lavaan model results are reported in Table 3, which contains every test statistic used in this audit. The audit uses the PMC JATS XML cached under the anchor above. The interview themes in Table 2 and the qualitative quotations were not audited, because they cannot be recomputed from printed values.

## Audited Claims & Verbatim Quotes

The methods section states the analysis tool. The verbatim sentence is: "Associations between latent constructs were explored using the R package lavaan [ 42 ]."

Table 3 prints the two regression rows that carry the audited statistics. The verbatim row text is: "Regressions : Physical Health Q8 ~ Discrimination -0.212 0.151 -1.407 0.159 Mental Health Q9 ~ Discrimination -0.519 0.130 -3.987 <0.0001".

The results text states that "only the one relating to the relationship between perceived discrimination and self-assessed mental health was statistically significant (β = -0.519; p<0.0001)." The audited claims are therefore the printed mental health estimate and z-value, the printed physical health estimate and z-value, and the printed p-values attached to them. The text labels the mental health estimate as a β. Table 3 labels the same column "Estimate" and does not state its scale, so the label is recorded here without being counted.

The paper also states interview composition: 18 of 20 participants were white (n = 18, 90%), 7 were aged 23 to 30 (n = 7, 35%), and 8 were trans women or feminine (n = 8, 40%). These percentages were recomputed from the printed counts.

## Deterministic Forensic Verification

Four kernel checks were sealed. Checks 1 and 2 are two-sided z tests on the printed z-values for the mental health row and the physical health row. Checks 3 and 4 verify that each printed estimate, standard error, and t-value are algebraically consistent. All four use the verbatim Table 3 locator.

Printed values are the estimates, standard errors, z-values, and p-values in Table 3, and the interview counts and percentages in the text. Derived values are the ratios of estimate to standard error and the two-sided p-values computed from the printed z-values. For the mental health row, the derived ratio is -3.992, and the two-sided p from the printed z of -3.987 is 6.69e-05. For the physical health row, the derived ratio is -1.404, and the two-sided p from the printed z of -1.407 is 0.1594.

Rounding bounds were computed, not asserted. Each printed estimate and standard error is given to three decimals, so each true value lies within plus or minus 0.0005. Under those limits the ratio for the mental health row lies between -4.012 and -3.973, which contains the printed -3.987. The ratio for the physical health row lies between -1.412 and -1.396, which contains the printed -1.407. The p-value range implied by the physical health z bounds is 0.158 to 0.163, which contains the printed 0.159. The mental health p-value range is 6.0e-05 to 7.1e-05, which is consistent with the printed p below 0.0001.

The seven measurement rows (Q2 to Q7 and the latent row) were also compared by the same method, and each printed z-value lies inside its derived rounding bounds. For example, the Q4 row prints 18.603, and the derived ratio is 18.724, with bounds of 18.556 to 18.896. These rows were not sealed as separate kernel checks. The interview percentages match their printed counts: 18 of 20 is 90 percent, 7 of 20 is 35 percent, and 8 of 20 is 40 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the single structure that carries the audited statistics: a latent perceived-discrimination construct with regression paths to self-rated mental and physical health. The printed values in the diagram are taken from Table 3. The figure itself, which carries boxed estimates, was not examined.

The significance decisions depend on the standard errors. Holding each estimate fixed, the mental health row would stop meeting the p below 0.0001 decision only if its standard error exceeded about 0.1334, which is 2.6 percent above the printed 0.130. The physical health row would reach p below 0.05 only if its standard error were below about 0.1082, which is 28 percent below the printed 0.151. These thresholds are derived from the printed estimates and are not reported values. The printed significance pattern is therefore not sensitive to rounding of the displayed values, but it is sensitive to the standard errors if they were misprinted by a substantial amount.

## Falsification Checks & Alternative Explanations

The first alternative is that the estimates are standardized rather than unstandardized. Standardization rescales the estimate and the standard error together, so the z-values and p-values computed here would be unchanged. The second alternative concerns the estimator. The paper does not state the estimator used by lavaan for ordinal indicators. Estimator choice changes the standard errors but does not change the arithmetic between the printed estimate, standard error, and z-value, which is what the checks test. A third alternative is that the z-values were computed from a different standard error than the one printed. The checks would then not reproduce, but all four rows reproduce within the printed precision, so no such mismatch was observed.

The sample size of the survey model is stated as 60 in the text, but Table 3 does not print the model sample size or the degrees of freedom. The standard errors cannot be checked against n from the printed values, so this is recorded as a limitation rather than as a check.

Discrepancies observed but not counted: the text calls the mental health estimate a β while Table 3 calls it "Estimate" without a stated scale; the text describes the association as strong, but no standardized effect size is printed to support that wording; and Figure 1 was not examined, so its boxed estimates were not compared with Table 3.

## Limitations & Scope of Verdict

The verdict covers only the printed statistics in Table 3 and the interview counts and percentages in the text. It does not cover the qualitative themes in Table 2, the interview excerpts, or the figure. The raw survey data are listed in the paper as an Open ICPSR project, but they were not downloaded, so no model was refit and no coefficient was re-estimated from data. The checks confirm internal arithmetic consistency of the printed table. They do not assess whether the latent construct is valid, whether the ordinal mapping in Table 1 is appropriate, or whether the regression supports any causal reading. The verdict is limited to computational reproduction of the printed quantities at the printed precision.
