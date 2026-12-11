# Audit Report: Pathways between climate change and HIV health in rural Kenya: a qualitative analysis.

- Work ID: `clin-pmc13342556`
- Track: `clinical-trials`
- DOI: `10.1038/s41598-026-52085-7`
- PMCID: `PMC13342556`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13342556` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13342556&retmode=xml` (SHA-256: `741977804f7b152432fe43f4a37bd933d4a4e87b9faebdcd87870b7c0385a0f4`)
- `ctgov_nct02815579` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02815579` (SHA-256: `6fec53d8442262e6dbb0456d5b5675d5f807b399048a3e786d7996cbcff7d76a`)

The target is a qualitative sub-study of the Shamba Maisha cluster-randomized trial. The Methods section describes in-depth, semi-structured interviews with 40 people living with HIV enrolled in the trial in rural Western Kenya. The full-text JATS XML contains one table element, Table 1, which reports baseline characteristics at trial enrollment for the 40 participants. The precheck pass found two figures, no null-hypothesis test statements, no retracted references, and one supplement entry in the metadata. That supplement was not retrieved and is not used here. The registry record NCT02815579 is in the snapshot; no value from it enters any check. The JATS metadata gives received 2026-01-07, accepted 2026-05-04, and published 2026-05-08. Those dates were not tested against an external source.

## Audited Claims & Verbatim Quotes

Four printed values were audited. The first two are the sample size and the completeness of enrollment in the Methods. The last four are cells of Table 1.

- Methods: "we planned to conduct interviews with a minimum of 40 participants equally divided between men and women."
- Methods: "All participants who were approached agreed to participate, and all completed the study."
- Results: "This study cohort included 40 PLHIV (20 intervention, 20 control)".
- Table 1, age: "Age in years, mean (SD) 43 (9)".
- Table 1, household size: "Household size, mean (SD) 5.3 (2.5)".
- Table 1, marital status: "Married 14 (35)".
- Table 1, food security: "Severely food insecure 28 (70)".

Each Table 1 quotation was extracted with `desk.py quote` and is recorded as a verified source locator in `proof.json`. Table 1 is the only table in the JATS text, so the xpath for every table-based check is `.//table-wrap[@id='Tab1']`.

## Deterministic Forensic Verification

Four checks were run with the parameters stored in `proof.json`. Each returned REPRODUCED_CLEAN.

1. GRIM check on the age mean. Printed: mean 43, n = 40, whole-number precision. Derived: the rounding interval [42.5, 43.5) multiplied by 40 gives integer totals 1700 to 1739; the total 1720 lies inside it.
2. GRIM check on the household-size mean. Printed: mean 5.3, n = 40, one decimal. Derived: the rounding interval [5.25, 5.35) multiplied by 40 gives integer totals 210 to 213; the total 212 gives 5.300 exactly.
3. Contingency check on married participants. Printed: 14 (35 percent) of 40. Derived: 14 of 40 is exactly 35.0 percent, and the whole-percent rounding interval admits counts 13.8 to 14.2, so 14 is the only integer count. The second cell, 26, is derived as 40 minus 14.
4. Contingency check on severe food insecurity. Printed: 28 (70 percent) of 40. Derived: 28 of 40 is exactly 70.0 percent, and the rounding interval admits counts 27.8 to 28.2, so 28 is the only integer count. The 12 remaining participants are derived.

Values were taken as printed unless marked derived. No value was read from a figure image. Separately from the checks, the three sex counts (20 and 20) sum to 40, the three food-security counts (1, 11, 28) sum to 40, and their percentages (2.5, 27.5, 70) sum to 100.0. These sums were computed and agree with the stated total, but they were not counted as checks.

A REPRODUCED_CLEAN result means the printed values are arithmetically consistent with the stated denominator under the stated assumptions. It does not show that those characteristics are accurate.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The GRIM check is a weak test at n = 40. The grid spacing of feasible means is 1/40 = 0.025, and the one-decimal rounding interval for 5.3 is 0.1 wide, so four feasible means fall inside it (5.250, 5.275, 5.300, 5.325, computed). A printed 5.3 is therefore one of four arithmetically possible values, and the test would reject only a mean that is not on the grid. The same limitation applies to the age mean, which has 40 feasible values inside its interval.

For the two percentage checks, the printed whole-percent values pin down a single integer count at this denominator. Counts 14 and 28 are the only integers consistent with 35 and 70 percent at n = 40. A printed percentage that implied a different count, such as 15 of 40 reported as 35 percent, would fail the check. None of the four printed values would reproduce under a different count.

The verdict depends on the denominator being 40 for each row, which the methods quote supports for the full cohort.

## Falsification Checks & Alternative Explanations

Each check carried a `methods_quote` field. That field quotes the planned cohort of 40 participants and the statement that all approached participants agreed and completed the study. This supports treating 40 as the unweighted denominator for all rows. No exclusion or missing-data footnote appears in the table, so no alternative denominator was introduced.

The main alternative explanation for a feasible GRIM result is that the variable is not integer-valued. Age is reported in years, and household size is a head count, so both are treated as integers. The paper does not state either assumption explicitly, and the age-mean check depends on it.

Several discrepancies were seen but not counted:

- The Results text cites "see Table 4" for baseline sociodemographic factors. The document contains no Table 4. The only table is Table 1.
- The Results text describes the 20/20 split as "evenly divided by gender of household head." Table 1 labels the row "Gender."
- The Results text states that sociodemographic factors "were similar among both intervention and control arms." Table 1 is not split by arm, so this statement was not testable.
- The Results text gives an age range of 18 to 60 years. Table 1 reports only the mean and SD, so the range was not tested.

These discrepancies do not change any of the four checks. They were not counted as defects because the table does not provide the data needed to test them.

## Limitations & Scope of Verdict

The verdict covers four deterministic checks on the one table and the stated cohort size. It uses only the open-access JATS full text. The supplement entry was not retrieved, and the registry record was not compared with any printed value. The qualitative content, including the interview coding, the themes, the quotations, and the interpretive claims, is not recomputable and was not evaluated.

Two of the four checks depend on integer-valued assumptions stated above. Both GRIM results show arithmetic feasibility only, which is a weak test at this sample size. The percentage checks rely on the denominator of 40, which is the planned and reported cohort. The verdict does not extend to the trial's clinical outcomes, to the pre-registration status of the sub-study, or to any other table in the wider trial publication.
