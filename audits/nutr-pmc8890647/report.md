# Audit Report: Perceptions of green space usage, abundance, and quality of green space were associated with better mental health during the COVID-19 pandemic among residents of Denver.

- Work ID: `nutr-pmc8890647`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0263779`
- PMCID: `PMC8890647`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc8890647` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8890647&retmode=xml` (SHA-256: `25329e1c3e715e76355a670887737e74985fcbf38a2a8ba5940d002df831a601`)

The target is a cross-sectional survey of Denver residents during the COVID-19 pandemic, published in PloS one in 2022. The paper reports a sociodemographic table of 911 respondents split across four survey periods (Table 1), univariate regressions of perceived stress, depression and anxiety on COVID-19 stressors (Table 2), and linear regressions of the same three outcomes on perceived and objective green space, first adjusted for sociodemographic variables (Table 3) and then for sociodemographic and COVID-19 variables (Table 4). The canonical source is the JATS XML record for PMC8890647 listed above. The audit reads the four tables as printed in that record. No figure image was used for any value in this report.

## Audited Claims & Verbatim Quotes

The audit tested the printed counts and percentages in Table 1, and the printed point estimates, 95% confidence intervals and p-values for two green space coefficients in Tables 3 and 4. The Table 1 total is printed as "Total N = 911 1", where the trailing "1" is a footnote marker. The period definitions are given in the Table 1 footnote, which reads "Before COVID-19 (before 3/12/21); Stay at home (3/13/20-5/8/20); Reopening (5/9/20-10/12/20); Second wave (10/13/20-1/2/21)".

The sex and age rows of Table 1 are quoted below, as extracted by the verbatim quote tool. The text "526 (58%)" and "186 (20%)" appear in the source as printed.

> Sex Female 526 (58%) 57 (60%) 171 (55%) 122 (60%) 176 (59%) Male 385 (42%) 38 (40%) 142 (45%) 81 (40%) 124 (41%)

> Age 18 to 29 186 (20%) 11 (12%) 61 (19%) 34 (17%) 80 (27%) 30 to 49 390 (43%) 35 (37%) 129 (41%) 89 (44%) 137 (46%)

The Table 4 cells for the NAIP NDVI 300 m buffer are quoted from the source as "-7.09 -13.82, -0.37 0.039" in the CES-D-10 column, and the Table 3 cells for the NAIP NDVI 500 m buffer as "2.27 -0.57, 5.12 0.118" in the PSS column. The Table 4 methods sentence used for the regression checks is "In our third set of models, we additionally adjusted for COVID-19 impact variables". The Table 3 caption reads "adjusted for sociodemographic variables."

## Deterministic Forensic Verification

Four checks were run, all with the verdict REPRODUCED_CLEAN.

Printed values, from the source: Table 1 row and column margins (sex by period, age by period), the grand total 911, and the printed percentages. Derived values, computed in this audit: the row and column sums of the printed counts, the shares of 911, and the two-sided p-values implied by the printed confidence intervals. Values read from a figure image: none.

Check chk-1 (contingency, sex by survey period, 2 by 4 table). The recomputed row sums 526 and 385 and column sums 95, 313, 203 and 300 match the printed margins. The kernel returned no anomaly. The printed percentages 58% and 42% agree with the counts 526 and 385 over 911.

Check chk-2 (contingency, age group by survey period, 4 by 4 table). The recomputed row sums 186, 390, 169 and 166 and column sums 95, 313, 203 and 300 match the printed margins. The kernel returned no anomaly. The printed whole percentages 20, 43, 19 and 18 agree with the shares 20.42%, 42.81%, 18.55% and 18.22% of 911, and they sum to 100.

Check chk-3 (regression consistency, Table 3, PSS model, NAIP NDVI 500 m buffer). The kernel tested whether the printed beta of 2.27 lies inside the printed 95% interval (-0.57, 5.12). It does. The kernel does not test p-values, so the p-value comparison is a derived result in this audit. Using a symmetric interval, an implied standard error and a t distribution with about 777 degrees of freedom, the implied two-sided p-value is about 0.118, with a rounding-box range of 0.116 to 0.119. The printed p is 0.118.

Check chk-4 (regression consistency, Table 4, CES-D-10 model, NAIP NDVI 300 m buffer). The printed beta of -7.09 lies inside the printed interval (-13.82, -0.37). The derived two-sided p-value, using the same method with about 771 degrees of freedom, is about 0.039, with a rounding-box range of 0.0385 to 0.0391. The printed p is 0.039.

The degrees of freedom used for the p-value derivations were not printed. Setting the degrees of freedom to 10,000 changes the derived p-values by less than 0.001. The derivations assume that the printed intervals are symmetric Wald intervals, which the paper does not state.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two kinds of check. The contingency checks sum printed cells against printed margins. The regression checks test whether each printed point estimate lies inside its printed interval, and the derived p-value comparison tests whether the printed p-value agrees with an interval-implied standard error.

Rounding bounds. A printed whole percentage such as 58% covers true values from 57.5% to 58.5%. The Female share, 526 over 911, is 57.74%, which lies inside that range. The Male share, 385 over 911, is 42.26%, inside the range for a printed 42%. For the age groups, 20.42%, 42.81%, 18.55% and 18.22% fall inside the ranges for printed 20, 43, 19 and 18. Counts are integers and carry no rounding error.

For the regression midpoints, a printed beta or interval bound carries a rounding half-width of 0.005. Over the full rounding box, the midpoint of the Table 3 interval lies between 2.270 and 2.280, and the midpoint of the Table 4 interval lies between -7.10 and -7.09. The printed betas 2.27 and -7.09 lie inside those ranges.

Sensitivity. No cell in Table 1 would need to change to reproduce the printed margins or percentages. For the two regression checks, the derived p-values stay within the printed rounding of the reported p-values under both the central degrees-of-freedom assumption and the 10,000 degrees-of-freedom alternative. A counterfactual reported value would be needed only if a check had failed; none did.

## Falsification Checks & Alternative Explanations

Each REPRODUCED_CLEAN check records a methods quote. The Table 1 checks cite the period definitions in the footnote. The Table 3 check cites the table caption, and the Table 4 check cites the methods sentence about the COVID-19 adjustment set.

The main alternative explanation for a sound margin check is that the printed table is internally consistent by construction, for example because a total was derived from the printed cells. The kernel cannot test that. It can show only that the printed cells and margins agree. A second alternative is that the regression intervals are not symmetric, for example because they are profile or bootstrap intervals. Symmetry was assumed for the derived p-values, and a mismatch would appear as a p-value difference larger than the rounding box. None appeared for the two checked rows.

The audit also observed a discrepancy that it did not count as a finding. The Table 1 footnote gives the "Before COVID-19" period as "before 3/12/21", while the "Stay at home" period begins on 3/13/20. The printed end date for the pre-pandemic period appears to be a year later than the start of the next period, which would make the periods overlap if read literally. The audit did not decide whether the footnote is a typographical error. This is a text discrepancy in the period definitions, not an arithmetic one, and it does not affect the Table 1 margins checked here.

## Limitations & Scope of Verdict

The verdict covers four checks: two contingency tables of Table 1 and two regression coefficients, one each from Tables 3 and 4. It does not cover the other regression rows, Table 2, the models' specifications, the survey instrument, the sample construction, or the supplementary tables. The paper lists nine supplementary files, which were not checked. The regression models were not refit, so the audit confirms the printed estimates and intervals only, not the modelling. The kernel check for regression consistency tests only point estimates against intervals. The p-value comparison is a derived result, and its validity depends on the symmetric-interval assumption stated above.

The source text contains encoding artifacts in some row labels (for example the "Looking part-time" row of Table 1 and the vegetation rows of Table 3) and hyphen artifacts in the NAIP NDVI labels. These were read as their printed meaning. The verdict is limited to the printed values in the JATS record for PMC8890647 as cached on the audit machine.
