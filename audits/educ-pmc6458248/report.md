# Audit Report: Exploring the Dimensional Structure of Bullying Victimization Among Primary and Lower-Secondary School Students: Is One Factor Enough, or Do We Need More?

- Work ID: `educ-pmc6458248`
- Track: `education-policy`
- DOI: `10.3389/fpsyg.2019.00770`
- PMCID: `PMC6458248`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors



- `pmc_pmc6458248` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6458248&retmode=xml` (SHA-256: `192b25845045453070d71df56bae9de606c26a5706cd0a7d085efc2669e9c036`)

The study compares three models of bullying victimization in 1,311 students from grades 3 to 8 in eight upper-primary and four lower-secondary schools: a one-factor model, a three-factor model with correlated verbal, physical and social factors, and a bi-factor model with a general factor plus three uncorrelated specific factors. The verified JATS full text was read from the cached canonical source. The article carries no retraction or Expression of Concern in the precheck record, and no pre-audit scrutiny notice was found for it. Figure 1 shows the model diagrams and was not used for any check.

## Audited Claims & Verbatim Quotes

The fit indices are printed in Table 2 under the heading "Model fit". The chi-square row reads "1022.752 (135)", "469.95 (132)" and "259.58 (120)" for the one-factor, three-factor and bi-factor models, and the RMSEA row reads "0.07", "0.04" and "0.03". The Methods describe the RMSEA as "the root mean square of approximation (RMSEA)". The sample is stated as "Sample consisted of 1311 students attending grade 3-8 in 8 upper-primary schools [51 classrooms, N = 807" and, for the second group, "4 lower-secondary schools [32 classrooms N = 504". The Table 1 caption gives "N = 1311". The Methods also state that about 2% of observations had partial missing data and that the authors retained those observations rather than imputing them.

## Deterministic Forensic Verification

Four checks were sealed and all four reproduce. Three test the RMSEA for each model. The one-factor RMSEA recomputes to 0.0709 against a printed 0.07, the three-factor RMSEA to 0.0442 against a printed 0.04, and the bi-factor RMSEA to 0.0298 against a printed 0.03. The fourth check is a partition: the two school groups in the Methods, 807 and 504 students, sum to 1,311, which equals the printed total. No check returned a discrepancy.

Several printed statistics are listed in the examination inventory but not sealed. The Table 1 means and standard deviations were tested for feasibility with a bounded-distribution check and all nine rows were feasible, but the scale maxima needed as bounds are not printed as tokens that can be bound to the source, so the rows are inconclusive rather than sealed. The I-ECV values in Table 2 were recomputed by hand from the bi-factor loadings; all 18 fall within rounding bounds, but no sealed check covers them. CFI, TLI, AIC and BIC, the factor loadings, the Table 3 correlations and the alpha values were not recomputed, because the printed inputs do not determine them.

## Counterfactual Mechanism & Sensitivity Analysis

The RMSEA is a function of the chi-square statistic, its degrees of freedom and the sample size. The sensitivity question is therefore whether the printed values depend on the exact sample size. Using the sample size of 1,311 gives 0.07085, 0.04421 and 0.02980. Reducing the sample size by 2 percent, to 1285 students, which approximates the partial-missing observations the authors retained, gives 0.07156, 0.04465 and 0.03010. All six values round to the printed two-decimal figures of 0.07, 0.04 and 0.03, so the printed RMSEA values do not depend on the exact sample size within the range the Methods describe. The rounding boundaries are 0.065 and 0.075 for the first model, 0.035 and 0.045 for the second, and 0.025 and 0.035 for the third; each computed value lies inside its boundary.

The sealed partition has no tolerance to adjust: 807 plus 504 equals 1,311 exactly, and the Methods describe these two groups as the whole sample. The teacher group of 83 is described separately and is not part of the student total, so it does not enter the partition.

## Falsification Checks & Alternative Explanations

For every sealed check the alternative explanations were tested. A different denominator for the RMSEA would have to be a sample size other than 1,311 or 1,285, and the sensitivity analysis above shows that neither changes any printed value. A different RMSEA formula could move the value by a few ten-thousandths; the kernel reports both the N-1 and N-g conventions, and the two differ by less than 0.0001 for all three models, which is below the rounding resolution. A chi-square reported for a different model than the one labelled would produce a different RMSEA; the Table 2 chi-square and RMSEA values for each column are consistent with one another, so the label mapping is supported by the table itself.

For the partition, the alternative is that the two school groups overlap or that a third group was counted in the total. The Methods name only these two groups, and the partition is exact, so neither alternative is supported by the printed text.

The inconclusive table rows have their own alternatives. The Table 1 feasibility result could fail if the true instrument maximum were lower than the observed range, but the bounded-distribution check was run on the observed ranges and remained feasible, so no feasibility conclusion is drawn from the rows that were not sealed.

## Limitations & Scope of Verdict

The audit covers the printed text, Table 1, Table 2 and the Methods of the cached JATS source. Individual-level responses were not available, so no check reruns a model on record-level data and no check tests a factor loading or a correlation. The supplementary files were not retrieved. CFI, TLI, AIC and BIC were not recomputed, and the comparison among the three models rests on the RMSEA values and the printed text. The verdict is limited to the four sealed checks and makes no claim about the measurement theory, the choice of model, or the substantive conclusions about bullying victimization. The reproduction of the RMSEA values shows only that the printed chi-square, degrees of freedom and sample size are consistent with the printed RMSEA; it does not establish that the models fit the data well or that the bi-factor model is the correct representation of victimization.

The study compares three models of bullying victimization in 1,311 students from grades 3 to 8 in eight upper-primary and four lower-secondary schools: a one-factor model, a three-factor model with correlated verbal, physical and social factors, and a bi-factor model with a general factor plus three uncorrelated specific factors. The verified JATS full text was read from the cached canonical source. The article carries no retraction or Expression of Concern in the precheck record, and no pre-audit scrutiny notice was found for it. Figure 1 shows the model diagrams and was not used for any check.

## Audited Claims & Verbatim Quotes

The fit indices are printed in Table 2 under the heading "Model fit". The chi-square row reads "1022.752 (135)", "469.95 (132)" and "259.58 (120)" for the one-factor, three-factor and bi-factor models, and the RMSEA row reads "0.07", "0.04" and "0.03". The Methods describe the RMSEA as "the root mean square of approximation (RMSEA)". The sample is stated as "Sample consisted of 1311 students attending grade 3-8 in 8 upper-primary schools [51 classrooms, N = 807" and, for the second group, "4 lower-secondary schools [32 classrooms N = 504". The Table 1 caption gives "N = 1311". The Methods also state that about 2% of observations had partial missing data and that the authors retained those observations rather than imputing them.

## Deterministic Forensic Verification

Four checks were sealed and all four reproduce. Three test the RMSEA for each model. The one-factor RMSEA recomputes to 0.0709 against a printed 0.07, the three-factor RMSEA to 0.0442 against a printed 0.04, and the bi-factor RMSEA to 0.0298 against a printed 0.03. The fourth check is a partition: the two school groups in the Methods, 807 and 504 students, sum to 1,311, which equals the printed total. No check returned a discrepancy.

Several printed statistics are listed in the examination inventory but not sealed. The Table 1 means and standard deviations were tested for feasibility with a bounded-distribution check and all nine rows were feasible, but the scale maxima needed as bounds are not printed as tokens that can be bound to the source, so the rows are inconclusive rather than sealed. The I-ECV values in Table 2 were recomputed by hand from the bi-factor loadings; all 18 fall within rounding bounds, but no sealed check covers them. CFI, TLI, AIC and BIC, the factor loadings, the Table 3 correlations and the alpha values were not recomputed, because the printed inputs do not determine them.

## Counterfactual Mechanism & Sensitivity Analysis

The RMSEA is a function of the chi-square statistic, its degrees of freedom and the sample size. The sensitivity question is therefore whether the printed values depend on the exact sample size. Using the sample size of 1,311 gives 0.07085, 0.04421 and 0.02980. Reducing the sample size by 2 percent, to 1285 students, which approximates the partial-missing observations the authors retained, gives 0.07156, 0.04465 and 0.03010. All six values round to the printed two-decimal figures of 0.07, 0.04 and 0.03, so the printed RMSEA values do not depend on the exact sample size within the range the Methods describe. The rounding boundaries are 0.065 and 0.075 for the first model, 0.035 and 0.045 for the second, and 0.025 and 0.035 for the third; each computed value lies inside its boundary.

![Model comparison and sample partition](diagrams/mechanism.svg)

The sealed partition has no tolerance to adjust: 807 plus 504 equals 1,311 exactly, and the Methods describe these two groups as the whole sample. The teacher group of 83 is described separately and is not part of the student total, so it does not enter the partition.

## Falsification Checks & Alternative Explanations

For every sealed check the alternative explanations were tested. A different denominator for the RMSEA would have to be a sample size other than 1,311 or 1,285, and the sensitivity analysis above shows that neither changes any printed value. A different RMSEA formula could move the value by a few ten-thousandths; the kernel reports both the N-1 and N-g conventions, and the two differ by less than 0.0001 for all three models, which is below the rounding resolution. A chi-square reported for a different model than the one labelled would produce a different RMSEA; the Table 2 chi-square and RMSEA values for each column are consistent with one another, so the label mapping is supported by the table itself.

For the partition, the alternative is that the two school groups overlap or that a third group was counted in the total. The Methods name only these two groups, and the partition is exact, so neither alternative is supported by the printed text.

The inconclusive table rows have their own alternatives. The Table 1 feasibility result could fail if the true instrument maximum were lower than the observed range, but the bounded-distribution check was run on the observed ranges and remained feasible, so no feasibility conclusion is drawn from the rows that were not sealed.

## Limitations & Scope of Verdict

The audit covers the printed text, Table 1, Table 2 and the Methods of the cached JATS source. Individual-level responses were not available, so no check reruns a model on record-level data and no check tests a factor loading or a correlation. The supplementary files were not retrieved. CFI, TLI, AIC and BIC were not recomputed, and the comparison among the three models rests on the RMSEA values and the printed text. The verdict is limited to the four sealed checks and makes no claim about the measurement theory, the choice of model, or the substantive conclusions about bullying victimization. The reproduction of the RMSEA values shows only that the printed chi-square, degrees of freedom and sample size are consistent with the printed RMSEA; it does not establish that the models fit the data well or that the bi-factor model is the correct representation of victimization.
