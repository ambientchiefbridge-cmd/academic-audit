# Audit Report: Burdens of post-acute sequelae of COVID-19 by severity of acute infection, demographics and health status.

- Work ID: `psyc-pmc8589966`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-021-26513-3`
- PMCID: `PMC8589966`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The analysed source is the JATS XML of the article from PubMed Central, listed in `source_snapshot.json` with its SHA-256 digest. The study is a retrospective cohort built from United States Department of Veterans Affairs health records. It compares 181,384 people with COVID-19 who survived the first 30 days with 4,397,509 Veterans Health Administration users without a recorded infection, and it reports burdens of at least one post-acute sequela per 1000 persons at six months. The article has two tables and seven figures. Its supplementary files, including Supplementary Tables 1 to 12, were not retrieved into the source set and are not downloaded, so nothing below relies on them. The article's DOI is linked to a preprint record in Crossref, and no retraction or newer published version was flagged at precheck.

## Audited Claims & Verbatim Quotes

The cohort flow sentence in the Results reads that 181,384 veterans survived the first 30 days, including 155,987, 19,359 and 6038 in the non-hospitalized, hospitalized and intensive-care groups. The Table 1 header gives the column denominators, 4,397,509 for VHA users and 155,987, 19,359 and 6038 for the three COVID-19 groups. Table 1 prints a count and a column percentage for each characteristic. Table 2 prints the adjusted burden per 1000 persons for the overall cohort and for each care setting, together with the control burden of 94.56 and a column headed as burden associated with COVID-19. The Results state the overall burden as 73.43 (72.10, 74.72), and the setting burdens as 44.51 (43.09, 45.85), 217.08 (212.43, 222.23) and 360.16 (350.53, 369.38). The Discussion restates the setting burdens as percentages: "4.4%, 21.7%, and 36.5%" for the non-hospitalized, hospitalized and intensive-care groups.

## Deterministic Forensic Verification

Five checks are sealed. Checks 1 to 4 are contingency checks on Table 1. Each one carries the printed counts, the column denominators, and every printed percentage, and the count rows are split by their printed sections. Check 1 covers the three race rows, check 2 the two sex rows and check 3 the three smoking-status rows. These three blocks are true partitions, so each one also tests that its column sums equal the printed column n. Check 4 covers the sixteen comorbidity and other rows, which are not partitions, so it tests percentages only. Check 5 is a flow check that the three care-setting counts sum to the printed cohort total of 181,384.

Rows run: 24 printed Table 1 rows and 96 printed percentage cells, with 96 counts. Rows passed: all 96 percentages reproduce at their printed decimals, and all three partitions sum exactly to the column n in every column. Check 5 sums exactly. Checks 1 to 4 are the substantive checks: four, against a minimum of two. Check 5 is a count-only sum and is reported for completeness but not counted toward the minimum.

Not sealed. Table 2, in the three rows whose burden is not the control column subtracted from the COVID-19 column, does not reproduce at printed precision. The overall row gives 168.01 minus 94.56 equals 73.45, against a printed 73.43. The hospitalized row gives 311.61 minus 94.56 equals 217.05, against a printed 217.08. The intensive-care row gives 454.74 minus 94.56 equals 360.18, against a printed 360.16. The non-hospitalized row reproduces exactly, 139.07 minus 94.56 equals 44.51. These three rows are not sealed because no kernel mode tests a difference between two model-estimated rates at printed precision, and the flow mode accepts only counts with exact equality. The article states burdens as Poisson-regression estimates and defines the burden as the excess over the control group, but it does not state the arithmetic used to produce the column.

Not sealed. The Discussion value of 36.5% for the intensive-care burden does not match Table 2. The printed 360.16 per 1000 equals 36.016%, so the difference is 0.48 percentage points. The non-hospitalized value of 4.4% is printed to one decimal, while 44.51 per 1000 equals 4.451%, which rounds to 4.5%. Both comparisons need a unit conversion, which no binding performs, so they are listed here rather than sealed.

Text values 73.43, 44.51, 217.08 and 360.16 with their intervals match Table 2 as printed. The negative-control hazard ratios in the Results lie inside their printed intervals. These were read from the text and are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the three unreproduced rows, the control value that would make the printed burden equal the COVID-19 group minus the control column would differ by row. The overall row would need a control value of 94.58 (168.01 minus 73.43), the hospitalized row 94.53 (311.61 minus 217.08), and the intensive-care row 94.58 (454.74 minus 360.16). These values are derived from the printed columns. The control column prints 94.56 in every row, so no single control value reproduces all three rows. Allowing for the printed rounding of each input, at most 0.005 per 1000 on each printed value, the overall difference can lie only between 73.44 and 73.46, the hospitalized difference between 217.04 and 217.06, and the intensive-care difference between 360.17 and 360.19. None of these ranges contains the printed value in its row.

For the Discussion percentages, the unit conversion is exact: 360.16 per 1000 is 36.016%, and 44.51 per 1000 is 4.451%. Rounding the second value to one decimal gives 4.5%, not 4.4%. These figures are derived by hand and are not sealed.

## Falsification Checks & Alternative Explanations

Each sealed check cites the Methods sentence describing how the care-setting groups were formed, which is the basis of the Table 1 denominators. The percentages were also tested against the column n, rather than against a row total or a block total, because the printed percentages reproduce only on the column n. No alternative denominator was needed.

For Table 2, three alternative explanations were considered. First, rounding: the printed inputs cannot account for a gap of 0.02 to 0.03 per 1000, because the largest possible rounding shift is 0.01. Second, a different control estimate in each row: the control column prints 94.56 in every row, and the non-hospitalized row reproduces with that value, which argues against a row-specific control. Third, a model-based excess that is not a simple subtraction of the two printed columns: the article does not state how the excess is computed, so this explanation is not excluded. For this reason the three rows are listed as unsealed rather than counted as findings.

For the Discussion percentages, the alternative is a convention that truncates rather than rounds. The article does not state a rounding convention, so the 4.4% value is listed as unsealed without a verdict on its cause.

## Limitations & Scope of Verdict

The verdict covers the printed arithmetic of Table 1 and the cohort total in the Results. It does not cover the Table 2 burden estimates, the Discussion percentages, the 12-week sensitivity burdens in the Results, the individual-sequela burdens by age, race, sex and comorbidity, or any value shown only in a figure. Supplementary Tables 1 to 12 were not retrieved, so the sequela-level results are not examined. The verdict is REPRODUCED_CLEAN on the five sealed checks only, and the unsealed items above remain open for review.
