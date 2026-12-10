# Audit Report: Refined Heart Failure Stages Incorporating Cardiorespiratory Fitness Are Differentially Associated With Heart Failure Risk in the Community.

- Work ID: `nutr-pmc13055785`
- Track: `nutrition-epi`
- DOI: `10.1161/jaha.125.045791`
- PMCID: `PMC13055785`
- Journal: Journal of the American Heart Association

## Target Work & Canonical Source Anchors

The target work is a 2026 Journal of the American Heart Association article that reclassifies traditional heart failure stages (healthy, stage A, stage B) by cardiorespiratory fitness, estimated as peak oxygen uptake. The canonical source is the PMC JATS XML record for PMC13055785, retrieved from the NCBI efetch endpoint and cached with SHA-256 `238f3742efc65d4a3c5e69925331b9b3842ce873b5d1a6799f7b782a5c9e6671`. The printed analytic sample is 1683 participants, of whom 522 were classified as healthy, 693 as stage A, and 468 as stage B (Table 2). The Results text reports a median follow-up of 20 years (range 0 to 23) and 99 incident heart failure events. The study design is an observational cohort analysis, and the audit treats all statistics as printed by the authors.

## Audited Claims & Verbatim Quotes

Four hazard-ratio rows from Table 3 were audited: the continuous cardiorespiratory fitness hazard ratio for all participants, the continuous hazard ratio for stage B, and the hazard ratios for cardiorespiratory fitness quartiles 1 and 3 against quartile 4. The verbatim printed row for all participants reads "All 1683 99 3.16 0.64 (0.51-0.81) 0.0002". The stage B row reads "Stage B 468 58 6.96 0.57 (0.43-0.76) 0.0001". The quartile 1 row reads "Quartile 1, 23.1-34.5 mL/kg per min (lowest CRF) 421 28 3.55 3.27 (1.59-6.71) 0.001", and the quartile 3 row reads "Quartile 3, 37.2-40.5 mL/kg per min 421 34 4.40 3.30 (1.72-6.31) 0.0003". The methods text states the model specification: "We then constructed Cox proportional hazard regression models, adjusted for age and sex, relating HF stages (and substages) to HF risk." Each quote was located with the verified quote tool, and the source locators are recorded in proof.json.

## Deterministic Forensic Verification

Each hazard ratio was recomputed from its printed 95% interval on the log scale. The auditor derived the geometric midpoint of the interval, the standard error implied by the interval width (width divided by 2 times 1.96 on the log scale), the Wald z statistic, and the two-sided p-value. Each derived quantity was then compared with the printed value across the rounding interval implied by the two-decimal printing of the hazard ratio and bounds.

For the all-participant row, the printed hazard ratio 0.64 with interval 0.51 to 0.81 gives a derived geometric midpoint of 0.6427 (derived; rounding range 0.6376 to 0.6479, which contains the printed 0.64). The derived standard error is 0.1180, the derived z is -3.782, and the derived p is 0.00016 (derived; rounding range 0.00007 to 0.00033, which contains the printed 0.0002).

For the stage B row, the printed 0.57 with interval 0.43 to 0.76 gives a derived midpoint of 0.5717 (rounding range 0.5665 to 0.5769), a standard error of 0.1453, a z of -3.869, and a p of 0.00011 (rounding range 0.00005 to 0.00022, containing the printed 0.0001).

For quartile 1, the printed 3.27 with interval 1.59 to 6.71 gives a derived midpoint of 3.2663 (rounding range 3.2600 to 3.2727), a standard error of 0.3673, a z of 3.226, and a p of 0.00126 (rounding range 0.00120 to 0.00132, containing the printed 0.001).

For quartile 3, the printed 3.30 with interval 1.72 to 6.31 gives a derived midpoint of 3.2944 (rounding range 3.2883 to 3.3005), a standard error of 0.3316, a z of 3.601, and a p of 0.00032 (rounding range 0.00030 to 0.00034, containing the printed 0.0003).

Table 3 counts were also summed as an arithmetic consistency check. The quartile events 28, 24, 34, and 13 sum to 99, the quartile at-risk counts sum to 1683, the stage event counts 15, 26, and 58 sum to 99, and the stage at-risk counts sum to 1683. The stage-specific incidence rates imply person-time of about 10,000, 13,000, and 8,333 years (derived from events divided by printed rates), which sum to about 31,333 years, consistent with the printed overall rate of 3.16 per 1000 person-years (derived as 99 divided by 31,333).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in the diagram is the recomputation path: printed table values are converted to log-scale midpoints and Wald p-values, and those derived values are tested against the rounding intervals of the printed numbers. Because the bounds are printed to two decimal places, the derived p-value ranges are wide relative to the fourth decimal place of the printed p-values. Within those ranges, each printed p-value is reproduced, so no alternative rounding of the printed hazard ratio or interval would be needed to reconcile the row. The procedure does not recover the unrounded interval bounds, and it does not identify which unrounded value the authors used. The Table 5 hazard ratio for stage B2 was not used as a check, because its lower bound is printed with one decimal place, which a single decimal-precision parameter cannot represent without changing the rounding range.

## Falsification Checks & Alternative Explanations

The verdict uses the methods quote above as the stated model. Alternative explanations were considered for each row that sits near a tolerance boundary. The healthy-stage row (hazard ratio 1.37, interval 0.68 to 2.77, printed p 0.37) yields a derived p-range of 0.371 to 0.388, which touches the printed value only at its lower edge. This is within rounding, and it is not counted as a discrepancy, but it is reported here for transparency. Table 5 reports the comparison of substage H2 with H1 twice, once under a H1 reference and once under a corresponding-substage reference, with upper bounds of 0.94 and 0.91 and a shared printed hazard ratio of 0.12 and p of 0.04. Both rows have derived midpoint ranges and Wald p-ranges (0.019 to 0.049 for the first row) that contain the printed values, so the difference in upper bounds is not treated as a finding. The text describes stage B2 as having a 2.75-fold higher risk, while the corresponding-substage block gives 2.61 for B2 against B1; the two blocks use different reference groups, so the values are not in conflict. Among the rows recomputed here, no printed p-value fell outside the rounding-derived range.

## Limitations & Scope of Verdict

The verdict covers four hazard-ratio rows and the arithmetic of the Table 3 counts. It does not evaluate the Cox proportional hazards assumption test reported in the methods, the restricted cubic spline model, the ANOVA comparison of spline and linear models, or the age-and-sex adjustment strategy, because those depend on individual-level data that are not published. The audit did not recompute the t tests or Wilcoxon tests in Table 4, because the standard deviations, medians, and sample sizes needed for those tests are not printed in a form that yields the reported p-values. The article does not name the method used to compute its confidence intervals or p-values, so the recomputation assumes symmetric Wald intervals on the log scale; a different interval method would change the derived ranges. The two Table 5 rows for substage H2 both describe H2 against H1 yet print different upper bounds (0.94 and 0.91), and this audit does not determine which bound is correct. No figure values were read for this audit. All numbers in this report are either printed in the article (quoted or read from its tables) or derived by the auditor from printed values, and each derived value is labelled as such. The REPRODUCED_CLEAN verdict means only that the checked printed values can be reproduced from printed numbers within rounding. It is not a judgment about the study design, the validity of the exposure or outcome measurement, or the causal interpretation of the associations.
