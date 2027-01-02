# Audit Report: Factors Influencing Retention of Transgender and Gender Nonconforming Students in Undergraduate STEM Majors

- Work ID: `educ-pmc9250371`
- Track: `education-policy`
- DOI: `10.1187/cbe.21-05-0136`
- PMCID: `PMC9250371`
- Journal: CBE life sciences education

## Target Work & Canonical Source Anchors

The source is the PMC JATS XML for PMC9250371 (SHA-256 `68bdf7a0a75b126e35502e21d83fcb5b75c409bbc4e870450cb3de09db6f6f39`). The study pools administrations of the College Senior Survey from 2015 to 2019, matched to each student's Freshman Survey response. After restricting to students who planned a STEM major at entry, the analytic sample is 20,910 students at 150 institutions, of whom 117 are transgender or gender nonconforming (66 and 51 respectively). The outcome is whether the student was still in a STEM major at the end of the fourth year.

Two models are reported. Table 1 is a hierarchical generalized linear model for the full sample, with multiple imputation (ten data sets) for the multivariate analysis. Table 2 is a single-level logistic regression for the TGNC subsample, with standard errors clustered on 47 institutions. The supplement (Tables S1 to S3) was not retrieved. The figures (Figures 2 to 4) are descriptive and were not used for numeric checks.

## Audited Claims & Verbatim Quotes

Table 1, constant row, as printed: "Constant -0.1666 0.204 -8.17". Table 2, constant row, as printed: "Constant -3.260 2.458 -1.33 0.815". The audit tested each row of both tables on its coefficient, SE, t-value and p-value.

The Results paragraph on Table 1 gives full-sample delta-p values in percentage points. It states that "seeking personal counseling (-3.1%)" predicts a lower likelihood of continuing in STEM. Table 1 prints "Sought personal counseling ... -2.5%" for the same row. This is the only delta-p value in the text that differs from the tables. The other 13 delta-p values in the text (the full-sample values and the two Table 2 values) agree with the tables exactly.

The Figure 2 note gives counts of TGNC 117, cisgender 20,205, LGBQ+ 1,763, non-LGBQ+ 18,279, URM 3,247 and non-URM 17,072. The text gives a total of 20,910 students. The abstract states that "the only significant predictor of STEM attrition for TGNC students" was counseling. Table 2 prints two significant TGNC predictors, first-generation status (p = 0.008) and counseling (p = 0.025). The first predicts retention and the second predicts attrition, so the abstract's wording can be read as covering only the second.

## Deterministic Forensic Verification

The regression kernel was run on all 27 coefficient rows (14 in Table 1 and 13 in Table 2). Each row was tested for the match between coefficient divided by SE and the printed t-value, using rounding bounds on the printed decimals. Where a p-value was printed with a number, it was also tested against the t-value. The p-values printed as "<0.001" were tested on coefficient, SE and t only, because the kernel has no inequality operator. Twenty-five rows reproduced. Two did not.

The Table 1 constant fails the coefficient-SE-t match. Coefficient -0.1666 divided by SE 0.204 gives t between -0.8189 and -0.8144 after rounding bounds, while the printed t is -8.17. The Table 2 constant fails the p-value test. The kernel call uses the normal reference, which gives the smallest p that the printed t of -1.33 allows (about 0.182 to 0.185 over the rounding bounds). The df-1 bound, computed by hand, is 0.4093 to 0.4116, the largest p any df allows; the paper prints no df that would bind the check. The printed p of 0.815 lies outside that whole range. The other 12 Table 2 rows reproduce their p-values within rounding.

The claim-consistency kernel (matched mode) was run on the counseling delta-p pair. Both sides have identical endpoint, arm, time, population, adjustment, scale and unit fields. Their values are -3.1 and -2.5, at one decimal each, so the tolerance is 0.1. The observed gap is 0.6, six times the tolerance, so the pair is sealed as a mismatch.

Two further arithmetic checks were made and passed. The average of 2.5 TGNC cases per institution matches 117 divided by 47, which is 2.49. The TGNC total of 117 equals 66 plus 51. Neither is a kernel mode, so neither is sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 1 constant, a coefficient of about -1.666 in place of -0.1666 would give a t-value of -8.17 with the printed SE of 0.204. The printed coefficient and SE cannot both be correct with the printed t. For the Table 2 constant, 1 minus 0.815 equals 0.185, which lies inside the allowed range at large df. A complement slip would therefore explain that p-value, but the paper does not say so, and no standard correction applied to the whole table reproduces 0.815.

For the counseling pair, if the table is correct the text would read -2.5%. If the text is correct, the table row would read -3.1%. The paper does not say which value is correct. In each case the sign is negative and the row is significant at p < 0.001 in Table 1, so the direction and significance of the counseling result are the same on either value. The two constant rows are not discussed in the text, so neither affects any claim in the paper.

## Falsification Checks & Alternative Explanations

For the two constants, the falsification question is whether a printed convention explains the mismatch. The Table 1 and Table 2 notes define only significance stars, the power footnote and the cluster footnote. No note describes a different scale, centering, pooling or correction for the constant rows. For the Table 2 p-value, a correction applied to the whole table would have to reproduce the other 12 rows, and those rows match uncorrected p-values, so no correction explains it.

For the counseling delta-p, the alternative is a different scale (probability against percentage points) or different coding. Both values are printed in percentage points, and the text uses the table's labels. The supplementary coding table was not retrieved, so the coding cannot be compared.

Several statements were checked and not sealed. Figure 2 counts do not reach the stated total. The cisgender and TGNC counts sum to 20,322 against 20,910; the URM counts sum to 20,319 and the LGBQ+ counts to 20,042. The paper describes multiple imputation only for the multivariate models, and it prints no missing count for the descriptive figures, so the denominators cannot be assigned. The figure percentages for Figure 4 (54%, 30%, 15%, 8%, 67%, 27%) appear only in the figure and were not tested. The SAT and high-school GPA p-values (0.271 and 0.303) cite the unretrieved supplement. The Discussion states that no experience variable was a significant predictor for TGNC students, which conflicts with Table 2's counseling result. No kernel mode tests that kind of claim, so it is reported only.

## Limitations & Scope of Verdict

The verdict covers the numbers printed in the PMC JATS XML, the two regression tables and the text. Figures were not used for numeric checks, and the supplement and the underlying data were not retrieved. The tests rely on the printed coefficient, SE, t and p values; the pooled degrees of freedom for the multiply imputed model in Table 1 are not printed, so the Table 1 p-values were tested only where they agree with the normal approximation, and the constant row was tested on its t-value alone. The verdict does not evaluate the study's causal reasoning, its sample definition, or its claims about STEM culture.
