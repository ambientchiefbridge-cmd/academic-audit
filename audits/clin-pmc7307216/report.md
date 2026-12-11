# Audit Report: Maintenance of clinical remission in early axial spondyloarthritis following certolizumab pegol dose reduction.

- Work ID: `clin-pmc7307216`
- Track: `clinical-trials`
- DOI: `10.1136/annrheumdis-2019-216839`
- PMCID: `PMC7307216`
- Journal: Annals of the rheumatic diseases

## Target Work & Canonical Source Anchors

The target is a 2020 report from the C-OPTIMISE phase 3b trial in early axial spondyloarthritis. It compares certolizumab pegol (CZP) 200 mg every 2 weeks, CZP 200 mg every 4 weeks, and placebo during a maintenance period, among patients who had sustained remission at Week 48. The canonical anchors cached for this bundle are the PMC JATS XML for PMC7307216 (SHA-256 `2fb8e18c3d43c455c3827956cff4a86df0c1f33e9f8ba4424bbb7a5b28e00e5e`) and the ClinicalTrials.gov record for NCT02505542 (SHA-256 `9bad28aea5941e8aa836a516e03a1108be46fece5ff57d388d5308d8b6c491ad`).

The numeric material used for recomputation is Table 1. Its header gives 736 patients in the All axSpA column and 313 patients randomised into the maintenance period, split into arms of 104 (CZP Q2W), 105 (CZP Q4W) and 104 (placebo). The precheck reported three parsed tables, four figures, one supplement reference, 24 reference DOIs and a Crossref erratum relation (`10.1136/annrheumdis-2019-216839corr1`). The erratum was not retrieved and its content is not assessed here. The registry record was used only to confirm that the registration window is not flagged as retrospective (first posted 2015-07-22, primary completion 2019-02). No registry-to-paper endpoint comparison is claimed in this bundle.

## Audited Claims & Verbatim Quotes

The methods sentence that defines the randomised arms is: "were randomised to double-blind CZP 200 mg Q2W (full maintenance dose), CZP 200 mg every 4 weeks (Q4W; reduced maintenance dose) or placebo" (abstract). The Table 1 header reads: "Patients randomised into maintenance period (n=313) All axSpA (n=736) CZP 200 mg Q2W (n=104) CZP 200 mg Q4W (n=105)".

The three checks audit the following Table 1 rows, each quoted as extracted by `desk.py quote`:

- Week-0 disease characteristics, mean (SD): "ASDAS 3.7 (0.8) 3.7 (0.7) 3.7 (0.8) 3.5 (0.8) BASDAI 6.7 (1.4) 6.5 (1.4) 6.7 (1.5) 6.3 (1.3)" and "BASFI 5.3 (2.1) 5.2 (1.8) 5.3 (2.1) 4.8 (1.9) BASMI 3.1 (1.5) 3.0 (1.3) 2.8 (1.4) 2.8 (1.6) Tender joint count 2.6 (5.0) 1.6 (2.9) 2.5 (4.1) 1.9 (3.6)".
- Geographic region, n (%): "America 33 (4.5) 3 (2.9) 3 (2.9) 4 (3.8) Western Europe 91 (12.4) 10 (9.6) 9 (8.6) 8 (7.7) Eastern Europe 537 (73.0) 82 (78.8) 83 (79.0) 82 (78.8) Asia 75 (10.2) 9 (8.7) 10 (9.5) 10 (9.6)".
- Race and sex, n (%): "Caucasian 681 (92.5) 97 (93.3) 97 (92.4) 98 (94.2) Asian 38 (5.2) 5 (4.8) 6 (5.7) 5 (4.8) Other/mixed/missing 17 (2.3) 2 (1.9) 2 (1.9) 1 (1.0)" and "Male, n (%) 514 (69.8) 79 (76.0) 83 (79.0) 85 (81.7)".

The printed values are the arm-level counts and percentages above, and the printed mean and SD pairs for each Week-0 variable. Every value used in a computation below is either printed (copied from the table) or derived (computed in this audit from printed values). No figure image was read.

## Deterministic Forensic Verification

Check 1 (`baseline_carlisle`) compares the Q2W column (n=104) with the placebo column (n=104) for nine Week-0 variables (ASDAS, BASDAI, BASFI, BASMI, tender joint count, swollen joint count, MASES, SIJ SPARCC, ASspiMRI-a). Each variable uses a Welch two-sample test on the printed mean and SD. Derived per-variable p-values range from 0.056 (ASDAS) to 0.705 (ASspiMRI-a). The Stouffer Z is 1.561 under independence (two-sided p 0.118). The tool's correlation-adjusted Z at max_corr 0.5 is 0.698 (two-sided p 0.485), and the Fisher combined p is 0.143. The verdict is REPRODUCED_CLEAN, because the correlation-adjusted p is above the 0.001 flag threshold.

Check 2 (`contingency`, region) sums the four region rows for each arm. Derived column sums are 104 (Q2W), 105 (Q4W) and 104 (placebo), matching the printed arm sizes exactly.

Check 3 (`contingency`, race and sex) sums the race categories for each arm (derived column sums 104, 105 and 104, matching the printed arm sizes) and recomputes twelve printed one-decimal percentages from their counts and arm denominators. Examples: 79/104 = 75.96, printed 76.0; 85/104 = 81.73, printed 81.7; 1/104 = 0.96, printed 1.0. All twelve match their printed values under standard rounding, and no exception was found.

A precheck lead reported BASELINE_DISTRIBUTION_ANOMALY, with five per-variable p-values of exactly 1.0 and four others between 0.15 and 0.79. Those values could not be reproduced from the printed Table 1 values. Recomputing with the All axSpA column (n=736) against the Q2W column gives different per-variable p-values (for example BASDAI 0.175, where the precheck reported 1.0), so the column-pairing explanation does not account for the full lead. The lead was not counted. Check 1 replaces it with a pairwise comparison of two independent arms, computed in this audit.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the data path from the printed Table 1 values to the three checks. The Carlisle check is the only check with a continuous sensitivity analysis. Each printed mean and SD is a rounded value (one decimal), so its true value lies within plus or minus 0.05. Taking the extremes over all sixteen corners per variable (derived), the independent Stouffer Z lies between -0.20 and 3.19, and the correlation-adjusted Z lies between -0.09 and 1.43. Under the independence assumption the upper rounding corner reaches a two-sided p of about 0.0014, which is above the 0.001 threshold. Under the correlation-adjusted statistic the flag would need an absolute Z above about 3.29, and no rounding corner reaches it.

The two contingency checks are arithmetic checks on counts and printed percentages. Integer counts have no rounding, and the percentages are matched within one-decimal rounding. Their sensitivity is therefore binary: an error in a single count would break the column sums or a percentage match, and none was found.

## Falsification Checks & Alternative Explanations

The precheck lead described above is the main discrepancy considered. Its per-variable p-values were not reproduced under the pairings tested (Q2W against placebo, and All axSpA against Q2W), so the lead is recorded as unexplained and not counted. The verdict does not depend on it, because check 1 is computed directly from the printed values for two independent arms.

A second alternative is that the Welch approximation is inappropriate for skewed count variables (tender joint count, swollen joint count, SIJ SPARCC) reported as mean (SD). The check therefore relies on a normal-theory summary rather than patient-level data. The result is stated as a summary-statistic consistency check, not a test of the trial's randomisation procedure.

A third alternative is that the Q2W and placebo pair does not represent the full randomisation design, which has three maintenance arms. The check covers one of the three pairwise comparisons. The Q4W column was not tested against either arm in this bundle, so no statement about the Q4W arm is made.

Benign explanations for the region and race checks include rounding in the printed percentages and the possibility that a category was merged in the table. Neither would change a column sum of integer counts, and both column sums match the printed arm sizes exactly, so no benign explanation is needed to account for an arithmetic mismatch.

The abstract and erratum relationship was not checked. The precheck found a Crossref erratum record for this DOI. Whether the erratum changes Table 1 is not determined here.

## Limitations & Scope of Verdict

The scope is Table 1 of the main article, the abstract methods sentence, and the cached JATS XML. Patient-level data were not available. The online supplementary table S2 referenced in the text was not analysed, because it was not in the cache, and the precheck recorded it as a supplement reference only. The erratum was not read. The verdict REPRODUCED_CLEAN means that the three listed checks reproduce from the printed values. It does not assess the efficacy analysis, the maintenance-dose comparison, the adverse-event reporting, or any other table or figure. The Carlisle check tests a pairwise summary-statistic pattern, not the full three-arm randomisation. These bounds apply to the verdict as written.
