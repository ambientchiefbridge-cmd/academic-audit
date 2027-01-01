# Audit Report: LEVEL (Logical Explanations & Visualizations of Estimates in Linear mixed models): recommendations for reporting multilevel data and analyses.

- Work ID: `appl-pmc6945753`
- Track: `applied-econ`
- DOI: `10.1186/s12874-019-0876-8`
- PMCID: `PMC6945753`
- Journal: BMC medical research methodology

## Target Work & Canonical Source Anchors

The target is a 2020 reporting guideline for multilevel (hierarchical) data and mixed-effects analyses. Its canonical source is the PMC JATS XML record, retrieved from the NCBI E-utilities endpoint (`pmc_pmc6945753`, SHA-256 `3e4e4e30c27d6561432dd664cc9af0f45832cba52a0e2cec03d0cb67ebbfff3c`). The paper contains one worked example, the Chilean Dental Study: caries in temporary dentition in 2275 children nested in pre-schools and districts of the Metropolitan Region of Chile. The example reports a null, an intermediate and a final random-intercept logistic regression (Table 3), with the final model fitted to n = 2134 children after non-response.

The one supplementary file, Additional file 1 (model equations for the example models), was not retrieved. The figure images were not examined. Of the four tables, only Table 3 prints odds ratios with confidence intervals, so it is the only table tested here.

Precheck reported four tables, one figure, one supplement and no retraction, expression of concern or public scrutiny notice. The leads scan returned zero count/percentage leads and zero estimate-versus-CI leads.

## Audited Claims & Verbatim Quotes

The example table row for rural location reads, in the form the desk quote step returned: "Rural location 1.82 (1.17-2.81) 1.45 (0.98-2.16)". The district-level row for the Human Development Index reads "Human Development Index 0.08 (0.01-0.82) 0.04 (0.01-0.39)". In the source these intervals use an en dash; the quote tool prints it as a hyphen.

The text states that "the ORs for school type and rural location are no longer significant" in the final model, and that "Secondary school education of the main caretaker was associated with higher likelihood of caries." It states that the intraclass correlation for schools within districts "is more than doubled" relative to districts (0.1278 against 0.0495), and that the final model "has a much better fit than the intermediate model (much lower AIC)." The table prints AIC values of 2836.8 (intermediate) and 2521.6 (final). The text also states the sample as "2275 children from 40 pre-schools in 13 districts."

The two odds-ratio columns for district- and school-level variables are read as the intermediate and final models, and the single column for child-level variables as the final model. This reading is inferred from the text, which describes rural location as significant in the intermediate model and not in the final one; the printed column headings in the XML are garbled, so this assignment is not printed directly.

## Deterministic Forensic Verification

Each of the 23 odds ratios in Table 3 was run through the `log_ratio_ci_midpoint` mode of the `table_ratio_and_subgroup` kernel, with `decimals` set to 2 and a 95% interval. All 23 rows were feasible and returned REPRODUCED_CLEAN with no anomalies. Of these, 10 passing rows were sealed as checks, which is the limit per check type and table. The remaining 13 passing rows were run and are listed here but not sealed.

Rows run: 23. Rows passed: 23. Rows sealed: 10. These counts come from the script that built the bundle after the last edit.

The sealed rows are: the first-column rural location, the second-column private (subsidized) and HDI rows, the first-column public row, the sex row, the age 2 and age 6 rows, the family income row, the presence of gingivitis row, and the secondary-school caretaker row. Printed values are taken as printed. Derived values are the geometric midpoint of each interval (the square root of the product of its two limits) and the implied two-sided p computed from the printed interval on the log scale. Neither derived quantity is a printed value.

Rows near a threshold. The first-column HDI row (0.08, interval 0.01 to 0.82) has a geometric midpoint of 0.091, about 13% above the printed ratio. Allowing for the rounding of the lower limit, which could lie anywhere from 0.005 to 0.015, the midpoint can fall between 0.064 and 0.111, so 0.08 is inside the range. The second-column HDI row (0.04, interval 0.01 to 0.39) has a midpoint that can range from 0.0439 to 0.0770 after rounding. The printed ratio must be below 0.045 to round to 0.04, so the overlap with the midpoint range is narrow, between 0.0439 and 0.045. It passes, but only at the edge of the rounding bounds.

Implied p values from the printed intervals are: sex (1.22, interval 1.00 to 1.48), implied p about 0.047; rural location in the final model, implied p about 0.065; public school type in the final model, implied p about 0.059. The text's significance statements for sex and for the two non-significant final-model effects agree with these values. No p value is printed in Table 3, so these are not compared with a printed p.

Percentages. The footnote reports 76 non-responders for family income, printed as 3.3%. Computed: 76 divided by 2275 is 3.34%, which rounds to 3.3%. The footnote does not print a denominator, so the match assumes the intermediate-model n of 2275. This is not a sealed check.

Text against table. The text's n of 2275 matches the table's n for the null and intermediate models. The text's intraclass correlations of 0.0495 and 0.1278 match the printed null-model values. Computed: 0.1278 divided by 0.0495 is 2.58, which supports "more than doubled." Computed: the AIC difference between the intermediate and final models is 2836.8 minus 2521.6, or 315.2 units.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked is the internal symmetry of each printed odds ratio with its printed interval on the log scale. A ratio that sits off the midpoint of its interval by more than the rounding bounds would indicate a misprinted limit or ratio. Outside the two HDI rows, the gap between each printed ratio and the geometric midpoint of its printed interval is at most 0.48% (caretaker with no studies: 0.90 against a midpoint of 0.896). The two HDI rows show larger gaps, 13% for the first column and 56% for the second. Both are explained by the rounding of the printed lower limit 0.01, which can lie anywhere from 0.005 to 0.015, and the kernel passes both rows within those bounds.

The test would not detect a misprint that shifts both limits and the ratio by the same factor. It does not test whether the model's estimates are correct, and it does not use variance components or likelihoods, which are not printed.

## Falsification Checks & Alternative Explanations

Each sealed check carries the sentence "The effect estimates and 95% confidence intervals (CIs) do account for the correlation among the observations," which the paper prints in its example section, immediately after the table. This sentence is the falsification field the kernel requires for a REPRODUCED_CLEAN verdict.

Alternative explanations for a symmetric log-scale interval were considered. A Wald interval for a logit-scale estimate is symmetric on the log scale, so a pass is expected under the model the paper describes. An asymmetric interval would have produced a failure, and none was found. Because the printed values match within rounding, there is no failing check that requires a benign explanation.

The unsealed items below are not findings, because the paper does not state what the parenthetical numbers in Table 2 mean, and the other quantities cannot be recomputed from the printed values.

Unsealed item one: the Table 2 sub-index column prints I (3), J (18) and K (29). The text describes the study as 13 districts, 40 pre-schools and 2275 children. The paper says Table 2 "displays the multilevel diagram for this study," but it does not define the parenthetical numbers. The two sets of values are reported here as printed, and the meaning of the parentheses is not stated, so the difference is not sealed.

Unsealed item two: the intraclass correlation values, the AIC values and the AUC values. These depend on variance components and likelihoods, which are not printed. The null-model AUC is printed as 0.50 with an interval of 0.50 to 0.50. The paper does not explain this zero-width interval, and it is reported as printed.

Not a finding: the null and intermediate models have n = 2275 and the final model has n = 2134. The table footnote attributes the lower final-model n to non-response across variables, and it names a count of 76 for family income. The remaining 65 children (2275 minus 2134 minus 76) are not attributed individually in the text, so the footnote explains the gap only in part, and the gap is not treated as a defect.

## Limitations & Scope of Verdict

The verdict covers only the internal consistency of the odds ratios and intervals in Table 3, and the text statements that compare them. It does not audit the Chilean Dental Study itself, its data or its conclusions, and the paper presents the study as an illustration of reporting practice.

The supplementary model equations (Additional file 1) were not retrieved, so the model specifications are taken from the main text and the table. The figures and the PDF layout were not examined. The XML column headings of Table 3 are garbled, so the assignment of the two odds-ratio columns to the intermediate and final models is inferred from the text and is stated as an inference.

Ten of 23 passing rows are sealed, as the check-type limit requires. Passing the remaining 13 rows is reported above and would not change the verdict.
