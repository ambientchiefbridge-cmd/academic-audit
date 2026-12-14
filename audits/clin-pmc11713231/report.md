# Audit Report: Effectiveness of shared decision making strategies for stroke prevention among patients with atrial fibrillation: cluster randomized controlled trial.

- Work ID: `clin-pmc11713231`
- Track: `clinical-trials`
- DOI: `10.1136/bmj-2024-079976`
- PMCID: `PMC11713231`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc11713231` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11713231&retmode=xml` (SHA-256: `1085b40a5e67729d366149bb6e76ee422b44d45a223d1419440e4d29ecea7831`)
- `ctgov_nct04357288` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04357288` (SHA-256: `8ac45256fe786d59b40cd0fcade91a8ea72136129aa1d1d3dcae13dd1b4de7f1`)

The target is a cluster randomized trial of stroke-prevention decision support for patients with non-valvular atrial fibrillation, run at six US academic medical centers. Patients were randomized to a patient decision aid (PDA), clinicians to an encounter decision aid (EDA), giving four arms: usual care, EDA and PDA, PDA only, and EDA only. The paper reports 1214 randomized patients (604 to the PDA arm and 610 to usual care) and an analysis cohort of 1117, with 97 exclusions (usual care 16, EDA and PDA 36, PDA only 20, EDA only 25). These counts are printed in the Results text. The four analysed arm sizes in Table 1 (306, 263, 285 and 263) sum to 1117. The PDA-randomized analysed count (263 + 285 = 548) equals 604 minus 56 exclusions, and the non-PDA count (306 + 263 = 569) equals 610 minus 41 (all derived from printed values).

The registry record NCT04357288 lists an ACTUAL enrollment of 1117, a start date of 2020-12-16, a primary completion date of 2024-09-20 and a first-posted date of 2020-04-22. The paper's primary outcomes are OPTION12 (shared decision making), a knowledge score and decisional conflict, which correspond to the three registered primary outcome measures.

## Audited Claims & Verbatim Quotes

The audited printed results are the three co-primary comparisons (Table 3, primary comparison row) and the registry primary-outcome and enrollment fields.

- Table 3, primary comparison: "EDA and PDA v control 12.1 (8.0 to 16.2) 2.09 <0.001 1.68 (1.35 to 2.09) <0.001 -6.3 (-9.6 to -3.1) 1.67 <0.001".
- Abstract, outcome measures: "Primary outcome measures were quality of shared decision making measured by OPTION12, knowledge of atrial fibrillation and its management, and decisional conflict."
- Results: "Our analysis cohort consisted of 1117 participants, as 97 participants were later found to be ineligible or withdrew from the study encounter visit"
- Table 3 footnote: "Treatment comparisons under linear mixed effects model (for decisional conflict and OPTION12) or generalized linear mixed effects model (for knowledge score)."

Footnote markers in Table 3 and Table 5 state a 96% interval for the EDA-versus-control row and a 99% interval for the PDA-versus-control row. The checks below apply the level stated for each row, and all other rows are read as 95% intervals.

## Deterministic Forensic Verification

Three checks were run. Each uses only printed values.

1. `regression_consistency` on the primary OPTION12 difference: estimate 12.1, SE 2.09, 95% CI 8.0 to 16.2. The CI midpoint is 12.1, and the SE implied by the CI half-width is 2.092 (derived; 2.066 to 2.117 over the printed rounding bounds), which contains the printed SE. Result: REPRODUCED_CLEAN.
2. `table_ratio_and_subgroup` (log-ratio midpoint) on the primary knowledge odds ratio: 1.68 with 95% CI 1.35 to 2.09 and printed p below 0.001. The geometric midpoint is 1.680 (derived), and the log-scale SE is 0.1115 (derived), giving z = 4.65 and a two-sided p of about 3e-6 (derived). Result: REPRODUCED_CLEAN.
3. `registry_diff` on NCT04357288: the three registered primary outcomes match the three paper outcomes, and the registry enrollment of 1117 matches the analysed cohort. Result: REPRODUCED_CLEAN.

As an additional derived check outside the kernel, I recomputed the adjusted mean differences in Table 2 (adjusted means, printed): OPTION12 43.7 minus 31.6 gives 12.1, matching Table 3; decisional conflict 19.5 minus 25.8 gives -6.3, matching Table 3. I also recomputed the SE-to-CI-to-p relationship for all 36 printed effect rows in Table 3 (12 difference rows, 6 odds-ratio rows for knowledge) and Table 5 (18 odds-ratio rows). The printed SEs fall within the rounding-bound ranges, and each printed p falls within the range implied by the printed CI under the stated confidence level. These 36 rows are derived checks, not counted as findings.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the arm structure (two randomization factors) and the three recomputed comparisons. No counterfactual value was needed, because no printed statistic failed reconciliation. The sensitivity bounds are the printed rounding bounds: for the OPTION12 SE, the implied range 2.066 to 2.117 contains the printed 2.09; for the knowledge odds ratio, the largest log-scale gap between the printed ratio and the CI midpoint over the rounding bounds is 0.0062 (derived), which 2-decimal rounding permits.

One structural observation is noted but not counted. The PDA-only versus control SE is printed as 1.02, while the Table 2 adjusted-mean SEs for those two groups are 1.45 and 1.46. Independent group means would give a contrast SE near 2.06. The printed 1.02 is plausible in a mixed model in which the two groups share clinicians (both groups include patients whose clinicians did not use the EDA), which makes their means positively correlated. The correlation cannot be recomputed from printed values, so this is recorded as an unverified explanation rather than a check.

## Falsification Checks & Alternative Explanations

- Rounding: every printed value was tested against its rounding bounds. Nothing required a bound to be asserted; all tests were met by direct recomputation or by bound enumeration.
- Confidence level: the stated 96% and 99% levels for secondary and PDA-versus-control rows were applied as printed. Using 95% for those rows would give different SEs, so the level assumption is part of the verdict.
- Model choice: the printed estimates come from linear and generalized linear mixed models. These were not re-fitted, because no raw data are available. Only the arithmetic relating printed estimates, intervals and p values was tested.
- Registry drift: the registry record was last updated 2025-01-08, 110 days after its primary completion date. The compared fields (primary outcomes, enrollment, registration timing) show no change. Registration preceded the start date by 247 days, so the retrospective-registration threshold of 90 days is not met.
- Participant counts: 1117 is printed consistently in the Results text, the registry, and Table 1 (arm totals). Table 4 denominators differ between items; the table note states that sample sizes and percentages weight each patient encounter equally, and the clinician items allow an "NA no discussion" response.

Benign alternatives considered: rounding (ruled out as the cause of every tested mismatch); a different df (not testable, since df is not printed, and the printed p values are consistent with normal-approximation tests); and an exclusion the paper does not disclose (the printed exclusions reconcile to the arm totals).

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the JATS full text (Tables 1 to 5 and the Results text) and the registry snapshot retrieved for NCT04357288. No raw trial data, no supplementary tables, and no statistical code were available, so no mixed model was re-fitted and no p value was recomputed from individual data. Figure values were not used; no value in this report was read from a figure image. Printed values are reported as printed; derived values are labelled as derived; computed values are the outputs of the stated arithmetic.

Discrepancies seen but not counted: Table 4 "To not take a stroke prevention drug" for usual care is printed 39 (12.8), while 39 of 306 is 12.7 (derived), a difference of 0.05 percentage points. Table 4 "No discussion" for EDA and PDA is printed 23 (8.8), while 23 of 263 is 8.7 (derived), a difference of 0.05 percentage points. Both are below the 0.2-point threshold and are not findings.

The verdict is REPRODUCED_CLEAN: three substantive checks were verified, and no printed value was found to be inconsistent beyond rounding.
