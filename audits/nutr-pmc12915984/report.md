# Audit Report: Parenting under the triple burden of violence, depression, and poor diet quality: An intergenerational mother-child syndemic in Nepal.

- Work ID: `nutr-pmc12915984`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pgph.0005977`
- PMCID: `PMC12915984`
- Journal: PLOS global public health

## Target Work & Canonical Source Anchors

- `pmc_pmc12915984` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12915984&retmode=xml` (SHA-256: `915f8f39ae3ce043b97b3e26e54749086cf0b455e5590a9ae0c964bbc38f3c6d`)

The paper is a secondary analysis of the 2022 Nepal Demographic and Health Survey. The analytical unit is the mother-child dyad. The Table 1 footnote states that 2,019 dyads were the population for the mother-child syndemic prevalence, and 1,655 women were the population for the maternal exposures. The Methods state that 3.6% of the analytical sample had missing covariate information and that complete-case analysis with listwise deletion was used. Table 2 reports two household-wealth subpopulations with 1,139 and 807 observations. Those two numbers sum to 1,946, which equals 2,019 x (1 - 0.036) = 1,946.3 within rounding, so the subgroup sizes are consistent with the stated deletion. The precheck run surfaced no retraction notice, expression of concern, or public-scrutiny notice for this record. The JATS record has no received or accepted dates, so no timeline check was run. Figures were not used for any number in this report.

## Audited Claims & Verbatim Quotes

The main claim concerns the three-way maternal interaction (IPV, depression, absent dietary iron) and child diarrhea. The Results state: "(aOR: 1.321, 95% CI: 1.000, 1.745, P = 0.05)" for Model 1a and "B = 0.027, 95% CI: -0.002, 0.055, P = 0.067" for Model 1b. The Abstract states "aOR=1.321, 95%CI:1.000, 1.745" and "B = 0.027, 95%CI:-0.002, 0.055". The Abstract values match Table 2. The Results also state that "The central finding is that in disadvantaged households, the syndemic interaction significantly increases the odds of child diarrhea, but not in advantaged households." Under the Methods, "3.6% of the analytical sample had missing covariate information" and "We conducted complete case analysis using listwise deletion." The Methods define the more disadvantaged group as "if they were in the bottom two quintiles". The Results describe the same group as "(poorer and poor levels of household wealth)", and the Table 2 header uses "Most Disadvantaged". These labels agree in substance, but the Results wording is not the same as the Table 1 labels. The Table 1 entry for absent iron, Least Poor, reads "(11.44. 23.66)*", where a period appears in place of the comma. That is a printed typo; it was not sealed because no kernel check binds it.

## Deterministic Forensic Verification

Rows run: 32 Table 2 items. These were 14 multiplicative (aOR) rows across Models 1a and 2a, 14 additive (B) rows across Models 1b and 2b, and 4 omnibus F tests. Rows sealed: 18. These were the 14 aOR rows (checks chk-5 to chk-18) and the 4 omnibus F tests (chk-1 to chk-4). The 14 additive B rows were not sealed, because the table prints B, a CI and a p-value but no standard error. The regression_consistency kernel without se tests CI containment only and is not substantive. Table 1 was not sealed: it has survey-weighted percentages with CIs and no printed counts.

All 18 sealed checks returned REPRODUCED_CLEAN from the kernel. The F tests were recomputed with the printed statistic rounded to two decimals. For Model 1b, F = 1.46 gives a recomputed p in the interval [0.10846, 0.11249] against a printed 0.1087. For Model 2b, F = 1.35 gives [0.16009, 0.16563] against a printed 0.1623. For Model 1a, F = 2.06 gives p = 0.00915 against a printed 0.009, and for Model 2a, F = 1.80 gives p = 0.02876 against a printed 0.029. These values were computed from F(16, 447), where 447 is the design degrees of freedom printed in the table.

For the aOR rows, the kernel checked log-scale midpoint symmetry and the CI-p decision. The kernel's symmetry test is coarse. I also recomputed each p-value from the printed aOR and CI under two references, a normal z and a t distribution with 447 df. The t reference is a benign alternative the paper does not rule out, since the Methods say svyset was used and the table prints design df 447. All 14 aOR p-values fall inside the rounding interval under the t reference. Under the normal reference, 13 of 14 do, and the exception is Model 2a absent iron (aOR 0.679, CI 0.279 to 1.649, printed p 0.391). Its normal-reference point value is 0.3930, with interval [0.3916, 0.3945], which sits just above the half-unit tolerance of 0.3915. Under the t(447) reference the point value is 0.3922 with interval [0.3908, 0.3937], which is inside tolerance. The row is therefore recorded as a near-threshold, benign-alternative case and not as a finding.

For the 14 additive B rows, I recomputed p-values from the printed B and CI under the normal and t(447) references. All 14 fall inside rounding intervals. The intervals are wide because the CI endpoints are printed to three decimals on coefficients of about 0.01. Examples are Model 1b depression (printed p 0.090, interval [0.066, 0.157] under the normal reference) and Model 1b IPV x depression (printed p 0.361, interval [0.231, 0.378]). These were not sealed, as described above.

The subgroup count check is an explained reconciliation. 1,139 + 807 = 1,946. The stated 3.6% missingness applied to 2,019 gives 72.7, so 73 dyads were dropped, and 2,019 - 73 = 1,946. This is consistent with the printed numbers and was not sealed as a kernel check.

Table 1 asterisks mark a significant difference between the poorest and least poor groups. A survey Wald test needs covariance information that is not printed, so the test cannot be reproduced deterministically. Using a normal approximation from the printed CIs, the four starred rows I checked by hand gave approximate z values of 2.7 for IPV, 2.6 for depression score, 2.4 for absent iron, and 2.7 for IPV plus absent iron. These approximations are consistent with the asterisks, but they ignore survey design and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the modelled structure: three maternal exposures, the three-way product term, and the child diarrhea outcome, split by household wealth. The sealed results give no counterfactual change, because every tested row reproduced. The sensitivity analysis below covers the rows that sit closest to a rounding or significance boundary.

The three-way Model 1a row is the main claim. Its printed p is 0.050, and the text reports "P = 0.05" together with an asterisk that the footnote defines as P < .05. The recomputed p from the printed CI is 0.0500 under both references, with rounding interval [0.0494, 0.0506] under the normal reference and [0.0494, 0.0506] under the t reference. The printed lower CI bound of 1.000 is rounded, so the true bound lies between 0.9995 and 1.0005. The significance statement depends on that rounding. The kernel returns REPRODUCED_CLEAN for this row. The claim is therefore at the 0.05 boundary, and the paper's own wording of "P = 0.05" matches the printed number.

For the Model 2a absent iron row, the printed p of 0.391 is inside tolerance under the t(447) reference and marginally outside it under a normal reference. The t(447) assumption is the reason this row is not treated as a finding.

Model 2a depression (printed p 0.045) is close to the 0.05 boundary. Model 1a depression (printed p 0.09) is printed to two decimals. Both reproduce within rounding under either reference. The Model 1b three-way B of 0.027 has a CI of -0.002 to 0.055 and a printed p of 0.067. The CI includes zero, which matches the p-value. The Results describe this as "P values were marginally insignificant", which is consistent with the printed numbers.

Benign alternative denominators and df were tested for the omnibus F tests. At F = 1.46, the recomputed p with df2 = 447 is 0.1105. It is 0.1112 with df2 = 400 and 0.1072 with df2 = 1000. The printed 0.1087 falls inside the F rounding interval for df2 = 447, so the printed value is consistent with the design df. The alternatives shift the p-value only in the third decimal, so they do not change the reading of the omnibus tests.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the 2a absent iron row is the reference distribution. The paper states it used svyset with a two-stage stratified design, and the omnibus tests use df2 = 447. Under a t(447) reference, the row reproduces. Under a normal reference, it misses by 0.0001 beyond the half-unit tolerance. This is recorded as a benign-alternative explanation, and no finding is sealed.

A second alternative is complete-case deletion. The subgroup sizes 1,139 and 807 sum to 1,946. The Methods state 3.6% missingness, which gives 73 dropped dyads from 2,019. This accounts for the difference, so no unexplained sample loss remains.

A third alternative concerns the wealth labels. The Results text says "(poorer and poor levels of household wealth)" while the Methods say "bottom two quintiles". These describe the same two categories, and the label mismatch is a wording issue rather than a numeric one.

Two items are not decided by the printed numbers. The additive B p-values are consistent within rounding, but no standard errors are printed, so no kernel check can confirm them. The Table 1 percentages and their asterisks depend on survey covariance that is not printed. The approximate z values I computed by hand are consistent with the asterisks, but they are not a reproduction.

Reviewer #2 in the PMC record states that the abstract appears to reverse the additive and multiplicative estimates. In the JATS text examined here, the Abstract values match Table 2, Models 1a and 1b. I did not check the manuscript version that reviewer read.

## Limitations & Scope of Verdict

This verdict covers only the printed numbers in Table 1, Table 2 and the in-text restatements, with the Abstract values checked against Table 2. It is an internal-consistency check. It does not rerun the regressions. The DHS microdata were not available in the cache, and the supplement with the model equations (S1 Text) was not retrieved, so the stated specifications were checked only against the Methods prose. Confidence in the causal reading of the interaction is outside this audit. The verdict is limited to whether the printed statistics agree with one another and with the stated test distributions within rounding.

Of the 32 Table 2 items run, 18 were sealed and 14 additive rows were recomputed off-kernel but not sealed. The sealed results were 18 REPRODUCED_CLEAN checks, with no discrepancy among them. One row, Model 2a absent iron, sits near the threshold under the normal reference and is inside tolerance under the t(447) reference. Table 1 was not sealed. Its survey-weighted percentages cannot be reproduced from the printed numbers.
