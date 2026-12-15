# Audit Report: The impact of a health facility construction campaign on health service utilisation and outcomes: analysis of spatially linked survey and facility location data in Ethiopia.

- Work ID: `appl-pmc7454195`
- Track: `applied-econ`
- DOI: `10.1136/bmjgh-2020-002430`
- PMCID: `PMC7454195`
- Journal: BMJ global health

## Target Work & Canonical Source Anchors

The only canonical source is one JATS XML record, PMC7454195, retrieved from the NCBI efetch endpoint recorded in `source_snapshot.json` (SHA-256 `4649c6eeeb2dbb31ba6d4319e09ac63f45663bdcbbebfa7a7ff152954f9a5582`). The paper is by Croke, Mengistu, O'Connell and Tafere and appeared in BMJ Global Health. The editorial timeline fields in the snapshot are null, so no publication dates are asserted here.

The design is a difference-in-differences two-way fixed effects linear probability model. The authors combine four Ethiopia Demographic and Health Survey rounds (2000, 2005, 2011 and 2016) with a 2014 census of public facilities. The Methods text reports 2314 survey clusters and 175 557 births before a restriction on place-of-delivery information. The regression output is printed in Table 2 (any facility within 5 km, full and rural samples) and Table 3 (primary hospital openings, urban subsample, and any hospital openings). The Table 2 full-sample observation count for facility delivery is 41 941.

## Audited Claims & Verbatim Quotes

Four quantitative claims were audited. Each is a printed point estimate with a printed 95% interval in the Results text, and each has a matching coefficient and standard error in Table 2 or Table 3:

1. Facility delivery, full sample: "increases facility delivery by 7.2 percentage points (95% CI 5.2 to 9.1)". Table 2 Panel A prints 0.072 with standard error (0.010).
2. Facility delivery after primary hospital openings: "facility deliveries (18.2 percentage points, 95% CI 12.7 to 23.7)". Table 3 Panel A prints 0.182 with standard error (0.028).
3. Antenatal care visits, full sample: "increases the number of ANC visits by 0.38 (95% CI 0.24 to 0.52)". Table 2 Panel A prints 0.380 with standard error (0.072).
4. Caesarean sections after primary hospital openings: "caesarean sections (6.8 percentage points, 95% CI 2.5 to 11.2)". Table 3 Panel A prints 0.068 with standard error (0.022).

The Methods text states the standard-error convention: "Robust standard errors are clustered at the woreda (district) level." The locators for every quotation are stored in `proof.json` and were produced with `desk.py quote`.

## Deterministic Forensic Verification

Each claim was passed to the regression_consistency kernel (`verify_regression_parameter`) with the printed coefficient as `beta`, the printed standard error as `se`, and the printed interval as `ci_low` and `ci_high`. Table coefficients are fractions and were multiplied by 100 so that they share units with the text. The printed Table 2 and Table 3 standard errors carry three decimals, which gives a half-unit of 0.05 percentage points for the facility and caesarean rows and 0.0005 visits for the ANC row. The printed interval bounds carry one decimal in the text (half-unit 0.05 percentage points) and two decimals for the ANC bounds (half-unit 0.005 visits).

The kernel used a 0.95 level and a t quantile with 1000 degrees of freedom, which equals 1.9623. The number of woreda clusters is not printed, so this degrees-of-freedom value is an assumption, and the sensitivity to it is discussed below.

Derived values are listed here. The derived interval for check 1 is 5.24 to 9.16 percentage points, against a printed 5.2 to 9.1. For check 2 the derived interval is 12.71 to 23.69, against a printed 12.7 to 23.7. For check 3 the derived interval is 0.2387 to 0.5213 visits, against a printed 0.24 to 0.52. For check 4 the derived interval is 2.48 to 11.12, against a printed 2.5 to 11.2.

Rounding bounds were computed over the full half-unit ranges of beta and se, not asserted. For check 1 the lower derived bound ranges from 5.09 to 5.39 and the upper from 9.01 to 9.31, and both printed bounds fall inside those ranges. Check 2 gives lower 12.56 to 12.85 and upper 23.55 to 23.84. Check 3 gives lower 0.2372 to 0.2402 and upper 0.5198 to 0.5228. Check 4 gives lower 2.33 to 2.63 and upper 10.97 to 11.27. In all four checks the printed bounds overlap their derived rounding ranges.

The implied standard error from each printed interval, computed as (upper minus lower) divided by twice the t quantile, was 0.9937 pp for check 1 (range 0.9682 to 1.0192), 2.8028 pp for check 2, 0.0713 visits for check 3, and 2.2167 pp for check 4. Each implied range overlaps the printed standard-error rounding range.

The kernel tolerance `ci_tol` was set to the propagated rounding allowance: the coefficient half-unit, plus the t quantile times the standard-error half-unit, plus the printed-bound half-unit. This gives 0.1981 percentage points for checks 1, 2 and 4, rounded up to 0.2, and 0.0065 visits for check 3. All four kernel runs returned `feasible: true` with no anomalies, and all four are recorded as REPRODUCED_CLEAN. These are not counted as discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps: printed inputs, recomputed interval, and comparison with the printed interval. No value in this section was read off a figure image. Every number is either printed in the paper (coefficients, standard errors, interval bounds, and the Table 2 observation count) or derived by the computation described above.

The kernel's flag rule is that a row flags only when the derived and printed values differ by more than twice the printed half-unit. For the one-decimal percentage-point bounds that threshold is 0.10 points, and for the ANC bounds it is 0.01 visits. The largest central difference among the one-decimal rows is 0.0829 points (check 4, upper bound), and the ANC difference is 0.0013 visits. None of these exceeds its threshold, so under the stated rule none of the four rows would flag.

The sensitivity to the degrees-of-freedom assumption is larger than the sensitivity to rounding. If the cluster count were small enough that the t quantile exceeded about 2.00, the derived upper bound for check 1 would differ from the printed 9.1 by more than the 0.10 threshold. Under the kernel rule, that difference first exceeds the threshold at about 61 degrees of freedom. At 30 degrees of freedom (t of 2.042) the derived upper bound would be 9.24. The printed interval is therefore reproduced at the assumed large degrees of freedom and would not be reproduced at very small cluster counts. The count of woreda clusters is not printed in the paper.

## Falsification Checks & Alternative Explanations

The first alternative explanation is a different inference convention. The Methods state robust standard errors clustered at the woreda level, but do not state the cluster count or any small-sample correction. A different degrees-of-freedom rule would move the derived bounds by the amounts given above, and the result for check 1 depends on that rule. This is the main reason the verdict is limited to internal arithmetic consistency.

The second explanation is rounding of the printed coefficients and standard errors. Each printed value was tested over its full rounding range, and every printed bound lies inside the derived range, so rounding alone accounts for the small residual differences.

The Discussion has a label that does not match the Results. The Discussion sentence "The estimated 6.8 percentage point increase in facility delivery" assigns 6.8 points to facility delivery. The Results text assigns 6.8 points to caesarean sections, and Table 3 Panel A prints 0.068 in the caesarean row. This is a text labelling discrepancy. It was noted but not counted, and it does not enter any check.

The Discussion also states that the minimum detectable effect is approximately 0.4 percentage points, from a standard error of 0.2 percentage points. The figure 0.4 equals 1.96 times 0.2 (0.39), while a conventional 80 percent power calculation would give about 2.8 times 0.2 (0.56). This is a calculation convention and was not counted.

## Limitations & Scope of Verdict

The verdict covers four printed interval tuples from the Results text and Tables 2 and 3. It shows that each printed coefficient, standard error and 95% interval agree arithmetically within rounding, under the stated degrees-of-freedom assumption. Other printed intervals in the text, including the caesarean and neonatal full-sample and rural results, were not included in the kernel runs and are not covered by this verdict.

The regressions were not re-estimated. The DHS microdata and the 2014 facility census are not part of this audit, so the coefficients were taken as printed. The online supplementary appendix, which the paper references for event-study graphs, was not examined. No value was read off a figure image.

The verdict does not assess the causal design. It does not address the parallel-trends evidence, the selection concerns the authors discuss, or the measurement error from displaced survey coordinates that the Discussion describes. REPRODUCED_CLEAN here means only that the four printed uncertainty statements are internally consistent under the stated assumptions.
