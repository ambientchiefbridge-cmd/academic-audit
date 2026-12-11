# Audit Report: Autogene cevumeran with or without atezolizumab in advanced solid tumors: a phase 1 trial.

- Work ID: `clin-pmc11750724`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03334-7`
- PMCID: `PMC11750724`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11750724` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11750724&retmode=xml` (SHA-256: `3038095c9322e4b4afbafc1077174d23736ef2382da772033654a6bccbf8d3cb`)
- `ctgov_nct03289962` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03289962` (SHA-256: `0ada0be104fa1917c7a631c044e5321e1fb45bf47757bcd0c5e9037cf3afff90`)
- `ctgov_nct03815058` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03815058` (SHA-256: `915c568208a8e86bd576e3f834a98bfb82849b6c8c43d84a58429bb59060e7fa`)
- `ctgov_nct04486378` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04486378` (SHA-256: `60a8d480844a02076facf7c179016202a8aa233fd99f8a970cf2b9957ee15236`)
- `ctgov_nct05968326` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05968326` (SHA-256: `3fdd98e04f57691b5498de7c555c0616e04ab8258f3842390be4961ebc53bd90`)

The target is a phase 1 report of autogene cevumeran, an individualized mRNA neoantigen vaccine, given alone in phase 1a (printed n = 30) or with atezolizumab in phase 1b (printed n = 183). The printed safety population is 213 patients, which equals 30 plus 183. The paper states that the primary objective was safety and tolerability, that no explicit power or type 1 error considerations were made, and that all analyses were descriptive and exploratory. The publication timeline in the cached JATS metadata is received 2024-01-08, accepted 2024-10-02, and published 2025-01-06. The printed data cutoff is 14 January 2022. The full-text JATS file for PMC11750724 is the primary source for every number checked here. The ClinicalTrials.gov record NCT03289962 is the first-in-human study that the paper names as its registration. The other three registry records were retrieved and hashed but were not used in any check in this bundle.

## Audited Claims & Verbatim Quotes

Three printed count-and-percentage sets were audited. The first is the ex vivo IFNγ ELISpot response count by cohort. The paper prints 64 of 90 patients with a detected response overall, 11 of 15 in the monotherapy cohort, and 53 of 75 in the combination cohort. The second is the phase 1b grade 3 all-cause adverse event row of Table 1, which prints counts and percentages for the 15 µg (n = 28), 25 µg (n = 135), 38 µg (n = 11) and 50 µg (n = 9) dose groups and for all 183 patients. The third is the treatment discontinuation count, which prints 9 of 30 monotherapy patients (30.0%) and 47 of 183 combination patients (25.7%) who discontinued owing to disease progression before the week 7 assessment.

All counts, denominators and percentages in this bundle are printed values from the paper. Nothing was read off a figure image. The three contingency checks use only the printed integers and the denominators stated in the text or in the Table 1 column headers. The locators stored in `proof.json` are verbatim substrings of the JATS full text, verified with `desk.py quote`.

## Deterministic Forensic Verification

Three checks of type `contingency` were run. Each check verifies row totals, column sums, and the printed percentages against the stated subject count.

The ELISpot check (`chk_elispot_cohort_contingency`) uses a two-row table with monotherapy 11 responders and 4 non-responders, and combination 53 responders and 22 non-responders. The row totals 15 and 75 and the overall total 90 match the printed denominators. The responder column sums to 64, which matches the printed overall count. Derived values: 11 of 15 is 73.3%, 53 of 75 is 70.7%, and 64 of 90 is 71.1%. These round to the printed 73%, 71% and 71%.

The Table 1 check (`chk_1b_grade3_ae_by_dose`) uses a two-row table with grade 3 counts 12, 63, 5 and 5 by dose group, and the complementary counts 16, 72, 6 and 4. The column sums are 28, 135, 11 and 9, which add to 183. The grade 3 row sums to 85. Derived values: 85 of 183 is 46.4%, 12 of 28 is 42.9%, 63 of 135 is 46.7%, 5 of 11 is 45.5%, and 5 of 9 is 55.6%. All five match the printed percentages.

The discontinuation check (`chk_disposition_contingency`) uses rows 9 of 30 and 47 of 183, with complements 21 and 136. The denominators 30 and 183 sum to 213. Derived values: 9 of 30 is 30.0% and 47 of 183 is 25.7%, which match the printed percentages.

Additional arithmetic that was recomputed by hand and matched the printed table: the phase 1a column counts sum to 30 for all-grade AEs, 11 for grade 3 AEs, 7 for grade 4 or 5 AEs, 27 for TRAEs, and 12 for serious AEs. The phase 1b all-patient counts sum to 85 for grade 3 AEs, 44 for grade 4 or 5 AEs, 165 for TRAEs, and 96 for serious AEs. Eleven of 183 (6.0%) is the printed TRAE-related discontinuation count in phase 1b.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path: printed counts are entered as a contingency table, row and column totals are recomputed, and the percentages are compared with the printed values.

Rounding bounds are computed from the printed precision. For the ELISpot percentages, the printed 73% with denominator 15 admits only the integer 11. The printed 71% with denominator 75 admits only 53, and the printed 71% with denominator 90 admits only 64. For the Table 1 grade 3 row, the printed 46.4% with denominator 183 admits only 85. A count of 86 would print as 47.0%, and a count of 84 would print as 45.9%. For the disposition percentages, the printed 30.0% with denominator 30 admits only 9, and the printed 25.7% with denominator 183 admits only 47.

These bounds are derived from the printed precision and the printed denominators. They do not depend on any rounding assumption beyond the stated decimal places. A count one unit away from the printed value would have produced a different printed percentage, so the printed counts are the only integers consistent with the printed percentages in each case.

## Falsification Checks & Alternative Explanations

The main alternative explanation for a percentage mismatch is a different denominator, such as evaluable patients rather than treated patients. The text states that all patients who received at least one dose were included in the safety and activity analyses, and the printed denominators 30, 183, 213, 28, 135, 11 and 9 match that population. No denominator mismatch was found.

A second alternative is that the Table 1 counts are events rather than patients. The Table 1 legend states that data are reported as n (%) of patients, so the counts are interpreted as patients. The footnote describes event types for the grade 4 and 5 TRAE row, which is consistent with that row count of 3 patients or events in the all-patient column.

Two differences were observed but not counted as defects in this audit.

First, the Results text lists the three grade 4 or 5 TRAEs in phase 1b as one grade 4 pancreatitis, one grade 4 systemic immune activation, and one grade 5 pneumonitis. The Table 1 footnote lists two grade 4 pneumonitis events and one grade 4 systemic immune activation event. Both sources give a total of three events, and the printed count in the table is 3 (1.6%). The event-type descriptions differ between the text and the footnote. This difference does not change any count checked here.

Second, the cached ClinicalTrials.gov record for NCT03289962 lists an actual enrollment of 273, while the paper reports 213 enrolled patients with a data cutoff of 14 January 2022. The registry record was last updated after the data cutoff, and it may include patients enrolled after the cutoff. No conclusion is drawn about which figure is correct, and the registry history was not examined.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers three arithmetic checks: the ELISpot cohort counts, the phase 1b grade 3 adverse event row by dose group, and the discontinuation counts. Each check reproduced the printed counts, totals and percentages from the printed integers. The verdict does not assess trial design, the choice of doses, the immunogenicity assays, or any clinical conclusion. The paper describes its analyses as descriptive and exploratory, and this audit does not change that description.

Record-level listings were not in the cache, so no check depends on individual rows. The supplementary tables (Supplementary Tables 1 through 9) and the extended data figures were not read in this run. Figure 2 and Figure 3 were not read as image data, so no value in this bundle was taken from a figure. The two differences in the Falsification section were recorded but not resolved, and the audit does not claim that either one is an error.
