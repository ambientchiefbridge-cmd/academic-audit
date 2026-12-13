# Audit Report: Exploring higher education students' intention to adopt meta-education

- Work ID: `educ-pmc11064079`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2024.e29544`
- PMCID: `PMC11064079`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

The target is a research article by Al-Adwan, Alsoud, Li, Majali, Smedley and Habibi, published in Heliyon in 2024 (DOI 10.1016/j.heliyon.2024.e29544). It reports an online survey of 596 higher education students in Jordan, collected between April and July 2023, and analyzed with partial least squares structural equation modeling (PLS-SEM) using an extended Decomposed Theory of Planned Behavior model. The outcome is students' intention to adopt meta-education, which the paper describes as metaverse-based education.

The canonical source is the PMC JATS XML record `pmc_pmc11064079`, retrieved from the NCBI E-utilities efetch endpoint. Its SHA-256 digest is recorded in `source_snapshot.json`. The front matter of the cached record also contains a reference to a corrigendum (Heliyon, 2025, article e43226, PMCID PMC11979632). That corrigendum was not in the cached source and was not examined, so this audit does not state what it changes. The precheck reported no retracted references and no supplementary files for this record.

The record contains four tables and one figure. Table 1 gives construct reliability and validity, Table 2 gives discriminant validity, Table 3 gives explanatory and predictive power, and Table 4 gives the hypothesis tests. The figure is the research model diagram and was not used for any value. Every number in this report was taken from printed table cells or printed text, or was computed from those printed values.

## Audited Claims & Verbatim Quotes

The audit covers the Table 4 path coefficients, their bootstrap standard errors, t statistics, confidence intervals and p values. The Methods describe the analysis as follows: "PLS-SEM was selected for analysis based on the dataset's non-normal distribution". The Table 4 rows used as checks include "H1 ATT→ADI 0.316 0.181 0.316 0.032 9.757 0.251, 0.381 0.000 Supported" and "H2 SI→ADI 0.362 0.241 0.363 0.030 12.196 0.303, 0.419 0.000 Supported". The rows for H1a and H1b read "H1a PEU→ATT 0.145 0.022 0.144 0.046 3.154 0.051, 0.234 0.002 Supported" and "H1b PU→ATT 0.147 0.022 0.148 0.045 3.278 0.058, 0.233 0.001 Supported".

The table also reports that the bootstrap degrees of freedom are not printed. The t statistics are therefore read against a large-sample reference with 595 degrees of freedom (the sample size minus one). This assumption is stated because it cannot be checked against the paper. Changing it to an infinite-degrees-of-freedom normal reference moves each checked p value by less than 0.0001 and does not change its rounded value.

## Deterministic Forensic Verification

Six checks were run. Chk-1, chk-2, chk-3 and chk-4 used the `regression_consistency` verifier on the H1 (ATT to ADI), H2 (SI to ADI), H1d (ENJ to ATT) and H3d (SIN to PBC) rows. Each check tested whether the printed point estimate lies inside the printed 95 percent interval, and whether the printed interval is consistent with the point estimate plus or minus the critical value times the printed standard error (tolerance 0.03). The verifier does not test the printed t statistic against the coefficient and standard error, so that comparison was made separately by hand (see below). All four regression checks passed. The expected intervals were 0.2532 to 0.3788 for H1, and the printed interval was 0.251 to 0.381.

Chk-5 and chk-6 used the `nhst` verifier on the H1a (PEU to ATT) and H1b (PU to ATT) rows. Each recomputed the two-tailed p value from the printed t statistic with 595 degrees of freedom. For t = 3.154 the recomputed p value is 0.00169, which rounds to the printed 0.002. For t = 3.278 it is 0.00111, which rounds to the printed 0.001. Both passed.

Values used in these checks are of three kinds. Printed values are the Table 4 coefficients, standard deviations, t statistics, intervals and p values, and the sample size of 596 printed in the Methods. Derived values are the ratios beta divided by standard deviation, the recomputed p values, and the expected intervals. No value came from a figure image.

Outside the checks, I recomputed the reliability and validity statistics in Table 1 from its printed loadings. Composite reliability was computed as the squared sum of loadings divided by that quantity plus the sum of one minus the squared loading, and average variance extracted as the mean squared loading. For all 15 constructs the recomputed composite reliability agreed with the printed value at three decimals, and the recomputed average variance extracted agreed to within 0.001, which is the uncertainty expected from loadings printed to three decimals (for example ATT: CR 0.9114 against printed 0.911, AVE 0.7200 against printed 0.720). The square roots of the printed average variance extracted agreed with the diagonal of Table 2 at three decimals. These are arithmetic consistency results and are not counted as checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed Table 4 cells to the six checks, with the one row that was excluded from the checks.

Rounding bounds were computed for each printed ratio. Each printed value to three decimals carries an uncertainty of half a unit in the last place, and the ratio of a coefficient to a standard deviation was bounded by taking the extreme values of both. For H2a (PEI to SI) the printed coefficient 0.380 and standard deviation 0.041 give a beta-over-standard-deviation ratio of 9.268, and the rounding window for that ratio runs from 9.145 to 9.395. The printed t statistic is 9.89, which lies 0.495 above the upper bound. No printed value in the row other than the t statistic is inconsistent with the coefficient and standard deviation. The printed interval 0.297 to 0.459 has half-widths of 0.083 and 0.079, which is close to 1.96 times 0.041, so the standard deviation agrees with the interval and the t statistic is the cell that does not agree with the rest of its row. Under the audit rules this is a single-cell discrepancy and it is not counted. Either the printed t statistic or the implied one gives a two-tailed p value far below 0.001, so the printed p value of 0.000 and the significance decision are unaffected.

For the other thirteen rows of Table 4, the printed t statistic lies inside the rounding window implied by its coefficient and standard deviation. The H2b row, with coefficient 0.010 and standard deviation 0.040, has a t statistic of 0.245 against a window from 0.235 to 0.266, and its printed p value of 0.807 is at the edge of the rounding range, so it was not used as a check.

## Falsification Checks & Alternative Explanations

The six checks pass, which argues against any printed interval, standard error or t statistic being mutually inconsistent in the rows that were checked. The alternative explanation for the H2a t statistic is a typographical error in that cell, which is the case the audit rules treat as a single-cell discrepancy. A different explanation, that the standard deviation was computed from a different bootstrap run than the t statistic, cannot be tested because the bootstrap settings are not printed.

The paper contains several narrative statements that do not match the printed tables. These are listed here as discrepancies and are not counted, because no check type in the kernel tests narrative claims. (a) The Discussion states that ENJ "had the strongest effect on meta-education adoption intention", but Table 4 contains no ENJ to ADI path. The only ENJ path is ENJ to ATT, with coefficient 0.286. (b) The Results call the coefficients 0.286 (ENJ), 0.289 (RFC) and 0.362 (SI) "effect size" values. Table 4 reports effect sizes f squared as 0.096 for ENJ to ATT, 0.136 for RFC to PBC and 0.241 for SI to ADI. (c) The Results say that the effect sizes for the hypothesized paths ranged from medium to large except for SUI. Table 4 reports f squared values of 0.022 for PEU to ATT and PU to ATT and 0.065 for COM to ADI, which fall below the conventional medium threshold of 0.15. (d) The paragraph on perceived behavioral control first says RFC was "the strongest predictor (0.289)" of PBC and then says SIN "generated the strongest effect" on PBC, where Table 4 gives 0.333 for SIN. (e) The Results text says compatibility influences attitude (H1c, COM to ATT), but Table 4 labels the path COM to ADI.

The text also gives loadings for PU_4 and PEU_4 of 0.603 and 0.578. Table 1 gives 0.623 and 0.506 for the same items. The text also reports "4.44 %" of variance for the SI model, while the same sentence gives R squared as 0.444, which is 44.4 percent. These are single-cell discrepancies and are not counted.

## Limitations & Scope of Verdict

The verdict covers six checks: four regression-consistency checks on Table 4 rows and two p-value checks on Table 4 rows. It does not cover the discriminant-validity claims, the predictive-power claims in Table 3, the measurement model beyond the arithmetic recomputations described above, or the research model figure. The bootstrap degrees of freedom are not printed, and the checks use a stated large-sample reference that does not change any rounded p value in the rows checked.

The corrigendum referenced in the source record was not examined, and the audit makes no statement about whether it alters any value. The Methods describe a purposive snowball sample, which limits the generalizability of the coefficients, and the audit does not evaluate the sampling design. The narrative discrepancies listed above are recorded for the reviewer and are not findings of this audit. The verdict is limited to the internal consistency of the printed Table 4 values at their printed precision, with one single-cell t statistic recorded as a discrepancy and not counted.
