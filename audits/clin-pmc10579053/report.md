# Audit Report: Elranatamab in relapsed or refractory multiple myeloma: the MagnetisMM-1 phase 1 trial.

- Work ID: `clin-pmc10579053`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02589-w`
- PMCID: `PMC10579053`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the first-in-human phase 1 MagnetisMM-1 study of elranatamab in relapsed or refractory multiple myeloma, published in Nature Medicine in 2023. Two canonical sources were used, both listed in the bundle snapshot: the PMC JATS XML record (`pmc_pmc10579053`, SHA-256 `f67dd1c82e96d76cc856614b2b31ade9f9983c81eeb06a61647bc028f595f599`) and the ClinicalTrials.gov record NCT03269136 (`ctgov_nct03269136`, SHA-256 `1174d542e70a049f1bdd537db4337ed6c28a8b3f8e75423b2516968f6d872c1a`).

The text reports 134 patients screened and 101 enrolled between November 2017 and April 2021. Of the 101, 88 received monotherapy (23 intravenous and 65 subcutaneous). Of the 65 subcutaneous recipients, 10 received sub-efficacious doses and 55 received efficacious doses at or above 215 micrograms per kilogram. The 55-patient efficacy and adverse-event population is the basis for Tables 1 and 2. The ClinicalTrials.gov record lists 101 as actual enrollment and phase 1 as the phase. The record was read from the cached copy and not re-fetched.

## Audited Claims & Verbatim Quotes

The audit tested the printed adverse-event counts in Table 2, the printed race counts in Table 1, and the printed enrollment and primary endpoints against the registry. Locators were generated with `desk.py quote`. The table locator for the adverse-event rows reads "Neutropenia 0 2 (3.6) 14 (25.5) 25 (45.5) 41 (74.5)". The registry locator is the sentence "For dose escalation (part 1), the primary endpoint was the number of DLTs." The race locator reads "White 37 (67.3) Black/African American 11 (20.0)". The methods anchor for the two contingency checks is the Table 2 footnote, "Values are n (%)." The methods anchor for the registry check is "This ongoing study is registered with ClinicalTrials.gov (NCT03269136)."

The response-rate statement "Overall, the ORR was 63.6% (35/55; 95% confidence interval (CI): 50.4-75.1)" was also checked, but it is not a kernel check and is reported in the falsification section.

## Deterministic Forensic Verification

- chk-1 (contingency, Table 2, 12 adverse events by four grades): each row's grade counts sum to the printed Total column, with totals 41, 37, 29, 28, 48, 31, 23, 22, 20, 20, 19, 19. The printed Total percentages reproduce at one decimal over n = 55 (for example 41/55 = 74.5454, printed 74.5; 48/55 = 87.2727, printed 87.3). Verdict: REPRODUCED_CLEAN.
- chk-2 (registry_diff, NCT03269136): the registered actual enrollment of 101 matches the 101 enrolled in the text. The registered primary outcomes are DLT count in part 1 and ORR and DOR in part 2, which match the endpoints described in the text. No retrospective registration is disclosed or indicated. Verdict: REPRODUCED_CLEAN.
- chk-3 (contingency, Table 1 race, four categories over n = 55): the counts sum to 55, and the printed percentages 67.3, 20.0, 7.3 and 5.5 reproduce at one decimal. Verdict: REPRODUCED_CLEAN.

Additional arithmetic from the text was checked by hand and is consistent. Among the 65 subcutaneous recipients, 11 ongoing plus 54 discontinued equals 65, and the discontinuation reasons (36 progression, 8 withdrawal, 6 adverse event, 2 death, 1 deterioration, 1 lost to follow-up) sum to 54. The ICANS subgroup of 15 gives 1 of 15 (6.7%) and 1 of 15 (6.7%). The 35 responders split into 15 stringent complete responses, 6 complete responses, 10 VGPR and 4 PR, which sums to 35. Across all 82 printed count-percentage pairs in Tables 1 and 2 with denominator 55, every pair reproduces at its printed precision.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each printed percentage, the counterfactual question is which integer count lies in the rounding band. Band edges below were computed from the printed numerator and denominator, and no figure values were read.

- Overall response 35/55 = 63.6364 (printed 63.6). The band is [63.55, 63.65), so the margin is 0.0136 points. The count 34 gives 61.8182, so a single responder changes the printed value.
- Complete response or better 21/55 = 38.1818 (printed 38.2). The band is [38.15, 38.25), so the margin is 0.0318 points.
- Neutropenia Total 41/55 = 74.5454 (printed 74.5). The band is [74.45, 74.55), so the margin to the upper edge is 0.0046 points, the tightest margin among the checked Table 2 values.
- Cytokine release syndrome Total 48/55 = 87.2727 (printed 87.3). The margin is 0.0227 points.
- Part 2A cytokine release syndrome 10/15 = 66.6667 (printed 66.7). The margin is 0.0167 points.

The printed values are the inputs. The exact ratios and band margins are derived. No value was read off a figure, and the Extended Data tables were not used because their cell contents are not present in the cached XML.

## Falsification Checks & Alternative Explanations

The verdict's falsification anchors are the Table 2 footnote for the two count checks and the registration sentence for the registry check. Three alternative explanations were examined.

First, the response-rate interval. The printed 95% CI for the 35 of 55 response rate, 50.4 to 75.1, matches a Wilson score interval (50.42 to 75.07). A Clopper-Pearson interval for the same counts is 49.56 to 76.19, which does not match. The methods name Clopper-Pearson for median intervals only, so the method for the response-rate interval is not stated. This was not counted as a defect, because the printed interval is reproduced by a named method.

Second, prior BCMA-directed therapy in Table 1. The rows read ADC 4, CAR-T 5 and both 4, with a total of 13. The total is reproduced only when the rows are mutually exclusive (4 plus 5 plus 4). If the rows were overlapping, the union would be 4 plus 5 minus 4, which is 5. The text wording supports the exclusive reading, so this was not counted.

Third, the cited response rates for the comparator therapies. Ide-cel 94 of 140 gives 67.1%, cilta-cel 94 of 113 gives 83.2%, and teclistamab 104 of 165 gives 63.0%, all of which match their printed values. The numerator 94 appears twice, which is not an error by itself. The cited external sources were not checked and are outside this audit.

## Limitations & Scope of Verdict

The verdict covers three checks on printed counts in Table 1 and Table 2 and one registry comparison for NCT03269136. Patient-level data were not available, so the survival, duration-of-response, and pharmacokinetic values were not recomputed. The Extended Data tables did not supply cell contents in the cached XML, and no figure values were used. The comparator response rates from the introduction were noted but not verified against their source papers. The verdict is REPRODUCED_CLEAN on the checks run, and the Wilson interval and prior-BCMA reading are described above as observations that were not counted.

