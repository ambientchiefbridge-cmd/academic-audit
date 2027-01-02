# Audit Report: A Phase II Study of Arginine Deiminase (ADI-PEG20) in Relapsed/Refractory or Poor-Risk Acute Myeloid Leukemia Patients.

- Work ID: `clin-pmc5595917`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-017-10542-4`
- PMCID: `PMC5595917`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc5595917` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5595917&retmode=xml` (SHA-256: `e9d09ffafe111bec2c29990340fd72d336bcd808879317480178199a120d72ac`)
- `ctgov_nct01910012` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01910012` (SHA-256: `8a501ded4e56485597e3cc7a305411e365a30fc039ac016b145b70e7b0514f8d`)

The paper reports a single-arm phase II trial of weekly intramuscular pegylated arginine deiminase (ADI-PEG20) monotherapy in 43 adults with relapsed, refractory or poor-risk acute myeloid leukemia. Its primary endpoint is the response rate. Of the 43 enrolled patients, 21 were evaluable for response. The paper also reports RNA-sequencing of bone marrow cells from the two CR patients and qRT-PCR in further patients; those analyses were not tested.

The registry record (NCT01910012) lists one primary outcome, "Response Rate", and an actual enrolment of 43. Archived registry snapshots and the supplementary tables were not retrieved. Per-patient rows are printed in Table 2 for the 21 evaluable patients only, and the duration, arginine and progression statements were recomputed from them.

## Audited Claims & Verbatim Quotes

1. Sample flow and baseline characteristics (Table 1, ITT, N = 43). The verbatim table reads: "Age (y/o) Median 67.3 Range 28.3~85 60~70 11 26 70~80 14 33 >80 4 9 Sex Male 21 49 Female 22 51 Prior chemotherapy Yes 34 79 1-2 lines 15 35 ≥3 lines (SCT*) 19 (3) 44(7) No 9 21 ECOG 0 12 28 1 26 60 2 5 12 Initial WBC count ... >10000/μl 11 26 ≤10000/μl 32 74".
2. Enrolment. The text reads: "A total of 43 patients were enrolled from Oct 2013 to Oct 2015 in Taiwan and the US."
3. Response in evaluable patients. The text reads: "For the 21 evaluable patients, the best response to ADI-PEG20 was observed in 2 patients, who achieved CR; 7 patients achieved stable disease (SD), whereas the other 12 patients experienced PD. The response rate was 9.5% (95% C.I., 1.2%~30.4%), and the disease control rate was 42.9%".
4. Intention-to-treat response rates (all 43 patients). The text reads: "the CR rate was 4.7% (95% C.I., 0~11.2%). The stable disease rate was 16.3% (95% C.I., 4.8%~27.8%)".
5. Adverse events (Table 3, N = 43). The verbatim table reads: "Skin rash 4 9.3 0 0 ... Hyperuricemia 3 7 0 0 ... Leukopenia 0 0 3 7.0 Anemia 0 0 2 4.7", with all 17 rows quoted in the sealed check.
6. Median overall survival (evaluable). The text reads: "The median PFS and OS were 1.8 months (95% C.I., 1.8–2.8 months) and 7.9 months (95% C.I., 3.5–16.9 months), respectively." The preceding paragraph is about the 21 evaluable patients, and the population was read from that context.
7. Registry primary outcome and enrolment, and the statistical-consideration sentence "The primary endpoint was the response rate."

## Deterministic Forensic Verification

Ten checks were sealed. Two fail (`claim_consistency`), and the verdict is FINDING_CONFIRMED. Eight pass: seven `contingency` checks and one `registry_diff` check.

The two failing checks compare the text's ages for the evaluable patients with Table 2, which lists all 21 of them:

- Youngest age: the text prints 28.3, and the youngest patient in Table 2 is 31.2 (patient 15).
- Median age: the text prints 67.3, and the 11th of the 21 ordered ages in Table 2 is 70 (patient 12).

The upper limit of 85 agrees. The seven contingency checks cover:

- Table 1, age bands, N = 43: counts 14, 11, 14, 4 and printed percentages 33, 26, 33, 9.
- Table 1, sex, N = 43: 21 and 22 with printed 49 and 51.
- Table 1, prior chemotherapy categories: 15, 19, 9 with printed 35, 44, 21. These three categories sum to 43.
- Table 1, ECOG: 12, 26, 5 with printed 28, 60, 12.
- Table 1, initial WBC: 11 and 32 with printed 26 and 74.
- Table 2 evaluable response categories: 2, 7, 12, summing to the printed 21, with the printed response rate 9.5%.
- Table 3 adverse events: all 17 rows and both grade columns, 34 count-percentage pairs, each divided by N = 43.

The seven contingency checks cover 49 printed percentages, and each reproduces from its count at the printed precision. The registry check compared one primary outcome and one enrolment figure. Each table section is a separate block, as the table's printed structure separates them.

Values recomputed by hand, outside the sealed checks:

- Response rate 2/21 = 9.52%, Clopper-Pearson 95% interval 1.17 to 30.38%, matching the printed 9.5% (1.2 to 30.4%).
- Disease control 9/21 = 42.86%, Clopper-Pearson interval 21.82 to 65.98%, matching the printed 42.9% (21.8 to 66.0%).
- Complete response 2/43 = 4.65%, rounding to the printed 4.7%.
- Stable disease 7/43 = 16.28%, rounding to the printed 16.3%.
- Overall survival median 7.9 months, Kaplan-Meier from the 21 evaluable overall-survival times with 15 deaths and 6 censored patients.
- Table 2 durations and arginine-depletion figures for the nine CR or SD patients: median 17 weeks (range 8 to 41) and median 8 weeks (range 5 to 25), both matching the text.
- Table 2 time to progression for the seven SD patients: median 3.5 months, range 1.76 to 8.37, matching the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks are counts and percentages, so the sensitivity analysis is the rounding tolerance of each printed percentage. Each percentage reproduces from its count at the printed precision, and the rounding boundary was taken as half a unit of the last printed digit. The closest printed percentage to a rounding boundary is the Table 1 age band 60 to 70: 11/43 = 25.58%, which lies 0.08 above the 25.5 boundary, so it rounds to 26 and would fall to 25 only if the count or denominator changed.

The two intention-to-treat intervals are unsealed, because no kernel mode checks single-rate intervals. Their method can be identified:

- Complete response, 2 of 43: a symmetric t interval for the mean of 0/1 outcomes (42 degrees of freedom) gives -1.91 to 11.21%. With the lower limit cut at zero this is the printed 0 to 11.2%.
- Stable disease, 7 of 43: the same formula gives 4.78 to 27.78%, the printed 4.8 to 27.8%.

The Methods name the Clopper-Pearson method for the response rate. It reproduces the two evaluable-patient intervals, but for the 43-patient rates it gives 0.57 to 15.81% and 6.81 to 30.70%. The paper therefore appears to use two interval methods and to name one.

For the ages, Table 1 prints the same 67.3 and 28.3 to 85 for all 43 patients. If the sentence had said intention-to-treat patients instead of evaluable patients, both failing checks would pass.

## Falsification Checks & Alternative Explanations

Alternative population for the all-patient percentages. The intervals might have been calculated on a different denominator. The 4.7% and 16.3% point estimates match the 43-patient denominator, so a different denominator would not reproduce the printed point estimates. This explanation is not supported.

Alternative interval method. Clopper-Pearson, Wald (0 to 10.95% and 5.24 to 27.31%) and Wilson (1.28 to 15.46% and 8.12 to 29.97%) do not give the printed all-patient limits. The t interval gives all four, so the numbers are explained by an unstated method and are not treated as errors.

Alternative reading of the ages. The sentence follows a reference to Table 1, which describes all 43 patients, so a wording slip is the likely source. The sentence names the evaluable patients, and Table 2 has no missing ages, so the mismatch stands as printed.

Patient 12 in Table 2. Progression-free survival is 5.30 months and overall survival is 5.27 months. The gap of 0.03 months could come from different day-to-month conversions. No kernel mode orders two durations, so the row is unsealed.

Design check. The stated rule (two or fewer responses, 21 patients) gives a one-sided error of 8.5% at a 5% response rate and 82.1% power at 20%, in line with the stated 8% and 82%.

Alternative survival convention. The overall-survival median uses the Kaplan-Meier convention (first time survival reaches 0.5 or below). The raw median of the 21 overall-survival times is 5.86 months, which differs from the printed 7.9, so the printed value is consistent with the Kaplan-Meier estimate rather than the raw median.

Survival populations. The paper prints two sets of survival medians. For all 43 ITT patients it gives PFS 1.8 months and OS 3.5 months, and for the evaluable patients it gives PFS 1.8 months and OS 7.9 months. The evaluable OS median of 7.9 months is reproduced from the Table 2 rows with a Kaplan-Meier estimate. The ITT medians were not tested, because no patient-level ITT data are printed.

Registry differences. The primary outcome "Response Rate" matches the paper's primary endpoint, and the registered enrolment of 43 matches the number enrolled. The registered secondary outcomes name only safety and tolerability. The paper also reports overall survival, pharmacodynamics, immunogenicity and treatment duration, so the paper's list is longer. This is recorded and is not a switch of primary outcome.

Registry start date. The registry's start date field (2015-01-06, actual) is later than the paper's stated enrolment window (October 2013) and the February 2014 accrual of Case 1. The first posting date of 2013-07-29 precedes accrual. The start-date field is a registry entry and not a claim of the paper, so the difference is listed as an open item.

## Limitations & Scope of Verdict

The verdict FINDING_CONFIRMED rests on the two age checks. They concern one descriptive sentence and do not affect the response rate or the trial's conclusion. The eight passing checks cover the printed counts and percentages of Tables 1, 2 and 3 and one registry comparison. It does not establish that the efficacy, toxicity or pharmacodynamic results are correct, since no patient-level data were available beyond the 21 evaluable rows printed in Table 2.

The all-patient confidence intervals were matched to a method by recomputation. The paper does not state that method, so the match is an inference from the printed numbers.

The supplementary tables and figure were not retrieved, so the supplementary biomarker data and the RNA-sequencing tables were not tested. The qRT-PCR and gene-set results in the text were not recomputed. The trial's Kaplan-Meier progression-free survival could not be reconstructed because Table 2 does not flag progression events.

The registry record was read in its current form. Archived snapshots were not retrieved, so registry changes over time were not compared.
