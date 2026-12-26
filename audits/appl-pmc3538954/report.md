# Audit Report: Symptomatic atherosclerosis is associated with an altered gut metagenome.

- Work ID: `appl-pmc3538954`
- Track: `applied-econ`
- DOI: `10.1038/ncomms2266`
- PMCID: `PMC3538954`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC3538954 (`pmc_pmc3538954`, retrieved 2026-12-26; SHA-256 `b6984e47c49966a6d6305e977588291df5b9149263537396a97bf3ed471288b0`). The article reports shotgun sequencing of the fecal metagenome of 12 patients with symptomatic carotid atherosclerotic plaques and 13 gender- and age-matched controls, with two further controls listed as excluded. The only table in the cached source is Table 1, the participant characteristics table, which prints group sizes in its header (Controls n=13, Patients n=12, Excluded controls n=2). The text states the same group sizes and "27 subjects" in total, which equals 13 + 12 + 2 (derived). The metagenomic abundance results (Figures 1 to 4, Supplementary Figures S1 to S19 and Supplementary Table S1) were not retrieved as data.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 count rows, each with a printed P-value, and the footnote that names the tests: "* Fisher's exact test. † Welch's t -test. ‡ n =11. § n =10. || Wilcoxon rank-sum test." The group sizes in the text ("12 patients" and "13 gender- and age-matched controls") agree with the table header. The Table 1 quotes used in the checks were taken from the cached JATS source with the verification tool, and the Fisher footnote is the methods quote for every count check.

## Deterministic Forensic Verification

Precheck reported one table, no statistics recognised by the nhst scanner, and no leads from the count/percentage or estimate/CI scanners. Ten count rows of Table 1 carry a printed Fisher exact P-value. Each row was tested as a 2 x 2 table with controls (n=13) and patients (n=12). The "without" cell in each row is derived as the header n minus the printed count, and both cells are bound to the header and the row. The exact two-sided Fisher P-value was recomputed for each row and compared with the printed value at the printed decimals.

Results, ten contingency checks sealed. Seven reproduce at the printed precision as REPRODUCED_CLEAN: males 10/13 vs 9/12, P = 1 (recomputed 1.000); current smoker 0/13 vs 4/12, P = 0.04 (recomputed 0.0391); hypertension 2/13 vs 10/12, P = 0.001 (recomputed 0.0012); statin treatment 0/13 vs 9/12, P < 0.001 (recomputed 0.000108); aspirin 0/13 vs 12/12, P < 0.001 (recomputed below 1e-6); minor brain infarction 0/13 vs 5/12, P = 0.01 (recomputed 0.0149); transient ischemic symptoms 0/13 vs 4/12, P = 0.04 (recomputed 0.0391).

Three reproduce as findings. Diabetes, previous myocardial infarction and retinal artery each have counts 0/13 vs 3/12 and a printed P = 0.09. The recomputed two-sided Fisher P is 0.0957 (derived), which rounds to 0.10 at two decimals. The gap of 0.0057 is outside the half-unit tolerance of 0.005, so the kernel records a P-value mismatch on these three rows. They are sealed as FINDING_CONFIRMED (checks `chk-t1-diabetes`, `chk-t1-prev-mi`, `chk-t1-retinal`, tier 3). The significance decision is unchanged, since both values exceed 0.05.

Rows run: 10 Fisher checks. Rows sealed: 10 (7 REPRODUCED_CLEAN, 3 FINDING_CONFIRMED). Rows near a threshold: the three 0.09 rows (0.0957, outside tolerance, sealed as findings); hypertension (0.0012 against 0.001), minor brain infarction (0.0149 against 0.01), and the two 0.04 rows (0.0391) sit inside half a unit of the printed decimals and pass.

Not sealed, with the reason for each. The age, BMI, cholesterol, HDL, LDL, ApoA1, ApoB and WBC P-values are Welch t-tests printed against mean and standard deviation. The nhst kernel needs a printed t, F, chi-square, z or r statistic, and none is printed, so these cannot be sealed. A hand Welch recomputation from the printed means, standard deviations and footnoted n gives age 0.268, BMI 0.086, cholesterol 0.102, HDL 0.024, LDL 0.106, ApoA1 0.194, ApoB 0.282 and WBC 0.0009 (derived). Taking each printed mean and standard deviation at its half-unit bound gives an interval for each P-value, and every printed value lies inside its interval: age 0.27 in [0.250, 0.287], BMI 0.08 in [0.068, 0.106], cholesterol 0.10 in [0.097, 0.108], HDL 0.026 in [0.018, 0.032], LDL 0.10 in [0.100, 0.112], ApoA1 0.22 in [0.139, 0.258], ApoB 0.27 in [0.235, 0.332], WBC 0.001 in [0.0008, 0.0010] (all derived). No discrepancy was found in these rows. The triglyceride and high-sensitivity CRP P-values are Wilcoxon rank-sum tests, which need the raw values, so they are not testable from the cached source.

The group-size footnotes (n=11 for controls and n=10 for patients on the BMI row, and the reverse on the WBC row) explain the smaller denominators of the continuous rows, so no sample-size discrepancy is recorded for them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each count row, the counterfactual is a different group size or a different test. The footnote names Fisher's exact test, and a one-sided Fisher test gives the same value for the 0 of 13 against 3 of 12 table. Changing either group size by one does not reproduce the printed 0.09: with 11 patients the derived P is 0.0815, with 13 patients 0.2200, with 12 controls 0.2174 and with 14 controls 0.0846. The first and last print as 0.08, the other two as 0.22. The value 0.09 would result from cutting 0.0957 to two decimals without rounding, which is a possible origin and not a stated convention.

Rounding bounds: a printed P-value at two decimals carries a half-unit tolerance of 0.005. Seven of the ten rows lie within that tolerance (for example 0.0391 against 0.04, and 0.0149 against 0.01). The three rows at 0.09 do not: the recomputed 0.0957 lies 0.0057 above the printed value, which is outside the tolerance, so it is recorded as a finding rather than as rounding. The statin and aspirin rows are below 0.001, so the "<" operator holds for both.

## Falsification Checks & Alternative Explanations

Benign alternatives considered and rerun for the three 0.09 rows (derived). (1) Test choice: the footnote names Fisher's exact test, so that test governs. The one-sided Fisher P is 0.0957, the same value, because the two-sided test equals the one-sided test here. Chi-square without correction gives 0.0546 and with Yates correction 0.1916, neither of which rounds to 0.09. (2) Denominator: the header prints Patients (n=12). A patient denominator of 11 would give 0.0815, which prints as 0.08, so it does not explain 0.09. The n=11 footnote is attached only to the BMI and WBC rows in any case, and no tested change of one in either group gives 0.09. (3) Multiple-testing correction: the table prints unadjusted P-values, and none is labelled as adjusted. (4) Missing data: the count rows carry no footnote, so the 13 and 12 totals are the denominators used.

The excluded controls are listed in a separate column, and the count rows use only the 13 controls and 12 patients. Both group sizes agree with the text, so no inconsistency between the table and the Results section is recorded.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED. Seven Fisher checks reproduce the printed P-values at the printed precision. Three rows with the printed value 0.09 do not match the two-sided Fisher value 0.0957 at two decimals, and each is sealed as a finding with tier 3 (minor rounding) and headline impact does_not_affect_headline, because the significance decision is unchanged and no outcome result is tested here. The audit tests the printed Table 1 only. The metagenomic abundance results, the Wilcoxon adjusted P-values of the species and KEGG analyses, the enterotype P-values, the serum beta-carotene result and the supplementary data were not retrieved, so statements that depend on them are not tested. The Welch and Wilcoxon P-values listed above were not sealed. No intent is inferred. The findings are limited to what the printed numbers show, and a reader can check each row against the cached source.
