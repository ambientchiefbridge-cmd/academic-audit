# Audit Report: Rivaroxaban versus no anticoagulation for post-discharge thromboprophylaxis after hospitalisation for COVID-19 (MICHELLE): an open-label, multicentre, randomised, controlled trial

- Work ID: `clin-pmc8673881`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02392-8`
- PMCID: `PMC8673881`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

- `pmc_pmc8673881` (`jats_xml`): full-text JATS XML cached from PubMed Central (PMC8673881). Tables 1 and 2 were read from the XML table markup. Figures were not read.
- Registration: ClinicalTrials.gov NCT04662684 (MICHELLE). The precheck also extracted five further NCT identifiers (NCT04508439, NCT04640181, NCT04650087, NCT04746339, NCT04801940). Their location in the paper was not examined and they were not audited.

The MICHELLE trial is an open-label, multicentre, randomised trial at 14 hospitals in Brazil. Patients hospitalised with COVID-19 and at high risk for venous thromboembolism were randomised 1:1 at discharge to rivaroxaban 10 mg/day for 35 days or to no anticoagulation. The paper enrolled 320 patients (160 per arm). Two patients were lost to follow-up and excluded from the intention-to-treat analysis, leaving 159 per arm. The primary efficacy outcome occurred in 5 of 159 rivaroxaban patients and 15 of 159 control patients (relative risk 0.33). No major bleeding occurred in either arm.

## Audited Claims & Verbatim Quotes

The audit covers the printed baseline percentages in Table 1, the primary and secondary outcome counts in Table 2, and the primary relative risk. The anchoring quotes are as follows.

- Methods, primary efficacy outcome: "a composite of symptomatic or fatal venous thromboembolism, asymptomatic venous thromboembolism on bilateral lower-limb venous ultrasound and CT pulmonary"
- Table 1, sex: "Female 62 (39%) 65 (41%)"
- Table 1, IMPROVE VTE score: "2-3 98 (62%) 99 (62%)"
- Table 1, creatinine clearance: "6/158 (4%) 5/157 (3%)"
- Table 2, primary outcome: "Primary efficacy outcome 5/159 (3·14%) 15/159 (9·43%) 0·33 (0·13-0·90) 0·0293"
- Results text: "relative risk 0·33, 95% CI 0·12-0·90; p=0·0293"

## Deterministic Forensic Verification

Seven checks were run. Four are contingency checks that reconcile printed counts and denominators with printed percentages (Table 1 sex, IMPROVE VTE score and creatinine clearance; Table 2 primary outcome). Two are denominator conservation checks on the primary composite (one per arm). One is a log-scale ratio check on the primary relative risk.

Contingency checks. Each printed count was divided by its printed denominator and rounded to the printed decimal place. All printed percentages reproduce. The column totals reconcile exactly: sex 62+97=159 and 65+94=159; IMPROVE 98+61=159 and 99+60=159; creatinine clearance 6+152=158 and 5+152=157. The creatinine-clearance denominators differ by arm (158 and 157). Against the 159 randomised per arm, these imply one missing value in the rivaroxaban arm and two in the control arm (derived; the table does not print the missing counts). For the Table 2 primary outcome, the table supplied to the kernel used the printed event counts plus the non-event counts derived as 159 minus the event count (154 and 144). The derived non-event counts were not printed.

Composite conservation. The printed primary composite is the sum of four categories: symptomatic or fatal VTE, asymptomatic VTE, symptomatic arterial thromboembolism, and cardiovascular death. Control arm: 8 + 5 + 1 + 1 = 15, matching the printed primary count. Rivaroxaban arm: 1 + 4 + 0 + 0 = 5, matching the printed primary count. The category values were taken from Table 2 rows: symptomatic and fatal VTE (1 and 8), asymptomatic DVT plus asymptomatic PE (3+1 and 1+4), symptomatic arterial thrombosis (0 and 1), and cardiovascular death (0 and 1). These checks were run with partition_confirmed set to false. The paper does not state that a patient can appear in only one category, so the sums show that the printed categories add to the printed total without asserting exclusivity.

Ratio check. The log-scale ratio check on the primary relative risk (RR 0.33, printed CI 0.13 to 0.90, printed P 0.0293) returned no anomaly.

Recomputed values (derived, not printed). From the counts 5/159 and 15/159, the relative risk is 0.3333. The log-scale standard error is sqrt(1/5 + 1/15 - 2/159), which equals 0.5041. The Wald 95% CI is 0.1241 to 0.8953, and the two-sided Wald P is 0.0293, matching the printed value. The audit also recomputed the other Table 2 rows. Rows with no zero cell reproduce from their counts on this same log-scale Wald basis. Rows with a zero cell (symptomatic DVT, fatal PE, symptomatic arterial thrombosis, CV death) reproduce only after adding 0.5 to each arm count (Haldane correction). For example, symptomatic DVT gives RR 0.1429, CI 0.0074 to 2.7433, P 0.1968, which matches the printed row.

Printed values read but not recomputed: Table 1 age and BMI (mean SD), and duration of hospitalisation (median and IQR). No model outputs are printed in the paper beyond the Table 2 relative risks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows how the primary composite is assembled from its four categories in each arm. The control arm counts reconcile to 15 and the rivaroxaban arm counts reconcile to 5, so the printed relative risk is driven by the 15 and 5 event counts over the 159-per-arm denominators.

Sensitivity to rounding. The printed lower CI bound of 0.13 would be the rounded value of a recomputed bound of at least 0.125. The recomputed bound is 0.1241. The derived difference is 0.0059, which is smaller than two half-units (0.005 times 2, or 0.01). Under the kernel tolerance this row is not flagged. The recomputed 0.1241 would round to the printed text value of 0.12. The text prints 0.12, so the discrepancy is between the table and the text, not between the text and the counts.

Counterfactual on the primary outcome. If the control event count were 14 rather than 15, the relative risk from the same denominators would be 5/14 (0.357), and the category sum (8 + 5 + 1 + 1) would no longer reconcile to the printed control total. The paper prints 15, and the audit asserts no alternative count.

## Falsification Checks & Alternative Explanations

Three alternatives were considered for the lower CI discrepancy. First, a different interval method (score or exact) could produce 0.13. The paper does not state its CI method for the relative risk, so this remains open. Second, the table value could be a transcription of a rounded intermediate. The text prints 0.12, which matches the Wald value, so the transcription explanation does not account for the table disagreement. Third, the difference could reflect a rounding convention. The recomputed value is 0.1241, which is 0.0009 below the 0.125 rounding threshold, so this is a near miss under half-unit rounding. Because the miss is below 0.2 of the printed unit, the row was not counted as a finding.

The Methods state that efficacy tests were one-sided at a 2.5% type I error rate, while Table 2 labels its P values as two-sided. The printed P of 0.0293 reproduces as a two-sided Wald P. A one-sided version would be about 0.0147 (derived). Both values are below 0.025, so the efficacy decision is unchanged. This mismatch is recorded as a disclosure discrepancy and was not counted.

Alternative tests on the same 2x2 counts give different P values: chi-square without correction 0.0209, chi-square with Yates correction 0.0376, and two-sided Fisher exact 0.0352. The printed P of 0.0293 corresponds to the log-scale Wald test, not to these alternatives. None of the alternatives changes the decision at a two-sided 0.05 level, so this was not counted.

Other text and table cross-checks: the Results text reports allergic reactions in two patients (1%), which is not in Table 2. The text reports 165 patients in intensive care (52%), which matches the Table 1 ICU counts (86 plus 79). The text reports 197 patients with IMPROVE 2 to 3 and 121 with 4 or more, which match the Table 1 totals (98 plus 99 and 61 plus 60). These agree with the printed tables.

## Limitations & Scope of Verdict

The verdict covers the printed Table 1 percentages, the Table 2 primary and composite counts, and the primary relative risk. It does not cover the secondary efficacy and safety outcomes beyond the composite reconciliation, the per-protocol sensitivity analysis, the risk-difference Wilson intervals, the subgroup interaction tests, or the statistical analysis plan, all of which are described in the appendix (p 10, p 26, p 27). The appendix and supplement were not available in the cache, so no check of the appendix content was possible.

The figures were not read. The three figures were not used for any recomputation. The per-category composite counts were read from table rows and assumed to be complete. No patient-level data were available, so the composite partition could not be checked against individual records.

The verdict is REPRODUCED_CLEAN, which requires at least two substantive verified checks. Four contingency checks and two composite conservation checks meet that bar. The composite checks were run without an exclusivity assertion. The ratio check is supplementary. The lower CI discrepancy between table and text is recorded as a discrepancy that was not counted.
