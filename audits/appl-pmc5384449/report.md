# Audit Report: How Important is Parental Education for Child Nutrition?

- Work ID: `appl-pmc5384449`
- Track: `applied-econ`
- DOI: `10.1016/j.worlddev.2017.02.007`
- PMCID: `PMC5384449`
- Journal: World development (2017)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc5384449`, jats_xml), cached as `PMC5384449_fullText.xml` and recorded in `source_snapshot.json`. The paper analyses 376,992 preschool children from 56 developing countries, drawn from Demographic Health Surveys (DHS), with height-for-age (HAZ) and stunting as outcomes. The audit used the printed text and tables, including the Table 9 list of countries and survey rounds. No value was read from a figure image, no supplementary file was in the cache, and no microdata were used.

## Audited Claims & Verbatim Quotes

- Introduction: "from 134 Demographic Health Surveys (DHS) for 376,992 preschool children from 56 developing countries".
- Table 2: six region rows with country counts of 2, 8, 8, 3, 4 and 32, and a total row of 56 countries and 376,992 children.
- Table 5: sample sizes 74,154 and 302,838 by stunting burden, and 158,138 and 208,691 by education quality.
- Table 9: each country's total and the size of each survey round, for example Guatemala 6,526.
- Results text on Table 6: "predicted to have HAZ scores 0.47 standard deviations larger".
- Results text on Table 5: "with the division set at stunting levels of 30%".
- Figure 1 note: "Regional groups are World Bank classifications".

Each quote was extracted with `desk.py quote`; the full locators are in `proof.json`.

## Deterministic Forensic Verification

Twenty-five checks are sealed. Nine are findings and sixteen reproduce.

Findings:

| Check | Printed values | Result |
| --- | --- | --- |
| chk-3 | Table 2 region country counts against the total of 56 | Sum is 57 |
| chk-14 | Latin America & Caribbean sample 84,015 (N = 8) | Its nine Table 9 countries sum to 90,541, a gap of 6,526 |
| chk-15 | Sub-Saharan Africa sample 179,779 (N = 32) | Its 30 Table 9 countries sum to 173,253, a gap of 6,526 |
| chk-20 | Benin total 7,731 | Survey rows sum to 12,788; the 2012 row (5057) is printed twice |
| chk-21 | Kenya total 7,339 | Survey rows sum to 10,098; the 2009 row (2759) is printed twice |
| chk-22 | Madagascar total 5,462 | Survey rows sum to 8,114; the 2009 row (2652) is printed twice |
| chk-23 | 134 surveys in the text | Table 9 lists 126 distinct surveys (129 rows with the three repeats) |
| chk-24 | South Asia effect of 0.47 in the text | Table 6 prints 0.375 |
| chk-25 | 30% stunting threshold in the text | Tables 2 and 5 print 25% |

The two region gaps are equal and opposite, and both equal the Table 9 count for Guatemala. That is the pattern expected if Guatemala's children were counted with Sub-Saharan Africa instead of Latin America. The paper does not say this, so it is recorded as a numerical match.

Checks that reproduce: the Table 2 region samples and burden samples sum to 376,992 (chk-1, chk-2); the Table 5 burden split sums to 376,992 (chk-5); the Table 5 education-quality split reconciles once the excluded region is counted (chk-4); the Table 9 countries reproduce the Middle East & North Africa, South Asia, and Eastern Europe & Central Asia samples (chk-16 to chk-18); the 56 country totals sum to 376,992 (chk-19); and the sample-weighted averages of the region and burden means reproduce the printed totals for HAZ, stunting, maternal education and paternal education (chk-6 to chk-13).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Moving Guatemala to Latin America closes both region samples exactly. It would give Latin America nine countries. Sub-Saharan Africa would keep 30 countries in Table 9, so its printed count of 32 would still be one above the 31 obtained with Guatemala included. The country-count excess of one in chk-3 therefore sits in the Sub-Saharan Africa row if Guatemala is counted there. The printed Middle East & North Africa count of 3 is supported by Table 9 (Egypt, Jordan and Morocco).

The Table 5 education-quality split sums to 366,829, which is 10,163 below the full sample. Table 2 prints 10,163 children for Eastern Europe & Central Asia. The Figure 3 note says that region is excluded from the maternal literacy measure "because there are very few mothers who have only completed a few years of primary schooling". Table 5 uses that same measure to define quality. The gap is therefore treated as explained, although the Table 5 note does not repeat the exclusion.

The allowed gap for the weighted means is 0.01 for two-decimal totals. The largest observed gap is 0.0066 (chk-10).

## Falsification Checks & Alternative Explanations

- **Region membership.** The paper states that its regions follow World Bank classifications, which place Guatemala in Latin America and the Caribbean. The other four regions match Table 9 exactly under the same classification.
- **Repeated survey rows.** Two surveys of one country in one year with the same sample size would also produce repeated rows. The country totals rule this out, because each total is met only when the repeated row is counted once.
- **Survey count.** Table 9 might omit some surveys. Its country totals already account for all 376,992 children, so no children are left for further surveys.
- **South Asia effect.** The text might describe a different model. It cites the Table 6 regional results, and the other two values in the same sentence (0.25) agree with Table 6 to within 0.01.
- **Stunting threshold.** The text might describe an earlier split. Only one pair of sample sizes is printed, under the 25% heading.
- **Sampling weights.** The paper does not state a weighting rule for the Table 2 means. Sample-size weighting reproduces every total, which is consistent with unweighted means.

Other items examined: the four Table 6 samples sum to 356,155, and the remaining 20,837 children equal the East Asia and Eastern Europe & Central Asia samples, which Table 6 does not show. The Table 8 reductions for girls and boys differ from the both-sexes value by 0.01 in two columns, which is within the rounding of three printed values. Tables 3 to 6 print no confidence intervals, t statistics or p values, so their significance marks were not tested.

## Limitations & Scope of Verdict

The verdict covers printed counts, means and two text-to-table comparisons. It does not test the regression coefficients, which need the DHS microdata. The main full-sample regressions in Table 3 use all 376,992 children and do not depend on region assignment. The Table 6 regressions for Latin America and Sub-Saharan Africa use the two affected samples. Guatemala's count is 7.8% of the printed Latin America sample and 3.6% of the printed Sub-Saharan Africa sample. The effect on those coefficients cannot be computed from printed values, so the headline impact is marked unclear.
