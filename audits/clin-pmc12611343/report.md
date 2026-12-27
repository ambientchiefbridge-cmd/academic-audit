# Audit Report: High Altitude Pulmonary Edema Response to Continuous Airway Positive Pressure: A Randomized Controlled Trial: The HAPER CAPER Trial.

- Work ID: `clin-pmc12611343`
- Track: `clinical-trials`
- DOI: `10.1111/acem.70126`
- PMCID: `PMC12611343`
- Journal: Academic emergency medicine : official journal of the Society for Academic Emergency Medicine

## Target Work & Canonical Source Anchors

The report describes a prospective, double-blind, randomized trial at three high-altitude emergency departments in Colorado. Sixty-four adults with high-altitude pulmonary edema were randomized to CPAP with high-flow oxygen or to a sham CPAP mask with high-flow oxygen. Six participants were excluded from analysis (two protocol violations and four withdrawals), leaving 31 in the CPAP group and 27 in the control group. The primary endpoint was time to clinical resolution of HAPE, reported as about 158 minutes for CPAP and about 178 minutes for oxygen alone (p = 0.297).

Two canonical sources were retrieved and hashed:

- `pmc_pmc12611343` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12611343&retmode=xml` (SHA-256: `4919da70ba13ddbdb219d371e4354c9bc065380d34be9cb3034144159c0e0975`)
- `ctgov_nct04186598` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04186598` (SHA-256: `5c7e81752ead6352098063da7f8fe8bca421645f6ad21fcf2b6015292b30dee9`)

The registry record lists 64 enrolled participants (actual) and one primary outcome, time to resolution of HAPE. Table 1 is a CONSORT flow diagram supplied as an image; its text was not retrieved. No supplement was located, and the figure images were not retrieved.

## Audited Claims & Verbatim Quotes

Four Results statements were tested against the printed Table 2 and were sealed as matched-claim checks. Each pair describes the same baseline quantity in the analysed groups, and the text introduces Table 2 as the source of those characteristics.

1. Baseline BMI, CPAP mean. Text: "BMI in the control group had a mean of 29.6 compared to the CPAP group's 29.3". Table 2, BMI row: "BMI 30.6 29.3 t = 0.824 0.414". The text gives the CPAP mean as 29.3; the table gives 30.6 (check `chk-1`).
2. Baseline BMI, control mean. The same text gives the control mean as 29.6; the table gives 29.3 (check `chk-2`).
3. Baseline BMI, between-group p value. Text: "( t = -0.265, p = 0.431)". Table 2 gives p = 0.414 for its own t of 0.824 (check `chk-3`).
4. Days from dyspnea onset to ED presentation, between-group p value. Text: "1.78 ± 1.05 days in the CPAP and standard of care patient groups, respectively ( t = -0.270, p = 0.708)". Table 2, dyspnea row: "Dyspnea onset to ED presentation, days 1.70 ± 1.12 1.78 ± 1.05 t = -0.270 0.788" (check `chk-4`).

The primary result, time to resolution, is stated as "( t = -1.053, p = 0.297)" in the Results and as p = 0.297 in the Abstract. The Abstract and the Results give the same means (158 and 178 minutes) and p value, and these agree with each other.

## Deterministic Forensic Verification

Four checks were sealed, all with the `claim_consistency` kernel in `matched` mode. All four return `CLAIM_CONSISTENCY_MISMATCH`. Each compares a text value against a table value printed in this paper, with the context fields identical on both sides and only the location different. The tolerance for each check is the sum of the two half-units of the printed decimals.

Hand recomputations were run on the remaining printed values. They are listed here and were not sealed, because the kernels cannot bind them.

- Percentages in Table 2: 12 printed values (sex, tobacco use, cough; CPAP n = 31, control n = 27). All 12 reproduce at the printed decimals from the implied counts. Rows run: 12. Rows that reproduce: 12. Sealed: 0, since percentages at one decimal with n of 10 or more are not substantive.
- Chi-square statistics in Table 2: 3 rows (sex, tobacco use, cough), df 1. Uncorrected Pearson values from the implied counts are 0.51446 (p 0.4732), 0.04367 (p 0.8345) and 1.06252 (p 0.3026). All three match the printed values at their printed decimals. Sealed: 0, because the counts are not printed.
- Student t statistics: 11 printed t values (5 in Table 2, 5 in Table 3, and the time-to-disposition t in the Results). Under the stated pooled t-test with df 56 (derived from 31 + 27 - 2), the printed p values reproduce within rounding. Sealed: 0, because df 56 is not printed and the binding format accepts a single printed operand pair.
- Table 3 heart rate: printed t = 1.250. Pooled t recomputed from the printed means and SDs (107.80 ± 17.64 vs 102.15 ± 16.35) is 1.2586, with rounding bounds of 1.256 to 1.261. The printed value lies outside those bounds. Welch t is 1.265. This is a hand-recomputation discrepancy that no kernel mode can test from two means and SDs, so it is listed as unsealed.
- Text BMI t = -0.265 with p = 0.431: at df 56 the text's own t gives p = 0.792. The df cannot be bound, so this internal inconsistency is listed as unsealed. The table-to-text p mismatch is sealed as `chk-3`.

Rows run: 4 sealed claim comparisons, plus 12 percentages, 3 chi-square statistics and 11 t statistics recomputed by hand, plus 2 internal-consistency items (the BMI text sentence and the time-to-disposition sentence). Rows sealed: 4. Substantive checks counted toward the verdict: 4, all failing. Passing matched comparisons were not sealed.

The automated pre-screen reported no count or percentage leads and no estimate-versus-CI leads for this paper. The pre-screen does not cover every table layout, so the absence of leads does not establish that the paper is free of discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `chk-1`, the printed text value 29.3 and the printed table value 30.6 differ by 1.3, against a tolerance of 0.1 (two half-units of 0.05). For `chk-2`, the text value 29.6 and the table value 29.3 differ by 0.3, against the same tolerance. No printed number was read from a figure.

For `chk-3`, the text p of 0.431 and the table p of 0.414 differ by 0.017, against a tolerance of 0.001. The table's t of 0.824 at df 56 gives a two-sided p of 0.41344 at the printed t. Allowing for rounding of t to three decimals, the p lies between 0.41315 and 0.41372, which is consistent with the printed 0.414. Under the same pooled test, a p of 0.431 would require |t| = 0.793, which neither printed t value gives.

For `chk-4`, the text p of 0.708 and the table p of 0.788 differ by 0.080, against a tolerance of 0.001. The printed t of -0.270 at df 56 gives p = 0.7882 (0.7878 to 0.7885 after rounding of t). A p of 0.708 would require |t| = 0.3765. The table value is the one consistent with the printed t.

The counterfactual values above are derived from the printed statistics. None of the four findings changes a result the paper treats as its primary outcome, and none involves a significance decision: every p value in the affected rows is above 0.05 in both the text and the table.

## Falsification Checks & Alternative Explanations

For each sealed check, the alternative explanations were tested before sealing.

- `chk-1` and `chk-2` (BMI means). A different BMI analysis set is not described in the paper, so it cannot be tested. Swapping the CPAP and control columns does not reconcile the values, because the text's control value 29.6 matches neither the table's CPAP value 30.6 nor its control value 29.3. The gaps are larger than rounding allows.
- `chk-3` (BMI p). The text pairs p = 0.431 with t = -0.265, and the table pairs p = 0.414 with t = 0.824. A Welch-type test would not move the table's p to 0.431. The Methods name the Student t-test, so the pooled test is the stated method.
- `chk-4` (dyspnea p). A Welch test (df about 55.7) gives p = 0.7882 for t = -0.270, the same as the stated df 56. The text p of 0.708 is therefore not explained by the choice of test.

Items listed as unsealed, with the reason for each:

- Table 3 heart rate t (printed 1.250 against a recomputed 1.256 to 1.261 from means and SDs). No kernel mode takes two means and SDs.
- Text BMI p of 0.431 against its own t of -0.265 (p = 0.792 at df 56). The df is derived, not printed.
- Chi-square and t statistics in Table 2 and Table 3. The counts and df are not printed, so no binding is possible.
- Discussion statement on "464 unrecruited patients". The paper does not define the group. Seen minus randomized is 563, and seen minus approached is 544, so the figure cannot be closed by a sum of printed counts.
- Repeated-measures statement "Greenhouse-Geisser p < 0.05". No F statistic, df or epsilon is printed.
- Arrival mean arterial pressure of 110.39 ± 13.91 mmHg. It is not printed in any table.
- Participant flow (83 approached, 19 declined, 64 randomized, 6 excluded, 58 analysed = 31 + 27). These reproduce as count sums and are not substantive.
- Registry comparison. Enrollment (64) matches. The primary outcome wording is close to the paper's definition. No registry divergence is claimed, and registry_diff was not run.

The paper states that the study was underpowered and terminated early. None of the findings above depends on that statement, since each concerns a printed number that does or does not match another printed number.

## Limitations & Scope of Verdict

The verdict covers the four sealed matched-claim comparisons. Each is a mismatch between a Results sentence and Table 2, and none of them concerns the primary outcome. The verdict does not state whether the trial's conclusions are correct, and it does not rate the study design, the sample size or the trial's clinical conclusions.

Several sources were not reviewed. The CONSORT flow diagram (Table 1) is an image and its text was not retrieved. The figure images (Figures 1 to 5) were not retrieved, so the figure-based values, including the SpO2 and time-course statements, were not checked. No supplement was located. The ClinicalTrials.gov record was read by hand and not run through the registry comparison kernel.

The chi-square and t statistics were recomputed by hand under the stated tests, but could not be bound to the kernels because the counts and degrees of freedom are not printed. Those recomputations are reported above and are not part of the sealed verdict. The one heart-rate t-statistic that does not reproduce from the printed means and SDs is also reported and not sealed.
