# Audit Report: Vaccination with poly(IC:LC) and peptide-pulsed autologous dendritic cells in patients with pancreatic cancer.

- Work ID: `clin-pmc5384142`
- Track: `clinical-trials`
- DOI: `10.1186/s13045-017-0459-2`
- PMCID: `PMC5384142`
- Journal: Journal of hematology & oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc5384142` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5384142&retmode=xml` (SHA-256: `5bcecb29f51cbe17801799db923b5d821b5f45c33de8215b2ac1d91921b63c21`)
- `ctgov_nct01410968` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01410968` (SHA-256: `9193ee55b1ab85d776bc8d5054f906c40b6f51240b1d19d097c060e43927fa84`)

The target is a single-centre, single-arm phase I pilot at one US academic centre. Thirteen patients were enrolled, one (patient #7) withdrew before leukapheresis, and twelve underwent apheresis. The planned sample size was 12 and the paper states that no power calculation was performed. Each patient received four intradermal injections of autologous dendritic cells pulsed with three HLA-A2-restricted peptides, with poly(IC:LC) given intramuscularly on the vaccination days. The JATS record shows receipt on 2016-12-03, acceptance on 2017-03-30 and publication on 2017-04-07. The ClinicalTrials.gov record is a live API response, not an archived page. It lists enrollment as 12 (type ACTUAL), primary outcomes as feasibility and safety, a Phase 1 design and completion in May 2015. The registry record also shows a first-submit date of 2011-08-04, three days after its start date, so no retrospective-registration flag was raised.

Printed values come from the four JATS tables, the abstract and the Results text. Medians and the PFS and OS reconciliations are derived by the auditor from printed per-patient values in Table 2. Figure images were not read and no value is taken from them. The Additional file 1 supplement is not in the cache.

## Audited Claims & Verbatim Quotes

The claims tested were these. Each is stated with its location.

- Abstract, Results: "One patient survived for 28 months post leukapheresis." (printed; tested in chk-2)
- Results, Anti-tumor activity and survival: "the median progression free survival (PFS) was 3.0 months" (printed; tested in chk-3)
- Results, Anti-tumor activity and survival: "the median overall survival (OS) was 7.7 months" (printed; not sealed, see below)
- Methods, DC lot-release criteria: "expression for monocyte marker CD14 (<50%)" (printed; tested in chk-4)
- Table 4 header: "Summary of percent expression of DC phenotypic markers ( N = 13)", row "CD14 (<25%)" (printed; tested in chk-4 for the cutoff and not sealed for N)
- Table 3, row "Fatigue | 5 | 1 | 0 | 0 | 6 (50)" through row "Pain in extremity" (printed; tested in chk-1)
- Table 2, row 13: "SD | 34.3 | 34.3" (printed; tested in chk-2)

The Figure 3 legend identifies the long survivor as "patient #13", which links the text value to Table 2 row 13.

## Deterministic Forensic Verification

Rows run and rows sealed: four checks were run and all four were sealed. Two were verified clean (chk-1 and chk-3), and two were confirmed discrepancies (chk-2 and chk-4). The verdict is FINDING_CONFIRMED.

Check 1 (contingency, REPRODUCED_CLEAN) covered all 24 rows of Table 3. The 24 rows were entered as a 24 by 4 matrix of grade counts. The printed Total column reproduces in every row. The printed Total (%) reproduces with denominator 12 at zero decimals. The grade-sum total is 69. The kernel returned no anomaly.

Check 2 (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH) compared the Abstract value of 28 months with Table 2's 34.3 months for patient 13. The two sides share endpoint, time origin, population, unit and scale. The kernel difference is 6.3 months, against a tolerance of 0.55 months.

Check 3 (claim_consistency, matched, REPRODUCED_CLEAN) compared the printed median PFS of 3.0 months with a value the auditor recomputed from the 12 PFS values in Table 2. The sample median and the Kaplan-Meier estimate both give 3.0.

Check 4 (claim_consistency, matched, CLAIM_CONSISTENCY_MISMATCH) compared the CD14 cutoff in the Methods (50) with the cutoff in the Table 4 label (25). The kernel difference is 25 points.

Derived values not sealed. The median OS of 7.7 months reproduces only under the averaging convention. The 6th and 7th of the 12 printed OS values are 6.3 and 9.1, and their mean is 7.7. Under the Kaplan-Meier convention, which takes the first time at which survival is at or below 0.5, the median is 6.3 months. The paper states only that OS is described with Kaplan-Meier curves, so the convention is unstated and the comparison is not deterministic. It is recorded here and not sealed.

Count-only reconciliations, recorded and not sealed because they carry no printed percentages. Table 1 sums reconcile: sex 4 plus 8, race 10 plus 2, ECOG 2 plus 10, disease burden 3 plus 9, prior surgery 1 plus 11, prior radiation 6 plus 6, and prior regimens 0, 6, 5 and 1, all summing to 12. From Table 2, nine patients are metastatic and three are locally advanced, which matches Table 1. Six patients received capecitabine with radiation, which matches the prior-radiation count of 6. Under the reading that excludes concurrent capecitabine with radiation, the regimen counts are 6 with one regimen, 5 with two and 1 with three. The Results text sums 8 completers plus 3 progression withdrawals plus 1 hospice withdrawal to 12. Table 2 shows 8 imaged at day 56, four with stable disease and four with progression.

Discrepancy seen but not sealed. The Table 4 header states N = 13 DC preparations. The Results state that 12 patients underwent apheresis and that vaccines were manufactured from all of them. The registry lists enrollment as 12. The matched kernel applies a tolerance of one full unit to whole-number counts, so a difference of exactly one is not flagged, and no other sealed mode compares two integer counts across locations. The header counts DC preparations, not patients, so the two units may also differ. It is not a verified agreement.

One label conflict was also seen. The Results text first names the stable-disease patients as "5, 6, 11, 13". Table 2 lists patient 6 with progression and patient 10 with stable disease, and a later sentence in the same paragraph names 5, 10, 11 and 13. These are identifiers, so no kernel mode tests them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For check 1, the rounding margins are small for three rows. The printed 42 for the five-patient rows (5 of 12 = 41.67), 17 for the two-patient rows (2 of 12 = 16.67) and 8 for the one-patient rows (1 of 12 = 8.33) each sit about 0.17 points from the nearest rounding boundary. All 24 printed percentages stay inside half a point. Had the denominator been 13 instead of 12, the 50 percent rows would print 46.2, so the denominator of 12 is the one that reproduces.

For check 2, the printed 28 carries a half-unit tolerance of ±0.5, so it can take any value in [27.5, 28.5). The printed 34.3 carries ±0.05. The smallest gap between the two intervals is 5.75 months, and the centre-to-centre gap is 6.3 months. A time origin at first vaccination instead of leukapheresis (35 days, or 1.15 months earlier) yields 33.15 months, which still leaves a gap of about 5.15 months. The value that would reproduce the text is about 34.3 months in Table 2, or about 28.0 months in the text.

For check 3, the two middle values (3.0 and 3.0 in sorted order) have bounds of ±0.05 each, so the median is bounded between 2.95 and 3.05. The printed 3.0 lies inside that range. Under the Kaplan-Meier convention with patient 11 censored at 4.6 months, the estimate remains 3.0.

For check 4, the printed cutoffs are whole numbers. The 25-point gap is far outside any rounding tolerance. Under the 25 cutoff, the Table 4 maximum of 29.5 percent (CD14) would fall outside the criterion. Under the 50 cutoff, none of the printed values does.

## Falsification Checks & Alternative Explanations

For check 2, the alternatives examined are the time origin (day 0 rather than leukapheresis), which leaves a gap of about 5.15 months, and rounding, which cannot close a 6.3-month gap. The text does not identify a different patient, censoring rule or end date. The Figure 3 legend names patient #13 as the long survivor. The finding is therefore recorded as a text-versus-table discrepancy that does not change the headline safety and feasibility conclusions. It is classed as Tier 2 table arithmetic.

For check 4, the alternative examined is that the Table 4 cutoff applies to a different use (such as analysis) rather than lot release. The paper does not state such a use, and the Methods tie the threshold to lot release. A second observation, which the paper does not reconcile, is that the Table 4 maximum of 29.5 percent would exceed 25 but not 50. The Methods state that all preparations passed lot release. The finding is classed as Tier 2 because the gap is not a rounding difference. No reported summary depends on the cutoff, and it does not affect the headline.

For check 1, the methods quote confirms that adverse events were graded by NCI-CTCAE version 4.0. The denominator of 12 is the printed study population. The highest totals in Table 3 are fatigue, hypoalbuminemia and hyponatremia at 6 each. The abstract names fatigue and flu-like symptoms as the most common. The table splits flu-like symptoms over several rows (fever 5, myalgia 3, chills 2, flu-like symptoms 2), so that statement cannot be tested from the printed counts.

For check 3, the PFS median reproduces under both conventions, so the convention is not an alternative that could change the result.

## Limitations & Scope of Verdict

The verdict covers the main-text tables, the abstract, the Results and Methods text, and the ClinicalTrials.gov record read through its live API. It does not cover the figures, which were not read, or Additional file 1 (Figures S1 to S3), which is not in the cache. The citation-integrity lookup returned HTTP 429, so none of the 68 reference DOIs was checked. No registry check beyond enrollment and primary-outcome text was run.

Of the four sealed checks, two are discrepancies in printed values that do not change the safety and feasibility conclusions, and two are clean. The OS median of 7.7 months and the N = 13 versus 12 count are recorded and not sealed, for the reasons given above. The findings state only what the printed numbers show.
