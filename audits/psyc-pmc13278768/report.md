# Audit Report: Predictors of Sustained Viral Suppression among Children Living with HIV in Kenya: Secondary Analysis of Data from a Randomized Control Study.

- Work ID: `psyc-pmc13278768`
- Track: `psych-behavior`
- DOI: `10.1093/jpids/piag038`
- PMCID: `PMC13278768`
- Journal: Journal of the Pediatric Infectious Diseases Society

## Target Work & Canonical Source Anchors

The audited article is a secondary analysis of the Opt4Kids randomized trial in Kisumu County, Kenya, which followed 704 children aged 1 to 14 years with HIV for 12 months. The analysed cohort is 668 children. The primary outcome is sustained viral suppression (SVS), defined as every viral load below 1000 copies/mL during follow-up. The checks below use the full-text JATS XML of PMC13278768 (`pmc_pmc13278768`, SHA-256 `0978da0bbeee233ada9491820401aa6e7df6ab7580974923816f2d3051025ec9`) and the cached ClinicalTrials.gov record for NCT03820323 (`ctgov_nct03820323`). The two tables audited are Table 1 (descriptive characteristics by SVS status) and Table 2 (unadjusted and adjusted odds ratios). Supplementary Tables S1 and S2 were not retrieved, and the Figure 1 flow diagram was not retrieved as an image.

## Audited Claims & Verbatim Quotes

The audit compared three kinds of printed value: percentages in Table 1 and in the text, counts that appear in both Table 1 and Table 2 under the same label, and unadjusted odds ratios in Table 2. The printed percentage for intimate partner violence in the Total column of Table 1 is 153 (23.0) and 514 (77.0). The text gives the same count with the percentage "N = 153, 23.0%". The text also states that among children aged 1 to 5 years "Among this subgroup only 45.4% achieved SVS", while Table 2 prints 32 (44.4) for the same group. The text gives caregiver depression as "N = 243, 36.5%". Table 2 prints the number of children with SVS for the 6-10 year age group as 236 (76.9), while Table 1 prints 229 (46.1) for that group. Table 1 prints 102 (20.5) children with SVS in the unknown parental-status column, and Table 2 prints 101 (79.5). For the other HIV-positive children in the home, Table 1 prints 86 (17.3) with SVS in the Yes category, and Table 2 prints 443 (74.0) under the same label.

The Abstract and Results also give adjusted odds ratios at a cut-off of 50 copies/mL. For less than 2 years on ART the Abstract prints "AOR 0.29 (0.14, 0.64)" and the Results print "AOR 0.21 (0.09, 0.66; P = 0.001)". For caregiver depression the Abstract prints "AOR 0.61 (0.41, 0.91)" and the Results print "AOR 0.55 (0.36, 0.84; P = 0.006)".

## Deterministic Forensic Verification

Twenty-five checks are sealed. Nineteen are contingency checks, each testing a printed percentage against its printed count and denominator. Four are matched claim-consistency checks: two compare a count printed in Table 1 with the same count in Table 2, and two compare an adjusted odds ratio printed in the Abstract with the same one in the Results. Two are count checks on the paternal HIV status row. Every printed percentage in Table 1 was recomputed, which covers 93 category rows across the three columns, and sixteen cells in Table 1 fail the half-unit rounding test. They are sealed in fifteen checks, because two maternal ART cells print the same 1 (1.0) over the same 112 and share one, and the school-level Missing cell in the children-without-SVS column (32 printed as 19.0) is one of them. Two Table 2 cells for children with SVS are sealed: no caregiver education (20, printed as 77.0) and father as caregiver (45, printed as 79.0). Two text percentages (45.4% and 36.5%) are sealed.

Unadjusted odds ratios from Table 2 were recomputed by hand from the printed counts. Point estimates reproduce to two decimals for sex, age, adherence, time on ART, time to facility, caregiver age, caregiver type, caregiver viral suppression, caregiver depression, electricity, food insecurity and other HIV-positive children. Wald confidence intervals reproduce for sex, age (1-5 and 6-10 years against 11-14 years), adherence, time on ART under 2 years, time to facility under 30 minutes, caregiver depression and other HIV-positive children. The P value for the other HIV-positive children row (0.559) reproduces from the Table 2 counts. Adjusted odds ratios were not recomputed, because the multivariable model coefficients are not printed.

Rows that miss the rounding test, and the value each implies, are listed here. Table 1, total column: intimate partner violence Yes 153 (23.0, exact 22.904), No 514 (77.0, exact 76.946), Parents HIV Discordant 94 (14.0, exact 14.072), Unknown 139 (21.0, exact 20.808), Missing 34 (5.0, exact 5.090), no education 26 (4.0, exact 3.892), diagnosis-to-ART Missing 26 (4.0, exact 3.892), parental status Missing 6 (1.0, exact 0.898), other children No 66 (10.0, exact 9.880), time to facility under 30 minutes 221 (33.0, exact 33.084). Table 1, children without SVS: school level Missing 32 (19.0, exact 18.713 over 171). Text: 45.4% for 32 of 72 children (exact 44.444), and 36.5% for 243 of 668 (exact 36.377). Table 1, maternal ART status without SVS, over 112 HIV-positive mothers: not on ART 1 (1.0, exact 0.893), on ART 110 (98.0, exact 98.214), unknown 1 (1.0, exact 0.893). Table 1, paternal ART status, total column, over the printed n = 47: on ART 46 (98.0, exact 97.872), unknown 1 (2.0, exact 2.128). Table 2: no education SVS 20 of 26 (printed 77.0, exact 76.923) and father SVS 45 of 57 (printed 79.0, exact 78.947). Two rows sit close to the boundary. For 221 to print as 33.0, the denominator would have to lie between 668.7 and 670.2, and for 514 to print as 77.0 it would have to lie between 667.1 and 667.97. No printed total supplies either value.

In the total column, the printed percentages for Parents HIV status sum to 100.0 and the printed percentages for intimate partner violence sum to 100.1. For the rows that miss, the printed counts sum correctly to the printed totals (for example 26 + 265 + 99 + 278 = 668 for diagnosis-to-ART), so the discrepancy sits in the printed percentage, not in a count.

Abstract against Results. At the 50 copies/mL cut-off the odds ratio for less than 2 years on ART differs by 0.08 (0.29 against 0.21), and that for caregiver depression by 0.06 (0.61 against 0.55). The rounding tolerance is 0.01. The confidence limits differ as well. Both pairs are sealed.

Paternal HIV status. Table 1 prints 45 father caregivers with SVS and 12 without, 57 in all, and heads the paternal HIV row n = 57. The HIV counts are 6 + 39 + 1 = 46 with SVS and 3 + 8 + 0 = 11 without. Each column is off by one, in opposite directions, and both are sealed. Placing the one unknown father in the column without SVS would reconcile them.

Three count pairs between Table 1 and Table 2 disagree, under identical labels and the same analysed cohort. Two are sealed. For age 6-10 years, Table 2 prints 236 children with SVS under the 6-10 header and 229 under the 11-14 header. Table 1 prints 229 for 6-10 and 236 for 11-14, and the printed percentages in Table 2 reproduce only under that interchange. The third pair is parental status: Table 2 prints 101 children with SVS in the unknown column where Table 1 prints 102. The gap is one child, which is inside the kernel's integer tolerance for matched counts, so it is reported here and not sealed. For other HIV-positive children, Table 2 prints 443 with SVS under the Yes column, where Table 1 prints 86. Table 2's counts for that block match the Table 1 row labelled other children in the home, not the row carrying the same label.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how a single count feeds the printed percentage, the Table 2 odds ratio and the text. Each sealed check changes one value in the chain while the others stay as printed.

For the other HIV-positive children block, the two versions of the counts give different unadjusted results. Using the Table 2 counts (Yes: 443 with SVS and 156 without; No: 51 with SVS and 15 without), the odds ratio for Yes against No is 0.84 (derived), equivalent to the printed 1.20 for No against Yes, with a Wald P of 0.559 that matches the printed value. Using the Table 1 counts for the same label (Yes: 86 with SVS and 19 without; No: 408 with SVS and 151 without), the odds ratio for Yes against No is 1.68 (derived), and the uncorrected chi-square P value is 0.055 (derived). This is a recomputation from the other table's counts, not a claim about which table is correct. Both count sets leave the association non-significant at the 0.05 level, but the second is close to the threshold and the direction of the point estimate reverses, so this block does not affect the headline, with this caveat.

For the two adjusted odds ratios at 50 copies/mL, every printed interval excludes 1. The direction and significance of both associations are the same in the Abstract and the Results, and only their size differs. The main analysis at 1000 copies/mL is not involved. Because the Abstract carries one of the two versions, headline impact is recorded as unclear.

For the percentage rows, the rounding bounds are derived. A printed value of 23.0 requires an exact share between 22.95% and 23.05%, which over 668 children is a window of about 0.67 children. No whole-number count over 668 falls in that range, so the printed 23.0 cannot come from any integer count with this denominator. The same holds for 77.0 and for 14.0. For the rows where a whole-number count fits, the printed percentage implies a count one above the printed count: 67 (for 10.0 against 66), 27 (for 4.0 against 26), 7 (for 1.0 against 6) and 140 (for 21.0 against 139). In each of those rows the printed counts sum correctly to the printed total, so the percentage is the value that does not reconcile.

The sensitivity to the denominator was also checked. For intimate partner violence, dividing by 667 (the total excluding the Missing category) gives 22.94% and 77.06%, which round to 22.9 and 77.1, so the printed values fail under that denominator too. For the sealed rows, the choice between half-up and half-even rounding does not change the outcome, because no exact value lies on a tie at the printed precision.

## Falsification Checks & Alternative Explanations

The Missing category is printed inside each Table 1 variable, so the total of 668 includes it. Using the total of 668 is therefore the printed denominator for every total-column percentage. The alternative of excluding the Missing count was tested for the intimate partner violence row and fails as well. The discrepancies are not explained by a different denominator for the rows sealed here.

For the odds ratios at 50 copies/mL, a different cut-off or model was considered. Both sentences name 50 copies/mL and neither names a second model. Supplementary Table S2 was not retrieved, so the audit does not say which version is right.

Some maternal and paternal HIV cells use the row header n and not the column subgroup: 3 of 457 gives the printed 0.7, and 1 of 57 gives the printed 1.8. These cells are treated as explained by that denominator and are not sealed.

Two alternative explanations were considered for the age block in Table 2. A typesetting interchange of two columns is consistent with both the printed counts and the printed percentages, and the paper does not describe any change to the age groups. The check is sealed because the printed headers and the printed Table 1 counts disagree. The same applies to the other HIV-positive children block: the counts match a different printed row, and the paper does not state that the variable was redefined.

The text sentence "nearly 25% of those without SVS" and "10% of the cohort" were not sealed. Both are approximate descriptions of 23.4% (40 of 171) and 10.8% (72 of 668), and the paper uses them as rounded descriptions.

The marital-status cell for children with SVS in Table 2 prints "316 (75.)" with the digit missing. The value cannot be read, so no check was built. The implied value from the Table 1 count is 75.1 (316 of 421).

The adjusted odds ratios were compared between the Abstract and the Results but not recomputed. The model was not refitted because its coefficients are not printed. The sex, age, and other adjusted rows therefore have no test in this audit. The supplementary tables for the 200 and 50 copies/mL thresholds were not retrieved.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED, and it applies to the printed tables and text checked here. Most sealed percentage discrepancies are 0.2 point or less; the largest are 45.4 against 44.4 in the text and 19.0 against 18.7 in Table 1. The most substantive disagreements are the two adjusted odds ratios and the other HIV-positive children counts. For those counts the association is non-significant at 0.05 under either set, but the point estimate differs in direction and size, so that disagreement needs the authors' clarification. The adjusted model was not refitted.

The audit did not compare the ClinicalTrials.gov record with the publication, so no registry-level statement is made. The participant flow figure was not retrieved as an image, so the 668 of 704 figure is checked against the text only. The audit does not evaluate the study design, the choice of covariates, or the statistical method, and no statement here concerns the intent or quality of the analysis.

A total of 25 checks are sealed: 19 contingency checks, 4 matched claim checks and 2 count checks. Table 1 contributed 16 sealed percentage cells (two share a check), Table 2 contributed 2 and the text 2. The one-child parental-status gap is unsealed.
