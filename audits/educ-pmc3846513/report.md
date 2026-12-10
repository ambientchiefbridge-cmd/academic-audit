# Audit Report: The Classroom Observation Protocol for Undergraduate STEM (COPUS): a new instrument to characterize university STEM classroom practices

- Work ID: `educ-pmc3846513`
- Track: `education-policy`
- DOI: `10.1187/cbe.13-08-0154`
- PMCID: `PMC3846513`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

- `pmc_pmc3846513` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3846513&retmode=xml` (SHA-256: `f38f016839a6c0242f6cafacbcd8b64f38779848b250c277448221d039c796da`)
- `oa_10_1187_05_06_0082` (`openalex_canonical_json`): `10.1187/05-06-0082` (SHA-256: `476ea25e9e54f6147897899d62140acbcbd85ab7251751710db93ca8c9a3acad`)
- `oa_10_1187_cbe_12_03_0024` (`openalex_canonical_json`): `10.1187/cbe.12-03-0024` (SHA-256: `4cf3b364a4efc46f7d8466bf0ed3cc75d0ec47e6fc2b6b492267ac7b16d98024`)
- `oa_10_1152_advan_00053_2006` (`openalex_canonical_json`): `10.1152/advan.00053.2006` (SHA-256: `cb5e575d103a0dde0b889f08d2391d7f2e050297e41f2d6857f21476ad61c9d7`)
- `oa_10_1126_science_1165919` (`openalex_canonical_json`): `10.1126/science.1165919` (SHA-256: `38b61439fe1722adec9ea2d231c378ad223296906e55ccb40934cba11c6a9f76`)
- `oa_10_1187_cbe_10_08_0101` (`openalex_canonical_json`): `10.1187/cbe.10-08-0101` (SHA-256: `3bbb3227613101448e60e0b322fbe86fc3e9466ab2cf8157e8cacedeebf6267a`)

Smith et al. (2013) introduced the Classroom Observation Protocol for Undergraduate STEM (COPUS), a 25-code structured instrument (13 student codes and 12 instructor codes) scored in 2-minute intervals. Following iterative development with 16 science education specialists at the University of British Columbia (UBC) and 16 K-12 teachers observing 16 courses at the University of Maine (UMaine), the final protocol was evaluated across 31 STEM courses observed by pairs of raters: 8 UBC courses (4 departments) observed by 7 STEM faculty members after 1.5 hours of training, and 23 UMaine courses (7 departments) observed by 16 K-12 teachers after 2 hours of training. The paper was received on 10 August 2013, accepted on 9 September 2013 (30-day editorial turnaround, handled by Erin L. Dolan), and published in 2013 without external trial registrations, parametric hypothesis tests, or linked code repositories.

## Audited Claims & Verbatim Quotes

Table 1 reports the final-version classroom sample counts and percentages (`xpath: .//table-wrap[@id='T1']`):
> "Table 1. Information on the courses observed using the final version of the COPUS Institution Number of classes observed Number of different STEM departments Percentage of courses at the introductory level a Percentage of classes with >100 students UBC 8 4 b 100 63 UMaine 23 7 c 96 35"

In the Analyzing COPUS Data section (`xpath: .//body`), the authors report clicker prevalence across the same 8 UBC and 23 UMaine courses:
> "Thirty-eight percent of UBC and 43% of the UMaine classes that were observed used clickers."

In Validity and Reliability (`xpath: .//body`), the authors summarize Table 3 (`xpath: .//table-wrap[@id='T3']`) and present two worked interrater-agreement examples:
> "Eighty-nine percent of the similarity scores are greater than 0.90, and the lowest is 0.80."
> "The student code “Ind: Individual thinking” was marked 12 times by observers 1 and 2, not marked eight times by both observers, and marked by observer 2 one time when observer 1 did not. Therefore, the calculation is: 20/(20 + 21 - 20) = 0.95."
> "For example, at UBC, when looking at all 25 codes in the COPUS, one observer pair had the following results: 1) both observers put a check in 83 of the same boxes, 2) neither observer put a check in 524 of the boxes, 3) observer 1 marked six boxes when observer 2 did not, and 4) observer 2 marked 12 boxes that observer 1 did not."

Table 4 (`xpath: .//table-wrap[@id='T4']`) reports mean Cohen's kappa scores (+/- SE) ranging from 0.79 to 0.87 across UBC and UMaine observer pairs. Five references (`B11`, `B13`, `B15`, `B19`, `B20`) carry explicit DOIs in the bibliography.

## Deterministic Forensic Verification

Sixteen deterministic kernel checks were executed against `pmc_pmc3846513` and the ten OpenAlex canonical/retraction snapshots, all returning `REPRODUCED_CLEAN`:

1. `chk-1` (`contingency`, Table 1 introductory-course share): `[[8, 0], [22, 1]]`, `N = 31`. Recomputed shares are 8/8 = 100.0% (UBC) and 22/23 = 95.65% (UMaine, reported 96%).
2. `chk-2` (`contingency`, Table 1 >100-student share): `[[5, 3], [8, 15]]`, `N = 31`. Recomputed shares are 5/8 = 62.50% (UBC, reported 63%) and 8/23 = 34.78% (UMaine, reported 35%).
3. `chk-3` (`contingency`, text clicker-usage share): `[[3, 5], [10, 13]]`, `N = 31`. Recomputed shares are 3/8 = 37.50% (UBC, reported 38%) and 10/23 = 43.48% (UMaine, reported 43%).
4. `chk-4` (`contingency`, Table 3 threshold summary): Across 44 numeric Jaccard cells (6 cells marked "Not used": 4 at UBC, 2 at UMaine), `[[20, 1], [19, 4]]` gives 39/44 = 88.64% exceeding 0.90 (reported 89%), and the five remaining values are 0.86 (UBC `PQ`), 0.84 (UMaine student `AnQ`), 0.85 (UMaine `FUp`), 0.80 (UMaine `PQ`), and 0.89 (UMaine instructor `AnQ`), matching the reported minimum of 0.80.
5. `chk-5` (`contingency`, Figure 2B worked Jaccard calculation): `[[12, 0], [1, 8]]` sums to 21 two-minute segments (42-minute class), with 20 agreed segments yielding `20/(20 + 21 - 20) = 20/21 = 0.9524` (reported 0.95).
6. `chk-6` (`contingency`, UBC worked Cohen's kappa 2x2 table): `[[83, 6], [12, 524]]` sums to 625 boxes (25 COPUS codes across 25 two-minute intervals = 50 minutes), yielding observed agreement `P_o = 607/625 = 0.9712`, chance agreement `P_e = 0.7489`, and Cohen's kappa = `0.8853`.
7. `chk-7` to `chk-11` (`citation_forensics`) and `chk-12` to `chk-16` (`structural_isomorphism`, `retracted_citation_dependency`): All five explicit DOIs (`10.1187/05-06-0082`, `10.1187/cbe.12-03-0024`, `10.1152/advan.00053.2006`, `10.1126/science.1165919`, `10.1187/cbe.10-08-0101`) resolve in OpenAlex to matching author surnames and article titles with `is_retracted = false`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All integer-denominator percentages in Table 1 and the main text reproduce within exact half-up integer rounding bounds (`+/- 0.5` percentage points). Counterfactually, for UBC (`n = 8`), each single class shifts the percentage by `12.5` percentage points (`5/8 = 62.5%` rounds half-up to 63%, whereas 4/8 = 50% and 6/8 = 75%; `3/8 = 37.5%` rounds to 38%, whereas 2/8 = 25% and 4/8 = 50%). For UMaine (`n = 23`), each class shifts the percentage by `4.35` percentage points (`22/23 = 95.65%` uniquely maps to 96%; `8/23 = 34.78%` uniquely maps to 35%; `10/23 = 43.48%` uniquely maps to 43%). Likewise, in Table 3, `39/44 = 88.64%` uniquely rounds to 89% (whereas 38/44 = 86.36% and 40/44 = 90.91%), confirming that the authors excluded the six "Not used" cells from the denominator (`44`, not `50`, since `39/50 = 78%`).

## Falsification Checks & Alternative Explanations

No discrepancy was triggered across any deterministic check, and alternative interpretations of the audited quantities were tested:
- Rounding convention: For UBC (`5/8 = 62.5%` and `3/8 = 37.5%`), round-half-up (63%, 38%) rather than round-half-to-even (62%, 38%) explains the reported 63% without arithmetic error.
- Jaccard denominator exclusion: We verified that the 89% figure (`39/44`) reflects valid exclusion of the 6 "Not used" code-institution pairs (`OG`, `Prd`, `SP`, `TQ` at UBC; `SP`, `TQ` at UMaine) rather than selective omission.
- Metric applicability for Table 4: Table 4 reports means and SEs of continuous pair-level Cohen's kappa scores (`n = 8` and `n = 23`), not integer-valued counts or Likert sums; therefore, discrete GRIM and GRIMMER granularity bounds do not apply, and implied SDs (`SE * sqrt(n)`: `0.085-0.113` at UBC and `0.144-0.192` at UMaine) remain well within feasible `[0, 1]` bounds.
- Citation integrity: All five DOI-bearing references matched canonical OpenAlex records with zero retractions.

## Limitations & Scope of Verdict

This audit verified all tabular counts, integer-denominator percentages, worked agreement examples, and explicit-DOI bibliographic entries available in the canonical PMC JATS XML and OpenAlex metadata. Underlying raw 2-minute classroom observation spreadsheets (used to compute the 44 pair-averaged Jaccard scores in Table 3, the 31 pair-level kappa values in Table 4, and the code-prevalence pie/bar charts in Figures 4-6) and the Supplemental Material training documents were not bundled in the canonical XML archive and were not re-executed. Eighteen bibliographic entries without explicit DOIs (books, web manuals, and print-only reports) were outside OpenAlex DOI-matching scope. Within these documented boundaries, all audited quantitative summaries and cited DOI records reproduced cleanly.
