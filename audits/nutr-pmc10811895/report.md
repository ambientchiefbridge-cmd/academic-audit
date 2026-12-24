# Audit Report: The role of stigma in cannabis use disclosure: an exploratory study.

- Work ID: `nutr-pmc10811895`
- Track: `nutrition-epi`
- DOI: `10.1186/s12954-024-00929-8`
- PMCID: `PMC10811895`
- Journal: Harm reduction journal

**Correction (2026-12-23):** this audit was first published as reproducing cleanly; three percentages and one standard deviation that conflict with other printed values are now sealed as confirmed findings. The first version had listed them only in prose. The eighteen reproduced checks are unchanged.

## Target Work & Canonical Source Anchors

The article is a 2024 survey study in Harm Reduction Journal on stigma and the disclosure of cannabis use to healthcare providers. It analysed 249 US adults who use cannabis. The canonical source is the PMC JATS XML recorded in `source_snapshot.json`. The audit used Tables 1, 2, 4, 5 and 6 and the Results text.

## Audited Claims & Verbatim Quotes

The audit tested whether printed counts and percentages agree in Tables 1, 2 and 4, whether three chi-square p values follow from their statistics, and whether the text agrees with the tables. The four passages with discrepancies are:

- Results text: "with 77.5% (193/245) stating “sometimes” or “always.”"
- Table 4: "Comfort level with healthcare provider 104 (42.5%)", under n = 245
- Table 2: 35 respondents (18.0%) using 20 to 30 mg of THC daily, under n = 195
- Results text: "Internalized stigma was the least encountered stigmatization experience captured among the four domains (mean = 8.62 ± 1.27)." Table 6 prints "Internalized stigma 6 30 8.62 ± 4.37 .1462"

The Methods state: "Associations between categorical variables were assessed using Chi-squared or Fisher’s exact tests."

## Deterministic Forensic Verification

Four checks confirm a discrepancy.

1. Overall disclosure (`chk-text-disclosure-pct`). 193 of 245 is 78.8 percent, against the printed 77.5. Table 4 gives 46.1 percent for "Always" and 32.7 percent for "Sometimes", which also sum to 78.8.
2. Comfort level (`chk-t4-comfort-pct`). 104 of 245 is 42.449 percent, which rounds to 42.4, against the printed 42.5. The text repeats 42.5.
3. Daily THC (`chk-t2-thc-daily-pct`). 35 of 195 is 17.949 percent, which rounds to 17.9, against the printed 18.0.
4. Internalized stigma (`chk-internalized-stigma-sd`). The text gives a standard deviation of 1.27 and Table 6 gives 4.37, with the same mean of 8.62.

Eighteen checks reproduce. Fifteen cover the category counts and percentages in Tables 1, 2 and 4. Three cover chi-square p values: household income (16.5 on 8 degrees of freedom, p = .04), duration of use (13.6 on 6, p = .03) and known CBD amount (16 on 6, p = .01).

## Counterfactual Mechanism & Sensitivity Analysis

![Printed values compared with recomputed values](diagrams/mechanism.svg)

The printed 77.5 percent equals 193 of 249, the full sample. The sentence itself gives 245 as the denominator, and four respondents are missing from this question. With the printed denominator the share is 1.3 percentage points higher, so the article slightly understates how many respondents disclose their use.

The two smaller differences are 0.1 point each. Both would arise from rounding twice: 42.449 becomes 42.45 and then 42.5, and 17.949 becomes 17.95 and then 18.0. Direct rounding to one decimal gives 42.4 and 17.9.

## Falsification Checks & Alternative Explanations

A different denominator was tested for each percentage. It accounts for how 77.5 may have been calculated, but the article prints 193/245 beside it, so the printed fraction and percentage disagree. For the other two, the remaining categories in the same group reproduce with the stated denominators of 245 and 195, so no other denominator is indicated. Adjusting percentages to sum to 100 was considered. The THC percentages already sum to 100.0 with 17.9, so that does not explain the 18.0.

For the stigma score, a standard error was considered in place of a standard deviation. With 234 respondents it would be about 0.29, which does not match 1.27. The text describes no subgroup.

Three further items carry no verdict. Table 5 prints p = .0389 for household income, while the statistic in the text gives about 0.036. The Methods allow either chi-square or Fisher tests, and Table 5 does not say which was used. The p values for anticipated and total stigma differ somewhat from those implied by their printed intervals, but the interval method is not stated. All of these remain below .05.

## Limitations & Scope of Verdict

The findings concern descriptive values. They do not alter the reported associations between stigma and disclosure or the conclusions of the article. The audit did not refit the ordinal logistic models, because the individual responses are not public. The three supplementary Word files were not opened. The survey used a convenience sample, and this audit does not assess how well it represents people who use cannabis.
