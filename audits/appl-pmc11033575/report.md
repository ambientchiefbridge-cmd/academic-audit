# Audit Report: A Patchy Prohibition: Product and Flavor Substitution After the Food and Drug Administration's Prioritized Enforcement Policy on Flavored E-cigarettes.

- Work ID: `appl-pmc11033575`
- Track: `applied-econ`
- DOI: `10.1093/ntr/ntad212`
- PMCID: `PMC11033575`
- Journal: Nicotine & tobacco research : official journal of the Society for Research on Nicotine and Tobacco

## Target Work & Canonical Source Anchors

- `pmc_pmc11033575` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11033575&retmode=xml` (SHA-256: `d46734c050b34f96d7076bff639165bdc1d8cc6d6f9850070d1d8ed113cf3fbe`)

The paper reports U.S. e-cigarette dollar sales from Nielsen retail scanner data, aggregated in 4-week periods from March 2017 to December 2021 and adjusted to January 2020 dollars. Its joinpoint analysis appears in Table 1 as 22 segment rows: 7 for overall sales, 7 for prefilled pod products and 8 for disposable products. Each row gives an average monthly percent change (AMPC), a 95% confidence interval and a p-value. The audited sources are the full text and Table 1 of the cached JATS XML. Supplementary files were not retrieved, and the Nielsen source data were not retrieved. Figures 1 to 3 were not used as evidence.

## Audited Claims & Verbatim Quotes

Five passages were bound to kernel inputs:

1. Results, prefilled pod paragraph: "to $307.7 million by their peak in August 2019", which gives prefilled pod sales in August 2019 as 307.7 (USD millions).
2. Prefilled Pod Sales by Flavor Category paragraph: "from $59.1 to $299.1 million", which gives prefilled pod sales for the window ending August 2019 as 299.1 (USD millions).
3. Results, disposable paragraph: AMPC 48.8 (95% CI 37.5, 61.0) for December 2019 to March 2020, AMPC 28.1 (22.0, 34.5) for March to May 2020, and AMPC 8.2 (4.3, 12.3) for May to August 2020. Each was matched to the corresponding Table 1 row.
4. Results, overall paragraph: AMPC 0.5 (0.4, 0.6) for the period after May 2020, matched to Table 1 overall segment 7.

The methods sentence "We analyze log-transformed sales, accounting for autocorrelated errors" was quoted as the methods reference for the four matched checks.

## Deterministic Forensic Verification

Five checks were sealed. One is a mismatch: chk-prefilled-level-aug2019 (claim_consistency, matched mode) finds that the two printed values for August 2019 prefilled pod sales differ by 8.6. Four are text-to-table matches that reproduce: chk-text-table-disp-seg3, chk-text-table-disp-seg4, chk-text-table-disp-seg5 and chk-text-table-overall-seg7.

Rows run and sealed, by category:

- Table 1 AMPC rows checked by hand: 22. Sealed: 0. The ratio kernel (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`) takes a ratio rather than a percent change, and 1 + AMPC/100 cannot be bound to a printed token. By hand, the log-scale midpoint of every printed interval reproduces its AMPC to within 0.006 percentage points, which is inside the combined rounding of the printed values.
- Table 1 p-values: 22 rows. The 16 printed as below .001 are consistent with the printed intervals. The six non-extreme rows were not sealed (see the unsealed list).
- Text-to-table AMPC matches: 4 run, 4 sealed, all reproduce.
- Prefilled August 2019 level comparison: 1 run, 1 sealed, mismatch.
- Percent-of-total shares checked by hand: 3. Sealed: 0 (see the unsealed list for why).
- Level sums checked by hand: 4 (307.7 + 8.7 = 316.4; 4.6 + 1.4 = 6.0; 32.1 + 26.4 = 58.5; 58.5 + 25.7 = 84.2). All four reproduce. Sealed: 0, because the flow mode rejects dollar units and the supplement conservation mode would need a unit conversion.
- Percent-change statements checked by hand: 8 numeric statements (item 9 below) and 3 qualitative ones ("more than four-fold", "nearly 99%", "over five-fold"). Sealed: 0, because no kernel mode takes two printed levels and returns a percent change. All 11 reproduce within the rounding bounds of their printed inputs.

Sealed checks:

| Check id | Kernel and mode | Verdict | Printed values compared |
|---|---|---|---|
| chk-prefilled-level-aug2019 | claim_consistency, matched | CLAIM_CONSISTENCY_MISMATCH | 307.7 (Results) against 299.1 (flavor section), prefilled pod sales, August 2019 endpoint |
| chk-text-table-disp-seg3 | claim_consistency, matched | REPRODUCED_CLEAN | AMPC 48.8 (37.5, 61.0) against Table 1 48.75 (37.46, 60.96) |
| chk-text-table-disp-seg4 | claim_consistency, matched | REPRODUCED_CLEAN | AMPC 28.1 (22.0, 34.5) against Table 1 28.08 (22.01, 34.46) |
| chk-text-table-disp-seg5 | claim_consistency, matched | REPRODUCED_CLEAN | AMPC 8.2 (4.3, 12.3) against Table 1 8.20 (4.26, 12.28) |
| chk-text-table-overall-seg7 | claim_consistency, matched | REPRODUCED_CLEAN | AMPC 0.5 (0.4, 0.6) against Table 1 0.53 (0.41, 0.64) |

Rows that miss or sit near a threshold, not sealed:

1. Mint share, August 2019. The text gives mint at 55% of pod-based sales. Using the printed values, 163.0 / 307.7 = 52.97% (derived; rounding bounds 52.95 to 53.00). Using the other printed August 2019 total, 163.0 / 299.1 = 54.497% (derived; rounding bounds 54.47 to 54.52), so the printed 55% is reachable at 299.1 and not at 307.7. The share therefore appears to use the flavor section total, which is the total already sealed as conflicting. The contingency kernel accepts integer counts only, and these values are printed in USD millions, so the row cannot be bound without a unit conversion.
2. Fruit share, August 2020. The text gives 70% of disposable sales. Using the printed values, 58.5 / 84.2 = 69.48% (derived; rounding bounds 69.38 to 69.58). The printed 70% is reached only at the upper edge of those bounds. The implied fruit count is 58.9 (derived: 70% of 84.2), against the printed 58.5. Not sealed, for the same unit reason.
3. Disposable share, August 2019. The text gives 2.7%. 8.7 / 316.4 = 2.75% (derived; bounds 2.73 to 2.77). Consistent. Not sealed, for the same unit reason.
4. Table 1 p-values, six non-extreme rows: overall segment 3 (printed .992), prefilled segment 3 (.445), prefilled segment 6 (.146), disposable segment 1 (.963), disposable segment 7 (.011) and disposable segment 8 (.885). The paper names no test, prints no standard error or test statistic, and states no degrees of freedom. A normal approximation from each printed interval gives .994, .456, .150, 1.000, .0093 and .880. A t distribution with 100 degrees of freedom reproduces disposable segment 7 (.0108) but not prefilled segment 6 (.153). No single choice reproduces all six. The footnote says the results were checked with permutation and Bayesian methods, so the test behind each printed p-value is not stated. Not sealed.
5. Date labels. The Results and the Figure 1 caption date the decline from August 2019. Table 1 starts the overall and prefilled decline segments on July 27, 2019. The four-week reporting periods are not dated in the paper, so this cannot be settled from printed values. Not sealed.
6. Previous peak. The text says total sales "surpassed their previous peak of $315.2 million per 4-week period" by May 2020. The printed August 2019 total is 316.4, and 307.7 + 8.7 = 316.4 (derived). The month and series of the 315.2 peak are not named, and the time labels do not match a text-to-text comparison, so no matched check fits. Not sealed.
7. AMPC 5.2% (95% CI 4.7, 5.8) for March 2017 to August 2019 overall. The paper says it is not shown in Table 1, and the period spans four Table 1 segments, so the value cannot be tested from printed inputs. Not sealed.
8. Estimate-inside-interval leads. The lead output flagged four text estimates as outside their intervals: 2.7 (1.4, 3.9), 48.8 (37.5, 61.0), 28.1 (22.0, 34.5) and 8.2 (4.3, 12.3). By hand, each printed estimate lies inside its printed interval, so these leads are not sealed. The cause of the lead flag was not determined.
9. Percent-change statements near rounding bounds. The printed 420% (59.1 to 307.7) gives 420.6% (derived; bounds 420.1 to 421.2), consistent. The printed 280% (8.7 to 32.9) gives 278.2% (derived; bounds 275.4 to 280.9), consistent. The printed 2300% (6.8 to 163.0) gives 2297% (derived; bounds 2279 to 2316), consistent. The printed 1766% (1.4 to 26.4) gives 1785.7% (derived; bounds 1717 to 1859), consistent. The printed 599% (4.6 to 32.1) gives 597.8% (derived; bounds 589 to 607), consistent. The printed 875% (6.0 to 58.5) gives 875.0% (derived), consistent. The printed 19% (7.3 to 8.7) gives 19.2% (derived), consistent. The printed 20.2% decline (316.4 to 252.4) gives 20.23% (derived), consistent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed values: prefilled pod sales of 307.7 (Results) and 299.1 (flavor section) at the August 2019 endpoint; disposable sales of 8.7 at the same endpoint; overall sales of 316.4 for August 2019. Derived values: 307.7 + 8.7 = 316.4, which reproduces the printed overall total exactly; 299.1 + 8.7 = 307.8, which does not. The kernel tolerance for the matched value is 0.1, the sum of half a unit at one decimal on each side, so the 8.6 gap is about 86 times that tolerance. Under the 299.1 reading, the printed 420% growth from 59.1 to the peak would instead be 406.1% (derived).

Sensitivity: rounding of the printed values moves the gap by at most 0.1, so the mismatch stands at every rounding. The text does not state which value the authors intended, and this bundle does not choose between them.

## Falsification Checks & Alternative Explanations

1. Different series or month. Both passages name the August 2019 endpoint of prefilled pod sales. The 299.1 passage belongs to the section that presents the same prefilled pod series by flavor (Figure 2 caption). No different series, month or adjustment is stated for either value.
2. Unclassified sales. The paper states that 99.9% of e-cigarette dollar sales were categorized as prefilled or disposable, so product type cannot explain the 8.6 gap. A total limited to products with a known flavor could be smaller than 307.7, and the paper prints no flavor coverage figure. The paper does not describe 299.1 that way: the sentence presents it as prefilled pod sales and starts from the same 59.1 as the Results total. This is the most plausible benign origin of the lower value, and it is not stated in the paper.
3. Adjustment basis. Both values are dollar sales adjusted to January 2020 CPI, per the Methods. The basis matches.
4. Overall identity. Table 1 footnote 2 defines the overall series as prefilled plus disposable. The printed August 2019 overall total (316.4) equals 307.7 plus 8.7. The 299.1 value does not reproduce it.
5. Headline dependence. The headline rests on the Table 1 growth rates and segment changes, which do not use these levels. Under both readings, prefilled sales rise to an August 2019 peak and total sales surpass the earlier level by 2020, so the headline direction holds either way. The impact is therefore recorded as not affecting the headline.
6. Share checks. The printed 55% mint share is reachable at the 299.1 total (54.47 to 54.52) but not at 307.7, and the printed 70% fruit share is reachable only at the upper edge of its bounds. Both are inside rounding at one printed denominator, and the kernel cannot take the printed dollar values, so neither is sealed. The printed 2.7% share reproduces.
7. Table 1 p-values. The paper's footnote says the p-values "indicate whether percent change is statistically different from zero." No test is named. No single degrees-of-freedom choice reproduces all six non-extreme values, so these are not sealed as a finding.
8. Percent-change statements. All 8 numeric statements and 3 qualitative ones reproduce within the rounding bounds of their printed inputs, so none is treated as a finding.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the basis of one sealed discrepancy: the two printed prefilled pod values for August 2019. It is classified as tier 2 (table and statistical arithmetic) and recorded as not affecting the headline finding, for the reason given above.

The sealed set covers one level comparison and four text-to-table AMPC matches. The remaining arithmetic was checked by hand and is listed above. The dollar-share checks, the Table 1 p-values and the date labels were not sealed for the reasons given, and each is reported with its printed values and computed results. A kernel that accepts printed dollar values, or a stated p-value test, would be needed to seal them.

Supplementary files and the Nielsen source data were not retrieved, and Figures 1 to 3 were not used. The audit does not assess the methods of the joinpoint analysis beyond the printed table, and makes no statement about the intent of the authors. The discrepancy is a difference between two printed numbers.
