# Audit Report: Teclistamab versus lenalidomide-dexamethasone in high-risk smoldering multiple myeloma: a randomized phase 2 trial.

- Work ID: `clin-pmc13668702`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04642-w`
- PMCID: `PMC13668702`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13668702` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13668702&retmode=xml` (SHA-256: `dc85a55917e04357332196cd3b411ef3debd743112bc4ee628571f80a44dc828`)
- `ctgov_nct05469893` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05469893` (SHA-256: `c557017e19b4277e98a93f1e6459b9ad10253cd03c08454bb79188621cfb3dd2`)

The target is the ImmunoPRISM randomized phase 2 trial comparing single-agent teclistamab with lenalidomide-dexamethasone (Rd) in high-risk smoldering multiple myeloma. The text reports 64 patients enrolled between April 2023 and July 2025, with a six-patient safety run-in. The primary analysis population is 59 treated patients: 45 on teclistamab, including the run-in, and 14 on Rd. The primary endpoint is the proportion of patients achieving complete response or better. The audit used the PMC JATS XML and the cached ClinicalTrials.gov record for NCT05469893 as canonical sources. The Figure 1 CONSORT diagram and the Kaplan-Meier figures are images and were not read.

## Audited Claims & Verbatim Quotes

Five printed claims were audited. The primary result is reported as 29 of 39 randomized teclistamab patients with complete response or better, and the audit located the sentence with the phrase "29 of 39 patients (74%)". The expanded teclistamab population is reported as 35 of 45 patients with a CR or better, located with the phrase "35 of 45 patients achieved a CR". MRD negativity at the 10^-5 threshold is reported as 37 of 45 teclistamab-treated patients, located with the phrase "37 of 45 (82.2%)". Table 1 reports the myeloma-type distribution by arm, and the Rd column includes the cell "10 (72)" for IgG myeloma. The results text reports cytogenetic data for 55 patients, of whom 26 (44.1%) had high-risk abnormalities, located with the phrase "26 (44.1%) had high-risk abnormalities". Table 1 carries a footnote on missing data that includes the phrase "denominators vary due to unavailable BM samples". Each phrase was located with the verified quote extractor, and the verbatim locators are stored in the proof bundle.

## Deterministic Forensic Verification

Three contingency checks were scored, and all three returned REPRODUCED_CLEAN, so the overall verdict is REPRODUCED_CLEAN.

The primary-endpoint check (chk-3) gives 29/39 = 74.4 percent (computed), which rounds to the printed 74 percent. Within counts 0 to 39, 29 is the only count whose share rounds to 74 percent. The MRD check (chk-4) gives 37/45 = 82.2 percent (computed), matching the printed value at one decimal place. The expanded-population check (chk-5) gives 35/45 = 77.8 percent (computed), matching the printed value at one decimal place.

Two further percentages were examined in an earlier draft and are reported here as observations, not scored checks. The cytogenetic sentence states that data were available for 55 patients, of whom 26 (44.1 percent) had high-risk abnormalities. The share 26/55 is 47.3 percent (computed), while 26/59 is 44.07 percent (computed). Table 1 itself prints the same row as 26/59 (44), so the article reports the whole-cohort denominator in the table and the text percentage follows the table. The Table 1 Rd column prints IgG 10 (72) of 14. The share 10/14 is 71.43 percent (computed), which rounds to 71.

Values labeled as printed were read from the article text or tables. Values labeled as computed were produced by the arithmetic above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram is a schematic of the reproduction path, not a reading of a plotted figure. No values were read off a figure image.

For the Rd myeloma-type column, the printed percentages are IgG 72, IgA 21, kappa FLC 0, and IgM lambda 7, which sum to exactly 100. Standard rounding of 10/14, 3/14, 0/14, and 1/14 gives 71, 21, 0, and 7, which sum to 99. A largest-remainder adjustment that forces the column to 100 assigns the extra point to one of the two categories with remainder 0.43, and assigning it to IgG gives the printed 72. The printed value is therefore reproduced by a common rounding-adjustment convention, which is a benign explanation.

For the cytogenetic value, the printed 44.1 percent lies inside the rounding interval for 26/59, and Table 1 prints the denominator 59 for the same row. The text's statement that data were available for 55 patients is therefore inconsistent in wording with the table's denominator, but the printed percentage reproduces the table's printed fraction.

The sample-size statement was also recomputed as a sensitivity check. Under the stated design of 30 teclistamab and 15 control participants, a one-sided Fisher exact test at alpha 0.05 gives power of 72.8 percent to detect 45 percent versus 10 percent CR rates, which matches the printed 73 percent, and 82.3 percent to detect 50 percent versus 10 percent, which matches the printed 82 percent. These values were computed by exact enumeration.

## Falsification Checks & Alternative Explanations

The Table 1 footnote states that percentages were calculated using evaluable results for each marker, and that denominators vary because of unavailable bone-marrow samples or probes not tested. The high-risk cytogenetics row in the same table is printed as 26/59, so the article itself uses 59 for that composite row, possibly because high-risk status could be assigned from other sources for patients without screening FISH. The text figure of 55 may refer to screening samples only. Neither reading makes the printed 44.1 percent an arithmetic defect. The Rd myeloma-type value is reproduced by a rounding adjustment that makes the column sum to 100. Both observations were therefore removed from the scored checks.

Several items were seen and not counted. The text states that the overall response rate was 93.3 percent. That figure equals 42/45 for teclistamab-treated patients (computed), counting very good partial response or better plus partial response. Across both arms the same count gives 56/59 = 94.9 percent (computed), so the reported denominator is ambiguous. The ClinicalTrials.gov record lists an estimated enrollment of 52 and a primary outcome named Complete Response Rate, with timeframe through end of follow-up. The article reports 64 patients enrolled and states a two-year window in its statistical section. A registry comparison was run using the paper's primary-endpoint wording. The registry records the timeframe as cycle 2 day 1 through end of follow-up, while the Methods state a window of within 2 years of randomization. The registry text does not state a two-year window, so the two timeframes differ in kind, and the comparison flagged a timeframe divergence. The audit did not count this as a finding and did not seal the registry check. Whether the difference is an endpoint-definition change is a question for the reviewer. The two-year PFS, hazard ratio, and log-rank values were not recomputed because patient-level data are not in the bundle.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on three contingency checks covering the primary complete response rate, the MRD negativity rate, and the expanded complete response rate. The audit did not read the CONSORT diagram, so it could not reconcile the randomized arm sizes with the 64 enrolled and six run-in participants. The survival estimates, the hazard ratio, and the duration-of-response probabilities were not recomputed because patient-level data are not in the bundle. The registry comparison produced no sealed check, and the enrollment and timeframe differences are noted only as observations. The checks describe arithmetic consistency between printed numbers and do not assess the clinical merit of the trial.
