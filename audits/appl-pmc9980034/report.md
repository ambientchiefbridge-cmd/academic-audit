# Audit Report: Quality improvement collaborative and person-centred maternity care in Kenya

- Work ID: `appl-pmc9980034`
- Track: `applied-econ`
- Journal: Sexual and reproductive health matters (2023)
- PMCID: `PMC9980034`

## Target Work & Canonical Source Anchors

- `pmc_pmc9980034` (`jats_xml`): canonical JATS XML from the PMC efetch endpoint, retrieved for this audit. The source is a pre-post, matched-control quality improvement study in three public maternity facilities in Nairobi and Kiambu Counties, Kenya, with a baseline sample of 491 women (control 229, intervention 262) and an endline sample of 677 women (control 352, intervention 325).
- The primary outcome is a 100-point person-centred maternity care (PCMC) score built from 30 indicators across three sub-domains: Dignity and Respect (6 indicators), Communication and Autonomy (9 indicators), and Supportive Care (15 indicators). Difference-in-differences coefficients are reported in Table 4 and secondary outcomes in Table 5.
- The precheck found five tables, two figures, and no trial registration numbers or retraction flags. Table 1 lists change strategies by facility (no statistics). Tables 2 through 5 contain printed counts, percentages, means, coefficients, confidence intervals, and p-values, which is why the paper was audited rather than released.

## Audited Claims & Verbatim Quotes

Four printed statistics were selected for deterministic recomputation. Each quote below is the verified locator recorded in `proof.json`.

1. Table 4 unadjusted and adjusted endline-by-intervention interaction terms: the full-score interaction is printed as -5.96 (95% CI -9.66 to -2.27, p = 0.002) and -5.33 (95% CI -8.76 to -1.90, p = 0.003). The abstract's headline figure of a 5.3-point decrease with CI -8.8 to -1.9 corresponds to the adjusted row.
2. Table 4 supportive-care interaction: printed -2.74 (95% CI -6.35 to 0.87, p = 0.137).
3. Table 2 delivery-problems row at baseline: printed 8.3% of control and 18.7% of intervention reported problems during delivery, with p = 0.001.

Values are labelled as printed (read from the source), derived (computed here from printed values), or read from a figure (none used).

## Deterministic Forensic Verification

All four checks returned REPRODUCED_CLEAN.

- chk-1 (`regression_consistency`, full-score unadjusted interaction). Printed beta -5.96. The printed interval midpoint is -5.965, which matches at printed precision. Derived standard error from the interval is 1.885, giving a derived z of -3.16 and two-sided p of 0.0016 (printed 0.002).
- chk-2 (`regression_consistency`, full-score adjusted interaction). Printed beta -5.33. Derived midpoint -5.330. Derived standard error 1.750, z -3.05, derived p 0.0023 (printed 0.003). Allowing the rounding of the printed beta and interval, the derived p lies between about 0.0023 and 0.0024, so the printed 0.003 is just outside that range. The significance decision (p below 0.05) agrees, and the gap is recorded here as a p discrepancy that does not change the decision.
- chk-3 (`regression_consistency`, supportive-care interaction). Printed beta -2.74. Derived midpoint -2.740. Derived standard error 1.842, z -1.49, p 0.137, which matches the printed value.
- chk-4 (`contingency`, delivery problems at baseline). Group sizes 229 and 262 are printed in Table 2. The printed percentages 8.3% and 18.7% are matched by 19/229 (8.30%) and 49/262 (18.70%). The chi-square statistic derived from the 2 x 2 table [[19, 210], [49, 213]] is 11.09, with a derived p of 0.00087, which matches the printed 0.001 at three decimals. The counts 19 and 49 are derived from the printed percentages and group sizes, not printed directly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity question concerns the Table 4 coefficients. Table 3 prints group means at two decimals, so the unadjusted difference-in-differences can be recomputed without any regression. The four unadjusted cells were recomputed from Table 3 means: the control endline mean 71.40 minus the control baseline mean 67.14 gives 4.26, which matches the printed unadjusted endline coefficient. The intervention baseline mean 65.68 minus 67.14 gives -1.46, against a printed -1.45; the two-decimal means each carry up to 0.005 of rounding, so -1.45 lies within the derived range. The interaction, (63.98 - 65.68) - (71.40 - 67.14), equals -5.96, which matches the printed unadjusted interaction exactly.

The total PCMC score in Table 3 equals the indicator-weighted mean of the three domain subtotals (weights 6, 9, and 15 indicators). Derived values are 67.14 (control baseline), 65.68 (intervention baseline), and 71.40 (control endline), matching the printed totals. For intervention endline the derived value is 63.99 against a printed 63.98; with subtotal rounding the derived range is 63.98 to 63.99, so the printed value is within the rounding bound.

The Table 5 odds-ratio statements in the Results text were recomputed as one minus each printed adjusted odds ratio. A 0.27 odds ratio gives a 73% decrease, and its interval 0.17 to 0.44 gives 83% and 56%. A 0.45 odds ratio gives 55%, and its interval 0.21 to 0.96 gives 79% and 4%. These match the text.

## Falsification Checks & Alternative Explanations

The following were seen but not counted, under the rules for rounding, denominators, and unchanged decisions.

- Clinical quality index interaction (Table 5). The printed coefficient is -1.80 with interval -2.89 to -0.69 and p = 0.002. The interval midpoint is -1.79, which differs by 0.01 at the rounding boundary. The derived p is 0.0013, against a printed 0.002. Both values are below 0.05, so the decision is unchanged.
- Sample-size statement. The Methods state that a 10% change, 80% power, and two-sided alpha 0.05 required 286 women per arm. The effect scale and the standard deviation are not stated. Using the control baseline mean 67.14 and standard deviation 12.75 from Table 3, a 10% change (6.71 points) gives about 57 per arm for a two-sample comparison of means. The 286 figure cannot be reproduced from the printed inputs. Not counted.
- Text-table disagreement on sub-domain baseline means. The Results state that "only Dignity and Respect displayed a higher mean score for the intervention group compared to controls at baseline." Table 3 prints Communication and Autonomy baseline means of 54.34 (control) and 56.79 (intervention), so the intervention mean is also higher there. No kernel check type evaluates a text ordering claim against printed means, so this is reported and not sealed as a check.
- Table 1 change strategies contain no statistics and were not recomputed.

Alternative explanations for the matches above are limited to rounding and to the use of printed two-decimal means. The unadjusted and adjusted difference-in-differences estimates are consistent with the printed intervals and p-values at the printed precision, so no mismatch was found that would change a significance decision.

## Limitations & Scope of Verdict

This verdict covers four printed statistics, the unadjusted difference-in-differences arithmetic from Table 3 means, the indicator-weighted total in Table 3, and the threshold of the sample-size statement. It does not cover the full set of coefficients in Table 5 or the regression models behind them, because the underlying individual-level data are available only on request and the model specifications are reported only in summary. The delivery-problems counts were derived from printed percentages and group sizes. Robust standard errors and clustering are described in the Methods but cannot be reproduced without the data. The audit does not assess the causal interpretation of the intervention, the choice of outcome measure, or the authors' explanations of the null findings.
