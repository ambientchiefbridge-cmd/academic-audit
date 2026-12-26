# Audit Report: Insulin Out-of-Pocket Spending Caps and Employer-Sponsored Insurance: Changes in Out-of-Pocket and Total Costs for Insulin and Healthcare.

- Work ID: `appl-pmc12636258`
- Track: `applied-econ`
- DOI: `10.1111/1475-6773.14656`
- PMCID: `PMC12636258`
- Journal: Health services research

## Target Work & Canonical Source Anchors

The audited article is a health services research paper on state insulin out-of-pocket caps and employer-sponsored insurance, published in 2025. The canonical source is the cached JATS XML record `pmc_pmc12636258` (SHA-256 `18d42635801e29adc5540a115971ec1a6727802311a5536968a903521c831332`). The Supporting Information was not retrieved, so the sensitivity tables (Tables A.1 to A.14) and the figures in it (Figures A.9 to A.11) are outside this audit.

The printed policy-year cohort is 218,441 insulin users: 27,834 cap-state fully insured, 22,131 cap-state self-funded, 97,239 control-state fully insured and 71,237 control-state self-funded. The year-prior cohort is 215,635. The four printed counts reproduce both totals exactly. The analysis is a triple difference-in-differences (DDD) estimated with generalized estimating equations, and the scope of this audit is the printed numbers in the main text and Tables 1 to 3.

## Audited Claims & Verbatim Quotes

Six passages carrying checked numbers are quoted below and were compared with Tables 1 to 3 and with each other.

- Abstract (Principal Findings): "p < 0.25" attached to the DDD estimate for annual total paid for healthcare, which is printed as -$1082 with a 95% CI of -$2918 to $755.
- Results, annual total paid for healthcare: "p = 0.25" for the same DDD estimate.
- Discussion: "p < 0.70" attached to the DDD estimate for annual total paid for insulin, printed as -$18 with a 95% CI of -$112 to $76.
- Results, annual total paid for insulin: "p = 0.70" for the same DDD estimate.
- Table 1, insulin fills: Long-acting "1,608,804 (53%) 2,046,700 (53%) 467,539 (52%) 662,046 (53%)" and Highly concentrated "26,704 (1%) 31,584 (1%) 8651 (1%) 11,015 (1%)", against "Entire period-All types" counts of 3,034,152, 3,869,019, 894,943 and 1,258,074.
- Abstract: the 95th-percentile annual out-of-pocket change is printed as -$347 with a 95% CI of "-$460 to $233". The Results print "-$460 to -$233".
- Table 3: the DDD for annual healthcare out-of-pocket spending is printed as -$133 with a 95% CI of -$210 to -$55 and "p = 0.008".

## Deterministic Forensic Verification

Rows run and dispositions:

1. Printed estimates against intervals: 24 estimates in Tables 2 and 3 were checked. Every estimate lies inside its printed interval, and every interval is centred on its estimate to within one unit of the printed precision. The quantile estimates in the Results text (25th to 95th percentile, annual and per 30-day) were checked the same way, with the same result. The 95th-percentile interval in the abstract is the exception and is sealed as chk-4.
2. Printed p-values against printed intervals: eight p-values were compared with the two-sided normal-reference p implied by their intervals, using the rounding bounds of the printed estimate and interval. Seven agree within rounding, including p = 0.19 (implied range 0.13 to 0.37) and p = 0.70 (implied range 0.698 to 0.717). The healthcare out-of-pocket p is printed as 0.008. Its interval (-$210 to -$55) gives z = 3.36 and p = 0.00077 (range 0.00068 to 0.00087). This row is not sealed; see the unsealed list.
3. Insulin fill percentages: eight cells in Table 1 were recomputed as count divided by the All-types denominator of the same column. All eight reproduce at the printed decimals: 53.02 (53), 52.90 (53), 52.24 (52), 52.62 (53) for Long-acting and 0.88 (1), 0.82 (1), 0.97 (1), 0.88 (1) for Highly concentrated. Sealed as check chk-3, REPRODUCED_CLEAN.
4. Abstract against Results, 95th-percentile interval: the abstract prints an upper limit of $233 and the Results print -$233, for the same estimate of -$347 and the same lower limit of -$460. Sealed as check chk-4, CLAIM_CONSISTENCY_MISMATCH, severity tier 2. The check compares the printed amount, 233, and records the printed sign separately as above or below zero.
5. Count-only sums: the cohort totals and claim totals reconcile exactly (218,441; 215,635; 2,728,289 fills in the two years; 9,056,188 across all years). These are count-only sums and are not counted as substantive checks.

Sealed checks: one FINDING_CONFIRMED (chk-4) and one REPRODUCED_CLEAN (chk-3).

Discrepancies seen but not sealed, with reasons:

- P-value operators. The abstract prints "p < 0.25" and the Discussion "p < 0.70", where the Results and Table 3 print 0.25 and 0.70. The printed intervals imply p of about 0.248 and between 0.698 and 0.717 (derived). A p-value of 0.248 is below 0.25 and also rounds to 0.25, so the two forms can both be true. These are explained and are not findings.
- Healthcare out-of-pocket DDD p-value. Table 3 and the Results print p = 0.008 for -$133 (-$210 to -$55). Under the normal reference used by the GEE Wald tests, the printed interval implies p of about 0.0008. No standard error, t or z is printed, and no check derives a p-value from an estimate and interval alone, so this row is not sealed. The significance decision is unchanged, but the printed p is inconsistent with its interval by roughly a factor of ten.
- Cap-state DiD for member out-of-pocket spending. Table 2 prints -$9 (-$10 to -$8). The printed means give fully insured $42 to $30 (-$12) and self-funded $37 to $35 (-$2), a difference of -$10. The four rounded means allow a difference between -$12 and -$8, so the printed estimate is within rounding. The estimate is a model output, so no further test is possible without the model specification.
- DDD from the Table 2 means. The means give -$6 for the triple difference, and the rounding range is -$10 to -$2. The printed -$5 lies inside that range.
- Results sentence on prescriptions. The Results state "No change was seen" for total annual paid for all prescriptions. In the same sentence, the control-state DiD of -$236 (-$389 to -$84) excludes zero. This is a narrative statement and no check was run on it.
- Table 1 percentages. Age-category and plan-type percentages have no printed category counts, so they have no printed denominator and were not recomputed. Plan-type columns sum to 100, 100, 100 and 101 percent, which is consistent with rounding.
- Cost-shift arithmetic in the Discussion. The stated range of $49 to $67 per utilizer per year equals the annual out-of-pocket estimate of -$67 less the total-paid estimate of -$18 (49), and -$67 alone when the total-paid change is zero. This arithmetic is consistent with the printed estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the abstract interval, the Results interval implies a symmetric 95% interval around -$346.5 with half-width 113.5, consistent with the printed -$347. Replacing the abstract's upper limit with -$233 would restore consistency. Under the printed +$233, the abstract interval would include zero, so the 95th-percentile example in the abstract would not show a significant change while the Results do.

For the healthcare out-of-pocket p-value, the implied value is about 0.0008 under the printed interval. A printed 0.008 would be inconsistent with that interval by about a factor of ten. The printed significance decision (p below 0.001 under the interval, or 0.008 as printed) is unchanged, since both are below 0.05.

For the cap-state DiD, the table means imply -$10 while the printed model estimate is -$9. The difference is inside the rounding range of the four means, so no sensitivity to the averaging scheme is needed for the verdict.

## Falsification Checks & Alternative Explanations

For chk-4 the matched context is identical: the same estimate, the same lower limit, the same outcome and the same percentile. One alternative is that the abstract uses a single minus sign for both limits. It does not do so elsewhere, because the same abstract prints an interval of -$2918 to $755, and the Results also give $755 as a positive value.

For chk-3, the methods state that insulin claims were identified using National Drug Codes for insulin products. The percentages reproduce only with the All-types denominators printed in the same column, which is the reading tested. No other denominator is printed for these rows. The alternative that the Long-acting and Highly concentrated rows use an unprinted subset denominator was not tested because no subset total is printed.

The second alternative for chk-4 is that the abstract's sign is correct. A positive upper limit would make the interval asymmetric about the estimate, which the Results interval contradicts. The alternative that the abstract interval refers to a different quantity was not supported: the same estimate, -$347, is printed in both places.

For the cap-state DiD and the DDD from means, the alternative that the model includes covariates or weights that move the estimate away from the unadjusted means was considered. The paper reports partially and fully adjusted models in the Supporting Information, which were not retrieved, so this alternative is not ruled out for those rows.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the main text, Tables 1 to 3, the Abstract and the Discussion. The Supporting Information, which contains the modelling equations, the state exclusions and the sensitivity analyses, was not retrieved, so no statement about those analyses is made. The generalized estimating equation models are not specified in the main text, so the difference-in-differences and triple-difference estimates were not recomputed from the underlying claims. The quantile regression figures were not used.

The unsealed items were checked by hand and are not verdict-bearing. The sealed finding concerns one sign in the abstract and does not change any primary estimate. The quantile intervals that appear only in the Results text were checked for symmetry and not against any figure.
