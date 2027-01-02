# Audit Report: Ultra-processed food consumption and abdominal obesity in older adults (Seniors-ENRICA-1)

- Work ID: `nutr-pmc7468731`
- PMCID: `PMC7468731`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

The source is a prospective cohort analysis of 652 non-institutionalized adults aged 60 and over in Spain, drawn from the Seniors-ENRICA-1 cohort. Ultra-processed food (UPF) intake, measured as a percentage of total energy, was divided into sex-specific tertiles. The outcome was incident abdominal obesity (AO) during six years of follow-up, with 177 incident cases. The audited source is the JATS full text cached from PubMed Central under PMCID PMC7468731. The paper reports two tables and two figures. One supplementary file is listed by the source; it was not downloaded or checked.

The Methods give the sample flow explicitly: 3,521 baseline participants, minus 1,618 lost to follow-up and 82 deaths, gives 1,821; minus 1,040 with prevalent AO and 129 with missing waist or implausible energy data, gives 652 (derived, and consistent with the printed total). The tertile sizes printed in Table 1 and Table 2 (217, 217 and 218) sum to 652.

## Audited Claims & Verbatim Quotes

The audited claims are the percentages, means and odds ratios printed in Table 1 and Table 2, and the values quoted in the Results text. Three rows of Table 1 were found to be discrepant, and the verbatim passages for those rows are listed below.

- Table 1, Ex-drinker row: "Ex-drinker, (%) 7.7% 10.6% 3.2% 9.1%"; the third tertile (n = 218) prints 9.1%.
- Table 1, Married row: "Married (%) 75.5% 75.6% 74.7% 76.2%"; the third tertile (n = 218) prints 76.2%.
- Table 1, physical activity in the household: "In the household 35.18 ± 28.81 37.17 ± 30.96 33.10 ± 27.03 35.31 ± 28.31"; the total mean is 35.18.
- Table 1 column headers: "Total (n = 652) Tertile 1 (Lowest) (n = 217) Tertile 2 (n = 217) Tertile 3 (Highest) (n = 218)".
- Methods: "the sample was divided into sex-specific tertiles"; Methods: "the study sample consisted of 652 participants, of which 177 developed incident AO".

Table 2 prints the odds ratios and 95% confidence intervals for abdominal obesity by tertile under four adjustment models. The Results text quotes the Model 3 values (1.55, 95% CI 0.99 to 2.44; 1.62, 1.04 to 2.54; trend p 0.037), and these agree with the table.

## Deterministic Forensic Verification

Three checks were sealed and each reports a discrepancy. Two are GRIM checks on Table 1 percentages printed without counts, with the column n as the denominator. One is a subgroup weighted-mean check on the household physical activity row. Counts of rows are taken from the script that produced the derived values; they are not kernel verdicts for the passing rows.

- Percentages in Table 1: 36 values were run (9 rows by 4 columns), 34 reproduce at their printed n, and 2 do not. Both failures were sealed as GRIM checks (derived by script).
- Raw means in Table 1 with tertile sizes: 10 rows were run, 9 fall within the tolerance of two half-units of the printed decimals, and 1 was sealed (derived by script).
- Odds ratios in Table 2: 8 intervals were run through the log-scale midpoint test. All 8 fall within 0.01 of the geometric midpoint of their limits, so none was sealed (derived by script). The two energy-adjusted sensitivity estimates in the Results text (1.84, 1.05 to 3.23; 2.55, 1.04 to 6.27) were run the same way and also pass.

The Ex-drinker row in the third tertile prints 9.1% with n = 218. The attainable shares are 19/218 = 8.72% and 20/218 = 9.17% (derived), so no count gives 9.1%. The Married row in the third tertile prints 76.2% with n = 218. The nearest attainable share is 166/218 = 76.147%, which rounds to 76.1%, and 167/218 = 76.61% (derived). The household physical activity means, weighted by their printed tertile sizes (217, 217 and 218), give 35.1935 (derived). The printed total is 35.18, a gap of 0.0135 against a tolerance of 0.01 (two half-units at two decimals).

The three sealed checks are the rows that fall outside the kernel tolerance. The rest of the passing rows are listed in the examination inventory.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed Table 1 percentages and the column sizes fix a set of counts. Tertile 1 has 23 of 217 ex-drinkers (10.6%) and tertile 2 has 7 of 217 (3.2%). The total row gives 7.7% of 652, which is 50 participants. The only count that closes the column is 20 in tertile 3 (derived). Twenty of 218 is 9.17%, which rounds to 9.2%, not 9.1%. The printed figure therefore differs from the count implied by the rest of its row by one digit in the tenths place.

The married row has the same structure. Tertile 1 has 164 of 217 (75.6%) and tertile 2 has 162 of 217 (74.7%). The total of 75.5% of 652 is 492, so tertile 3 needs 166 (derived). With 218 as the denominator, 166/218 rounds to 76.1%, not 76.2% (derived), so the printed value is not reached by any whole count at that base.

The household physical activity row is a weighted-mean check on raw means. Sensitivity to rounding is small: each printed tertile mean can move by up to 0.005, and the total by up to 0.005, so the pooled mean can differ from the printed total by at most 0.01 (derived). The observed gap of 0.0135 is larger than that. The sibling rows of Table 1 (total energy, UPF, age, leisure activity, medications, chronic diseases, fiber, omega-3 and the Mediterranean index) all fall within tolerance, so the pattern is specific to one row.

Sensitivity: none of the three sealed values enters an odds ratio in Table 2, so no odds ratio in the paper depends on them. The gaps are 0.07 to 0.09 percentage points for the two shares and 0.0135 for the activity mean (derived).

## Falsification Checks & Alternative Explanations

For the two percentage failures, the benign alternative is a smaller denominator caused by missing data in the third tertile. The paper reports no missing data for the marital status or ex-drinker variables. Each alternative was tested against the same variable's printed total. A restricted search over tertile bases of 200 or more found no combination that reproduces all printed values for the ex-drinker row, or the married row, when the total base is the printed 652 (derived). For the married row, four missing answers in the third tertile would fit every value (163 of 214 and 489 of 648, derived), but the ex-drinker row does not fit at those bases. A smaller total base would mean the paper's own total column used a denominator it does not print, so that alternative is not supported by the text.

For the physical activity row, the benign alternative is missing physical activity data for some participants, which would change the tertile weights. The paper discloses missing data only as the 129 participants excluded for waist circumference or energy intake, and it reports a total of 652 analysed participants. No missing-data statement covers physical activity, so the check was run with missing_data_disclosed set to false. The sibling rows pass, which makes a row-specific missing-data explanation less likely but does not exclude it.

The odds ratio intervals were tested for a log-scale construction. The paper does not state the method, but every interval in Table 2 is consistent with a log-scale midpoint, so no unstated-method exception was needed.

Items checked and not sealed, with reasons: the Table 2 trend p-values cannot be tested from the printed figures, because they are tests of a continuous exposure and no test statistic is printed; the energy-adjusted sensitivity odds ratios are printed only in the text, so they have no table to be checked against; the abstract figures agree with Tables 1 and 2 at their printed precision; and the supplementary file was not retrieved.

## Limitations & Scope of Verdict

The verdict covers the values printed in the cached JATS full text. The PDF was not compared with the XML, and the supplementary file was not retrieved. The checks test arithmetic consistency among printed counts, percentages, means and intervals. They do not test the validity of the NOVA classification, the questionnaire, the dietary history method or the causal interpretation, which the paper describes as a limitation. The GRIM checks depend on the column n printed in the header; if the authors used a different set of participants for a given variable, a smaller denominator would explain the value, and the report records that possibility. The discrepancies are small, are graded as minor rounding, and none of them changes a comparison or an odds ratio reported in the paper.

