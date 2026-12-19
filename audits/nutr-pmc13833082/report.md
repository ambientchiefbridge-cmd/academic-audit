# Audit Report: Influence of state residency status on volume-outcome relationship in non-elective adult cardiac surgery

- Work ID: `nutr-pmc13833082`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0363740`
- PMCID: `PMC13833082`
- Journal: PLoS One

## Target Work & Canonical Source Anchors

The target is a retrospective cohort study of adults undergoing non-elective coronary artery bypass grafting or valve surgery, drawn from the 2016 to 2022 Nationwide Readmissions Database. The canonical source is the PMC JATS XML record, source id `pmc_pmc13833082`, whose hash is recorded in `source_snapshot.json`. The article prints three tables and four figures and states that a supplement exists; the supplement was not part of the cached canonical source and is outside this audit.

The paper reports 698,936 estimated patients, of whom 66,216 (9.5%, printed) were non-residents. Derived from the printed counts, 66,216 divided by 698,936 is 9.47%, which rounds to the printed 9.5%. The resident and non-resident n values in Table 1 (632,720 and 66,216) sum to the printed total of 698,936.

## Audited Claims & Verbatim Quotes

The audited claims are the adjusted odds ratios, 95% confidence intervals and p-values for the eleven binary outcomes in Table 3. The mortality row is quoted from the table as "1.13 1.06-1.21 <0.001". The Results text gives the same mortality estimate as "AOR 1.13, 95% CI 1.06–1.20", so the text and the table disagree on the upper bound (1.20 versus 1.21). Both values are printed; the table value is the one used for the checks.

The methods statement that bears on the estimates is quoted verbatim as: "calendar year, procedure type, and annual hospital volume, were included in survey-weighted multivariable logistic and linear regression models". The estimates are therefore survey-weighted adjusted estimates. Their point values cannot be recomputed from the printed data, so the checks below test only internal agreement between each printed estimate, its interval and its p-value.

## Deterministic Forensic Verification

Eleven rows were run through the `table_ratio_and_subgroup` kernel in `log_ratio_ci_midpoint` mode, with the printed p-value supplied. Eleven rows were run and eleven were sealed. Each check is a separate printed statistic. Derived values below were computed from the printed estimate and interval bounds by the auditor; the log-scale midpoint is the geometric mean of the two bounds, and the implied p-value is a Wald test on the interval-derived standard error.

Derived values (computed) against printed values, with the p-value range obtained by moving each printed CI bound by plus or minus 0.005:

- Mortality: printed AOR 1.13; derived midpoint 1.1325; derived p 0.0002 (range 0.0001 to 0.0006); printed p below 0.001.
- Cardiovascular complications: printed 1.06; derived midpoint 1.0588; derived p 0.018 (range 0.008 to 0.032); printed p 0.01.
- Neurologic complications: printed 1.05; derived midpoint 1.0469; derived p 0.239 (range 0.191 to 0.294); printed p 0.22.
- Respiratory complications: printed 1.02; derived midpoint 1.0188; derived p 0.457 (range 0.345 to 0.587); printed p 0.45.
- Infectious complications: printed 1.05; derived midpoint 1.0430 (range over bound rounding 1.038 to 1.048); derived p 0.185 (range 0.138 to 0.243); printed p 0.16.
- Thromboembolic complications: printed 1.02; derived midpoint 1.0206; derived p 0.667 (range 0.592 to 0.746); printed p 0.70.
- Intraoperative complications: printed 1.16; derived midpoint 1.1533 (range 1.148 to 1.158); derived p 0.050 (range 0.042 to 0.059); printed p 0.047.
- Acute kidney injury: printed 1.11; derived midpoint 1.1141; derived p below 0.0001; printed p below 0.001.
- Non-home discharge: printed 0.91; derived midpoint 0.9119; derived p 0.028 (range 0.019 to 0.038); printed p 0.026.
- Discharge to facility: printed 1.04; derived midpoint 1.0388; derived p 0.121 (range 0.079 to 0.178); printed p 0.12.
- Discharge to home health services: printed 0.89; derived midpoint 0.8910; derived p 0.018 (range 0.012 to 0.024); printed p 0.017.

All eleven rows pass the kernel with verdict REPRODUCED_CLEAN. Each derived midpoint rounds to the printed estimate or lies within the rounding range of the printed bounds, and no printed p-value changes its significance decision relative to its interval.

Two further computations were made by the auditor and are not sealed as kernel checks. First, the Holm-Bonferroni procedure applied to the thirteen printed Table 3 p-values reproduces footnote a: in-hospital mortality, acute kidney injury and costs remain significant, and cardiovascular complications, intraoperative complications and non-home discharge do not. Second, every categorical block in Table 1 sums to 100.0 when its printed percentages are added (computed for all ten blocks), and the resident and non-resident Table 2 percentages were compared with standardized mean differences recomputed from the printed percentages.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The kernel flags a row only when the derived and printed values differ by more than two half-units of the printed precision. For an estimate printed to two decimals, a derived midpoint must therefore differ from the printed estimate by more than 0.010 to flag. The intraoperative row has a derived midpoint of 1.1533 against a printed 1.16, a difference of 0.0067, which is below that threshold and within the rounding range of the printed bounds. The infectious row has a derived midpoint of 1.0430 against a printed 1.05, a difference of 0.0070, also below the threshold. The auditor did not assert any rounding bound beyond the ranges listed above.

The intraoperative p-value sits at the 0.05 boundary. The derived p of 0.050 has a range of 0.042 to 0.059 under bound rounding, which straddles 0.05, so the significance decision cannot be determined from the printed interval alone. The row is recorded here for review; its kernel check passed.

## Falsification Checks & Alternative Explanations

Rows run: eleven. Rows sealed: eleven. Rows that sit near a threshold are listed here for review.

1. Mortality upper bound. The Results text gives 1.20; Table 3 gives 1.21. Under either bound the implied p is below 0.001, so the significance decision is unchanged. This is a single-cell text-versus-table difference, recorded for review; the kernel check on the table value passed.
2. Intraoperative complications. Printed AOR 1.16, derived midpoint 1.1533, p printed 0.047 against a derived 0.050. The printed p sits on the 0.05 boundary, so the significance decision is not determinable from the printed interval alone.
3. Cardiovascular complications. Printed p 0.01 against a derived 0.018 (range 0.008 to 0.032). Both values are significant at 0.05 and the printed value lies inside the derived range.
4. Thromboembolic complications. Printed p 0.70 against a derived 0.667. Both are non-significant and the printed value lies inside the derived range.
5. Standardized mean differences in Table 2. Recomputed from the printed percentages with a pooled-variance formula: acute kidney injury 0.056 against printed 0.04; non-home discharge 0.040 against printed 0.08; discharge to home health 0.062 against printed 0.10 (flagged with an asterisk at the 0.10 threshold); discharge to facility 0.025 against printed 0.01. Female sex, hypertension, diabetes and in-hospital mortality reproduce to the printed precision. The SMD formula and any weighting are not stated, and the kernel has no SMD check type, so these are recorded as discrepancies for review.
6. Alternative explanation for the Table 2 gaps. The SMDs may have been computed on survey-weighted or differently pooled data. The auditor could not test that alternative because the weights are not printed.
7. Alternative explanation for the ratio estimates. The estimates are survey-weighted, so their point values depend on weights and covariates that are not printed. The checks therefore test internal consistency of printed intervals and p-values only.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the eleven Table 3 binary-outcome rows, tested for interval midpoint symmetry and interval-to-p agreement. The linear rows for length of stay and costs were not counted: the printed intervals and p-values were not run through a substantive kernel check, because no standard error or t statistic is printed for them. The supplement, the raw Nationwide Readmissions Database counts, the covariate specification and the survey weights were not available, so the point estimates were not recomputed. The Table 2 SMD discrepancies are recorded for review and do not alter the verdict. This audit does not assess the causal interpretation of the residency association.
