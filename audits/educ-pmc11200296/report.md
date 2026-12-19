# Audit Report: Investigating influencing factors of learning satisfaction in AI ChatGPT for research: University students perspective

- Work ID: `educ-pmc11200296`
- Track: `education-policy`
- DOI: `10.1016/j.heliyon.2024.e32220`
- PMCID: `PMC11200296`
- Journal: Heliyon

## Target Work & Canonical Source Anchors

The canonical source is the PubMed Central JATS XML for PMC11200296, cached by the desk tool and recorded in `source_snapshot.json`. The article reports a self-report questionnaire completed by 262 students at King Faisal University, analysed with two-step PLS-SEM in SmartPLS 4.0. The model combines Technology Acceptance Model constructs (perceived ease of use, perceived usefulness, ChatGPT use) with interaction learning, interaction quality, information quality, collaborative learning, learning motivation and learning satisfaction, and tests fifteen hypothesised paths (H1a to H8a) in Table 8.

The precheck found nine tables, three figure images, no supplementary files, no retraction or correction notices, and no spinbot, fabrication, or clone leads. The three figures were not read, and no value in this report was taken from them. Every number below comes from the printed text and Tables 1 to 8, or from a computation shown in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the sample composition in Table 2 and Results 4.1, the measurement statistics in Tables 3, 4 and 7, the R-squared values in Table 5, and the hypothesis p-values in Table 8.

Verbatim anchors for the sealed checks were extracted with `desk.py quote`. The gender counts come from "Gender Female 87 33.21", the age counts from "Age(Years) 18–22 34 12.98", and the academic-level counts from "Academic Level Undergraduate 153 58.40". The sample-size sentence is "The demographic analysis of the dataset, comprising 262 participants", from Results 4.1. The abstract also states that 262 students responded, which matches the Table 2 totals.

Text-to-table checks were run by hand. The Results text percentages (66.79 percent male, 33.21 percent female, 59.54 percent aged 23 to 26, 58.40 percent undergraduate) match Table 2. The pilot alpha range in the text (0.75 to 0.90) matches Table 1.

## Deterministic Forensic Verification

Three rows were run and sealed, all in Table 2, each as a count-sum reconciliation whose printed percentages reproduce: gender (87 plus 175 equals 262), age (34, 156, 17, 27 and 28 equal 262), and academic level (153 plus 109 equals 262). Each printed percentage was recomputed as count divided by 262 and matches its printed value at two decimal places. The age percentages total 100.01 because of rounding.

One Table 2 row fails and was not sealed. The field-of-study counts (43, 135 and 48) sum to 226, not 262. The printed percentages for those rows are 16.41, 51.53 and 32.06, and they sum to 100.00. The first two percentages reproduce from the counts (43 divided by 262 is 16.41, and 135 divided by 262 is 51.53). The third does not: 48 divided by 262 is 18.32, while 32.06 percent of 262 is 84.0. The column residual, 262 minus 43 minus 135, is also 84. Both the printed percentage and the column total therefore point to a count of 84 for the medical-colleges row, and the printed 48 appears to be a single-cell error. The text does not mention the field-of-study distribution.

Table 8 hypothesis p-values were recomputed under a two-tailed normal reference, using the printed T statistics. Fourteen of the fifteen rows reproduce to the printed three decimals. These are H1a, H1b, H2a (T 1.254, p 0.210), H3a, H4a, H4b, H5a, H5b (T 2.495, p 0.013), H6a (T 0.891, p 0.373), H6b, H6c, H7a (T 2.138, p 0.033), H7b (T 1.691, p 0.091), and H8a. The one row that does not reproduce is H5c, which has printed T 1.932, printed p 0.023, and printed decision "Supported". Under the same two-tailed reference, T 1.932 gives p 0.053, which is above 0.05 and would change the decision. A one-tailed reference gives p 0.027, which still does not match the printed 0.023. The paper does not name the test used for its p-values, so no Table 8 check was sealed. Under the audit rules a p mismatch where the paper does not name the test is not counted. It is reported here because the two-tailed value would change the printed decision.

Table 5 R-squared values were checked against their adjusted values using n = 262 and the number of predictors implied by the paths in Table 8. For ChatGPT use (six predictors), the recomputed adjusted R-squared is 0.6694 against printed 0.669. For learning motivation (three predictors), it is 0.4213 against 0.421. For learning satisfaction (four predictors), it is 0.7146 against 0.714, within the rounding of the printed R-squared. For perceived ease of use and perceived usefulness (one predictor each), it is 0.4469 and 0.4218 against printed 0.447 and 0.422. These are derived values and were not sealed, because no kernel check takes these inputs.

Table 3 and Table 4 were checked as follows. The average variance extracted (AVE), computed as the mean of squared loadings from Table 3, agrees with the third numeric column of Table 4 to within 0.001 for all nine constructs. The composite reliability computed from the same loadings ranges from 0.914 to 0.950, and it does not match the second numeric column of Table 4 (0.878 to 0.938). The Results text describes composite reliability as ranging from 0.710 to 0.838, which is the range of the third numeric column, i.e. the AVE values. The column headers and the text therefore disagree with the numbers printed under them. This was not sealed, because no kernel check covers AVE or composite reliability.

Fornell-Larcker diagonal values in Table 7 agree with the square roots of the AVE values to within 0.001 for all nine constructs. The Table 3 item codes are assigned to the two quality constructs in reverse. Items INQ1 to INQ5 appear under "Interaction Quality (IQ)" and items IQ1 to IQ4 under "Information Quality (INQ)". The AVE and diagonal values follow the construct names in Table 4 and Table 7 respectively, so the labels are inconsistent across tables but the numbers agree.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path structure of Table 8 and marks the one hypothesis whose p-value did not reproduce. Printed path coefficients are shown as printed. The sensitivity of the one unresolved row is direct. Under the two-tailed reference that the other fourteen rows follow, H5c would move from significant (printed p 0.023) to not significant at 0.05 (recomputed p 0.053). A printed T value about 0.07 larger, 2.00 instead of 1.932, would give a two-tailed p of about 0.045 and restore the printed decision. The printed T value is therefore the quantity to check against the source tables or the SmartPLS output.

The field-of-study count sensitivity is similarly direct. If the medical-colleges count is 84 instead of 48, the column sums to 262 and the printed 32.06 percent reproduces. No other printed count changes.

## Falsification Checks & Alternative Explanations

For the Table 2 count reconciliations, the alternative reading is that some responses were removed before the sample was reported. The paper says data were screened for outliers and incomplete replies and that missing values were handled by mean imputation or deletion, but it prints no count of removed or imputed cases. The reported N of 262 equals the category sums, so the printed tables show no unexplained gap. The reconciliations therefore test internal consistency of the printed counts, not the pre-screening sample size.

For H5c, the alternative readings were considered. A one-tailed test gives p 0.027. A t distribution with 258 degrees of freedom gives p 0.054. A bootstrap p-value, which PLS-SEM software often reports, could differ from any analytic reference, but the paper does not state that method and the other fourteen rows reproduce under a two-tailed normal reference. None of the alternatives yields the printed 0.023 from T 1.932.

For the field-of-study row, the alternative is that the printed percentage is wrong and the count is right. The count of 48 is consistent with the total only if the sample is 226, which the paper's own N of 262 rules out.

## Limitations & Scope of Verdict

The verdict covers only what was sealed: three Table 2 count reconciliations, each with printed percentages. It does not cover the structural model, the measurement model, the hypothesis decisions, or the discriminant validity results. The PLS-SEM path estimates cannot be re-estimated because participant-level responses are not published. The one unresolved hypothesis p-value (H5c) and the field-of-study count discrepancy are reported above for the reader and for review; they are not sealed as findings, because the paper does not name its p-value test and the field-of-study row falls under the brief's single-cell rule. The three figure images were not read. The composite reliability and AVE labelling problem in Tables 4 and 3 is a presentation issue and is not treated as a numerical finding.
