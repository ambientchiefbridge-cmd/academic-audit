# Audit Report: The impact of physician migration on mortality in low and middle-income countries: an economic modelling study.

- Work ID: `appl-pmc7042584`
- Track: `applied-econ`
- DOI: `10.1136/bmjgh-2019-001535`
- PMCID: `PMC7042584`
- Journal: BMJ Global Health (2020)

## Target Work & Canonical Source Anchors

The target is an economic model of the annual cost of excess mortality from physician emigration out of 125 low and middle-income countries (LMICs). The model multiplies a value of statistical life, adjusted by country income, by the number of lives saved per physician and by the number of physicians abroad, and it runs a 10 000-iteration Monte Carlo simulation. The canonical source is the PMC JATS full text. Its supplementary appendix (tables 1 to 4) was not retrieved, so the country-level figures it contains are not checked here.

The source anchor is `pmc_pmc7042584` (`jats_xml`), as recorded in the sealed source snapshot for this bundle.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1: counts of countries, population, physicians and physicians abroad by WHO region and World Bank income group, with the physicians-abroad share in parentheses. The printed totals are 125 countries, 6 345 003 physicians and 259 454 physicians abroad. The Methods define P as the number of physicians in a country and PA as the number of physicians abroad, so the share is PA / (P + PA).

Claim 2, Table 2: annual cost in million US$, the percentage of gross national income (GNI), and the cost per physician per year, each with a median and 95% interval. The printed total is 15 855 million US$ (3384 to 38 245).

Claim 3, Results text: "$15.86 billion (95% CI $3.38 to $38.25)" and "0.057% (95% CI 0.012% to 0.138%) of total LMIC GNI". The Results also state that lower middle-income countries account for 67% of total cost.

## Deterministic Forensic Verification

Four checks were sealed, all on Table 1. Two are count sums for the quantities behind the printed shares, and two test the printed total GNI per capita:

- chk-1 (REPRODUCED_CLEAN): physicians by region sum to the printed total of 6 345 003. Derived by addition: 189 157 + 1 110 361 + 552 434 + 1 161 351 + 1 064 199 + 2 267 501 = 6 345 003.
- chk-2 (REPRODUCED_CLEAN): physicians abroad by region sum to the printed total of 259 454. Derived by addition: 24 166 + 39 421 + 49 484 + 45 596 + 80 437 + 20 350 = 259 454.

- chk-3 (REPRODUCED_CLEAN): GNI per capita of the six WHO regions, weighted by the printed populations, gives 9271.19 (derived) against the printed total of 9271.
- chk-4 (REPRODUCED_CLEAN): the same test over the three income groups gives 9271.09 (derived) against 9271. The regions and the income groups divide the same 125 countries in two different ways, so the two tests use different inputs.

Also derived by hand, not sealed: the country counts (45 + 23 + 12 + 20 + 10 + 15 = 125, and 28 + 48 + 49 = 125), the population totals (both groupings give 6 084 608 930), and the physicians-abroad totals for income groups (5204 + 137 976 + 116 274 = 259 454).

The nine printed shares were recomputed by hand as PA / (P + PA) and reproduce at their printed decimals: Africa 11.33 (printed 11.3); Americas 3.43 (3.4); Eastern Mediterranean 8.22 (8.2); Europe 3.78 (3.8); Southeast Asia 7.03 (7.0); Western Pacific 0.89 (0.9); low income 11.07 (11.07); lower middle income 6.29 (6.29); upper middle income 2.66 (2.66); total 3.93 (3.93). These shares are not sealed as contingency checks because the printed counts use a space as the thousands separator, which the gate cannot bind.

Table 2 cost sums were checked by hand. The six regional costs sum to 15 855 million (6425 + 1079 + 3468 + 434 + 3804 + 645), and the three income groups sum to the same total (936 + 10 582 + 4337). The regional lower limits sum to 3 385 and the upper limits to 38 245, against printed totals of 3 384 and 38 245. Limits are not additive in general, so this is not a finding. These count-only sums are not sealed.

Table 2 cost per physician was checked by hand against the total cost divided by physicians abroad from Table 1. The printed values are 4 to 16 percent higher than the derived values, for example 293 printed for Africa against 265.9 derived, and 208 printed for low-income countries against 179.9 derived. The paper does not state its denominator for this column, so the difference is unsealed: no kernel check can test a base that is not printed.

Table 2 percentages of GNI were checked by hand. Population-weighted GNI per capita from Table 1 averages to 9271.19, matching the printed 9271, so the Table 1 per-capita column is population-weighted. Multiplying each region's population by its per-capita value gives a total GNI of about 56.4 trillion PPP dollars. Dividing the printed total cost of 15 855 million by that gives 0.028%, against a printed 0.057%. The regional ratios between printed and derived values are not constant (Africa 2.14, Americas 1.56, Eastern Mediterranean 2.68, Europe 2.07, Southeast Asia 3.24, Western Pacific 1.61). The paper does not state which GNI basis it uses, so these values are not sealed.

Text against tables: the Results value "0.26% (95 CI 0.06% to 0.61%)" for low-income countries matches the table value 0.258% (0.064% to 0.609%) at the printed precision. The Africa value 0.370% (0.091% to 0.888%) matches exactly. The lower middle-income share of 67% of total cost is 10 582 / 15 855 = 66.7% (derived), which rounds to 67. The abstract value of US$15.86 billion matches 15 855 million, and the interval $3.38 to $38.25 billion matches 3 384 to 38 245 million at half-unit rounding; the unit change means no matched check was sealed.

Leads from the automated screen: none for count or percentage pairs and none for estimates against their intervals.

Counts: rows run by hand, 9 Table 1 shares, 10 Table 2 cost-per-physician rows, 10 Table 2 percent-of-GNI rows, 6 text values. Rows sealed: 4 checks covering 12 Table 1 count values and 9 pairs of population and GNI per capita. No defect was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed checks show that the Table 1 counts reconcile and that the printed shares use the same base. Each printed share is PA divided by the sum of P and PA. The two open items are the cost-per-physician column, whose denominator the paper does not state, and the percent-of-GNI column, whose GNI basis it does not state. Under the PPP per-capita base derived from Table 1, the total share would be 0.028%; the printed 0.057% corresponds to a base of about 27.8 trillion dollars (derived: 15 855 million / 0.057%). The two bases differ by about a factor of two, consistent with a nominal rather than PPP GNI, but the paper does not say which it used.

Sensitivity values quoted in the Results (US$49.5 billion with IE set to 1.0, and US$30.5 billion with the OECD base VSL) are not in any table and were not checked.

## Falsification Checks & Alternative Explanations

The Table 1 counts were tested against their printed totals and against both groupings (regions and income groups), and both reconcile exactly. The shares were tested against both PA/(P+PA) and against PA/P; only PA/(P+PA) reproduces the printed shares. This follows the Methods formula, which uses P + PA as the physician total.

For the cost-per-physician column, alternative denominators were tested: physicians abroad from Table 1 (printed values 4 to 16 percent higher), and the country physician totals (which give values far above the printed ones). Neither matches. The paper's own formula for the cost, a sum of value of statistical life times lives saved times physicians abroad, uses medians drawn from distributions, so a ratio of printed medians is not expected to equal the ratio of total cost to physicians abroad. This is why the column is reported as unsealed.

For the percent-of-GNI column, the GNI basis was tested two ways: PPP per-capita times population from Table 1 (0.028%), and a half-scale base (about 0.057%) that would correspond to a nominal GNI. The paper does not state which base was used, so the difference is unsealed: it depends on a base the paper does not print, and no kernel check can test it.

Text-against-table differences are all within half-unit rounding. The abstract rounds $15.86 billion to "US$16 billion" in the Discussion, which is consistent with the table.

## Limitations & Scope of Verdict

The audit used the cached JATS full text. The supplementary appendix was not retrieved, so the country-level inputs and the per-country lives-saved figures were not checked. Figures 1 to 3 are images and were not read for values. The claim that 89% of the cost comes from under-five mortality is shown only in Figure 1 and was not checked.

The sealed verdict is REPRODUCED_CLEAN on two substantive checks, the population-weighted GNI per capita by region and by income group, and on two count sums, the Table 1 physician and physicians-abroad counts behind the printed shares. The shares themselves were recomputed by hand and reproduce, but they are not sealed because of the printed space separators. The cost-per-physician and percent-of-GNI columns are unsealed because their denominators are not stated in the paper. No defect is confirmed in this paper.
