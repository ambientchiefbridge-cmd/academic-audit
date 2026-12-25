# Audit Report: Apomorphine Subcutaneous Injection for the Management of Morning Akinesia in Parkinson's Disease.

- Work ID: `clin-pmc5298032`
- Track: `clinical-trials`
- DOI: `10.1002/mdc3.12350`
- PMCID: `PMC5298032`
- Journal: Movement disorders clinical practice

## Target Work & Canonical Source Anchors

- `pmc_pmc5298032` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5298032&retmode=xml` (cached full text)
- `ctgov_nct01770145` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01770145` (cached record)

The paper reports a Phase IV, multicenter, open-label study of subcutaneous apomorphine in Parkinson's disease patients with morning akinesia. The safety population was 127 patients and the full analysis set (FAS) was 88. Time-to-ON was recorded in a 7-day levodopa baseline period and a 7-day apomorphine treatment period, using a diary read every 5 minutes for the first 60 minutes after each morning dose. Efficacy analyses used the Student t test. The supplement was not retrieved, and no supplement files were listed in the cached source.

## Audited Claims & Verbatim Quotes

The audited claims are the counts and percentages in Table 1 (baseline characteristics and adjunct medications), Table 3 (adverse events leading to discontinuation), the optimal-dose distribution given in the results text, the time-to-ON and dose-failure proportions in the abstract and results, and the treatment-effect rows of Table 2. The text gives "Almost all subjects (84 of 88, 95.5%)" with improved time-to-ON, and "144 of 310 (46%)" and "20 of 307 [7%]" for dose failures at baseline and with apomorphine. The text also gives the optimal dose distribution "2 mg in 25 patients (28.4% of FAS), 3 mg in 12 patients (13.6%), 4 mg in 35 patients (39.8%), 5 mg in 12 patients (13.6%), and 6 mg in 4 patients (4.5%)". Table 2 gives the EQ-5D-3L index as a baseline score of 3.430 and an apomorphine score of 2.18, with a treatment effect of 1.11.

## Deterministic Forensic Verification

Rows run: 8 contingency checks. Rows sealed: 8. All 8 returned REPRODUCED_CLEAN.

Sealed checks: the FAS column of Table 1 (five printed rows, each count over 88 at one decimal), the safety column of Table 1 (five printed rows over 127), the 17 printed rows of Table 3 over 127 (one decimal), the five-row optimal-dose distribution in the results text (a partition summing to the printed 88, with percentages over 88), and four results-text proportions: 84 of 88 at 95.5%, 144 of 310 at 46%, 20 of 307 at 7%, and 88 of 127 at 69%. Every printed count and percentage was bound to its printed token. The 1-decimal percentages reproduce exactly under half-up rounding. The derived values were 63.64, 66.14, 76.14, 65.35, 51.14, 46.46, 47.73, 40.16, 25.00, 22.05, 18.11, 2.36, 1.57, 0.79, 95.45, 46.45, 6.51 and 69.29. The dose distribution sums to 88 and its percentages reproduce, with 4 of 88 giving 4.545, printed 4.5.

Derived mean dose: the printed counts give a mean of (2 x 25 + 3 x 12 + 4 x 35 + 5 x 12 + 6 x 4) / 88 = 310 / 88 = 3.523, printed 3.5 in the text. This is a derived value and was not sealed.

Table 2 arithmetic, checked by hand: the CGI-S, Hoehn and Yahr, PGI-S, UPDRS motor, and EQ-5D VAS treatment effects equal their printed baseline minus apomorphine means, to within the printed rounding. The CGI-S (4.26 - 3.73 = 0.53) and Hoehn and Yahr (2.79 - 2.31 = 0.48) differences are exact. The PGI-S difference is 0.97 against a printed 0.98, the UPDRS motor difference is 18.21 against 18.22, and the VAS difference is 15.29 against 15.28. Each of these lies inside the half-unit rounding range of its inputs, so none is a finding. The EQ-5D-3L index row does not reconcile: 3.430 - 2.18 = 1.25, against a printed treatment effect of 1.11. The rounding range is 1.2445 to 1.2555, so this difference is outside rounding. It was not sealed, because no kernel mode computes a difference between two printed means. This is reported as an unsealed discrepancy.

Derived t statistics from the printed treatment-effect means and SDs, assuming n = 88 and that each SD is the SD of the paired change: CGI-S 5.40, PGI-S 6.01, VAS 6.48, EQ-5D index 6.05, Hoehn and Yahr 7.76, UPDRS motor 19.42, time-to-ON 16.99. Each exceeds the two-sided threshold for P < 0.0001 at 87 degrees of freedom. These are consistent with the printed P values, but they are derived off the kernel, depend on the assumption about the SDs, and were not sealed, because no printed test statistic exists to bind.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed contingency checks, a printed percentage would have been a mismatch if its one-decimal or integer value differed from the exact count over its denominator rounded half-up. Only the 4 of 88 cell is close to a boundary: 4.545 rounds to the printed 4.5, and a printed 4.6 would have been a mismatch. The largest deviation among the 8 checks is 0.045 percentage points, derived as 4.545 minus 4.5. All counts are printed; the exact percentages are derived.

Unsealed discrepancy, EQ-5D-3L index: the printed means give 3.430 - 2.18 = 1.25, against a printed 1.11. If the printed treatment effect were correct, the apomorphine mean would be 2.32 or the baseline mean 3.29, with the other value unchanged. The baseline mean of 3.430 is also above 1.0, which is the usual upper bound of the EQ-5D-3L index, so the index values in that row should be checked against the source. The paper does not state the number of patients contributing to the effect row, so a sample-size explanation cannot be ruled out from the text.

Unsealed text claim, discontinuation site: the text says "half of the patients (n = 10) who discontinued because of an AE came from just one site." Table 3 gives 23 discontinuations for AEs in total, and 10 of 23 is 43.5 percent. Half would be 10 of 20, the number discontinuing during titration, as stated elsewhere in the text. The denominator for "half" is not stated, so this is not sealed. The printed values are 10 and 23 (and 20 in the text), with the derived 43.5 percent and 50 percent.

## Falsification Checks & Alternative Explanations

Near-threshold rows: the 4 of 88 cell (4.545, printed 4.5) and the 84 of 88 cell (95.45, printed 95.5) sit close to a rounding boundary. Both reproduce under half-up rounding.

Alternative explanation for the EQ-5D row: the printed means could come from different patient subsets, since the paper does not state the number of patients for the EQ-5D effect. That would explain the difference without any error, but the paper does not say so, so the discrepancy is reported rather than explained.

Other observations, not sealed: Table 1 gives the UPDRS motor score (ON) for the safety population as 20.05 plus or minus 0.97, while the FAS value is 20.36 plus or minus 9.71. The SD of 0.97 is an order of magnitude below the FAS SD and the other Table 1 SDs. This is reported as a possible transcription error, not a finding, because no kernel check tests SDs. The text states that "All treatment effects were analyzed using the Student t test". The paired-change test is not otherwise specified, and the paper prints no test statistics.

Registry: the cached ClinicalTrials.gov record was not compared with the paper's design in this audit beyond the registration number, which the paper gives as NCT01770145.

## Limitations & Scope of Verdict

The verdict covers the eight sealed contingency checks: the Table 1 FAS and safety columns, the Table 3 AE rows, the results-text optimal-dose distribution, and four results-text proportions. It does not cover the time-to-ON means and SDs, the treatment effects in Table 2 beyond the arithmetic noted above, or the EQ-5D-3L index row, which is an unsealed discrepancy. It does not cover the adverse-event percentages in the text (nausea 26.8 percent, dizziness 16.5 percent and others), because the counts behind them are not printed. The supplement was not retrieved. The verdict is REPRODUCED_CLEAN for the 8 sealed checks, with no mismatch in those rows, and it is not a statement about the unsealed EQ-5D-3L row or the site-count sentence.
