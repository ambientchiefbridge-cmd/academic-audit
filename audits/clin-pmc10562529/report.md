# Audit Report: Efficacy and safety of cilta-cel in patients with progressive multiple myeloma after exposure to other BCMA-targeting agents.

- Work ID: `clin-pmc10562529`
- Track: `clinical-trials`
- DOI: `10.1182/blood.2022015526`
- PMCID: `PMC10562529`
- Journal: Blood

## Target Work & Canonical Source Anchors

- `pmc_pmc10562529` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10562529&retmode=xml` (SHA-256: `37c36062c4052a218632f934a5b813f2cab80bd6380dfccab047b93bea9e6b9c`)
- `ctgov_nct04133636` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04133636` (SHA-256: `fa034cc4f99ada1ed830d88f30950e3a32cce5ad06102a175406a8259fb332fa`)

The target paper reports a single-arm cohort of patients with progressive multiple myeloma who had received other BCMA-targeting agents before a single cilta-cel infusion. The cached full text describes 20 treated patients: 13 whose last anti-BCMA exposure was an antibody-drug conjugate (ADC) and 7 whose last exposure was a bispecific antibody (BsAb), with one ADC-group patient also having prior BsAb exposure. The primary endpoint is minimal residual disease (MRD) negativity at 10^-5. The reported median follow-up is 11.3 months (range 0.6 to 16.0), as printed in the abstract and results text. The analysis below uses the JATS full text and the printed tables. The ClinicalTrials.gov record for NCT04133636 was retrieved as a source anchor, but no registry-to-paper comparison was run in this audit.

## Audited Claims & Verbatim Quotes

The overall response rate is stated in the results text as follows: "The ORR for all patients in cohort C (n = 20) was 60.0% (95% CI, 36.1-80.9), with 55% of patients achieving ≥VGPR and 30% achieving ≥CR". The MRD result is stated in the abstract as "7 of 20 (35%) patients were MRD negative (7 of 10 [70.0%] in the MRD-evaluable subset)." Subgroup response rates are stated as "ORR was 61.5% (95% CI, 31.6-86.1)" for the ADC-exposed group and "ORR was 57.1% (95% CI, 18.4-90.1)" for the BsAb-exposed group. Table 3 prints the three response rates together as "61.5 (31.6-86.1) 57.1 (18.4-90.1)" in the overall response row.

The methods text defines the statistics that the checks depend on: "The MRD-negative rate and its 2-sided 95% Clopper-Pearson exact CI were determined in MRD-evaluable patients and in all treated patients." and "ORR was defined as the proportion of patients who achieve at least partial response according to the IMWG criteria."

Every quotation above was extracted with the verified quote tool against the cached JATS file. Figure values were not used anywhere in this audit.

## Deterministic Forensic Verification

Four checks were run, all with the verdict REPRODUCED_CLEAN.

1. Contingency, response rate of 'very good partial response or better' by prior exposure (`chk-1`): the table [[8, 5], [3, 4]] with row totals 13 and 7 and stated N = 20. The 8 and 3 counts are printed in Table 3, and the 5 and 4 cells are derived as 13 minus 8 and 7 minus 3. Printed percentages 61.5 and 42.9 match 8/13 = 61.54 and 3/7 = 42.86 at one decimal.
2. Contingency, responders by prior exposure (`chk-2`): the table [[8, 5], [4, 3]]. Responders are the sum of stringent complete response, complete response, very good partial response and partial response rows of Table 3, giving 8 for ADC and 4 for BsAb, which sums to 12. This matches the 12 responders printed in Table 2. Printed percentages 61.5 and 57.1 match 8/13 and 4/7.
3. GRIM on the overall response proportion (`chk-3`): n = 20 and reported proportion 0.600 at three decimals. The value 12/20 = 0.600 is reachable, so the printed 60.0% is arithmetically possible at N = 20.
4. GRIM on the MRD proportion (`chk-4`): n = 10 and reported proportion 0.700. The value 7/10 = 0.700 is reachable, consistent with the printed 7 of 10 (70.0%).

Derived values from my own calculation were compared with the printed values. The Clopper-Pearson intervals I computed are 36.1 to 80.9 for 12/20, 31.6 to 86.1 for 8/13, 18.4 to 90.1 for 4/7, and 34.8 to 93.3 for 7/10. Each matches the printed interval. Table 1 row sums also reconcile: the ISS stage, ECOG and cytogenetic rows sum to the group sizes 20, 13 and 7.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes how the printed counts feed the checks. The response proportions are small-denominator binary proportions, so the reported percentages are sensitive to a single patient. One patient changes the overall response rate by 5.0 percentage points (1/20), the ADC subgroup rate by about 7.7 points (1/13) and the BsAb subgroup rate by about 14.3 points (1/7). Rounding bounds were computed for each printed percentage. A printed 61.5 corresponds to a true value in [61.45, 61.55), which contains 8/13 = 61.54. A printed 57.1 corresponds to [57.05, 57.15), which contains 4/7 = 57.14. No rounding interval was needed to reach the verdict for the overall 60.0 value, because 12/20 is exact.

One discrepancy was found and not counted. Table 1 prints "Bone marrow plasma cells 60% or more" as 6 (31.6) overall, 4 (33.3) for ADC and 2 (28.6) for BsAb. The printed percentages imply denominators of 19 (6/19 = 31.58), 12 (4/12 = 33.33) and 7 (2/7 = 28.57). The overall and ADC denominators differ from the printed group sizes of 20 and 13. The table carries a section symbol on that row. The footnote for that symbol is present in the cached JATS, but it only states that the maximum of the bone marrow biopsy and aspirate values was used when both were available; it does not state a denominator, so the cause cannot be determined from the cached source. If 6 (31.6) were computed on 20 patients, the printed value would be 30.0, and if the ADC group were 13 patients, 4 would be 30.8.

## Falsification Checks & Alternative Explanations

The methods quotes for each check come from the cached methods section, and the checks were rerun from the printed cells only. The main alternative explanation for the Table 1 discrepancy is a missing-data exclusion, for example a patient without an evaluable bone marrow value, which the row footnote does not mention. A second alternative is that the bone marrow row was taken from a different data cut. Neither can be confirmed from the cached source, so the row was neither counted as a defect nor used in any verified check.

Two further checks were considered and not run. A registry comparison against the ClinicalTrials.gov record was not run, because the registry JSON was not compared to the paper's endpoint list in this audit. Supplementary Tables 1 and 2 were referenced in the text but were not in the cached source, so the per-patient response classifications were not checked.

## Limitations & Scope of Verdict

The verdict covers the four checks listed above, which use only printed counts and printed intervals from the cached JATS full text. The sample is 20 patients, so the proportions have wide intervals and the GRIM checks have low power to detect small errors. The contingency checks reproduce printed margins and percentages but do not test the between-group differences, because no p-values are printed for those comparisons. No supplementary file, figure value or registry comparison was used. The verdict does not assess the clinical conclusions, the adequacy of the design or the handling of the bone marrow row beyond the arithmetic described above. The verdict is REPRODUCED_CLEAN for the checks listed, with the Table 1 discrepancy disclosed and not counted.
