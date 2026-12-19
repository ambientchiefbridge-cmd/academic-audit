# Audit Report: MRI Investigation of the Association of Left Atrial and Left Atrial Appendage Hemodynamics with Silent Brain Infarction.

- Work ID: `nutr-pmc11401958`
- Track: `nutrition-epi`
- DOI: `10.1002/jmri.29349`
- PMCID: `PMC11401958`
- Journal: Journal of magnetic resonance imaging : JMRI

## Target Work & Canonical Source Anchors

The audited source is the PMC JATS XML for PMC11401958, registered as source `pmc_pmc11401958` (`jats_xml`, SHA-256 `78ca5c0502307ca179e4c952f6329f2ee2a2119212ceae0de7ab67a97a76225d`, from the scaffold's source anchor). The paper is a single-site prospective observational sub-study of 125 participants from the Multi-Ethnic Study of Atherosclerosis (MESA) who had no prior stroke, with 1.5 T cardiac MRI (cine bSSFP and 4D-flow) and 3 T brain MRI. It reports silent brain infarction (SBI) in 26 of 125 participants (20.8%) with 40 lesions in total. The JATS contains five tables and four figures. Precheck found no retracted references, no prior-scrutiny notice, no registered-trial identifier, and no linked code repository. The supplement file that precheck located was not opened, so values said to be in Table S1 are outside this audit.

No value in this report was read from a figure image. Every number below is either printed in the JATS tables or text, or derived by the audit from printed numbers. Printed values are reported as printed. Derived values are labelled as derived and were computed with the kernel or with a short script.

## Audited Claims & Verbatim Quotes

The audit covered these printed claims, each taken from the JATS with `desk.py quote`:

1. Table 1, age row: "Age (years) 72.4 ± 7.2 69.0 ± 4.5 76.8 ± 8.5 <0.001" (entire cohort, no SBI, SBI).
2. Text, cohort description: "Mean age was 72.3 ± 7.2 years and 69 (55%) participants were female."
3. Table 1, BMI row: "BMI (kg/m 2 ) 26.5 ± 5.1 26.6 ± 5.0 26.1 ± 5.5 0.543".
4. Table 2, lesion totals: "Total number of SBI lesions 40".
5. Table 4, univariable odds ratios, for example "Age (per 10 years) 2.73 1.51-4.97 0.001" and "LAA peak velocity 0.88 0.8-0.96 0.005".
6. Table 5, stepwise multivariable model: "Age (per 10 years) 1.99 (1.30-3.04) 0.002" and "LAA peak velocity (per cm/sec) 0.87 (0.81-0.93) <0.001".
7. Methods: Bonferroni threshold "a P value of 0.0019 (0.05/26 tests)".

The headline claims are that older age and lower LAA peak velocity are associated with SBI in the multivariable model, and that volumetric measures and conventional risk factors are not. The audit tested the printed arithmetic and statistics behind these claims rather than the design or causal reading.

## Deterministic Forensic Verification

Run counts. Subgroup mean conservation: 2 rows run (age, BMI). Contingency p-values from Table 1: 7 rows run (sex, diabetes, hypertension, history of AF, alcohol, current or former smoker, race). Denominator conservation: 1 row run (Table 2 lesion location). Log-ratio CI midpoint with reported p: 25 odds-ratio rows run (23 in Table 4, 2 in Table 5). Table 3 means and SDs: 11 rows recomputed by hand from printed summary statistics and not sealed. In total 14 checks were sealed: 1 FINDING_CONFIRMED and 13 REPRODUCED_CLEAN.

Confirmed discrepancy (sealed, chk-1). The Table 1 entire-cohort age row is inconsistent with its two subgroup rows. Using the printed no-SBI values (n = 99, mean 69.0, SD 4.5) and SBI values (n = 26, mean 76.8, SD 8.5), the derived weighted mean is 70.62. The printed entire-cohort mean is 72.4. Allowing each printed mean to vary by its half-unit rounding (0.05), the feasible weighted mean lies between 70.57 and 70.67, so the gap of about 1.7 years is far outside the rounding bound. The derived pooled sample SD, from the within-group and between-group sums of squares, lies between 6.32 and 6.44, against a printed 7.2. The subgroup sizes do reconcile (99 + 26 = 125). The row is therefore a Tier 2 table arithmetic discrepancy in the descriptive table.

Reproduced checks (sealed). The BMI row reproduces: derived weighted mean 26.50 against printed 26.5, and derived pooled SD between 5.04 and 5.14 against printed 5.1. This row is the sibling variable of the age row, and it passes, so the age failure is not a table-wide conservation failure. Four Table 1 contingency p-values reproduce: race (uncorrected chi-square 0.176, printed 0.18), hypertension (Yates-corrected 0.044, printed 0.04), history of AF (Yates-corrected 0.107, printed 0.11), and alcohol (Yates-corrected 0.424, printed 0.42). The Methods say only "chi-square test", so the correction used for hypertension, AF and alcohol is an assumption that the audit records. The Table 2 lesion-location counts (9, 6, 5, 3, 3, 4, 3, 3, 2 and 2) sum to 40, which matches the printed total of lesions. The per-participant lesion counts (17, 6, 1 and 2) sum to 26 participants, and their weighted lesion total is 40. The hemisphere counts (17 left, 23 right) also sum to 40. These two last reconciliations were checked by hand and not sealed.

The 25 odds-ratio rows in Tables 4 and 5 were each tested for the printed CI midpoint and for agreement between the printed CI and the printed p-value. None was flagged. Seven were sealed (chk-8 to chk-14): the Table 4 age, hypertension, CHA2DS2-VASc, LAA stasis and LAA peak velocity rows, and the Table 5 age and LAA peak velocity rows. The Table 4 age row has a printed OR of 2.73 whose CI midpoint is 2.74, which is inside the rounding bound.

Discrepancies recorded but not counted. These are listed for transparency and were not sealed as findings under the runbook's non-finding rules.

- Table 1 diabetes percentage: the entire-cohort cell prints 18 (14.0%), but 18 of 125 is 14.4%. The no-SBI and SBI cells (14, 14.1%; 4, 15.4%) reproduce, and the printed count is consistent with the other cells, so this is treated as a single-cell percentage discrepancy.
- Table 1 p-values that do not change the decision under any variant: sex prints 0.95 (chi-square 0.876, Yates and Fisher both 1.0); diabetes prints 0.92 (chi-square 0.872); current or former smoker prints 0.99 (chi-square 0.832). All remain non-significant, so the decision is unchanged.
- Entire-cohort age in text versus table: the text gives 72.3 and Table 1 gives 72.4, a 0.1-year difference.
- Table 2 text percentage: 2 of 26 participants is 7.7%, and the text prints 7.6%, a miss of about 0.04 point. Other percentages in that paragraph reproduce: 17 of 26 is 65.4%, 6 of 26 is 23.1%, and 1 of 26 is 3.8%.
- Table 3 p-values. Using the printed means, SDs and group sizes (99 and 26) and assuming a two-sample Student t test, the derived p-values for most rows fall within the rounding bounds of the printed inputs, but two do not. For LA stasis the printed p is 0.021, and the reachable range is 0.083 to 0.098. For LAVI min the printed p is 0.039, and the reachable range is 0.161 to 0.204. Both printed values would be significant before correction and both derived values would not. The Methods name a Student t test or a Mann-Whitney U test but do not say which test was used for each row, so these two p-value mismatches are not counted. The runbook directs that a p mismatch where the paper does not name the test is left uncounted.
- Bonferroni threshold: 0.05 divided by 26 is 0.0019. The LAA peak velocity p of 0.001 passes. The LAV min p of 0.002 does not pass as printed, but its reachable range (0.0014 to 0.0018) lies on both sides of the threshold, so its bold status cannot be checked from the XML.
- Table 4 LAV max row: the printed OR is 1.02 with CI 1.00 to 1.04 and p 0.027. The lower CI bound sits on the null, and the p implied by the printed CI is about 0.048. The printed p is reachable under rounding, so no discrepancy is counted, but the row sits close to the significance boundary.
- Table 3 SV and LVEF rows (printed p 0.92 and 0.82) are reachable under rounding, with ranges 0.91 to 0.95 and 0.81 to 0.91.

Uncounted discrepancies, in total: the diabetes percentage, three non-decision p-value mismatches, the 72.3 versus 72.4 text-table gap, the 7.6% text percentage, and the two Table 3 p-value mismatches. Together with the sealed finding, that is one sealed finding and eight uncounted discrepancies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram restates the mechanism proposed in the paper's Introduction and Figure 1 as a schematic. It is not a measured quantity and does not enter any computed value.

For the entire-cohort age row to hold as printed, with the printed subgroup values and sizes, one of the subgroup means would have to change. The SBI mean would need to be 85.3 years (printed 76.8), or the no-SBI mean would need to be 71.2 years (printed 69.0). Neither value appears anywhere in the paper. Using the sample SD convention and printed rounding, the pooled SD implied by the subgroup rows is 6.32 to 6.44, so the printed 7.2 would also require a different subgroup SD. These are derived counterfactuals and do not identify which value is wrong.

Sensitivity of the reported age-row finding to the statistical convention: a population SD instead of a sample SD moves the implied SD range to 6.35 to 6.47, which still excludes 7.2. The mean remains 70.62 under either convention, because the mean does not depend on the SD convention.

For the odds-ratio checks, each printed ratio and bound was treated as rounded to two decimals, with a half-unit tolerance of 0.005. All 25 rows fall inside the tolerance, and the seven sealed rows carry the rounding assumption into their verdicts.

## Falsification Checks & Alternative Explanations

For the sealed age finding (chk-1), the kernel was rerun under each benign alternative the paper does not rule out.

- Population SD instead of sample SD: still a violation (mean gap unchanged; SD range 6.35 to 6.47).
- Text mean of 72.3 instead of table mean of 72.4: still a violation (implied weighted mean 70.62).
- Unweighted average of the two group means: 72.9, which differs from the printed 72.4 by 0.5 and is outside the rounding bound.
- Larger denominator: the paper excludes four participants for prior stroke or transient ischemic attack and four for poor 4D-flow image quality, and the Table 1 cohort is 125. Adding the four stroke or TIA exclusions would require their mean age to be about 128 years, and adding all eight would require about 100 years. Neither is plausible for this cohort, so no denominator in the paper reconciles the row.

No alternative tested passes, so the finding stands as a provisional confirmed discrepancy. Two explanations cannot be tested from the paper. First, the entire-cohort column may use a different age reference (for example an age at a different MESA examination) that the paper does not state. Second, the entire-cohort row may have been computed on an earlier data pull. Either explanation would have to affect both the mean and the SD in the same row while leaving the subgroup rows intact.

For the four reproduced contingency checks, the Yates correction is an assumption that cannot be confirmed from the Methods. Race reproduces without correction, so the correction choice is not uniform across the Table 1 tests. The unresolved Table 3 p-values may reflect the Methods' normality-driven switch to a Mann-Whitney test in some rows, which cannot be recomputed from summary statistics. This alternative is noted and was not used to clear or to count any row.

## Limitations & Scope of Verdict

The audit used the JATS tables and text only. The four figures were not read, the supplement was not opened, and Table S1 is referenced in the text but is not available to this audit. Some quantities in Table 3, including the median and IQR rows for LV volumes and the Cohen's kappa values for reader agreement, cannot be recomputed from printed summaries. The Table 3 p-value mismatches for LA stasis and LAVI min remain open because the per-row test is not named.

The verdict is FINDING_CONFIRMED on one descriptive row, and it is provisional. The discrepancy does not change the group-level values, the SBI counts, or the reported multivariable models, so the impact on the headline finding is recorded as not affecting it. The verdict does not assess the study design, the choice of covariates, causal interpretation, the selection of 125 participants from 240 invited, or the clinical meaning of 4D-flow measures. Reader-agreement and inter-rater statistics were not recomputed. Bundle counts: 14 sealed checks (1 FINDING_CONFIRMED, 13 REPRODUCED_CLEAN) from 40 rows run.
