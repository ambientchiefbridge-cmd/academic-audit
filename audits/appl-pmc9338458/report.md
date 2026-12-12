# Audit Report: The Deferred Action for Childhood Arrivals program and birth outcomes in California: a quasi-experimental study.

- Work ID: `appl-pmc9338458`
- Track: `applied-econ`
- DOI: `10.1186/s12889-022-13846-x`
- PMCID: `PMC9338458`
- Journal: BMC public health

## Target Work & Canonical Source Anchors

The target is a 2022 BMC Public Health article that estimates the association between the Deferred Action for Childhood Arrivals (DACA) program and birth outcomes, using California birth certificate records from June 2009 through May 2018. The authors compare births to likely DACA-eligible mothers with births to demographically similar ineligible mothers in a difference-in-differences design. Eligibility is proxied by maternal birthdate, with a one-year window on each side of the June 15, 1981 cut-off, and the primary sample is restricted to singleton live births from the 15 leading DACA countries of origin.

The canonical source for this audit is the PubMed Central JATS full-text record listed below. Every quotation and table value in this report was located through the verified locator tool against that single cached file. The publisher's Figure 1, a coefficient plot, is an image and no values were read from it.

- `pmc_pmc9338458` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9338458&retmode=xml` (SHA-256: `8dbd7d7ee06505f0b258eb4dfc6ba4e53bf485a86bed40e48614e5bf3c57128b`)

The Methods state that the analysis was pre-registered at EGAP (identifier 20190605AB). The registry entry was not retrieved, so no registry comparison was performed. The supplementary eTables and the Supplemental Appendix were also not read, because the supplement was not in the cached source.

## Audited Claims & Verbatim Quotes

The Abstract makes the headline claim: "In the 7 years after its passage, DACA was associated with a lower risk of small-for-gestational age (− 0.018, 95% CI: − 0.035, − 0.002) and greater birthweight (45.8 g, 95% CI: 11.9, 79.7) for births to Mexican-origin individuals that were billed to Medicaid."

The Results section repeats the same coefficients with more decimals: "and greater birthweight (β: 45.77 g, 95% CI: 11.87, 79.68) and term birthweight (β: 44.34 g, 95% CI: 15.20, 73.45) for DACA eligible individuals in the years after DACA passage".

Table 2 prints the same cells as "45.77**" and "44.32**" for the Mexican-born Medicaid-only rows, with the note that "* p < 0.05, ** p < 0.01, *** p < 0.001".

The Methods sample statement reads: "We restricted the analytical sample to all live singleton births." Table 1 prints the two group sizes as "Observations 27,898 29,578", and Table 2 prints the all-payor top-15 sample as "Observations 57,476 57,476 57,476 57,476 53,351".

The Results text also states mean birthweight as "3323 g (SD: ± 521)" for eligible and "3322 g (SD: ± 520)" for ineligible mothers, which matches the Table 1 entries "3323 (521)" and "3322 (520)". That agreement was read by hand and was not counted as a check.

## Deterministic Forensic Verification

Four checks were run through the forensic kernel. All four returned REPRODUCED_CLEAN.

1. `economics_forensics`, mode `cross_table_sample_conservation`: the Table 1 group sizes sum to 57,476 (derived: 27,898 + 29,578), equal to the printed Table 2 all-payor top-15 Observations (57,476, printed). Relative difference 0.0 (derived).
2. `regression_consistency`, Table 2 Mexican-born Medicaid-only birthweight cell: printed beta 45.77, printed 95% interval (11.87, 79.68). The standard error 17.2979 was derived from the interval width with a t critical value at 22,400 degrees of freedom. The midpoint is 45.775 (derived), so beta minus midpoint is -0.005 (derived), inside the 0.01 tolerance for two-decimal printing. Two-sided p is 0.0081 (derived), consistent with the double star.
3. `regression_consistency`, Table 2 Mexican-born Medicaid-only small-for-gestational-age cell: printed beta -0.018, printed interval (-0.035, -0.002). Derived standard error 0.008418. Midpoint -0.0185 (derived), a difference of 0.0005 (derived), inside the 0.001 tolerance for three-decimal printing. Derived z is -2.138 and p is 0.0325, consistent with the single star.
4. `regression_consistency`, Table 2 Mexican-born Medicaid-only term birthweight cell at the table value 44.32: printed interval (15.20, 73.45), midpoint 44.325 (derived), difference -0.005 (derived). Derived p is 0.0029, consistent with the double star.

Two further checks were computed outside the kernel by the auditor, using a normal approximation with the interval-implied standard error. Across all 20 cells of Table 2, the printed stars match the two-sided p computed from the interval (20 of 20 cells, derived). The midpoint of each interval lies within the rounding tolerance of its printed beta in 19 of 20 cells (derived). The exception is the low-birthweight cell for Mexican-born Medicaid-only births, discussed below.

Three discrepancies were seen and are not counted as findings:

- Low-birthweight cell, Mexican-born Medicaid-only births. The printed beta is 0.001 and the printed interval is (-0.015, 0.013), so the midpoint is -0.001 (derived). Allowing for each printed value to be rounded to three decimals, beta minus midpoint must lie between 0.001 and 0.003 (derived), so the printed triple cannot be exactly symmetric. The kernel's default tolerance of 0.03 passes this cell. A tolerance of 0.001 flags it as a CI and standard error mismatch. It was not used as a check.
- Term birthweight, Mexican-born Medicaid-only births. The Results text gives 44.34 g. Table 2 prints 44.32, and its interval midpoint is 44.325 (derived), with rounding range 44.32 to 44.33 (derived). The text value is outside that range.
- Medicaid-only sample sizes. Table 2 prints 29,159 births for the top-15 Medicaid-only model. Table 1 prints Medicaid shares of 53.4 percent (n = 27,898) and 54.9 percent (n = 29,578). Those shares, with rounding bounds, imply between 31,107 and 31,165 Medicaid-billed births (derived), a gap of 1,948 to 2,006 births (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the difference-in-differences structure. The reported coefficient is the interaction between eligibility and the post-passage period. It equals the change in outcomes for the eligible group minus the change for the ineligible group, under the parallel-trends assumption the authors state. The coefficient is a comparison of changes, not of levels.

Counterfactual values for the discrepancies above, all derived:

- For the low-birthweight cell, centering the interval on the printed beta of 0.001 with the printed lower bound of -0.015 would require an upper bound of 0.017. Keeping the printed upper bound of 0.013 would require a lower bound of -0.011.
- For the term birthweight text value, a midpoint of 44.34 with the printed lower bound of 15.20 would require an upper bound of 73.48. The printed upper bound is 73.45, so the difference is 0.03 grams.
- For the Medicaid-only sample, no single value is proposed. The gap of about 1,950 to 2,000 births would be explained if the Table 1 percentages used a different denominator, for example births with a recorded payer. The auditor could not confirm this from the source text.

Sensitivity to the critical value: the standard error was derived with a t critical value at 22,400 degrees of freedom (1.96007, derived), against the normal value of 1.95996. The difference changes the expected interval bounds by less than 0.002 grams for the birthweight cells, and less than 0.0001 for the proportion cells (derived). It does not change any verdict.

Rounding bounds for the headline cells, derived: the midpoint of the Mexican-born Medicaid-only birthweight interval lies between 45.77 and 45.78, so the printed beta of 45.77 is reproduced within rounding. The midpoint of the small-for-gestational-age interval lies between -0.0190 and -0.0180 (derived), so the printed -0.018 is within rounding.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check cites the Methods sentence that describes the estimator: "We estimated linear models with robust standard errors in which we regressed each outcome on an indicator of whether the birth was to an individual." The sample check cites "We restricted the analytical sample to all live singleton births."

Alternative explanations for the low-birthweight cell mismatch include a transcription or typesetting error in one of the printed numbers, a rounding or reporting step applied before the interval was printed, or a model that produces asymmetric intervals. A standard linear model with a symmetric standard error produces symmetric intervals, so the third explanation is less likely, but the auditor did not have the replication code. The discrepancy is a printed-value inconsistency of 0.002 on a coefficient measured on the proportion scale. Whether it is a defect worth escalating is a judgment for the reviewer, and it was not escalated here.

For the term birthweight discrepancy, the text and the table could differ because the text was edited after the table was produced, or because a different model was reported in one place. The printed table value is the one consistent with its own interval.

For the Medicaid-only sample sizes, possible explanations include different denominators in Table 1 (for example, births with a missing payer being excluded from the percentages), exclusions in the Medicaid-only models that are not described in the main text, or a transcription error in one of the printed counts. The Methods state that 8.6 percent of observations were excluded for missing covariates (nativity, date of birth, education, parity, race and ethnicity, and infant sex). Payer status is not listed among them, and the supplement that might resolve the gap was not read.

The standard errors were derived under a normal approximation, and all 20 star assignments match that approximation. A test based on the paper's own standard errors could differ at the margin for cells with p-values near 0.05, such as the Top-15 Medicaid-only birthweight cell (derived p = 0.0511) and the Mexican-born all-payor birthweight cell (derived p = 0.0507). Both are unstarred, which is consistent with p-values above 0.05. Because the paper's own standard errors are not printed, the auditor cannot say whether they would fall on the other side of 0.05.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers four checks. One checks the arithmetic that links the Table 1 and Table 2 sample sizes. The other three check that the printed intervals are centered on the printed coefficients for three headline Mexican-born Medicaid-only cells, within rounding, and that the derived p-values match the printed stars. The verdict does not assess causal identification. It does not test the parallel-trends assumption, the placebo tests, the year-by-year estimates, the three-period specification, or the DACA eligibility proxy, because those are described in the eTables and the Supplemental Appendix, which were not read.

The standard errors used in the checks were derived from the printed intervals, not taken from the paper. The checks therefore cannot test the reported standard errors. No raw birth records were available, so no coefficient was re-estimated.

Three discrepancies were seen and not counted: the low-birthweight Medicaid-only cell, the term-birthweight text value of 44.34, and the Medicaid-only sample-size gap. Each was computed from printed values, and each depends on the assumption that the printed values refer to the same sample. The verdict does not depend on them, but a reviewer may wish to decide whether any of them meets the bar for a confirmed finding. The figure image was not read, and no value in this report was taken from it.
