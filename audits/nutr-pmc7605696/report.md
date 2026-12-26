# Audit Report: Association of poor housing conditions with COVID-19 incidence and mortality across US counties.

- Work ID: `nutr-pmc7605696`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0241327`
- PMCID: `PMC7605696`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc7605696` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7605696&retmode=xml` (SHA-256: `7ce780d4a1c808fd40c35b219e6fc7f84d6f91dfc46f2f877989b1a6964b9c4f`)

The study is a cross-sectional ecological analysis of 3,141 US counties. Six counties with missing exposure data were excluded, leaving 3,135 (Methods). The exposure is the percentage of households with poor housing conditions, analysed per 5% increase. Outcomes are county COVID-19 incidence and mortality rate ratios from multilevel negative binomial models with random intercepts for state, using data through 21 April 2020, with 31 March and 10 April as sensitivity time points. The canonical source is the JATS XML above. The supplementary county CSV was not retrieved, so no row-level recomputation was possible.

## Audited Claims & Verbatim Quotes

The abstract and Results state the fully adjusted incidence rate ratio as 1.50 (95% CI 1.38 to 1.62) and the fully adjusted mortality rate ratio as 1.42 (95% CI 1.25 to 1.61). Both match Table 2 Model VIII and Table 3 Model VIII as printed. The Results also state the unadjusted ratios 1.59 (1.49 to 1.70) and 1.63 (1.48 to 1.79), which match Table 2 Model I and Table 3 Model I. The abstract and Results both give the mean cases and deaths per county as 255.68 (SD 2877.03) and 13.90 (SD 272.22), which match the overall column of Table 1.

The Results state a total of 144190 cases and 14887 deaths across the 3,135 counties. The printed overall means multiplied by the printed n give 801,557 cases (255.68 x 3135 = 801,556.8) and 43,577 deaths (13.90 x 3135 = 43,576.5). The two stated totals equal the printed maximum county values in the overall column of Table 1 (0 to 144190 and 0 to 14887). This text claim is not sealed, because the paper prints no total and no kernel mode takes a total derived from a printed mean.

## Deterministic Forensic Verification

Table 1 was checked with the subgroup weighted-mean conservation mode, using the four quartile means and quartile n values (679, 912, 830, 714; sum 3,135) against the overall mean and overall n of 3,135. Twenty-seven rows were run. Twenty reproduce within the 0.01 rounding allowance. Seven do not and are sealed as findings:

- Total population (2010): recomputed 98418.5397 against printed 98418.71 (gap -0.1703; allowance 0.0202, because the Q4 mean is printed to one decimal).
- Population density: recomputed 344.4047 against printed 345.18 (gap -0.7753).
- COVID-19 cases up to 31 March: recomputed 57.6457 against printed 58.04 (gap -0.3943).
- COVID-19 cases up to 10 April: recomputed 155.3176 against printed 156.35 (gap -1.0324).
- COVID-19 cases up to 21 April: recomputed 254.0474 against printed 255.68 (gap -1.6326).
- COVID-19 deaths up to 10 April: recomputed 5.7215 against printed 5.76 (gap -0.0385).
- COVID-19 deaths up to 21 April: recomputed 13.8048 against printed 13.90 (gap -0.0952).

Each sealed check gives the rounding allowance and the recomputed value in its counterfactual summary. The sealed checks use printed values only, and every recomputed value is derived from them.

Not run: the quartile mean for American Indian/Alaska Native population in Quartile 1 is not printed in the cached XML (the cell shows only "± 3.07"), so that row is not checkable. The Number of Tests and Test Density rows have no quartile values. Sibling rows were run in full for every row with complete quartile values, as the conservation check requires. The pooled-SD identity was run on all 27 rows with quartile values, and no row exceeds the kernel's allowance of 2% of the SD. The largest gap outside the COVID-19 rows is heart failure mortality, printed 19.60 against an implied 19.52 to 19.53, which is inside that allowance.

Two printed ranges conflict but no kernel mode tests ranges, so they are not sealed. For heart failure mortality, the overall maximum is 148.3 and the largest quartile maximum is 139.8. For the American Indian/Alaska Native share, the overall maximum is 82.2 and the Quartile 4 maximum is 90.3.

Regression ratio checks: all 24 printed ratios in Tables 2 and 3 were run through the log-ratio midpoint mode. All 24 reproduce, with the geometric mean of each printed interval within rounding of the printed ratio. These 24 checks are not sealed individually.

The sensitivity analyses and the quartile trend tests in the text were not recomputed, because no standard errors, test statistics or degrees of freedom are printed for them. The text's p values below 0.001 for quartile trends cannot be tested from the printed material.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed row, the counterfactual is the overall mean that the printed quartile means and sizes imply. For COVID-19 cases up to 21 April the implied overall mean is 254.05 against a printed 255.68. The benign alternatives were rerun by hand. An unweighted average of the four quartile means gives 269.50 for that row and does not reproduce the printed value. If the overall column instead summed all 3,141 counties, the six excluded counties would need to total 6,652 cases. Their values are not printed in the cached source, so this alternative is not tested. Population and death rows give the same pattern. The demographic and health-care rows reproduce on the 3,135 basis within 0.0065, so the discrepancy is confined to the flagged rows.

## Falsification Checks & Alternative Explanations

The three required falsification fields were completed for each sealed check. Missing data was checked: the methods state that six counties were excluded for missing exposure, and the overall n of 3,135 is printed, so the subgroup n values can be compared with it directly. No covariate missingness is disclosed, and no covariate n differs from 3,135.

The alternative of a different denominator is not excluded by the printed text, and it is recorded above with the implied totals for the six counties. A further alternative fits the five COVID-19 rows: dividing the quartile totals by about 3,114 counties, rather than 3,135, gives the printed overall means (the implied divisors run from 3,113.5 to 3,115.0). That would fit about 20 counties without COVID-19 data. The paper prints n = 3135 for the column and discloses no missing outcome data, so this alternative is not used. The alternative of an unweighted average is excluded for every flagged row. Rounding alone does not explain the gaps, because the allowance is 0.01 or 0.0202 and the gaps are 0.0385 or larger.

## Limitations & Scope of Verdict

The verdict rests on internal arithmetic in one printed table and its cross-references to the text. It does not test the regression models, which need the county data. The findings concern descriptive means only. They do not change the printed ratios, which were checked for internal consistency and not re-estimated. The headline inferential results do not use the flagged means. The abstract does quote the overall cases and deaths means, which are among the flagged cells. Whether the overall or quartile values are the intended figures cannot be determined from the printed material.
