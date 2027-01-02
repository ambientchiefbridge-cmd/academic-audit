# Audit Report: Tobacco and nicotine product use patterns and trends among United States youth and young adults (2021-2024).

- Work ID: `nutr-pmc13370811`
- Track: `nutrition-epi`
- DOI: `10.1016/j.pmedr.2025.103284`
- PMCID: `PMC13370811`
- Journal: Preventive medicine reports

## Target Work & Canonical Source Anchors

The paper reports past 30-day use of e-cigarettes, combustible tobacco products and oral nicotine pouches among United States residents aged 15 to 24, from a repeated online tracking survey run in 2021, 2022, 2023 and 2024. The main sample is N = 24,649 (unweighted). The 2024 sociodemographic analysis uses N = 6,367. The canonical source is the PubMed Central JATS XML record `pmc_pmc13370811` (`jats_xml`), retrieved from the NCBI E-utilities efetch endpoint (SHA-256 `17088e0d96410783abd738d974354a3897409320dda54086595fb5510c55bbdc`). All three tables were read from that XML. Two joinpoint figures were not read as data. Supplemental Table 1 was not retrieved, so no check depends on it.

## Audited Claims & Verbatim Quotes

Four groups of printed numbers were audited.

1. Table 1 group counts for each year, and the row totals, against the printed year totals and the printed total sample. The table note reads: "N = unweighted frequency. % = weighted proportions."
2. Table 2 race and ethnicity counts for each usage group in 2024, against the printed group totals, and the printed usage-group rows against the Total Sample column. The Methods state that the 2024 analysis covers participants "who were not missing on any sociodemographic information."
3. Table 3 odds ratios and 95% confidence intervals, checked for whether each estimate lies inside its interval and whether its log-scale interval midpoint matches the printed value within rounding.
4. Text statements that restate table values (the usage-group percentages in the Total column, the sociodemographic shares in the 2024 sample, and the odds ratios quoted in the Results). Each restated value was compared with its table cell and matched.

Quoted table rows used as source locators are reproduced in `proof.json` exactly as the cached XML prints them. The Table 2 locator includes the Overall Sample row (1732 for the dual use of e-cigarettes and combustible tobacco column) and the race and ethnicity rows (987, 241, 421 and 77 in that column; 181, 293, 26, 241, 31, 62 and 109 in the Black row).

## Deterministic Forensic Verification

Count sums were run through the supplement_conservation denominator kernel with declared missing or excluded counts set to 0. The paper states that the 2024 sample has no missing sociodemographic information, and it prints no missing or excluded count for the usage groups. Odds ratios were run through the table_ratio_and_subgroup log-ratio kernel.

Rows run: 57 count sums (Table 1: 5 columns and 8 rows; Table 2: 32 block-by-column sums and 12 row sums). Passed: 53. Failed: 4. Sealed as FINDING_CONFIRMED: the 4 failing sums (checks chk-1 to chk-4). Not sealed: the 53 passing sums, which are count-only and not substantive on their own.

Rows run: 48 odds ratios (Table 3, six outcome models, eight printed rows each). Passed: 48. Sealed: 10 passing log-ratio checks (chk-5 to chk-14), the maximum per table and check type. The 38 remaining passing odds ratios were run but not sealed.

| Check | Table and row | Printed total | Sum of printed parts | Gap | Verdict |
|---|---|---|---|---|---|
| chk-1 | Table 2, race and ethnicity, dual ECIG+CTP column | 1,732 | 987 + 241 + 421 + 77 = 1,726 | -6 | FINDING_CONFIRMED |
| chk-2 | Table 2, Black/African American row | 949 | 181 + 293 + 26 + 241 + 31 + 62 + 109 = 943 | -6 | FINDING_CONFIRMED |
| chk-3 | Table 1, 2021 column | 6,169 | 6,196 | +27 | FINDING_CONFIRMED |
| chk-4 | Table 1, group rows against Total Sample | 24,649 | 24,676 | +27 | FINDING_CONFIRMED |

The Table 2 cells for the other six usage groups reconcile in every race and ethnicity, gender, age and financial block. The Table 2 age, gender and financial blocks reconcile in all seven usage-group columns. The Table 2 overall row sums to 6,367. The 2022, 2023 and 2024 columns of Table 1 reconcile exactly.

Printed odds ratios: the log-scale midpoint of each interval matches its printed value within rounding for all 48. Every estimate lies inside its own interval. The Results text quotes 19 odds ratios with intervals; each matches its Table 3 cell.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 2, dual use of e-cigarettes and combustible tobacco, race and ethnicity block. The column total printed is 1,732 and the four race cells sum to 1,726. The Black/African American row total printed is 949 and its seven cells sum to 943. The two mismatches share one cell. If that cell read 247 instead of 241, both sums would close. The value 247 is derived from the printed totals: 949 minus the other six Black-row cells (702) is 247, and 1,732 minus the other three race cells in that column (1,485) is 247. The printed percentage for that cell (14.4) is a weighted proportion and cannot be used to recover an unweighted count. The change from 241 to 247 alters only the units digit.

Table 1, 2021 column. The seven printed group counts sum to 6,196 against a printed total of 6,169. The row totals sum to 24,676 against the printed grand total of 24,649. Both gaps are 27. The printed 6,169 and the sum 6,196 differ by a swap of the last two digits. All seven group rows add correctly across the four years, and the printed grand total equals the sum of the four printed year totals. A swapped digit pair in the 2021 total, carried into the grand total, would therefore explain both gaps. On that reading the sample would be 24,676 (derived), and chk-4 follows from chk-3. The paper does not confirm this, so it is offered as the simplest explanation and not as a corrected value.

Sensitivity to missing data. The paper states that the 2024 sample has no missing sociodemographic information, so the declared missing count is 0 for Table 2. No missing or excluded count is printed for the usage groups, and a declared count would have to be inferred from the same sums, which was not done.

Sensitivity to the test used for the chi-square statements. The paper reports chi-square p-values below 0.001 for all four sociodemographic comparisons. These were recomputed on the unweighted 2024 counts: gender p = 6.8e-86, race and ethnicity p = 5.2e-47 (with 241) and 1.1e-46 (with 247), financial p = 3.3e-25, age p = 2.2e-14. The paper does not state its test or weighting, so these values are recomputations and are not sealed.

## Falsification Checks & Alternative Explanations

For each sealed finding the required falsification fields were checked. Supplement and table footnotes were read. Table 2's note states that N is an unweighted frequency and % is a weighted proportion. Table 1's note carries the same statement. Neither footnote explains a gap in counts. The Methods state that participants were categorized into the seven usage groups, so the groups are intended to partition the sample.

Alternative explanations considered. Weighting does not apply to counts, because the notes state that N is unweighted. Missing data cannot account for the race and ethnicity gap, because the paper states no sociodemographic values were missing. For the Table 1 gaps, missing or excluded cases would reduce a sum, but the group sums here exceed their totals, so missing data cannot explain them. Overlapping usage groups would also inflate a sum, but the Methods define the groups as mutually exclusive categories of each participant. A transcription error in the source markup cannot be excluded from the XML alone, and the findings describe the printed values as they appear in the cached XML.

Unsealed items, with reasons:

- Eleven count and percentage pairs in Table 1 (for example 1,445 of 6,169 printed as 23.3%; the division gives 23.4%). The percentages are weighted proportions according to the table note, and the weights are not printed, so they cannot be recomputed from unweighted counts.
- Table 2 block percentages. They are weighted in the same way, so they are not testable.
- The chi-square p-values reported in Table 2 as below 0.001. The test and weighting are not stated. The unweighted recomputation is reported above and is not a finding.
- The joinpoint quarter-year percentage changes (14.75% and 6.82%) in the Abstract and Results. The joinpoint model, weights and variance method are not printed.
- The group percentages in the 2021 column and in the Total column of Table 1 each sum to 100.2. Seven rounded values can differ from 100 by at most 0.35, so this is within rounding.

## Limitations & Scope of Verdict

The verdict covers only the internal arithmetic of the printed tables and the printed odds ratio intervals. It does not test the survey microdata, the survey weights, the joinpoint analysis, or the supplement. The four sealed findings are count-level mismatches. None of them affects a statement the Abstract or Results make about prevalence ranking, the sociodemographic direction of association, or the odds ratios. The overall verdict is FINDING_CONFIRMED because of the four kernel failures. The headline impact is recorded as does_not_affect_headline with the reasons above. The reader should treat the four cells as printed values that do not reconcile with their printed totals until the source is checked against the published table.
