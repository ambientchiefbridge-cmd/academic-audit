# Audit Report: Can conditional cash transfers improve the uptake of nutrition interventions and household food security? Evidence from Odisha's Mamata scheme.

- Work ID: `appl-pmc5724821`
- Track: `applied-econ`
- DOI: `10.1371/journal.pone.0188952`
- PMCID: `PMC5724821`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a household survey of 1,161 mothers of children under two in three Odisha districts (Jagatsinghpur, Kalahandi and Keonjhar), collected in 2014. It estimates whether receipt of money under the state's Mamata maternity cash transfer scheme is associated with uptake of nutrition interventions and with household food insecurity. The cached source is the JATS XML of the article. The article reports 627 beneficiary households and 534 non-beneficiary households, with 622 beneficiaries reporting an amount received. Table 1 gives the scheme's instalment conditions, Table 2 gives exposure and amounts by district and by child age, Table 3 gives sample characteristics by treatment status, Table 4 gives unadjusted adherence, Table 5 gives unadjusted food-insecurity measures, and Tables 6 and 7 give OLS and matching estimates. The supplementary tables were not in the cache.

## Audited Claims & Verbatim Quotes

The Methods section states the final sample: "After data cleaning, our final sample size was 1161 households". The Table 5 quotation checked is the HFIAS score row, which prints a mean of 3.89 for the non-beneficiary group, 2.93 for the beneficiary group, and 3.44 for all households. The Results section reuses this 3.44 as the comparison point for the regression effect of -0.84 on the HFIAS score in Table 6.

The Table 4 quotation for BCG reads "Child received BCG vaccine | 97.7 | 390 | 99.6 | 537 | 98.8 | 927". The Results text describes beneficiaries as more likely to receive "the recommended doses of vaccinations including BCG, Polio and DPT for their children (unadjusted p<0.01)". The printed BCG p-value in that table is 0.015, so the text claim for BCG is not supported at p<0.01. This point is reported as unsealed, because the underlying regression cannot be rerun from printed percentages and no kernel check applies.

## Deterministic Forensic Verification

Checks sealed: 10. Discrepancies: two (the HFIAS mean and one significance level). Passing: eight.

Weighted-mean conservation checks were run for the all-household column of Tables 2, 3, 4 and 5. For each, the printed subgroup means and sizes were combined and compared with the printed total, with half-unit rounding on each input. Eight passed: maternal age (25.84 against printed 25.8), child age in months (8.63; the rounding intervals overlap the printed 8.7), girl share (50.08; integer counts 247 and 334 give 581 of 1161 = 50.04, matching the printed 50.0), amount received (3208.37 against printed 3208.4 for 622 beneficiaries), antenatal checkup (96.21 against 96.2), BCG receipt (98.80 against 98.8 for 927 children), worried-about-food share (33.94 against 33.94), and insufficient-quality share (48.84 against 48.84).

The HFIAS mean failed. The subgroup means 3.89 (n 534) and 2.93 (n 627) give a weighted mean of 3.372, with an achievable range of 3.367 to 3.377 under half-unit rounding. The printed all-household mean is 3.44, with an achievable range of 3.435 to 3.445. The two ranges do not overlap. The article reports no missing HFIAS data, and every column uses the same N. The gap is about 0.07 points, so this is a discrepancy in the printed values, sealed as a finding.

The second discrepancy is between text and table. The Results say participation in the health day was associated with receipt of IFA tablets by "5 pp, p<0.05". Table 6 prints that coefficient as 0.05 with one star, and its note defines one star as p<0.1. The neighbouring values in the same sentence (3 pp with p<0.05 and 15 pp with p<0.01) match their stars.

Every other row of Tables 3, 4 and 5 that prints an all-household value was run by hand, and each agrees within rounding.

Count identities in the text and tables hold exactly: 534 + 627 = 1161; 622 amount reporters + 5 non-reporters = 627 beneficiaries; 523 use reporters + 104 non-reporters = 627. The text claim that over 90% of enrolled women received money is consistent with 627 of 679 (92.3%). The district rows in Table 2 (73.9% of 379, 46.3% of 385, 42.3% of 397) weight to 53.94%, which agrees with the printed 54.0% for all 1,161 households within rounding.

Not sealed. The unadjusted p-value for BCG (0.015) does not match the text claim of p<0.01. The text gives no BCG estimate to match, and the p-value comes from a regression clustered by village, so no kernel check can test it. The Methods say standard errors were clustered by village, while the notes to Tables 6 and 7 say by block; this is a difference in wording with no number to test. The Table 4 adherence percentages cannot be recomputed as contingency tables because cell counts are not printed. Table 6 and Table 7 coefficients, standard errors and stars depend on the microdata and were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

If the HFIAS all-household mean were 3.37 instead of 3.44, the descriptive comparison in the Results text would change by 0.07 points, and the statement that the regression effect of -0.84 represents a sizeable decline relative to the mean would be slightly larger in relative terms. The regression coefficient itself is a separate estimate from the same survey and is not implicated by this arithmetic. The discrepancy therefore does not bear on the headline estimates. If the mean were computed on a subsample with missing HFIAS responses, the printed group sizes would need to differ from 534 and 627; the article gives no such subsample, so that explanation is not supported by the text.

The BCG p-value discrepancy has a small direct effect. If the p-value were 0.015, the sentence should state p<0.05 for BCG. The Polio 1, 2 and 3 and DPT 1, 2 and 3 rows carry printed p-values of 0.000, so the text claim about those vaccines stands.

## Falsification Checks & Alternative Explanations

For the HFIAS discrepancy, the alternatives checked were rounding, subgroup missingness, and a different N. Rounding of the printed means and of the printed N cannot close a gap of 0.07 points. Missingness would change the group N or the mean; the article states the final sample as 1161 in Methods and reports the same N in every column of Tables 3 to 5, so no missing-data footnote applies. A different N for the mean row would be an undisclosed subsample, which the text does not describe. The methods quote above is the only scope statement in the cached text that bears on this check.

For the passing checks, the alternative explanation was that a match could be accidental at one decimal. Each passing check uses the printed total and both subgroup values, and each is tested against rounding intervals, so a pass at one decimal is not a coincidence of loose tolerance. The girl-share check was also tested with integer counts, which is stricter than the interval test.

The BCG claim was checked against the printed Table 4 p-value, which is the only p-value in the table for that row. The text may intend a different test or a pooled comparison; the article does not say, so the mismatch is reported without a verdict on the cause.

## Limitations & Scope of Verdict

This verdict covers the text, tables and numbers in the cached XML. The supplementary tables (S1 to S3) and figure S1 were not retrieved. The regression coefficients in Tables 6 and 7 and their stars were not recomputed; they depend on the microdata and covariates. The propensity-score and nearest-neighbour matching estimates were not recomputed. One sealed discrepancy is in a descriptive mean that the text uses as a comparison point; the other is the significance level of a covariate. Neither is a headline estimate. The verdict FINDING_CONFIRMED rests on those two sealed discrepancies. Other printed values that reproduced within rounding are listed above with the check that tested each.
