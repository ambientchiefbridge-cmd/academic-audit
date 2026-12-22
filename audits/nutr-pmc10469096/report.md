# Audit Report: The rationale, design and baseline data of FLOW, a kidney outcomes trial with once-weekly semaglutide in people with type 2 diabetes and chronic kidney disease.

- Work ID: `nutr-pmc10469096`
- Track: `nutrition-epi`
- DOI: `10.1093/ndt/gfad009`
- PMCID: `PMC10469096`
- Journal: Nephrology, dialysis, transplantation

## Target Work & Canonical Source Anchors

The target is a 2023 design and baseline report for FLOW (NCT03819153), a randomised, double-blind, phase 3b trial of once-weekly semaglutide 1.0 mg versus placebo in adults with type 2 diabetes and chronic kidney disease. The paper reports 3534 enrolled and randomised participants and Table 3 baseline characteristics. The composite primary endpoint is described but no outcome results are reported, because the trial was ongoing at publication.

The canonical source is the PMC JATS XML record `pmc_pmc10469096` (`jats_xml`), SHA-256 `aa20c51526ad3f9fa8287d5b8c016608f46cb5eb285f433e087d052d66dba68c`. Four NCT identifiers are cited. Cached ClinicalTrials.gov JSON exists for each (NCT03574597, NCT03819153, NCT03914326, NCT04865770). Precheck reported three tables, five figures, one supplement reference, and one funding group (Novo Nordisk).

Prior scrutiny. Precheck flagged one published correction. The JATS related-article link (correction-forward) points to PMC10966322, a correction dated 2023-11-30. Its text changes one introduction sentence on finerenone guidance and states that supplementary Figure S1 was omitted in error. It does not touch Table 3. The correction is recorded in `proof.json` under `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

Results, first paragraph (verbatim from the JATS record): "A total of 3534 participants have been enrolled and randomised to treatment."

Abstract (verbatim): "68.2% were at very high risk for CKD progression."

Table 3 footnote (verbatim): "As the trial is ongoing, data may be subject to minor changes until database lock." This footnote is the methods quote recorded for each sealed check.

Table 3 rows sealed as checks (verbatim through the quote tool):
- Ethnicity: "Ethnicity, n (%) Hispanic or Latino Not Hispanic or Latino Not reported 556 (15.7) 2833 (80.2) 145 (4.1)".
- Region: "Region, n (%) Europe Asia North America South America Africa Other 962 (27.2) 913 (25.8) 865 (24.5) 252 (7.1) 101 (2.9) 441 (12.5)".

Table 3 race row, recomputed but not sealed: "2323 (65.7) 160 (4.5) 846 (23.9) 25 (0.7) 5 (0.1) 96 (2.7) 79 (2.2)".

## Deterministic Forensic Verification

Rows run: all 57 count-and-percentage cells of Table 3 (7 race, 3 ethnicity, 6 region and 41 others) were divided by 3534, and the race, ethnicity and region blocks were summed. Rows sealed as checks: 2 blocks, ethnicity and region. Both are `supplement_conservation` in `denominator_conservation` mode with a missing count of 0.

Method. Counts, percentages and N = 3534 are printed values. Sums and recomputed percentages are derived. No values were read from figure images.

Results. Ethnicity: 556 + 2833 + 145 = 3534. Region: 962 + 913 + 865 + 252 + 101 + 441 = 3534. All nine printed percentages in these blocks reproduce at one decimal. Race: 2323 + 160 + 846 + 25 + 5 + 96 + 79 = 3534, and its seven percentages reproduce. The race block is not sealed because the paper does not state that its categories are mutually exclusive.

Of the 57 cells, 56 reproduce at their printed precision. The exception is item 1 below.

1. Very high CKD progression risk. 2413/3534 = 68.28%, which rounds to 68.3. Table 3, the abstract and the text print 68.2. The difference is 0.08 point.
2. Diabetic retinopathy in worst eye. The first printed value, 1585 (44.9%), is the count with any retinopathy; the text states that 44.9% had retinopathy. The three severity rows below it are mild non-proliferative 943 (26.7%), moderate-severe non-proliferative 436 (12.3%) and proliferative 204 (5.8%). They sum to 1583, two fewer than 1585. The paper does not state that severity was recorded for every participant with retinopathy, so the severity rows are not a confirmed partition of the 1585 and no conservation check applies. Two participants without a recorded severity would account for the difference. So would a one-digit change of 943 to 945 or of 204 to 206, either of which keeps the printed percentage.
3. Male 2464 (69.7%). 2464/3534 = 69.72%. The female count is not printed, so there is no partition to sum.
4. Medication and cardiovascular disease rows. Subcategories can overlap. The insulin subtypes, for example, sum to 3133 against 2172 on the overall insulin row. These rows are not partitions.
5. Key learning points, "high or very high risk". Only the very high category is printed, so the combined share cannot be recomputed.
6. Mean (SD) rows. Age, blood pressure, pulse, body mass index, weight, HbA1c, diabetes duration and eGFR are printed as mean (SD). A sample of 3534 at one decimal gives no granularity constraint, so they were not tested.

Registry. The cached ClinicalTrials.gov record for NCT03819153 is the current version and lists an actual enrolment of 3533, one fewer than the 3534 in the paper. The Table 3 footnote says data may change until database lock. Archived registry versions were not retrieved, so registration history was not checked.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the chain for the sealed checks: printed N, printed counts and percentages, the count / N test, and the sum-to-N test.

A change of one in any single count would break the sum to 3534 in its block, so both checks test the printed arithmetic. A one-unit change is 0.03 point of 3534, so the percentages alone would often not reveal it.

For 68.2% to be the rounded value, the count would have to lie between 2409 and 2411. The printed count is 2413. Truncating 68.28 to one decimal gives 68.2.

## Falsification Checks & Alternative Explanations

Alternative explanation 1: a different denominator for the ethnicity or region block. Each block sums to the printed N of 3534, so no other denominator is needed.

Alternative explanation 2: "Not reported" as missing data. Ethnicity "Not reported" (145) is printed as a category with its own percentage and is included in the sum. No missing count was inferred.

Alternative explanation 3: the correction notice (PMC10966322) changes Table 3. The correction concerns one introduction sentence and an omitted supplementary figure. It does not mention Table 3.

The sealed checks test arithmetic within Table 3. They do not test randomisation, eligibility or the trial design.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the two sealed conservation checks only. It is not a verdict on the FLOW design, its eligibility rules, its statistical plan or its results. The trial was ongoing at publication.

The audit used the JATS text and tables, the cached ClinicalTrials.gov current records and the correction notice. Supplementary Table 1 and Supplementary Figure S1 were not retrieved.

Two printed differences remain in Table 3 and are stated here so a reader can weigh them: 68.2% where the count gives 68.28%, and retinopathy severity rows that sum to 1583 beside a printed total of 1585.
