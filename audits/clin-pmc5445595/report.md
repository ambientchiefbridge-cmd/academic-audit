# Audit Report: Evaluation of the safety and immunomodulatory effects of sargramostim in a randomized, double-blind phase 1 clinical Parkinson's disease trial.

- Work ID: `clin-pmc5445595`
- Track: `clinical-trials`
- DOI: `10.1038/s41531-017-0013-5`
- PMCID: `PMC5445595`
- Journal: NPJ Parkinson's disease

## Target Work & Canonical Source Anchors

The article was checked from its JATS XML full text, retrieved from the NCBI PMC efetch endpoint (`pmc_pmc5445595`, SHA-256 `bc603183735407c144c807c4a66884c66c3e316603ce8da68bb2033a761e4402`). The trial registry record NCT01882010 (ClinicalTrials.gov API v2, SHA-256 `d75919014909fc6b7b53988a2550ef0a4731cec9dc440324b6ffd2311d5ff1fb`) was used only for the registered enrollment and primary outcome. Supplementary Figures S1 to S5 and the raw metabolomic and gene-expression data were not retrieved, so every check below uses only the printed tables, the Results text and the figure legends.

The study is a randomized, double-blind phase 1 trial in people with Parkinson's disease. The article reports 22 PD patients enrolled and assessed for eligibility, 20 randomized to sargramostim (N = 10) or placebo (N = 10), and 17 non-Parkinsonian controls. Table 1 gives demographics and entry profiles for the non-Parkinsonian column (N = 17) and the PD column (N = 20). Table 2 gives demographics and adverse events for the placebo and sargramostim arms (N = 10 each). Figure 4c text reports seven F-tests for beta event-related desynchronization in the precentral gyri and premotor cortex.

## Audited Claims & Verbatim Quotes

Every table row below was checked against its own column denominator. The printed counts and percentages are the printed values; the denominators are the column N values printed in each table's Age row. The verbatim quotes for the checks are stored in the proof file. The main quoted sentences are:

- Table 1, non-Parkinsonian and PD columns: "Job with pesticides 1 (5) 2 (10)".
- Table 2, placebo and sargramostim arms: "Jobs with other chemical fumes 5 (40) 4 (40)".
- Table 2 time rows: "Time since first symptoms (years) 9 7 (3) 10 7 (2)" and "Time since diagnosis (years) 10 5 (4) 10 6 (3)".
- Table 1 time rows: "Time since first symptoms (years) n/a n/a 20 7 (3)" and "Time since diagnosis (years) n/a n/a 19 6 (3)".
- Results, Treg function: "to placebo group (differences in slope, P = 0.06 and elevation, P = 0.07) (Fig. 1i)", and Figure 1 legend: "P slope = 0.063, P elevation = 0.058) (Treatment)".
- Results, motor section: "Factorial ANOVA showed an effect of randomized treatment group (P = 0.05) and marginal effects of visit (P = 0.07)".
- Results, Figure 4c text: "visit-by-group interaction [F (2, 9) = 3.321, P = 0.06]" and "marginal effect of visit [F (2, 9) = 3.050, P = 0.07]".

Other claims were checked by hand and are listed in the examination inventory. They include the adverse-event severity means (1.6 with SD 0.3 and 1.2 with SD 0.1, matching Table 2), the pre-treatment pain counts (2/10 and 1/10), the four withdrawals (matching the printed 4 (40)), the Fisher P values of 0.003 (laboratory values) and 0.179 (pain other than injection site), and the enrollment total of 37 in the registry record (17 controls plus 20 PD patients).

## Deterministic Forensic Verification

The article was checked with 20 kernel checks. Eleven pass and nine fail. The fails are sealed as findings, and each is listed with its tier in the proof file.

Passing checks:
- C-01: Table 1, six categorical rows on N = 17 and N = 20 (12 printed percentages reproduce).
- C-03: Table 2 demographic rows, six rows on N = 10 (12 printed percentages reproduce).
- C-05: Table 2 adverse-event block, 29 rows on N = 10 (58 printed percentages reproduce).
- F-05: Table 1 PD male count 16 equals the Table 2 arm counts 8 + 8.
- W-01 and W-02: weighted means of the Table 2 arms reproduce the Table 1 PD age mean (64) and UPDRS III mean (22), with pooled SDs of 6.84 (printed 7) and 7.96 (printed 8). The age gap is 0.5, one half-unit, inside the two-half-unit tolerance.
- N-01, N-02, N-03, N-05 and N-07: five F-tests reproduce their printed P values to the printed decimals (recomputed P values 0.00745, 0.02171, 0.00826, 0.04177 and 0.03284).

Failing checks, sealed as FINDING_CONFIRMED:
- C-02 (tier 3): Table 1, non-Parkinsonian cell of "Job with pesticides", printed 1 (5) on N = 17. The recomputed value is 1/17 = 5.88%, which rounds to 6. The printed 5 matches 1/20, the PD denominator.
- C-04 (tier 2): Table 2, placebo cell of "Jobs with other chemical fumes", printed 5 (40) on N = 10. The recomputed value is 5/10 = 50.0%. The printed 40% matches 4/10.
- F-01 (tier 2): "Job with pesticides" in Table 1 PD (2) against the Table 2 arms (3 and 0), which sum to 3.
- F-02 (tier 2): "Job with other chemical fumes" in Table 1 PD (8) against the Table 2 arms (5 and 4), which sum to 9. Replacing 5 with 4 closes the gap.
- F-03 (tier 2): time since first symptoms, Table 1 PD N = 20 against Table 2 arm N values 9 and 10, which sum to 19.
- F-04 (tier 2): time since diagnosis, Table 1 PD N = 19 against Table 2 arm N values 10 and 10, which sum to 20.
- N-04 (tier 2): F(2, 9) = 3.321 with printed P = 0.06. The recomputed P is 0.0831.
- N-06 (tier 2): F(2, 9) = 3.050 with printed P = 0.07. The recomputed P is 0.0974.
- F-06 (tier 3): elevation P value for Treg activity, sargramostim against placebo during treatment. The Results text prints 0.07 and the Figure 1 legend prints 0.058, which rounds to 0.06. The gap of 0.012 exceeds the summed half-units of 0.0055.

The automated precheck flagged all seven F-tests as MINOR_NHST_DRIFT because it compared them at one decimal more than printed. Rerun at the printed decimals, five of the seven recomputed values round to the printed P, and only N-04 and N-06 remain.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual values below are computed, not printed. Printed values are the table and text numbers; derived values are the recomputed percentages, sums and P values; no value was read from a figure image.

For C-02, no integer count on N = 17 prints as 5%: 0/17 is 0.0% and 1/17 is 5.9%, which prints as 6%. The printed 5% equals 1/20. The other six non-Parkinsonian cells reproduce on N = 17, so the N = 20 explanation does not apply to the column as a whole.

For C-04, the printed 40% on N = 10 corresponds to a count of 4 (4/10 = 40.0%). With count 4, the placebo and sargramostim arms sum to 8, which equals the Table 1 PD count of 8 (40%). With the printed count 5, the sum is 9.

For N-04, the printed F(2, 9) = 3.321 gives P = 0.08313, with a rounding range of 0.08311 to 0.08316 for F between 3.3205 and 3.3215. A one-sided value would be 0.04157. The printed P = 0.06 is reproduced with an error degrees-of-freedom value near 17.5 (P = 0.0599); at 18 the value is 0.0592. For N-06, the printed F(2, 9) = 3.050 gives P = 0.09743, a one-sided value of 0.04872, and the printed P = 0.07 is reproduced with df near 20 (0.0698) or 18 (0.0723). The other F(2, 9) effects in the same section reproduce with df2 = 9.

For F-01 to F-04, the smallest change that closes each gap is one printed count or one N value, as stated in the check descriptions.

## Falsification Checks & Alternative Explanations

Population. The Table 1 PD column and the two Table 2 arms are treated as the same people. This is supported by the Results text ("Twenty PD patients randomized to receive sargramostim (N = 10) or placebo (N = 10)"), by the Table 1 footnote a (demographics at enrollment), and by five of the seven categorical rows, which sum exactly across the arms (male 8 + 8 = 16, exposure 7 + 3 = 10, solvents 4 + 4 = 8, metals 1 + 1 = 2, Caucasian 10 + 10 = 20). Under this population, F-01 to F-04 are count inconsistencies. The Results text also states that 22 PD patients were enrolled and assessed for eligibility. That accounts for two patients who were not randomized, but it does not explain the one-patient differences in F-03 and F-04, which run in opposite directions.

Missing data. The article prints no missing-data footnote for the time rows in Table 1 or Table 2, apart from "n/a" in the Table 1 time rows. No count in the article is described as missing.

Degrees of freedom. The F-test degrees of freedom are printed. The check treats them as the model df. For N-04 and N-06, a larger error df reproduces the printed P, but the article does not state a design or df derivation that gives those values. The alternative is therefore recorded, not adopted. A correction for multiple comparisons or sphericity cannot produce the printed values, because such corrections raise P and both printed P values are lower than the recomputed ones.

Tails. The F-test is an upper-tail test. For injection site reactions the two-sided Fisher P is 0.0108, which rounds to the printed 0.01 at two decimals, so it is inside the rounding tolerance and was not sealed as a finding (the one-sided P is 0.0054).

Figure legend. For F-06, the text cites Fig. 1i and the legend labels the same comparison as Treatment. The slope P for that comparison agrees in both places (0.06 and 0.063), and the legend's other elevation values (0.065, 0.17 and 0.04) are labelled as different comparisons. The article gives no second analysis that would explain two elevation values.

Confidence intervals. The adverse-event CIs (10/10 with 95% CI 72-100; 8/10 with 95% CI 49-94) match Wilson score intervals when computed by hand. The article does not name the method, and no kernel mode checks a single-rate interval, so the match was recorded without a sealed check. The value printed as a hazard ratio, 1.25 (0.92 to 1.70), equals the risk ratio of the printed counts, (10/10)/(8/10), with a log-scale Wald interval; event times are not printed, so a time-to-event hazard ratio cannot be recomputed.

Benign explanations for the percentage findings. A single mis-printed cell would account for C-02, C-04 and the F-02 gap. The printed values are consistent with that reading, but this audit cannot establish the cause.

## Limitations & Scope of Verdict

This verdict covers only the printed tables, the Results and Methods text, the figure legends, and the registry fields named above. The raw participant data, the supplementary figures and the metabolomic and gene-expression datasets were not retrieved, so claims that rest on them are untested. The Fisher results for injection site reactions, laboratory values and pain were recorded as hand checks only. The statement that the trial was not long-term is disclosed in the article, but the registered primary outcome has a 52-week timeframe, and the article's adverse-event tables do not report a 52-week window.

The overall verdict is FINDING_CONFIRMED because nine kernel checks fail. None of the failing checks changes a significance decision at alpha 0.05, and none of them is set as a headline finding. The remaining 11 checks pass. Passing checks confirm that most of the printed percentages, means and F-test P values reproduce, but they do not establish that the trial's conclusions are correct.

The verdict depends on the population assumption described above. If the Table 1 PD column is not the same set of patients as the two Table 2 arms, the four count findings (F-01 to F-04) would not be discrepancies. The percentage findings (C-02 and C-04) do not depend on that assumption.
