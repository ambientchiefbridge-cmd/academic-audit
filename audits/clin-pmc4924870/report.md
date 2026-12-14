# Audit Report: Long-Term Use of Everolimus in Patients with Tuberous Sclerosis Complex: Final Results from the EXIST-1 Study.

- Work ID: `clin-pmc4924870`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0158476`
- PMCID: `PMC4924870`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target work is the EXIST-1 final long-term report on everolimus in patients with tuberous sclerosis complex, published in PLoS One (DOI `10.1371/journal.pone.0158476`, PMCID `PMC4924870`). The two canonical sources are the PMC JATS full text and the ClinicalTrials.gov record for NCT00789828, both listed above with their SHA-256 anchors.

- `pmc_pmc4924870` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4924870&retmode=xml` (SHA-256: `60b46eec1ab600012bcb6d65ab7e088fbe555fe3cde7747696a2cbf6e42311f6`)
- `ctgov_nct00789828` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT00789828` (SHA-256: `34f1cc9e50671f0fd50525c563dd30cf57a22e3ebce1064f29efdd82f0bf3880`)

The analysis set is the 111 patients who received at least one dose of everolimus. The printed Table 1 reports baseline characteristics against this denominator of 111. The printed Table 2 reports adverse events by year of emergence, with column denominators of 111, 106, 98, 88 and 57. The figure images were not used for any value in this audit. Every count and percentage below is read from the printed tables or the printed text; any sum or recomputed percentage is labelled as derived.

## Audited Claims & Verbatim Quotes

The Results text states the analysis population as "Overall, 111 patients (33 originally assigned to receive placebo) received ≥1 dose of everolimus and were included". The text also states that "The majority of patients (83.8%) were aged <18 years ( Table 1 )." This 83.8 percent is a printed value. The same age category counts in Table 1 are the printed row "Age category, n (%) <3 years 18 (16.2) 3 to <10 years 41 (36.9) 10 to <18 years 34 (30.6) ≥18 years 18 (16.2)".

The race row in Table 1 reads "Race, n (%) White 104 (93.7) Black 4 (3.6) Pacific Islander 1 (0.9) Other 2 (1.8)". The target SEGA lesion row reads "No. of target SEGA lesions, n (%) 0 2 (1.8) 1 60 (54.1) 2 46 (41.4) 3 2 (1.8) ≥4 1 (0.9)". The adverse-event table begins "AEs, n (%) ≤12 months (N = 111) 13-24 months (n = 106) 25-36 months (n = 98) 37-48 months (n = 88) >48 months (n = 57) Any AE 108 (97.3) 93 (87.7) 84 (85.7) 66 (75.0) 28 (49.1)". All quotations were produced by the desk quote tool from the cached JATS full text.

## Deterministic Forensic Verification

Four contingency checks were run, each with the printed counts as the table and the printed one-decimal percentages as the reported values.

- chk-1 (Table 1, age category): the four printed counts 18, 41, 34 and 18 sum to 111, which equals the printed denominator. All four printed percentages reproduce.
- chk-2 (Table 1, race): the printed counts 104, 4, 1 and 2 sum to 111. All four printed percentages reproduce.
- chk-3 (Table 1, target SEGA lesion number): the printed counts 2, 60, 46, 2 and 1 sum to 111. All five printed percentages reproduce.
- chk-4 (Table 2, adverse events by year of emergence): the twelve preferred-term rows were entered as the count matrix, and all 65 printed cell percentages were recomputed against the column denominators of 111, 106, 98, 88 and 57. The "Any AE" row, which is a total rather than a preferred term, was checked as 5 additional percentages in the same check. All 65 cells reproduce to one decimal.

Across the 78 percentages checked in the four checks, the largest absolute gap between the exact quotient and the printed value is 0.049 percentage points. For a value printed to one decimal, the rounding bound is 0.05, so each reproduced value lies inside that bound. The Table 2 cells reach a largest gap of 0.049 points. No cell sits outside the bound.

The derived checks on the text also reproduce. The printed 83.8 percent under 18 years equals 93 divided by 111, which is 83.8 when rounded. The text states that "All but one patient (99.1%)" had an adverse event, and 110 divided by 111 rounds to 99.1. The count of 110 is derived from the printed statement and is not printed in the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Sensitivity was assessed against the kernel tolerance. A row would be flagged only when the derived and printed values differ by more than twice the half-unit of the printed precision. For one-decimal values, that threshold is 0.10 points. Under that threshold, no row in the four checks is flagged. The largest gap of 0.049 points is below the 0.10 threshold, so no sensitivity flag is raised.

For the Table 1 counts, the printed one-decimal percentages reproduce against the single denominator of 111 that the printed counts sum to. No alternative denominator was needed for any check. No counterfactual value is reported, because no check failed.

## Falsification Checks & Alternative Explanations

The Table 1 counts reconcile exactly to 111 in each sub-table, so the reproduction does not rely on a missing-data exclusion. The Table 1 footnote states that one median is "Calculated in patients with ≥1 target renal angiomyolipoma lesion (≥1.0 cm in longest diameter) and a readable scan", with n = 38. That footnote concerns a median volume, not a count, and it does not affect the four checks. The 41 patients with a target renal angiomyolipoma are shown as a count in the printed table and in the text, and the three printed lesion-count rows sum to 41.

The table shows that 2 patients had zero target SEGA lesions, while the text states that "all patients (100%) had evidence of SEGA". This is not treated as a contradiction. Target lesions are a subset of SEGA, so a patient can have SEGA with no target lesion.

A repeated-row or copy-paste pattern was checked in Table 2. No two rows of Table 2 carry identical value tuples across all five columns, and no whole row is duplicated, so no cloned-row lead was raised.

## Limitations & Scope of Verdict

The verdict covers only the printed Table 1 and Table 2 values and the two text percentages named above. Individual-level records were not available, so no value was re-derived from source records below the published tables. The SEGA response rate of 57.7 percent with its 95 percent confidence interval of 47.9 to 67.0 was not recomputed in this pass. The registry record NCT00789828 and the three supplement files were not tested. The mechanism diagram summarises the check structure only and is not a figure reading.

The verdict is REPRODUCED_CLEAN, based on four substantive contingency checks that each reproduce. No discrepancy was counted as a finding. The verdict is limited to the arithmetic consistency of the printed tables and does not assess the design, the analysis choices, or the clinical interpretation of the study.
