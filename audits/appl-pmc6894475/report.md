# Audit Report: Does increased implementation support improve community clinics' guideline-concordant care? Results of a mixed methods, pragmatic comparative effectiveness trial.

- Work ID: `appl-pmc6894475`
- Track: `applied-econ`
- DOI: `10.1186/s13012-019-0948-5`
- PMCID: `PMC6894475`
- Journal: Implementation science : IS

## Target Work & Canonical Source Anchors

- `pmc_pmc6894475` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6894475&retmode=xml` (SHA-256: `17a524ab1fd7527890e6e1cba4374053909dcaea65637cdec9b90bab5111c11e`)
- `ctgov_nct02325531` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02325531` (SHA-256: `143bd82e9f64886a43e1038f44fa0eaea51b9aee7671125bff9603df6f5ada7b`)

The paper reports a pragmatic, cluster-randomized comparative effectiveness trial of 29 community health center clinics in three implementation-support arms (arm 1 n = 9, arm 2 n = 11, arm 3 n = 9), compared with 137 non-study clinics. Prescribing rates were estimated with generalized estimating equation Poisson difference-in-difference models over 48 months, from May 2014 to April 2018. The audit used the JATS full text and the ClinicalTrials.gov record NCT02325531 as cached at retrieval. The ClinicalTrials.gov record gives the study start only as a month (2014-09) and the first submission date as 2014-12-15. The supplement was not downloaded, and no supplement files were listed in the cached source.

## Audited Claims & Verbatim Quotes

The audited numbers are the baseline patient-characteristic counts and percentages in Table 2, the p-values printed for each characteristic block, the attendance counts in Table 4, and the rate ratios and confidence intervals in Table 3 with their matching statements in the abstract and results text. The Table 2 statin row prints 3299 (85.7) for arm 1, and the ACE/ARB row prints 2589 (67.3) for arm 1. The results text states that 86% of arm 1 patients were indicated for statins (N = 3,299) and 67% were indicated for ACE/ARBs. Table 3 prints the statin change within arm 1 as 1.09 (1.06-1.13) and the change relative to comparison clinics as 1.05 (1.01-1.08). The text reports the same value as "5% greater in arm 1 (RR 1.05; 95% CI 1.01–1.08)". Every rate ratio and interval that the audit compared agrees between text and table.

## Deterministic Forensic Verification

Rows run: 19 contingency checks on Table 2, consisting of 11 percentage checks and 8 p-value checks. Rows sealed: 19. All 19 returned REPRODUCED_CLEAN, and the kernel accepted each check.

The percentage checks cover eight characteristic blocks with complete printed counts (age, gender, race/ethnicity, preferred language, household income, insurance, LDL control and HbA1c control), the blood pressure block's printed cells, and the statin and ACE/ARB indicated-patient rows. Each printed count was entered as a table cell, and each printed percentage was compared with its count divided by its printed column total at one decimal place, using half-up rounding. The column totals 3849, 5098, 3370 and 33638 are printed in the Total patients row. For the eight complete blocks, each block's counts sum exactly to those totals. The 138 tested cells are 120 in the eight complete blocks, 10 in the blood pressure block and 8 in the two indicated-patient rows. All 138 printed percentages reproduce at one decimal. The blood pressure block's Unknown row has printed dashes for arms 1 and 3; those dashes are not percentages and were not entered, so that block's column sums were not tested against the totals.

The p-value checks cover the eight blocks with complete printed counts. Each block's printed counts were tested with the kernel's uncorrected Pearson chi-square variant over all printed categories, including Unknown. The footnote states that the p-values are "from chi-square test for general association". All eight block p-values reproduce at their printed precision. Values were derived by the kernel: age 0.00936 (printed 0.009), and the remaining seven blocks give p below 0.001, as printed.

Rows not sealed as p-value checks: the statin row (printed 0.009) and the ACE/ARB row (printed below 0.001). Their tests need not-indicated counts that the paper does not print. Those counts can be derived by subtracting the printed indicated counts from the printed totals, but a derived count cannot be bound to a printed token, so the kernel cannot run the check. Off the kernel, the derived values on that complement table are 0.00852 for statins and 0.000137 for ACE/ARB. These agree with the printed values at their printed precision, but they are not sealed results. The blood pressure block p-value (printed below 0.001) was not sealed because of its dash cells. Off the kernel, the derived value with the dashes entered as zero is also below 0.001, which is consistent with the printed value, but this is not a sealed result.

Table 4 attendance counts were checked by hand. The clinic counts for organizations in arms 1, 2 and 3 sum to 9, 11 and 9, matching the arm sizes in the text, and to 29 in total. The July 2015 in-person attendees sum to 8 in arm 2 and 10 in arm 3, which is 18 and matches the text. The trainee role lists match their in-person counts for every organization. These are count-only sums and were not sealed, because count-only sums are not substantive under the audit contract.

Table 3 rate ratios were checked for containment only. Each printed point estimate lies inside its printed 95% confidence interval. The paper prints no standard errors or test statistics, so these containment checks are not counted. The audit also computed the ratio of each arm's within-arm rate ratio to the comparison's within-arm rate ratio, which would equal the relative-change column if the models were built that way. For arm 2 statin prescribing this gives 1.11 divided by 1.04, which equals 1.067, against a printed 1.06. Propagating the half-unit rounding of both inputs gives a range of 1.057 to 1.077, which contains 1.06. The paper does not state how the relative-change column was built, so this comparison was not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the sealed percentage checks, a printed percentage would have been a mismatch if its one-decimal value differed from the exact count-over-total value rounded half-up. The largest absolute deviation between an exact percentage and its printed value is 0.0495 percentage points. It occurs in the Hispanic row of the race/ethnicity block, arm 1 (1249 / 3849 = 32.4495, printed 32.4). This is inside the half-unit rounding tolerance of 0.05, so no printed percentage in the 19 checks is a mismatch. The printed values and the derived values are kept separate: the counts, totals, percentages and p-values are printed, while the exact percentages and chi-square statistics are derived.

For the block p-value checks, a printed p would have been a mismatch if the derived value differed from the printed value outside the printed precision. The derived age-block p-value of 0.00936 differs from the printed 0.009 by 0.00036, inside half a unit of the third decimal (0.0005). No other block p-value tested is near a boundary. The sensitivity of these results to the omission of Unknown categories was not tested and is left unrun.

## Falsification Checks & Alternative Explanations

Near-threshold rows: the age-block p-value (derived 0.00936, printed 0.009) sits near the rounding boundary at three decimals and rounds to the printed value. The Race arm 1 Hispanic cell (32.4495, printed 32.4) is the nearest percentage to the half-unit boundary. The statin row p-value, derived off the kernel at 0.00852 against the printed 0.009, is near the same boundary but is not sealed.

Rows not sealed: the statin and ACE/ARB row p-values, and the blood pressure block p-value, are not sealed for the reasons given above. Table 3 standard errors, test statistics and p-values are not printed, so the rate ratios can be tested only for containment. The relative-change ratio check described above is within rounding and is not sealed because the construction is not stated. The Table 3 text statement that results in italics are significant cannot be verified from the cached text, because italic formatting is not preserved in the source file.

Text observation not sealed: the results text states that staff from all 12 organizations attended "the first training webinar in April 2015". Table 1 lists the first webinar as June 2015, and Table 5 lists the first webinar as September 26, 2015. The dates conflict across text and tables. They are dates rather than counts, and no kernel check tests them, so they are reported here and not sealed.

Alternative explanations: the block p-values are reproduced under the chi-square test named in the footnote, in the uncorrected form. The paper does not state whether a continuity correction or an exact test was applied. The kernel applies the uncorrected variant to these tables, which are larger than two by two. Registry timing: the ClinicalTrials.gov record gives a study start of 2014-09 and a first submission of 2014-12-15. Counting from 1 September 2014, the first submission was 105 days after the start. This is recorded as an observation, not as a kernel check. It does not show whether another registration existed or why the record was submitted when it was.

## Limitations & Scope of Verdict

The verdict covers the nine Table 2 characteristic blocks, the eight block p-values that could be bound to printed counts, and the two indicated-patient percentage rows. It does not cover the statin and ACE/ARB row p-values or the blood pressure block p-value, which are not sealed. It does not cover Table 3 beyond containment, because no standard errors or test statistics are printed. It does not cover the difference-in-difference model specification, the covariate set or the clustering. The supplement was not downloaded, and no supplement files were listed in the cached source. The qualitative findings and interview material are outside the scope of the quantitative verdict. The verdict is REPRODUCED_CLEAN for the 19 sealed contingency checks, with no mismatch found in those rows.
