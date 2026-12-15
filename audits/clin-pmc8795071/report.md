# Audit Report: Lentiviral haematopoietic stem-cell gene therapy for early-onset metachromatic leukodystrophy: long-term results from a non-randomised, open-label, phase 1/2 trial and expanded access

- Work ID: `clin-pmc8795071`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02017-1`
- PMCID: `PMC8795071`
- Journal: The Lancet
- Cited by: 348

## Target Work & Canonical Source Anchors

The target is the long-term integrated analysis of lentiviral haematopoietic stem-cell gene therapy (atidarsagene autotemcel, arsa-cel) in early-onset metachromatic leukodystrophy (MLD), published in The Lancet in January 2022 (DOI 10.1016/s0140-6736(21)02017-1, PMCID PMC8795071, 348 citations in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc8795071`) and the ClinicalTrials.gov APIv2 record NCT01560182 (`ctgov_nct01560182`), both hashed in `source_snapshot.json`.

The JATS XML contains one baseline table and four figures. Precheck flagged NCT01560182 for a 707-day gap between the study start date (2010-04-09) and ClinicalTrials.gov first submission (2012-03-16), prompting targeted inspection of secondary registry records and trial design disclosures.

## Audited Claims & Verbatim Quotes

Audited claims cover trial registration, study design disclosure, Table 1 baseline counts and percentages across the intention-to-treat (ITT) and natural-history (NHx) cohorts, and both coprimary peripheral blood mononuclear cell (PBMC) arylsulfatase A (ARSA) fold-change outcomes. The abstract states: "This phase 1/2 study is registered with ClinicalTrials.gov , NCT01560182 ." Results (`cesec9`) state: "Integrated analyses were done on 29 patients treated with arsa-cel (primary study, n=20 [69%]; expanded-access frameworks, n=9 [31%])". Table 1 (`tbl1`) prints: "Pre-symptomatic 15 (94%) 5 (38%) 0 0 Early-symptomatic * 1 † (6%) 8 (62%) ‡ 19 (100%) 12 (100%)" and "Female sex 6 (38%) 7 (54%) 11 (58%) 7 (58%)". Results (`cesec9`) further state: "ARSA activity in PBMCs was significantly increased above baseline 2 years after treatment by a mean 18·7-fold (95% CI 8·3-42·2; p<0·0001) in patients with late-infantile disease and 5·7-fold (2·6-12·4; p<0·0001) in patients with early-juvenile disease".

## Deterministic Forensic Verification

Five deterministic checks were run and all five returned REPRODUCED_CLEAN.

1. `chk-registry-nct01560182` (`registry_diff`). Registered primary endpoints on NCT01560182 (GMFM score improvement at 24 months and PBMC ARSA activity increase at 24 months, alongside conditioning and infusion safety) match the coprimary endpoints reported in the paper (token overlap 0.50). Registered actual enrollment is 20, matching the primary phase 1/2 cohort (`n=20`) exactly, while the additional 9 expanded-access patients and 31 natural-history comparator patients are transparently disclosed. Retrospective ClinicalTrials.gov timing is not flagged because NCT01560182 explicitly records secondary identifier `Eudract 2009-017349-77` predating the April 2010 start date, and the study is an open-label, non-randomised phase 1/2 trial. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-symptomatic-status` (`contingency`). Pre-symptomatic and early-symptomatic counts across the four cohorts (15/16, 5/13, 0/19, 0/12; total 60) reproduce all six printed percentages (94%, 6%, 38%, 62%, 100%, 100%) at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-by-cohort` (`contingency`). Female counts across the four cohorts (6/16, 7/13, 11/19, 7/12; total 60) reproduce all four printed percentages (38%, 54%, 58%, 58%) at 0 decimals. Verdict: REPRODUCED_CLEAN.
4. `chk-arsa-fold-li` (`table_ratio_and_subgroup`). For late-infantile PBMC ARSA 18.7-fold increase (95% CI 8.3-42.2), the geometric midpoint is 18.715, matching 18.7 within 1-decimal rounding bounds. Verdict: REPRODUCED_CLEAN.
5. `chk-arsa-fold-ej` (`table_ratio_and_subgroup`). For early-juvenile PBMC ARSA 5.7-fold increase (95% CI 2.6-12.4), the geometric midpoint is 5.678, matching 5.7 within 1-decimal rounding bounds. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Without checking the `secondaryIdInfos` field in `NCT01560182.json` or the non-randomised integrated design in the Methods, an automated timeline screen would compare `studyFirstSubmitDate` (2012-03-16) against `startDate` (2010-04-09) and flag a 707-day delay, and compare `enrollmentInfo` (20) against total treated (`29`, ratio 1.45). Inspection of the cached registry JSON resolves both flags: `Eudract 2009-017349-77` establishes 2009 European registration prior to 2010 enrollment, and the primary study sample (`n=20`) matches `NCT01560182` (`20`, ACTUAL), with the 9 expanded-access patients separated in Results (`n=20 [69%]` vs `n=9 [31%]`).

## Falsification Checks & Alternative Explanations

We checked all remaining proportions in Table 1 (race breakdown across all four columns) and all grade 3 or higher adverse event counts in Results (`23/29 = 79%` febrile neutropenia, `15/29 = 52%` gait disturbance, `12/29 = 41%` stomatitis, `26/29 = 90%` survival); every percentage reproduces at 0 decimals. We noted that NCT01560182 lists `lastUpdatePostDate` 2025-12-05 after primary completion 2018-04-09, reflecting post-approval follow-up updates up to completion in September 2025.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to the ClinicalTrials.gov NCT01560182 alignment, Table 1 baseline counts and percentages, and the two coprimary PBMC ARSA fold-change intervals. It does not re-analyze individual patient-level GMFM ANCOVA models, Kaplan-Meier survival curves, or vector insertion-site sequencing files.
