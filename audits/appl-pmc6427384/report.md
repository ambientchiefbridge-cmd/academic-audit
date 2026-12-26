# Audit Report: Associations between Obesity, Obesogenic Environments, and Structural Racism Vary by County-Level Racial Composition.

- Work ID: `appl-pmc6427384`
- Track: `applied-econ`
- DOI: `10.3390/ijerph16050861`
- PMCID: `PMC6427384`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

- `pmc_pmc6427384` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6427384&retmode=xml` (SHA-256: `08a358658f8349dfe5015407016afca0d04df11f832f966d7e06bef8a36ebf2f`)

The target is a cross-sectional county-level study. It uses County Health Rankings and BRFSS obesity data (2007 to 2014 county-years, with 2007 to 2016 in Table 1), County Business Patterns grocery and fast food counts (2012 to 2016), and five-year American Community Survey inputs. It reports random-effects linear regressions for obesity and Poisson regressions for store counts and their ratio, on five Black-White inequality indicators, with results stratified by county racial composition. The article has five tables, no figures, and no trial registration. The canonical source is the PMC JATS full text. The supplementary material and the county-level analysis files were not retrieved, so no value below was recomputed from raw data. The Methods describe the racial-composition split as the county average of percent Black, while Table 1 and the Results use 9 percent; this audit treats the 9 percent split as the one the printed tables use.

The precheck screen raised no retraction notice and no prior-scrutiny notice, and listed no supplementary files.

## Audited Claims & Verbatim Quotes

Six printed values were run through the audit's kernel. Each is quoted from the JATS table with its en dashes as printed.

1. Table 4 (fast food restaurants, incidence rate ratios), poverty inequality, medium high row, middle estimate column (counties at or below 9 percent Black, as the Results text identifies that block): "Medium high 1.01 (0.97–1.04) 1.00 (0.07–1.04) 1.04 (0.92–1.18)".
2. Table 3 (grocery stores), college graduation inequality, high row, middle column: "High 1.04 (0.99–1.09) 1.02 (0.93–1.07) 1.36 (1.04–1.78)".
3. Table 3, unemployment inequality, low row, middle column: "Low 0.94 (0.91–0.97) 0.96 (0.90–1.00) 0.98 (0.86–1.12)".
4. Table 3, homeownership inequality, high row, first column: "High 0.97 (0.93–0.99) 0.97 (0.93–1.01) 0.88 (0.62–1.24)".
5. Table 3, homeownership inequality, low row, third column (counties above 9 percent Black): "Low 0.94 (0.91–0.97) 0.94 (0.90–0.98) 0.86 (0.60–1.21)".
6. Table 1, percent Black row, t and p columns: "% Black, mean ± S.E. 1.9 ± 0.0 27.5 ± 0.2 −0.01 <0.001".

The Methods sentences used for the test type and the model are "were assessed using Student’s t and chi-square tests" and "all t -tests were two-sided", and "Poisson regressions were used when the dependent variable was number of grocery stores or fast food restaurants with county population as the exposure variable".

Text-to-table matches were checked by hand. The following agree with the printed tables: obesity 28.5% and 30.9% (Results; Table 1 "% obese" 28.5 ± 0.1 and 30.9 ± 0.1); grocery stores 27.9 ± 0.2 and 20.3 ± 0.2; fast food 60.8 ± 0.3 and 64.4 ± 0.5; fast food to grocery ratio 3.38 ± 0.02 and 3.83 ± 0.04; college graduation inequality 0.67 and 0.51 (Table 1); grocery IRR 0.94 (0.90–0.99) and 0.93 (0.89–0.98) for poverty (Table 3); fast food IRR 1.03 (1.01–1.05) for unemployment and 0.96 (0.94–0.99) for homeownership (Table 4); Table 2 overall poverty β 0.28 (S.E. 0.12) and 0.45 (S.E. 0.13); Table 5 β values for college graduation in counties at or above 9 percent Black. Two labels differ from the tables without changing a number: the Results call one Table 4 estimate an odds ratio (OR = 0.97) while Table 4 prints incidence rate ratios, and the Results write "≥9% Black" where the tables write ">9% Black".

## Deterministic Forensic Verification

Kernel checks run and sealed are listed in the verify output below. Two rows failed their kernel test. The first is the Table 4 interval (check 1 above). The printed interval 0.07 to 1.04 around a ratio of 1.00 has a log-scale midpoint 1.31 away from the ratio (derived). The second is the Table 1 row for percent Black (check 6), where the printed t of −0.01 cannot correspond to p below 0.001 (recomputed two-sided p 0.992, derived).

The four remaining interval checks (checks 2 to 5) were accepted by the kernel within its rounding tolerance. Their log-scale midpoint gaps are +0.0223 (Table 3, college graduation, high, ≤9% column), +0.0119 (Table 3, unemployment, low, ≤9% column), +0.0109 (Table 3, homeownership, high, overall column) and +0.0093 (Table 3, homeownership, low, above-9% column), all derived. Over the half-unit rounding bounds of the printed values, the hand ranges are +0.0123 to +0.0322, +0.0014 to +0.0223, +0.0005 to +0.0212, and −0.0028 to +0.0213 (all derived). Only the first range excludes zero, so the college graduation cell sits closest to the threshold. It is listed here as a near-threshold row and is not sealed as a finding, because the kernel's tolerance accepts it.

Hand computation covered all 96 printed interval estimates in Tables 3 and 4 (32 rows by 3 columns). Apart from the five cells above, every cell has a log-scale midpoint gap below 0.008 (derived), and all printed ratios lie inside their printed intervals.

Table 1 pooled Student t values were recomputed from the printed means, standard errors and group sizes (19,358 and 7,270). The pooled form reproduces the population row exactly (−22.56, derived). The printed t values for the following rows lie outside the range obtained from the printed means and standard errors under their half-unit rounding bounds (derived): percent college graduate (printed 9.26, range 2.29 to 9.18), percent unemployed (printed −53.49, range −33.09 to −10.13), income inequality (printed 32.22, range 5.74 to 19.51), and homeownership inequality (printed −13.80, range −9.18 to −2.29). No kernel check tests a t value against means and standard errors, so these four rows are not sealed; both values are listed here. The percent Black row is sealed under the p-value check above.

The precheck baseline screen (Carlisle-type statistic over the Table 1 rows) flagged this table. It is not sealed: that test assumes random allocation, and the two groups here are defined by county racial composition, which is correlated with every baseline variable by construction. The paper does not claim randomization.

Rows run: six kernel checks, all sealed. The verify output lists one RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY, four REPRODUCED_CLEAN and one DECISION_P_MISMATCH. Two of these are defects (the Table 4 interval and the Table 1 percent Black p value); four interval cells passed the kernel's tolerance.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 4 interval, a log-symmetric interval around 1.00 with the printed upper limit 1.04 has lower limit 1/1.04 = 0.9615, printed as 0.96 (derived). The printed lower limit 0.07 is the only value that departs from this pattern in the row. A lower limit of 0.97 would give a gap of −0.0044 (derived), inside the rounding bounds. The printed effect estimate 1.00 is therefore unaffected; only the interval bound is inconsistent with the rest of the row.

For the Table 1 percent Black row, the printed t of −0.01 would have a p-value near 0.99 under any df from 1 to 26,626 and under one-sided or two-sided testing (derived). The printed p below 0.001 therefore cannot be reproduced by any choice of the stated test. The cause of the mismatch cannot be determined from the paper.

For the Table 3 college graduation interval (check 2, accepted by the kernel), the geometric midpoint of 0.93 and 1.07 is 0.9976 (derived), which prints as 1.00. A point estimate of 1.00 rather than 1.02 would bring the gap to +0.0025 (derived), inside rounding.

## Falsification Checks & Alternative Explanations

For both sealed findings the required falsification fields were completed. The interval check assumes a log-symmetric Wald interval, as Poisson regression with a log link produces by default. The paper does not state an asymmetric interval method, so no rerun under an asymmetric method is applied. The p-value check uses the stated two-sided Student t test; one-sided testing and df = 1 give the same conclusion (derived).

Benign alternatives considered: a different denominator (not applicable to a printed interval), a different degrees-of-freedom choice (no effect on the p-value conclusion), a multiple-testing correction (the paper names none for these tables, and a correction would raise p, not lower it below 0.001), and a different rounding of the printed values (the half-unit bounds are reported above). None of these clears the two findings.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in Tables 1, 3 and 4 that the kernel could test, the printed interval estimates in Tables 3 and 4 (hand computed for all cells), and the text-to-table matches listed above. Tables 2 and 5 print β and standard errors with significance stars but no t value or interval, so the kernel does not test them; their star pattern was not checked. Supplementary material and county-level files were not retrieved, so the regression models were not re-estimated. The findings concern printed values only and do not assess the causal interpretation of the associations, which the paper itself notes is limited by its cross-sectional design. Both findings are rated not to affect the headline results, because neither number is used to support a conclusion in the Abstract or Conclusions.
