# Audit Report: Acute kidney injury, persistent kidney disease, and post-discharge morbidity and mortality in severe malaria in children: A prospective cohort study.

- Work ID: `clin-pmc8850340`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2022.101292`
- PMCID: `PMC8850340`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors


- `pmc_pmc8850340` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8850340&retmode=xml` (SHA-256: `979ea4656f9e4f40cd3b154428d3cb0ba68123df1dd39b7e492a23c2b4acd34d`)
- `ctgov_nct04251351` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04251351` (SHA-256: `080be695b145c019941759f273d0d0cb25be18f1d435a660c70d1c3416c98426`)

The target is a two-site prospective cohort in Uganda (Mulago National Referral Hospital in Kampala and Jinja Regional Referral Hospital). Enrollment ran from 28 March 2014 to 18 April 2017. The printed analysis population is 598 children with severe malaria and 118 community children, followed for one year. The primary exposure is acute kidney injury (AKI) defined by KDIGO creatinine criteria over the first 24 hours of hospitalization, and the primary outcome is acute kidney disease (AKD) at one-month follow-up. The audit reads the main-text tables from the cached JATS XML. Supplementary tables S1 to S6 were not examined, and no figure image was read.

The printed AKI prevalence is 45.3 percent. Table 1 prints 327 children without AKI and 271 with AKI, which sums to the 598 severe-malaria children. The audit treats 327 and 271 as the complete column totals for Table 1, and checks each row against them. Values in this paragraph are printed in the paper unless marked otherwise.

## Audited Claims & Verbatim Quotes

Four Table 1 rows were selected because each has counts whose percentages reproduce exactly from the column totals of 271 (AKI) and 327 (no AKI). The rows are female sex, Jinja site, respiratory distress and prostration. The printed row for female sex reads "Female, n (%) 143 (43·7) 118 (43·5) 0·99 (0·72, 1·37) 0·9631". The Jinja row reads "Jinja site, n (%) 114 (34·9) 154 (56·8) 2·46 (1·77, 3·42) <0·0001". The respiratory distress row reads "Respiratory distress, n (%) 56 (17·1) 119 (43·9) 3·79 (2·60, 5·51) <0·0001". The prostration row reads "Prostration, n (%) 207 (63·3) 222 (81·9) 2·63 (1·79, 3·85) <0·0001". Each quoted row is taken from the Table 1 element of the JATS source, and each row's source locator is stored in the proof file.

The Statistical analysis section states the test used for the unadjusted frequency comparisons. The verbatim text is "differences in frequencies were assessed using Pearson's Chi-squared test or Fisher's exact test." This sentence is the methods quote for every check in this bundle. The same section states that bivariate logistic regression was used to assess risk factors for AKI. That statement is relevant to the p-values in the odds-ratio column, discussed below.

## Deterministic Forensic Verification

Four contingency checks were run on 2x2 tables built from the printed AKI and no-AKI counts. Each table has AKI as the first row and no AKI as the second row. The first column is the feature present and the second column is the feature absent.

Check chk-1 (female sex) used the table 118, 153 and 143, 184. Its row totals are 271 and 327. The printed percentages 43.5 and 43.7 were reproduced at one decimal (118/271 is 43.54 and 143/327 is 43.73). The Pearson chi-square p-value without continuity correction is 0.9631 (derived). The printed p is 0.9631, so the two agree at four decimals. The crude odds ratio is 0.992 (derived) with a Woolf 95 percent interval of 0.72 to 1.37 (derived). The printed odds ratio and interval are 0.99 (0.72, 1.37).

Check chk-2 (Jinja site) used the table 154, 117 and 114, 213. The printed percentages 56.8 and 34.9 were reproduced (154/271 is 56.83 and 114/327 is 34.86). The derived Pearson chi-square p-value is 7.6 x 10^-8, which satisfies the printed bound of less than 0.0001. The derived crude odds ratio is 2.459 (1.77 to 3.42), which rounds to the printed 2.46 (1.77, 3.42).

Check chk-3 (respiratory distress) used the table 119, 152 and 56, 271. The printed percentages 43.9 and 17.1 were reproduced (119/271 is 43.91 and 56/327 is 17.13). The derived chi-square p-value is 7.7 x 10^-13, which satisfies the printed bound. The derived crude odds ratio is 3.789 (2.60 to 5.51), which rounds to the printed 3.79 (2.60, 5.51).

Check chk-4 (prostration) used the table 222, 49 and 207, 120. The printed percentages 81.9 and 63.3 were reproduced (222/271 is 81.92 and 207/327 is 63.30). The derived chi-square p-value is 4.8 x 10^-7, which satisfies the printed bound. The derived crude odds ratio is 2.626 (1.79 to 3.85), which rounds to the printed 2.63 (1.79, 3.85).

All four checks use the printed counts only. No adjusted odds ratio was recomputed, because the adjustment model and its covariate data are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes how the printed counts feed each check. The counterfactual question for each row is whether any plausible denominator change would move the printed value outside its rounding bound. For the four checked rows, the printed denominators are the column totals, so no alternative denominator is needed to reproduce the printed values.

Rounding bounds were computed for each printed value. A percentage printed to one decimal implies a true value within plus or minus 0.05 points. The derived percentages sit inside those bounds for all eight percentages in the four checks. An odds ratio printed to two decimals implies a true value within plus or minus 0.005. The derived odds ratios of 0.992, 2.459, 3.789 and 2.626 each fall inside the corresponding bound. Printed interval endpoints were compared the same way, and each endpoint matched at two decimals.

The printed p-values for the four checked rows are given as 0.9631 for female sex and as bounds of less than 0.0001 for the other three rows. The female-sex p-value is reproduced exactly under the uncorrected chi-square test. The bound-type p-values are consistent with the derived chi-square values, which are far below 0.0001. A value that would have reproduced a different printed p is not identified, because none of the four printed p-values disagrees with its derived value.

Values in this section are of three kinds. Counts, percentages, odds ratios and interval endpoints printed in Table 1 are printed. Chi-square p-values, crude odds ratios, Woolf intervals and rounding bounds are derived by the audit. No value in this bundle was read off a figure image.

## Falsification Checks & Alternative Explanations

The following discrepancies were observed and are recorded here as discrepancies the audit did not count. They are excluded from the checks list for the reasons stated.

Several Table 1 rows print percentages that imply denominators smaller than the column totals. The anti-malarial row prints 198 (62.1 percent) and 166 (61.7 percent). Those percentages imply denominators of 319 and 269, while 198/327 is 60.6 percent. The printed odds ratio of 0.98 is reproduced with the implied denominators (0.985 derived). The shock row prints 31 (11.7 percent) and 18 (5.6 percent), which imply denominators of 265 and 321. Under 271 and 327 the AKI percentage is 11.4 percent, a miss of 0.26 points, and the printed odds ratio of 2.24 with interval 1.23 to 4.11 is not reproduced (derived 2.22, 1.21 to 4.06). Under the implied denominators the odds ratio is 2.23 (derived). Both mismatches disappear under the implied denominators, so neither was counted. The antibiotic row prints 103 (38.3 percent) and 100 (31.4 percent), which imply denominators of 269 and 318. The printed odds ratio of 1.36 differs from the full-denominator value of 1.39 (derived), and the printed p of 0.0781 differs from the derived Wald value of 0.0566. These differences also disappear under the implied denominators, so they were not counted. The paper does not disclose missing data for these variables.

Several other printed percentages miss their rounding bounds by less than 0.2 points. These include blackwater fever (31.5 printed, 31.4 derived), jaundice (29.3 printed, 29.2 derived), and the Table 2 rows for greater than 20 mg/dL blood urea nitrogen (5.9 printed, 5.8 derived) and greater than 80 mg/dL (4.3 printed, 4.4 derived). The Coma row prints an interval of 1.20 to 3.27 where the derived interval is 1.21 to 3.28. These are not counted.

The Table 1 p-values for odds ratios match a Wald test on the crude logistic model, not the chi-square test. The herbal medication row prints p = 0.0038, which matches the derived Wald value (0.0038) and not the chi-square value (0.0021). The methods section states that bivariate logistic regression was used for these risk factors, so this is an alternative explanation and not a mismatch. It was not counted.

Table 2 hyperkalemia percentages imply denominators of about 256 for the AKI total (31 printed as 12.1 percent). This is consistent with undisclosed missing potassium values and was not counted.

Several text statements could not be reproduced because their denominators are not printed. The text states that 84.0 percent, 7.4 percent and 8.6 percent of severe AKI had unresolved, partial and complete recovery at 24 hours. No integer denominator of 128 or fewer reproduces all three printed percentages, so the denominator is not determinable from the paper. The text also states that 11.3 percent of AKI was classified as severe. Stage 2 and stage 3 together are 128 of 271 AKI children (47.2 percent derived), and stage 3 alone is 11.4 percent of 598 (derived). The intended denominator is unclear, so this statement was not counted. The statement that 37 of 43 admission deaths had AKI gives 86.0 percent (derived) against a printed 86.1 percent, a miss of under 0.01 points, and was not counted.

The mortality by stage percentages (1.8, 7.7, 13.3 and 26.5 percent) are consistent with the implied counts of 6 of 327, 11 of 143, 8 of 60 and 18 of 68 (derived). Those counts sum to 43, matching the printed number of admission deaths. These are consistent, not findings.

## Limitations & Scope of Verdict

The verdict covers four unadjusted Table 1 rows and nothing else. The verdict is REPRODUCED_CLEAN because four substantive contingency checks were verified. The verdict does not assess the adjusted odds ratios, the logistic models, the AKD outcome, the one-year mortality estimates, the Table 2 medians, or the Figure 2 and Figure 3 plots. Supplementary tables S1 to S6 were not examined, and they may hold the denominators that the discrepancies above depend on. No figure image was read.

The audit cannot determine whether the discrepancies in the falsification section reflect missing data, a different analysis sample, or a reporting convention. They were recorded and not counted, in line with the rules for discrepancies. The findings in this bundle describe only the printed numbers and their deterministic recomputation. They make no claim about the clinical meaning of the associations or about the quality of the study.
