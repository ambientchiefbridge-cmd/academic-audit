# Audit Report: Longitudinal associations of dispositional forgivingness with multidimensional well-being: a two-wave outcome-wide analysis in the Global Flourishing Study.

- Work ID: `psyc-pmc12823676`
- Track: `psych-behavior`
- DOI: `10.1038/s44184-026-00187-5`
- PMCID: `PMC12823676`
- Journal: Npj mental health research

## Target Work & Canonical Source Anchors

- `pmc_pmc12823676` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12823676&retmode=xml` (SHA-256: `a32d87de07ceee230262ab906f7b7e314905b17e2088ba2fcd0fea03d6550aee`)

The article is a preregistered two-wave longitudinal analysis of the Global Flourishing Study. Wave 1 (N = 207,919 across 23 countries) measured dispositional forgivingness, and Wave 2 (N = 128,868) measured 56 main well-being outcomes. Country-specific weighted regressions were pooled with random-effects meta-analysis. The checked material is the JATS full text: Table 1 (weighted sample characteristics), Table 2 (pooled associations) and Table 3 (E-values). The supplementary tables (S1 to S35) and the figures were not retrieved, so no value was taken from them.

## Audited Claims & Verbatim Quotes

Three groups of printed statements were tested.

1. Table 1 count blocks. Each block (forgivingness, year of birth, gender, education and country, for both waves) is checked against its printed N. The Wave 1 header prints "Wave 1 ( N = 207,919)" and "Always 61,254 (29.5%) 32,316 (25.1%)". The table note reads "Table is based on non-imputed data; cumulative percentages for variables may not add up to 100% due to rounding".
2. Results text against Table 1. The text states that the sample had "9–15 years of education (57%)" and that "The most common age group was 30–39 years (20%)". Table 1 prints "9–15 years 116,015 (55.8%)" and "1983–1993 (current age: 30–39 years) 40,297 (19.4%)" for Wave 1.
3. Other text figures that can be recomputed from Table 1 or Table 2, including attrition, country shares, the male share, and the E-value ranges in Table 3.

## Deterministic Forensic Verification

Rows run: 10 Table 1 count blocks; 89 printed Table 1 percentages recomputed at their printed decimals, with 3 entries printed as "< 0.1%" left untestable; 4 text-to-table comparisons with a Table 1 counterpart; attrition and country-share claims; E-value spot checks. Rows sealed: 2 matched claim checks, both findings. No check was sealed as REPRODUCED_CLEAN.

Count sums (derived), not sealed because the gaps are inside rounding:

- Wave 1 forgivingness: 61,254 + 93,572 + 43,112 + 9,266 + 714 = 207,918, against N = 207,919. Difference −1.
- Wave 2 forgivingness: 32,316 + 61,616 + 28,600 + 5,874 + 461 = 128,867, against N = 128,868. Difference −1.
- Wave 2 year of birth: 3,445 + 12,684 + 19,538 + 20,495 + 21,996 + 24,641 + 12,309 + 13,760 + 1 = 128,869, against N = 128,868. Difference +1.

Table 1 is titled "Weighted Sample Characteristics", and the Methods say its statistics are weighted. Its counts are therefore weighted estimates printed as whole numbers, not tallies of people. Each printed count carries a half-unit of 0.5, so five cells can miss the total by up to 2.5 and nine cells by up to 4.5 (derived). A gap of 1 is inside both bounds, so these sums are not evidence of an error.

The other seven blocks sum exactly to their printed N: Wave 1 year of birth, gender, education and country, and Wave 2 gender, education and country. Each printed percentage in the ten blocks recomputes at its printed decimals.

Matched text claims:

- chk-4, education: the text gives 57 percent; Table 1 prints 55.8 percent for Wave 1 (116,015 / 207,919 = 55.80 percent, derived). The paragraph opens by placing these figures at Wave 1 and in Table 1. Difference 1.2 points against a combined half-unit tolerance of 0.55. Sealed as CLAIM_CONSISTENCY_MISMATCH, tier2.
- chk-5, age 30 to 39: the text gives 20 percent; Table 1 prints 19.4 percent (40,297 / 207,919 = 19.38 percent, derived). Difference 0.6 points against a tolerance of 0.55. Sealed as CLAIM_CONSISTENCY_MISMATCH, tier3.

Rows near a threshold or inconclusive:

- Male share: Table 1 prints 48.4 percent (100,661 / 207,919 = 48.41 percent, derived). The text gives 49 percent. Excluding the 386 missing respondents gives 48.50 percent, which rounds to 49. The text figure therefore depends on a denominator the paper does not state, and it is recorded as inconclusive rather than sealed.
- Attrition: 1 minus 128,868 / 207,919 gives 38.02 percent overall (derived). Tanzania's weighted attrition is 38.4 percent, which rounds to 38, so the text's count of 11 countries at or below 38 percent is consistent.
- Educational attainment E-value: Table 3 prints 1.00 for both Model 1 and Model 2 point estimates; the text starts the range at 1.01. The difference of 0.01 is inside the matched tolerance.

Matching values (checked by hand, not sealed): the country shares for the United States (18 percent), Japan (9.9), Sweden (7.2), Turkey (0.7), South Africa (1.3) and Hong Kong (1.4); overall attrition, China (8.9 percent) and Hong Kong (79.8 percent); the Table 2 values quoted in the Results text; the attenuation of orientation to promote good from 0.08 to 0.04; and the Forgivingness threshold of 1.13. The formula E = RR + sqrt(RR(RR − 1)) reproduces the Forgivingness row of Table 3 from its risk ratios (1.13 gives 1.51 and 1.10 gives 1.43, both derived).

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The two text values are the only failing rows. The three one-unit gaps in the weighted count sums are inside the rounding bounds given above.

For the education value, the printed Wave 1 share rounds to 56, not 57, at whole-percent precision. A base of about 205,300 or fewer would be needed for 57 (derived), which no reading of the sample supports. The printed Wave 2 share of 56.6 percent rounds to 57, so the text figure matches Wave 2. For the age value, a count of at least 40,545 people would be needed for 20 percent at whole-percent precision (derived); the printed count is 40,297, which is 248 fewer.

Neither text discrepancy touches the pooled associations reported in Table 2. Those estimates depend on the country-level models, which were not retrieved.

## Falsification Checks & Alternative Explanations

For the count sums, the alternative of independently rounded weighted counts was tested and it covers all three gaps, so no finding is recorded for them. The table note itself concerns only cumulative percentages.

For the education and age claims, the alternative denominators were tried. Excluding the 158 missing education respondents gives 55.84 percent, which still rounds to 56. Excluding the 18 missing year-of-birth respondents gives 19.38 percent, which still rounds to 19. The Wave 2 reading explains the education figure only if the sentence refers to Wave 2, which the text does not state. No subset of the printed sample reaches 20 percent without the additional respondents noted above.

The male share is the one claim where the denominator decides the outcome. It is recorded as inconclusive because the paper does not state the base.

The E-value checks used the formula above, which the paper does not name in the text. Its reference (VanderWeele and Ding) is the standard formula for risk ratios, and the Forgivingness row reproduces with it. The continuous-outcome conversions were not recomputed, because the paper does not state which conversion was used.

## Limitations & Scope of Verdict

The verdict covers the article's full text, Table 1, Table 2 as printed, Table 3 and the Results text. The supplementary tables and figures were not retrieved, and the country-level models behind Table 2 could not be recomputed, so the pooled estimates and the global p-values were not tested. Two checks were sealed, both findings. The overall verdict is FINDING_CONFIRMED on that basis. The headline impact is recorded as does_not_affect_headline, because the discrepancies sit in descriptive sample figures and not in the pooled associations that support the article's conclusions.
