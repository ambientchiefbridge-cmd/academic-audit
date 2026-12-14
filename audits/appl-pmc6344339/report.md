# Audit Report: Effect of pneumococcal conjugate vaccine introduction on childhood pneumonia mortality in Brazil: a retrospective observational study.

- Work ID: `appl-pmc6344339`
- Track: `applied-econ`
- DOI: `10.1016/s2214-109x(18)30455-8`
- PMCID: `PMC6344339`
- Journal: The Lancet. Global health

## Target Work & Canonical Source Anchors

- `pmc_pmc6344339` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6344339&retmode=xml` (SHA-256: `ba13f0a39e95eb0b53076e919c20ba907173d5658b56fe7d204063d414507994`)

The target paper is a 2019 retrospective observational study of childhood pneumonia mortality in Brazil around the 2010 introduction of the ten-valent pneumococcal conjugate vaccine (PCV10). The analysis uses quarterly record-level death data for children aged 3 to 11 months, 3 to 23 months, and 3 to 59 months, with municipal strata defined by Human Development Index (HDI), extreme poverty, and maternal education. The paper reports synthetic control rate ratios and time-trend rate ratios with Bayesian credible intervals (CrIs).

The canonical source is the PMC JATS XML cached from the endpoint above. The audit used the full text and the two tables in that XML. Table 1 (`tbl1`) gives mortality per 100 000 population, number of deaths, and population in thousands for the national total and each stratum. Table 2 lists published post-marketing studies and randomised trials. The precheck recorded one supplement reference, but no supplement file was retrieved, so the appendix referred to in the text was not examined.

## Audited Claims & Verbatim Quotes

The Table 1 cells were checked against three printed-value claims: each rate equals deaths divided by population; the population-weighted mean of the stratum rates equals the printed national rate; and the stratum deaths and populations sum to the national totals. The Table 1 values were extracted with `desk.py quote` using this verbatim string:

> National 37 746 2035 24 1126 4730 11 1459 13 118 Human Development Index Low 58 167 288 36 244 683 15 295 1944 Medium 42 197 473 29 321 1106 13 413 3097 High 30 382 1274 19 561 2941 9 751 8077

The population method is stated in this verbatim sentence: "Population estimates for each municipality and age group were obtained from the Brazilian Institute of Geography and Statistics (censuses 1991, 2000, and 2010)."

The Results also state that pneumonia mortality was "dropping from 147·0 to 16·1 annual deaths per 100 000 children younger than 5 years" between 1980 and 2010. The synthetic control and time-trend rate ratios and CrIs (for example, the 3 to 11 month national estimate printed as 12% with a 95% CrI of −6 to 12) were not recomputed.

## Deterministic Forensic Verification

Printed values are the 30 Table 1 cells (three national rows and 27 stratum cells) and the Table 2 event counts and denominators. Derived values are the rates recomputed as deaths divided by population in thousands, multiplied by 100 000, and the population-weighted means of the printed stratum rates.

All 30 printed Table 1 rates fall within their printed rounding intervals when recomputed from deaths and population. The national rates recomputed from deaths and population are 36.658 (3 to 11 months), 23.805 (3 to 23 months), and 11.122 (3 to 59 months). Stratum deaths sum exactly to the national deaths in all nine stratification and age-band combinations. The HDI population sums match the national populations exactly. The poverty strata sum to 2034, 4727, and 13112 thousand, against national totals of 2035, 4730, and 13118. The maternal education 3 to 11 month strata sum to 2034 against 2035.

Five substantive checks used the `table_ratio_and_subgroup` kernel in `subgroup_weighted_mean_conservation` mode, where each stratum's printed population is the weight and its printed rate is the mean. The HDI checks cover all three age bands, and the maternal education checks cover the 3 to 23 month and 3 to 59 month bands, where the stratum population sums match the national totals. Computed weighted means were 36.752 against a printed national 37 (3 to 11 months, HDI), 23.793 against 24 (3 to 23 months, HDI), 10.834 against 11 (3 to 59 months, HDI), 23.577 against 24 (3 to 23 months, maternal education), and 11.189 against 11 (3 to 59 months, maternal education). Each computed weighted mean lies inside the printed national rounding interval, and the kernel returned REPRODUCED_CLEAN for each.

Table 2 trial rows were checked as crude rate ratios from the printed event counts and denominators. The Gambia RR is 0.8444 (printed 0.84) and the Latin America RR is 0.7308 (printed 0.73), both reproducing. The South Africa LRI RR is computed as 1.0023 (printed 1.01) and the all-cause RR as 0.9426 (printed 0.95). These two were not counted (see below). No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is arithmetic. Population-weighted averaging of the printed stratum rates should return the printed national rate, because the national rate is deaths over population and the stratum deaths and populations sum to the national totals. The five checks reproduce this relation within the printed rounding intervals, so no counterfactual value is required for them.

The kernel tolerance for integer-printed means is two half-units, which is 1.0 point. For the HDI check at 3 to 11 months, the computed weighted mean is 36.752, so a printed national value would be flagged only if it were below 35.752 or above 37.752, which in whole numbers means 35 or lower, or 38 or higher. The printed value 37 is not flagged. The same tolerance is looser than the printed rounding interval, so a passing check here does not exclude small subgroup-level rounding effects.

The synthetic control rate ratios and CrIs were not sensitivity-tested, since their posterior outputs are not printed as numbers in the main text. The 3 to 11 month CrI printed as −6 to 12 has its upper limit equal to the printed point estimate of 12 percent, which cannot be confirmed without the posterior output. This is recorded as a discrepancy only.

## Falsification Checks & Alternative Explanations

No whole-row duplication was found in Table 1 or Table 2; each stratum row has distinct values for deaths and population.

The population sum shortfalls in the poverty strata (1, 3, and 6 thousand) and in the maternal education 3 to 11 month stratum (1 thousand) could reflect municipalities without a stratum assignment. The paper does not disclose such an exclusion, so these were not counted as findings, and the affected checks were left out of the substantive set.

The mismatch between the printed South Africa RRs and the crude RRs from the printed counts may arise because the source trials reported model-based or person-time estimates. Table 2 does not state the estimator, so this was not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for five Table 1 subgroup-weighted-mean checks only. It does not cover the synthetic control or time-trend rate ratios, their CrIs, the Figure 2 exponential fit, the Figure 4 CrIs, or the appendix validation analyses. Those outputs were not recomputed because the cached source does not include the model code, the posterior draws, or the appendix.

The verdict does not address the vital statistics data quality, the ICD-10 coding assumptions, the possible confounding by the 2010 change in antibiotic prescription status that the paper notes, or the ecological design discussed in the paper. The Findings text phrase "decreased by 10 times" for national pneumonia mortality is not used in any check; the computed ratio 147.0 divided by 16.1 is 9.13, and the computed reduction is 89.05 percent. The wording was recorded as a discrepancy and not counted.
