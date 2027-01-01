# Audit Report: High red cell distribution width as a prognostic indicator in heart failure.

## Target Work & Canonical Source Anchors

The work is a meta-analysis published in the World Journal of Methodology in 2026 (DOI 10.5662/wjm.v16.i1.108611; PMC12968752). The audit used the PMC full-text JATS XML. Its title, abstract, Results, Discussion, Table 1 (baseline characteristics) and Table 2 (study quality) were examined. The source is recorded in source_snapshot.json. The text cites one trial registration, NCT02937454, in the Discussion; a cached ClinicalTrials.gov record for it was read. Figures 1 and 2 were not retrieved as image files, so no value was read off a figure.

## Audited Claims & Verbatim Quotes

The audited claims are: seven included studies with 11460 patients (Abstract, Results); two groups in the Results, the low quartile (n = 6562) and the high quartile (n = 5098); the Methods statement that each of four quartiles represents 25% of patients; the lowest quartile holding 6562 (57.26%) of patients (Abstract); the pooled odds ratio of 1.84 (95% CI 1.31-2.57) for all-cause mortality (Abstract, Results); the trim-and-fill adjusted odds ratio of 1.72 (95% CI 1.25-2.45) (Discussion); and the printed Table 1 combined, low-quartile and high-quartile columns for 26 baseline variables. Table 2 prints the population size of each of the seven studies. The Results sentence used in the falsification checks reads: "participants were categorized into two groups". Every quoted phrase was taken from the cached XML and is stored in the check locators.

## Deterministic Forensic Verification

The verification sealed 5 checks. Two are findings: the Table 1 count sum (chk-1) and the quartile share (chk-3). Three reproduced: the Table 2 study-size sum (chk-2), which equals 11460, and the pooled and trim-and-fill ratio midpoints (chk-4, chk-5).

Table 1 count sum (chk-1). The printed low-quartile and high-quartile counts are 6562 and 5098. Their sum is 11660; the printed cohort is 11460, a difference of 200. Changing one digit closes the gap: 5098 becomes 4898 (11460 minus 6562). The low-quartile percentage reproduces at that denominator (6562 / 11460 = 57.26%, derived). The paper prints no high-quartile count or percentage to confirm 4898 directly.

Table 2 study sizes (chk-2). The seven study populations 635, 698, 614, 402, 978, 1734 and 6399 sum to 11460 exactly (derived). This supports 11460 as the cohort total and places the error in the Table 1 group counts.

Quartile share (chk-3). The Methods state that each of four RDW quartiles represents 25% of the patients. The Results state that the lowest quartile holds 6562 (57.26%). Both sentences describe the share of the same 11460 patients in the lowest quartile, so the kernel compared 25 with 57.26 under the matched mode. The mismatch is a claim-consistency finding.

Table 1 combined column (unsealed). Each of the 26 baseline variables was compared by hand with the count-weighted mean of the two group columns. In 25 rows the printed combined value differs from it by 0.169 to 8.611, against a rounding tolerance of 0.100; white blood cell count is inside tolerance. In 24 rows the combined value equals the high-quartile value exactly (for example female sex 41.5, NYHA I-II 64.6, hypertension 62.0). These rows are unsealed for a concrete reason: the paper does not state how the combined column was computed or how many patients contributed to each variable, and the Methods describe four quartiles while the table prints two. The count-weighted mean of two columns is therefore not a total that the paper defines.

Pooled and trim-and-fill ratios (chk-4, chk-5). The geometric midpoint of the pooled interval 1.31 to 2.57 is 1.8349 (derived), about 0.0001 below the lower edge of the rounding band for the printed 1.84 (1.835 to 1.845); the kernel's asymmetry tolerance, the larger of 2.5 half-units and 3% of the ratio, accepts the difference. The trim-and-fill interval 1.25 to 2.45 has geometric midpoint 1.750 (derived), 0.03 from the printed 1.72; the same tolerance (0.052) accepts it, so both checks are recorded as reproduced. This is a midpoint comparison only; the paper does not print per-study estimates, so the pooled estimate was not recomputed from study data.

Percentages. The 13 printed percentage rows (39 values, three columns each) were tested for whether some whole-number count over the printed denominator (6562, 5098 or 11460) gives the printed percentage to one decimal. All 39 values are feasible, so no percentage was sealed on this test.

Not tested. Mean values have no printed standard deviations, so the within-group checks could not be run. The forest-plot estimates per study are not printed in the text, so the pooled OR could not be recomputed from study-level data.

## Counterfactual Mechanism & Sensitivity Analysis

The count excess does not depend on any reading of the quartiles. Two separate groups drawn from one cohort cannot hold more patients than the cohort, whether or not middle quartiles were left out.

For the combined column, replacing 5098 with 4898 changes the row gaps by at most 0.150, and 25 of 26 rows remain outside the rounding tolerance, so the count error alone does not explain that pattern. Study-level averaging, different patient numbers for each variable, or the inclusion of middle quartiles in the combined column could each move the combined value away from the two-group weighted mean. The paper gives no information to choose among them. Age is the one row where the combined value (78.9) lies above both group means (71.3 and 78.8), by one unit in the last decimal.

If the counts 6562 and 5098 are both correct and the cohort is 11660, the Table 2 study sizes (which sum to 11460) would be incomplete by 200 patients. The paper does not print a study with 200 patients, so that alternative is not supported by the text.

The Methods state each quartile is 25% of the patients. A 25% quartile would contain 2865 patients of 11460. The printed 6562 therefore cannot be a quartile of equal size, and the 25% statement is inconsistent with the printed count.

## Falsification Checks & Alternative Explanations

Missing data. No missing-data statement, complete-case rule or exclusion count for patients appears in the Methods, Results or table notes. Missing patients would make the two groups sum to less than the cohort, not more, so they cannot explain chk-1.

Footnotes. Table 1 has no footnote giving a denominator other than the printed counts; its note defines NYHA only. Table 2 notes give quality scoring only.

Quartile share. The Methods say the four quartiles were made by splitting patients into four equal groups based on patient count. The lowest quartile would then hold 2865 patients. A different cut-off in each source study could produce unequal groups, but that contradicts the printed Methods sentence, so the mismatch stands.

Combined column. The paper does not state the weights, the per-variable patient numbers or the quartiles covered by this column, which is why the 25 differing rows are reported above as unsealed.

Trial registration. The Discussion describes AFFIRM-AHF (NCT02937454) as an ongoing trial. The cached registry record lists the status as completed, with primary completion on 2020-07-21 and a last update on 2021-06-18. This is a status statement, not a kernel quantity, so it is listed as unsealed, and the registry_history entry records that no outcome comparison applies.

Text-table agreement. The Results quote mean LVEF 42.7%, hypertension 62.0% and diabetes 37.9%. These match the combined column of Table 1 exactly. The agreement shows that the text repeats the table; it does not confirm how the column was computed.

The NYHA I-II and NYHA III-IV rows sum to 99.8 (combined), 99.9 (low) and 99.8 (high). The paper does not explain the shortfall of 0.1 to 0.2; missing class data is possible, so it is listed as inconclusive.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the XML text and tables. No figure image was read, so the forest-plot values and any study-level estimates are not checked. The Table 1 combined column is described but not sealed, because its method is not stated. The sealed findings do not bear on the pooled odds ratio, which the paper computes from study-level estimates that are not printed here, so the headline estimate is not reported as wrong. The registration status comparison is outside the kernel's scope. Diagram: diagrams/mechanism.svg shows the count-sum and quartile-share relations with the printed values.
