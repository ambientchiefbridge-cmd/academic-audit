# Audit Report: Trends in antenatal care visits and associated factors in Ghana from 2006 to 2018.

- Work ID: `nutr-pmc8783507`
- Track: `nutrition-epi`
- DOI: `10.1186/s12884-022-04404-9`
- PMCID: `PMC8783507`
- Journal: BMC pregnancy and childbirth

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc8783507`, SHA-256 `eb910e39eaaee714a72e6073e45bcda68749a9c7d513b71fa9972e11b794d007`). The paper analyses women aged 15 to 49 from three waves of the Ghana Multiple Indicator Cluster Survey (2006, 2011 and 2017-2018). The printed totals are 1456, 2873 and 3466, which sum to 7795 women. The outcome is antenatal care (ANC) visits in three categories: fewer than 4, 4 to 7 and 8 or more. Table 1 gives counts and percentages by subgroup for each wave, Table 2 gives unadjusted multinomial relative risk ratios (RR) with 95% confidence intervals, and Table 3 gives adjusted relative risk ratios (ARR).

The supplementary Additional file 1 (a Poisson trend regression on year) was not retrieved. The survey microdata were not downloaded, so survey weights and unrounded counts could not be checked.

## Audited Claims & Verbatim Quotes

The quotes below were taken from the cached JATS text with the desk quote tool and are reproduced as printed.

- Table 1, 2006 total: "Total 1456 (100)"; 2011 total: "2873 (100)"; 2017-2018 total: "3466 (100)".
- Table 1, 2006 ANC overall: "389 (26.7) 717 (49.2) 350 (24.1)".
- Table 1, 2011 ANC overall: "384 (13.4) 1436 (50.0) 1053 (36.6)".
- Table 1, 2017-2018 ANC overall: "519 (15.0) 2031 (58.6) 915 (26.4)".
- Table 1, 2006 wealth block: "Poorer 347 (23.9)".
- Table 1, 2011 education block: "1007 (35.0)" (junior high school row).
- Table 1, 2017-2018 region block, Upper East row: "112 (3.3)".
- Table 2, 2006 column, Upper West row, 8+ category: "0.34** [0.1, 0.6]".
- Results text: "the proportion of mothers achieving adequate antenatal care (4 to 7 antenatal care visits) increased from 49.3% in 2006 to 49.98% in 2011 to 58.61% in 2017-2018."
- Results text: "women with secondary or higher education ... consistently had at least three times higher proportion of optimal ANC attendance compared to women without education/pre-primary education."
- Results text: "The proportion of urban women who had optimal ANC attendance ... was consistently at least twice as high compared to rural women."
- Methods: "The GMICS predefined survey weights for the differential probability selection of sample were accounted for with the Taylor linearization technique."

## Deterministic Forensic Verification

Five checks are sealed. Three are passing contingency checks that reproduce the overall ANC percentages from the printed counts (REPRODUCED_CLEAN). Two fail and are sealed as FINDING_CONFIRMED.

Sealed failures:
- Table 2, 2006, Upper West, 8+ visits: RR 0.34 with 95% CI 0.1 to 0.6. The log-scale midpoint of the interval is 0.245. With half a unit of rounding on each limit it lies between 0.166 and 0.312, so 0.34 is too high for the interval printed beside it. The estimate is inside the interval; its position is what does not fit.
- Table 1, 2017-2018, Upper East: 112 (3.3). The count gives 112/3466 = 3.23 percent, which prints as 3.2. If both numbers are rounded weighted counts, the share can reach 3.246 percent at most, which also prints as 3.2.

Ratio intervals. All 308 estimates with an interval in Tables 2 and 3 were tested the same way, with half a unit of rounding on every printed number. The other 307 are consistent. Stars and intervals also agree in every cell, apart from limits printed as 1.0 where one decimal cannot settle the question.

Count sums, unsealed. Five sums miss the printed total by one: 2006 region (1457 against 1456), 2011 age (2874 against 2873), 2011 region (2872 against 2873), 2017-2018 age (3465 against 3466) and 2017-2018 overall ANC (519 + 2031 + 915 = 3465 against 3466). The Methods say that the survey weights "were accounted for" before they describe the frequencies and percentages in Table 1. Weighted counts are not whole numbers, and rounding each one separately can move a sum by one. A one-unit gap is therefore expected from the stated method and does not show an error.

Count and percentage pairs, unsealed. Twelve more cells miss by a few hundredths of a point when the printed whole numbers are divided: 2006 Poorer 347 (23.9) and 350 (24.1); 2011 Volta 214 (7.5), JHS 1007 (35.0), Richest 530 (18.5), Rural 1659 (57.8) and 1053 (36.6); 2017-2018 age 25-34 1634 (47.2), Urban 1464 (42.3), Double 660 (19.1) and Upper West 88 (2.6); and the text's 58.61 percent for 2031 of 3466. All twelve fit once the count and the total may each be up to half a unit from the printed whole number. Upper East is the only cell that still misses, which is why it is sealed.

Row percentages, unsealed. Table 1 prints the share of each subgroup with fewer than 4, 4 to 7 and 8 or more visits, without counts. These are weighted, so whole-number tests do not apply. Three rows do not come close to 100: 2011 previous child loss, yes (18.0, 5.4 and 28.7, sum 52.1); 2011 richest (1.5, 50.0 and 36.6, sum 88.1); and 2006 double parity (20.6, 50.6 and 21.5, sum 92.7). Two more miss by about one point: 2011 secondary and above (100.8) and 2017-2018 Volta (101.0). No kernel check tests a sum of percentages without counts, so these are reported here only.

Text against table. The Results give the 2006 adequate share as 49.3%, while Table 1 prints 49.2%; the gap equals the two half-units. Three statements about ratios are not borne out by Table 1. Secondary or higher education is said to have at least three times the optimal share of no education in every wave, but 2017-2018 gives 45.2/15.8 = 2.86. The richest are said to have at least three times the share of the poorest, but 2011 gives 36.6/13.1 = 2.79 and 2017-2018 gives 45.5/16.2 = 2.81. Urban women are said to have at least twice the share of rural women, but 2011 gives 1.85 and 2017-2018 gives 1.89. No kernel check tests a ratio of two percentages, so these are listed without a sealed verdict.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the ratio, the estimate of 0.34 would fit its interval if the lower limit were about 0.2 (0.34 squared over 0.6 is 0.19) or the upper limit about 1.2 (0.34 squared over 0.1 is 1.16). An estimate of about 0.25 would fit the limits as printed. The paper prints none of these values, so the source does not show which number is wrong. This is also one of the few Table 2 estimates printed to two decimals. The printed two stars are compatible with the interval once the limits are allowed their rounding.

For the Upper East cell, a count of 113 would give 3.26 percent and print as 3.3. The ten region percentages in that column sum to 100.0 with 3.3 and to 99.9 with 3.2.

Derived values in this section are computed from printed counts, totals and limits. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Survey weighting is the main alternative explanation, and it was applied to every result. It accounts for the five one-unit sums and the twelve small percentage gaps, so those are unsealed. It does not account for the two sealed items. A weighted count that prints as 112 over a weighted total that prints as 3466 cannot exceed 3.246 percent. A design-based confidence interval for an exponentiated coefficient uses a different standard error and a t reference, but it is still symmetric around the estimate on the log scale.

For the ratio, the paper names STATA version 14 and robust multinomial logistic regression, and describes no asymmetric, profile-likelihood or bootstrap interval. Coarse rounding of the limits was allowed for in full and does not reach 0.34. The same test passes for the other 307 estimates, which are printed the same way.

For the Upper East cell, the percentage may have been raised by a tenth so that the column sums to 100. The paper does not state such an adjustment, and other columns in Table 1 do not sum to exactly 100.

Neither sealed item bears on the rise in adequate and optimal attendance or on the adjusted associations for education, health insurance, wealth and Upper East residence. The headline impact is recorded as none.

## Limitations & Scope of Verdict

The verdict covers only the printed values in the cached JATS full text. The supplementary trend file, the survey weights and the microdata were not retrieved, so no check uses unrounded weighted values. The explanation by weighted rounding is an inference from the stated method and from how well it fits the printed cells; the paper does not say so directly. The text ratio claims and the row percentages are reported without a sealed verdict because no kernel check covers them. Tables 2 and 3 were tested for internal consistency of each estimate with its interval and stars, not by refitting the models. This verdict does not judge the study's causal interpretation or its policy recommendations.
