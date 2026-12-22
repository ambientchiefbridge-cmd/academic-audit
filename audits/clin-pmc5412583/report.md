# Audit Report: Efficacy and Safety of Brexpiprazole (OPC-34712) as Maintenance Treatment in Adults with Schizophrenia: a Randomized, Double-Blind, Placebo-Controlled Study.

- Work ID: `clin-pmc5412583`
- Track: `clinical-trials`
- DOI: `10.1093/ijnp/pyw076`
- PMCID: `PMC5412583`
- Journal: The international journal of neuropsychopharmacology (2017)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC5412583, recorded in `source_snapshot.json` and used for every locator in `proof.json`. The trial is a phase III, multicenter, double-blind, placebo-controlled maintenance study. A total of 524 patients were enrolled, 406 in an open-label conversion phase and 118 directly into a single-blind stabilization phase. Of the 202 patients who met stability criteria, 97 were randomized to brexpiprazole and 105 to placebo. The efficacy sample for the final maintenance analysis is 200 patients (96 brexpiprazole, 104 placebo).

Two NCT records (NCT01435928 and NCT01668797) are cached by precheck. Their registered endpoints were not compared with the paper, so no registry check was run.

Every printed value used here comes from the JATS tables or running text. No value was read from a figure image. The Kaplan-Meier figure, the patient disposition figure and the supplementary figures were not read as images.

Derived arithmetic that reconciles: 97 plus 105 gives 202; 96 plus 104 gives 200; 406 plus 118 gives 524; and 97 plus 104 gives 201, the maintenance safety sample. The safety sample has one fewer placebo patient than the randomized sample, and the text does not explain this. The 71% reduction in impending relapse risk stated in the body text (it does not appear in the abstract) equals 1 minus the final hazard ratio 0.292, which is 0.708.

## Audited Claims & Verbatim Quotes

The audited claims are the hazard ratios for time to impending relapse in the final and interim analyses, and the chi-squared comparison of impending relapse proportions in the maintenance phase. The quoted passages are the hazard ratio phrases in the results text, the relapse proportions "13.5% [n=13/96] vs 38.5% [n=40/104]", and the sample-size sentence "included 200 patients". The method sentences quoted are the Cox model sentence and the sentence that names the chi-squared test for the key secondary analysis.

## Deterministic Forensic Verification

Precheck found three tables and two figures. Three rows were run through the kernel and all three were sealed. Two are `table_ratio_and_subgroup` checks in `log_ratio_ci_midpoint` mode on the final and interim hazard ratios, and one is a `contingency` check on the 2 by 2 relapse table with a `chi2_uncorrected` test.

For the final hazard ratio, the printed value 0.292 lies 0.00038 from the geometric midpoint of its interval, and the rounding tolerance is 0.00050. For the interim hazard ratio, 0.338 lies 0.00041 from the midpoint, inside the same tolerance. For the relapse table, the uncorrected chi-squared test gives P = 0.0000662, which matches the printed P < .0001. The 13 and 40 event counts and the 96 and 104 denominators are printed. The non-event cells 83 and 64 are derived by subtraction and are bound that way in the bundle.

The check-level derived values are as follows. The Yates-corrected P for the same table is 0.000129, which would not satisfy P < .0001; the printed test is named only as a chi-squared test, so the uncorrected variant is the one recorded. Fisher's exact P is 0.0000964, which also satisfies the printed inequality. The printed percentages 13.5 and 38.5 reproduce from the counts.

Hand-computed results that were not sealed as kernel checks are these. The stability comparison 79.2% (76/96) against 56.7% (59/104) gives uncorrected chi-squared P = 0.00071, matching the printed .0007. The withdrawal percentages 1.7% (7/406), 4.5% (21/464), 1.0% (4/406) and 6.0% (28/464) reproduce. The exposure percentage 51.5% (50/97) and the dose percentage 99% (96/97) reproduce. All printed percentages in Table 3 reproduce against the printed denominators 464, 97 and 104. The female and White percentages in Table 1 also reproduce.

Three rows were run and three were sealed. The hand-computed results above are not included in those counts.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The schematic shows the comparison: stabilized patients randomized to brexpiprazole or placebo, followed for time to impending relapse, with the hazard ratio as the outcome measure. It is drawn from the text and was not read from any figure.

For the sensitivity of the sealed rows, a printed ratio would need to move by more than the tolerance, 0.00050 for three decimals, before the midpoint test would fail. The printed values are within 0.00041 of their midpoints, so no alternative value is needed. For the relapse table, changing the test variant changes the answer: the Yates variant gives P = 0.00013, which would not satisfy the printed P < .0001. The paper says only "chi-squared test" and does not state whether a continuity correction was used, so the uncorrected variant is an assumption of this audit. The paper's other chi-squared result supports it: for stability at last visit (76/96 against 59/104) the uncorrected test gives P = 0.00071, matching the printed .0007, while the Yates variant gives 0.0012, which does not.

The Cox-model P values are a different matter. The text says the P values come from the log-rank test, not from the Cox model. The Wald P implied by the printed interval is 0.00012 for the final hazard ratio and 0.0013 for the interim hazard ratio, against printed values below .0001 and .0008. These differ because the log-rank score test and the Wald test from a Cox model are different tests. Neither printed P changes its decision. The check therefore omits reported P values for the two hazard ratios.

## Falsification Checks & Alternative Explanations

Several printed items did not reproduce or could not be tested with the available numbers. They are listed here and were not counted.

- Table 2, maintenance treatment difference for PANSS total: the difference -7.95 equals 3.25 minus 11.20. The printed interval implies a standard error of 2.32, whereas the two least-squares standard errors 1.94 and 1.77 give 2.63 if they were independent. The gap fits positive covariance between least-squares means in an ANCOVA, which is not printed, so no discrepancy is asserted.
- Precheck's Carlisle-Stouffer lead for Table 2 baseline variables reported zero P values for 16 variables. Only one variable was checked by hand: PANSS total at maintenance baseline, 56.66 (8.51) with 96 patients against 58.07 (8.13) with 104, Welch t = 1.20. That result does not support the lead. The remaining 15 variables were not evaluated, and the lead is listed as inconclusive.
- Table 2 reports LOCF and MMRM results with very small week-52 samples, 15 and 9. The text explains the early termination, so no discrepancy is asserted.
- A single placebo patient appears in the randomized sample (105) but not in the placebo safety sample (104). The text does not explain it; this is recorded only.

The main alternative to the hazard ratio is the log-rank P value, which the paper uses. It is not recomputable from the printed interval, so only the interval is checked. The main alternative to the relapse comparison is the continuity correction; the paper does not say which variant it used, and the uncorrected one is recorded because it reproduces both printed chi-squared P values.

## Limitations & Scope of Verdict

This verdict covers three checks: two hazard ratio intervals and one relapse comparison. It does not evaluate the Cox model, the adjustment, the MMRM or LOCF models, the safety tabulations as inferential statements, or the supplementary figures and tables, which were not read. Registry records for NCT01435928 and NCT01668797 were cached but not compared with the paper's outcome or sample statements.

The verdict REPRODUCED_CLEAN is supported by three substantive checks, each passing its kernel test. The percentages and sample-size arithmetic reproduce by hand but are not sealed as kernel checks. The verdict says nothing about whether the trial design, the stopping rule, or the conflict-of-interest disclosures are adequate.
