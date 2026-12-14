# Audit Report: Onasemnogene abeparvovec for presymptomatic infants with two copies of SMN2 at risk for spinal muscular atrophy type 1: the Phase III SPR1NT trial

- Work ID: `clin-pmc9205281`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-022-01866-4`
- PMCID: `PMC9205281`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc9205281` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9205281&retmode=xml` (SHA-256: `36ddbd6c7cffc8b52b577dd48d1a29ff4a7bb0f6c4a493fc454e6bbbdef87f8d`)
- `ctgov_nct03505099` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03505099` (SHA-256: `cbdd6f624bbf62feb61205f3424fd206a1773281d2b0b97b450b159b52f92ed8`)
- `ctgov_nct04042025` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04042025` (SHA-256: `6fa12845f734e45ea01f26e305e9bc05926594a4654a781d172260e2afede6e2`)

The target is a single-arm, open-label Phase III trial (SPR1NT, NCT03505099) of one intravenous infusion of onasemnogene abeparvovec in presymptomatic infants with biallelic SMN1 deletions and two SMN2 copies, treated at or before 6 weeks of age. The report covers 14 infants in the intention-to-treat population. Efficacy is compared with a matched Pediatric Neuromuscular Clinical Research (PNCR) natural-history cohort of 23 patients. The article's Table 3 also lists the ITT sizes of two STR1VE trial populations (22 and 32) and two NURTURE cohorts (15 and 10), plus a three-copy SPR1NT cohort of 15. The long-term follow-up study LT-002 (NCT04042025) is named in the Methods and its record is cached, but it was not used in any check. The canonical article text is the PMC JATS record hashed above. The two ClinicalTrials.gov records are cached and hashed in `source_snapshot.json`.

## Audited Claims & Verbatim Quotes

The abstract states that all 14 enrolled infants sat independently for at least 30 seconds by 18 months (Bayley-III item 26; P < 0.001), that all survived without permanent ventilation at 14 months, and that 13 maintained body weight at or above the 3rd WHO percentile through 18 months. The audit recomputed the count tables that bear on these statements. The verbatim sentence used as the enrollment anchor is: "Fourteen presymptomatic infants with genetically confirmed SMA and two SMN2 copies (71% female) were enrolled". The verbatim survival row of Table 3 is: "6 (26) g 20 (91) 31 (97) 14 (100)".

## Deterministic Forensic Verification

Four substantive checks were run with the kernel. All four returned REPRODUCED_CLEAN.

1. Table 1, sex: male 4 (29%) and female 10 (71%) with denominator 14. Derived percentages are 28.57 and 71.43, which round to the printed 29 and 71. The counts sum to 14.
2. Table 1, modality of SMA diagnosis: prenatal testing 5 (36%) and newborn screening 9 (64%) with denominator 14. Derived percentages are 35.71 and 64.29, which round to the printed 36 and 64. The counts sum to 14, matching the text's statement that 9 children were identified by newborn screening.
3. Table 1, race: White 7 (50%), Other 4 (29%), Asian 2 (14%), Black or African American 1 (7%), with the two zero rows omitted. Derived percentages are 50.00, 28.57, 14.29 and 7.14, which round to the printed values. The counts sum to 14.
4. Table 3, survival row ("alive without permanent ventilation", printed as at 18 months in the row label and as at 14 months in footnote g): PNCR 6 of 23 (derived 26.09, printed 26), STR1VE-US 20 of 22 (90.91, printed 91), STR1VE-EU 31 of 32 (96.88, printed 97), SPR1NT two-copy 14 of 14 (100), SPR1NT three-copy 15 of 15, NURTURE two-copy 15 of 15 and NURTURE three-copy 10 of 10. The row denominators equal the printed ITT row (23, 22, 32, 14, 15, 15, 10).

The following values are derived by the audit and are not counted as checks. The 97.5% one-sided exact (Clopper-Pearson) lower bound for 14 of 14 is 0.76836, which rounds to the printed 77% in the printed 77 to 100% interval. The one-sided exact binomial probability of 14 of 14 successes against the stated 0.1% null is 1.0 x 10^-42, and against the 26% null used for survival it is 6.5 x 10^-9. Both fall below the printed P < 0.0001 bound. The Methods describe a one-sided exact binomial test with alpha = 0.025, which the kernel does not implement, so these probabilities are not entered as nhst checks. The 13 of 14 weight-maintenance figure is derived as 92.86%, printed as 93%.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each percentage was tested against an integer-precision tolerance. A percentage flags only if the derived value falls outside the printed value's rounding interval. For example, the printed 29 requires a derived value in [28.5, 29.5). The derived value for 4 of 14 is 28.57, which lies inside that interval by 0.07 point. Under the kernel rule, a printed value would need to differ from the derived value by more than the half-unit rounding width to flag, so no count in Table 1 or Table 3 would need to change to reproduce the printed percentages. The row totals and the ITT denominators are consistent under the same rule. No counterfactual count is proposed.

## Falsification Checks & Alternative Explanations

The Table 1 and Table 3 checks test only internal arithmetic (counts, denominators and rounding). They do not test whether the counts describe the same patients across tables. Alternative explanations were considered for the discrepancies below. None was counted.

- Median baseline weight. The Results text gives "a median weight of 3.3 kg (range, 2.72 to 4.35 kg)" for the two-copy cohort. Table 1 gives a median of 3.7 (range 3.0 to 4.3) and a mean of 3.6 (s.d. 0.39). The two sources disagree on the median and the range. Which value is correct cannot be determined from the printed values, so this is not counted.
- Enrollment accounting. The Methods report 44 newborns screened and 14 excluded, which leaves 30. The Results report 14 two-copy and 15 three-copy infants enrolled, which totals 29. The registry record NCT03505099 lists an actual enrollment of 30. The one-patient difference is not explained in the printed text. The Supplementary Fig. 1 flow diagram was not retrieved, so it is not resolved here. This is noted but not counted.
- Table 3 survival row label. The row label reads "at 18 months", while footnote g and the Results text say 14 months. The 14-month reading matches the text, so the label is treated as a label error and not counted.
- STR1VE-EU population. The Introduction gives 33 treated patients, while Table 3 gives an ITT population of 32, which is the denominator used for the printed 97%. The populations may differ between the treated and ITT definitions, so this is not counted.
- Thrombotic microangiopathy row in Table 2. The row shows 2 of 14 children with any TEAE. The text states that no TMA event was identified. Footnote a explains that the counted terms (thrombocytopenia and platelet count decreased) fall under the TMA AESI category. This is consistent with the footnote and is not counted.

## Limitations & Scope of Verdict

The verdict covers four recomputed count checks. These were drawn from the printed tables and the stated denominators only. The primary efficacy test is a one-sided exact binomial test against an assumed natural-history rate, and the kernel does not implement that test, so no p value from it is counted. The comparator cohort (PNCR, n = 23) is an external natural-history dataset that was not retrieved. The Supplementary Materials, including Supplementary Fig. 1 and the supplementary tables for milestones and adverse events, were not retrieved. The three-copy cohort is reported in a companion manuscript that was not reviewed. The registry records were cached and compared at the level of primary-outcome wording only; the enrollment comparison in the registry is described above but not counted. No figure images were read, so no value was taken from a figure. Values in this report are printed (from the tables and text), derived (by arithmetic, rounding-interval comparison or exact binomial calculation) or read from figure images (none). The verdict does not address the safety conclusions, the choice of comparator, or the causal interpretation of the efficacy results.
