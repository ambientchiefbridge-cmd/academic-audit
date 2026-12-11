# Audit Report: A Plant-Based High-Carbohydrate, Low-Fat Diet in Overweight Individuals in a 16-Week Randomized Clinical Trial: The Role of Carbohydrates.

- Work ID: `nutr-pmc6165066`
- Track: `nutrition`
- DOI: `10.3390/nu10091302`
- PMCID: `PMC6165066`
- Journal: Nutrients (2018)

## Target Work & Canonical Source Anchors

- `pmc_pmc6165066` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6165066&retmode=xml` (SHA-256: `94d898ed9a91b112477f8b86b627a27f81577f1b4bc2b09d7ebddcdacb9a63e4`)

The target is a 16-week, single-center, open-label randomized trial comparing a plant-based, high-carbohydrate, low-fat diet with a control group that kept its usual diet. The trial enrolled overweight adults, and the paper reports baseline characteristics in Table 1 (n = 75) and dietary changes in Table 2. The source anchor is the cached JATS XML for the PMC record. Every quote in this report was extracted from that file with the desk quote tool, and the flattened tables were read from the same file.

## Audited Claims & Verbatim Quotes

The Results state the mean age of the sample, verbatim from the cached JATS XML:

> Characteristics of the Participants The flow of participants through the study is shown in Figure 1 . The mean age was 53.2 ± 12.6 years. The majority of our study participants (89%, n = 67) were women. Baseline characteristics

The same section gives the enrolment and completion counts:

> Of 75 participants who were randomized, 96% ( n = 72) completed the entire study.

Four claims were audited. Claim 1 is that the mean age is 53.2 years for the 75 randomized participants, at one decimal place. Claim 2 is that the age standard deviation is 12.6 years, using the sample SD. Both values refer to the same variable and the same n. Claims 3 and 4 are the Table 1 race and ethnicity rows, quoted verbatim from the cached JATS XML:

> Race (number, %) White 34 (45%) Black 34 (45%) Asian, Pacific Islander 4 (5%) Native American 2 (3%) N/A—did not disclose 1 (1%) Ethnicity (number, %) Non-hispanic 64 (85%) Hispanic 6 (8%) N/A—did not disclose 5 (7%) The completion counts were checked as a derived consistency and are not kernel checks.

## Deterministic Forensic Verification

Four checks were run. Two are on the age variable, a GRIM check (`grim`) and a GRIMMER check (`grimmer`). Two are `contingency` checks on the Table 1 race and ethnicity rows.

- chk-t1-race (contingency): the counts 34, 34, 4, 2 and 1 sum to 75, the stated n. The recomputed shares are 45.33, 45.33, 5.33, 2.67 and 1.33 percent (computed), which round to the printed 45, 45, 5, 3 and 1. Verdict: REPRODUCED_CLEAN.
- chk-t1-ethnicity (contingency): the counts 64, 6 and 5 sum to 75. The recomputed shares are 85.33, 8.00 and 6.67 percent (computed), which round to the printed 85, 8 and 7. Verdict: REPRODUCED_CLEAN.

The two contingency checks carry most of the evidential weight. The GRIM test has little power here: at n = 75 the feasible means are spaced 1/75 = 0.0133 apart, finer than the 0.1 printing step, so every one-decimal mean is feasible. GRIMMER at this n is similarly permissive. The age checks are kept as consistency records, not as strong evidence.

- chk-1 (GRIM, mean): n = 75, reported mean 53.2 at one decimal. A mean of 53.2 requires an integer sum S with S/75 rounding to 53.2. The feasible sums are S = 3,987 through 3,993 (computed), giving means 53.16, 53.1733, 53.1867, 53.2, 53.2133, 53.2267 and 53.24. The printed mean is feasible. Verdict: REPRODUCED_CLEAN, conditional on whole-year ages (see the next section).
- chk-2 (GRIMMER, mean and SD): n = 75, reported mean 53.2 and reported sample SD 12.6, each at one decimal. I searched for an integer dataset with values in the range 18 to 90 that reproduces both printed values. A witness exists: 4 values of 18, 30 values of 52, 36 values of 53, and 5 values of 90. This dataset has 75 values, sum 3,990 (mean 53.2 exactly), and sample SD 12.6127, which rounds to 12.6 (computed). Verdict: REPRODUCED_CLEAN, under the same whole-year assumption.

Printed values are the mean, the SD, and the n of 75. Derived values are the feasible sums, the witness dataset, and the SD of the witness. The verdict on the two checks does not depend on any figure image, and this paper has no supplementary files in the precheck.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed summary statistics through the integer-feasibility tests to the verdict. The bounds below were computed, not asserted.

- Rounding of the mean. A printed mean of 53.2 at one decimal means a true mean in [53.15, 53.25). With n = 75 this admits sums 3,987 to 3,993. A printed mean of 53.3 would require a sum of at least 3,994 (computed), which is also feasible, so the GRIM test cannot distinguish between nearby printed means at this n.
- Rounding of the SD. A printed SD of 12.6 means a true sample SD in [12.55, 12.65). The witness dataset gives 12.6127, inside that interval. The SD check was constructed for each feasible sum, and the witness values for sums 3,987 to 3,993 give SDs between 12.6104 and 12.6149 (computed), all inside the interval.
- Whole-year assumption. If age were recorded with fractional years, GRIM would not apply and the printed mean would carry no integer constraint. The paper does not state the recording unit, so the GRIM result is conditional on the assumption.
- Denominator. The printed table n of 75 is the randomized count. A mean computed over the 72 completers would use a different denominator. This alternative was not tested and is not counted.

Derived but not counted: the completion rate 72 / 75 = 96.0 percent matches the printed 96 percent, and 67 / 75 = 89.3 percent matches the printed 89 percent for women.

## Falsification Checks & Alternative Explanations

- Alternative: the age variable has fractional values, so the integer constraint does not hold. This would remove the GRIM constraint and leave the printed mean unconstrained. The Methods do not state the recording unit, so this alternative cannot be excluded from the paper alone. It is the main limit on the verdict.
- Alternative: the mean and SD were computed over the 72 completers instead of the 75 randomized. The printed table states n = 75, and the alternative denominator was not tested.
- Alternative: the printed values are consistent only by coincidence. Both checks are integer-feasibility tests, so passing them rules out only arithmetic impossibility for this n. It does not establish that the printed values are correct.
- Derived, not counted: Table 2 reports a treatment effect of +22.3 for carbohydrate percent of energy. The printed group means give (69.6 - 46.1) - (46.6 - 45.5) = 22.4. Accounting for the one-decimal rounding of each mean, the same expression ranges over [22.2, 22.6], which contains the printed 22.3. This is an arithmetic consistency check. It is not a kernel check and is not counted toward the verdict.
- Discrepancy observed and not counted: the Medications rows of Table 1 are labelled "(%)" but list counts with percentages, for example "9 (12%)" for lipid-lowering therapy at n = 75. The counts are consistent with the stated percentages (9 / 75 = 12 percent), but the label does not match the content.

## Limitations & Scope of Verdict

The verdict covers the Table 1 race and ethnicity counts and percentages, and two summary statistics for one variable, the mean age and its SD, checked against n = 75 by the GRIM and GRIMMER integer-feasibility tests, which are weak at this sample size. It does not verify the trial outcomes, including weight, body composition, insulin resistance, or the dietary-change effects in Table 2 beyond the single arithmetic consistency noted above. The trial registration (the paper reports one NCT identifier) was not fetched, so no registry comparison was made. The audit used only the cached PMC full text, and the paper has no supplementary files in the precheck. Because the two age checks share one variable, they are not independent evidence, and their result is conditional on the age variable being recorded in whole years, which the Methods do not state. The race and ethnicity checks do not depend on that assumption.
