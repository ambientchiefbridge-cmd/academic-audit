# Audit Report: Workplace Policy Awareness, Training, and Supervisory Support as Correlates of Generative Artificial Intelligence Use Among Practicing Nurses.

- Work ID: `psyc-pmc13731167`
- Track: `psych-behavior`
- DOI: `10.1002/nop2.71000`
- PMCID: `PMC13731167`
- Journal: Nursing open

## Target Work & Canonical Source Anchors

The target is a nursing survey report on work-related generative AI use among 1,136 nurses (DOI in the record; PMCID PMC13731167). The canonical source is the PMC JATS XML (source id `pmc_pmc13731167`). The XML contains three tables, all read in full, and no figures. The record cites two supplementary files, S1 and S2, which were not in the cache and were not read. The precheck found no retraction notice, no expression of concern, and no prior public scrutiny.

Table 1 prints the sample characteristics with N = 1,136. Tables 2 and 3 print unadjusted and adjusted odds ratios (OR) with 95% confidence intervals and p values. Table 2 models any work-related generative AI use in the previous 12 months with binary logistic regression. Table 3 models the habitual frequency of clinical generative AI use with proportional-odds ordinal regression.

## Audited Claims & Verbatim Quotes

Claim 1, the primary result: supervisor support is associated with higher adjusted odds of any work-related generative AI use. The Table 2 adjusted OR is printed as 1.42 with a 95% CI of 1.17 to 1.72 and p below 0.001.

Claim 2, further odds ratios. Six further rows were sealed. In Table 2, the adjusted estimates for other nursing role (1.91; CI 0.99 to 3.67; p 0.052), workplace AI policy (0.72; CI 0.49 to 1.07; p 0.103) and educator role (1.72; CI 0.61 to 4.83; p 0.303) were tested. In Table 3, the adjusted estimates for not knowing the policy status (0.65; CI 0.47 to 0.90; p 0.011) and workplace AI policy (0.97; CI 0.73 to 1.28; p 0.813), and the unadjusted estimate for age (0.91; CI 0.82 to 1.00; p 0.045), were tested. The verbatim locators are stored in `proof.json` (checks chk-1 to chk-7), extracted with `desk.py quote` from the table-wrap of each table.

This report does not reproduce longer passages of the paper. The audit reports the numbers only.

## Deterministic Forensic Verification

Rows run and sealed. I ran the log-scale midpoint and CI/p decision test on every OR entry in Tables 2 and 3. That is 88 entries: 22 predictor rows in each table, each with an unadjusted and an adjusted model. The test takes the geometric mean of the two printed CI bounds and compares it with the printed OR, allowing each printed value its half-unit rounding range (0.005). It also compares the printed p with the decision implied by the CI, using the kernel's rule. None of the 88 entries was flagged. Seven were sealed as `table_ratio_and_subgroup` checks (chk-1 to chk-7). The seven were chosen to cover the primary result, the rows whose CIs come closest to 1, and the rows with the widest CIs.

Implied Wald p values. For the seven sealed rows I also computed the Wald p implied by the printed CI, under the same rounding ranges. The printed p values lie inside the implied ranges in every case. For example, the age row in Table 3 (OR 0.91, CI 0.82 to 1.00) implies a p between 0.037 and 0.097 (derived), which contains the printed 0.045. The adjusted other-role row (OR 1.91, CI 0.99 to 3.67) implies a p between 0.051 and 0.055 (derived), which contains the printed 0.052. These implied ranges are derived by me from the printed values.

Table 1, supporting analysis, not sealed. I summed each of the nine count blocks in Table 1 and compared the printed percentages with each count divided by 1,136. All nine blocks sum to 1,136 (derived). All 43 printed percentages reproduce to one decimal (derived). This is a substantive kind of reconciliation, but I did not seal it as a check. The publication gate requires a printed-cell binding for every count in a contingency check, and the 1,136 denominator is printed only in the table caption. The result is recorded here and in the inventory.

Table 3 omnibus test. The table note refers to an omnibus Brant test for the proportional-odds assumption, but no test statistic or p value is printed. That assumption therefore could not be tested from the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism for the sealed checks is the rounding of the printed CI bounds. Each bound is known only to within half of its last printed digit, so the geometric mean of the bounds is known only to a range. The test asks whether the printed OR falls inside that range. For the adjusted supervisor-support row, the printed OR of 1.42 lies inside the achievable range (derived). For the unadjusted age row, the printed OR of 0.91 lies inside the range (derived), and the printed upper bound of 1.00 sits at the edge of significance. A small change to that bound would move the row from significant to non-significant, so the row is the most sensitive of the seven.

The p-value sensitivity works the same way. Because the CI is symmetric on the log scale, the implied z statistic is the absolute log OR divided by the log-scale standard error. For the other-role row, the printed p of 0.052 falls within the implied range of 0.051 to 0.055 (derived). Under the rounding bounds, the decision at the 0.05 threshold is not settled for that row, and the report records it as near the threshold.

No sealed check depends on the choice of denominator, because the odds ratio tests use only the printed OR and CI. The Table 1 reconciliation depends on the denominator of 1,136, which the caption prints and every count block sums to.

## Falsification Checks & Alternative Explanations

Model choice. The methods state that unadjusted and adjusted odds ratios are reported with 95% confidence intervals. The paper does not say whether the CIs are Wald intervals or profile intervals. The log-symmetric test assumes Wald intervals. If the paper used profile intervals for some rows, the midpoint test would not be expected to hold for those rows, and the sealed results would not apply to them.

Ordinal model. Table 3 uses proportional-odds regression. The proportional-odds assumption was not verifiable, because the Brant test statistic is not printed. The adjusted ORs in Table 3 therefore depend on an assumption the paper does not show in numbers.

Multiple models. The methods state that two multivariable models were estimated, and secondary covariate findings with borderline significance are discussed with caution. The sealed checks cover the primary and borderline rows only. The remaining 81 entries were tested offline with the same rule and produced no anomaly, but they are not sealed individually.

Duplicated values. On reading the three tables, I did not find a whole row duplicated across tables. This is a reading check, not a systematic scan.

Table 1 denominator. All nine count blocks sum to 1,136. The same denominator is printed in the caption, so the Table 1 reconciliation does not depend on an unstated denominator.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN. It rests on seven table-level log-midpoint and p-decision checks, all accepted by the kernel with no anomaly. The checks test arithmetic agreement among printed ORs, CIs and p values. They do not assess the survey design, the sampling, the measurement of AI use, the item wording, or the interpretation of the results. The audit covers only numbers printed in the JATS XML. The two supplementary files were not available, and the abstract text was not compared against the tables.

Counts. Tables 2 and 3: 88 OR entries run offline, 0 anomalies, 7 sealed. Table 1: nine count blocks checked, all sum to 1,136, 43 printed percentages reproduce, 0 sealed because of the publication-gate binding requirement. The Brant test is not printed and was not tested.

Where the audit cannot reach. The printed p values depend on a Wald or other test that the paper does not name in the table notes. The audit assumes the usual Wald construction, which the symmetric log-scale CI supports. The supplementary files could contain additional tables, and the abstract could state figures that were not compared here. These limits apply to the scope of the verdict and do not change the arithmetic results reported above.
