# Audit Report: Artificial Intelligence in Health Care: Bibliometric Analysis.

- Work ID: `psyc-pmc7424481`
- Track: `psych-behavior`
- DOI: `10.2196/18228`
- PMCID: `PMC7424481`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc7424481` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7424481&retmode=xml` (SHA-256: `2c09238c83fefd57857f4c9691ff7546c917d0fa77256f6bb9dfa40c8f22a55f`)

The target is a bibliometric analysis of artificial intelligence research in health care, published in 2020. The authors searched Web of Science Core Collection (SCI-Expanded and SSCI) on 9 September 2019 and retrieved 5,235 records dated January 1995 to September 2019. According to the text and Figure 1, 32 inapplicable or duplicate records were removed, 3,730 records were excluded at screening, and 1,473 papers were included. The article reports a publication-growth analysis, country, journal and research-domain tables with counts and shares (Tables 1 to 3), a keyword table with frequencies and centrality values (Table 4), and citation-burst and cluster analyses produced with HistCite. The canonical source is the PMC JATS XML above. Figures and supplementary appendices were not retrieved; the audit is limited to the printed text and tables in that XML.

## Audited Claims & Verbatim Quotes

The audit covered the screening counts, every count-and-share table, and the share and total statements in the Results and Discussion that refer to those tables. The following passages were extracted with verified locators:

- Results, Publication Patterns: "Overall, 95.59% (1408/1473) of the included papers were published from 10 countries, shown in Table 1."
- Table 1, footnotes: "a N=1400. b N=21,123."
- Table 1, United States row: "United States 1 669 (47.79) 1 10,794 (51.11) China 2 183 (13.07)"
- Table 2, footnotes: "a N=242. b N=4012."
- Table 3, footnotes: "a N=1368. b N=74,749."
- Table 4, footnote a: "Breast: n=124; carcinoma: n=46; prostate: n=45; lung: n=44; other: n=14."
- Methods, screening: "A total of 5235 papers that were registered between January 1995 and September 2019" and "First, 32 inapplicable and duplicate papers were removed." and "According to the screening criteria, 3730 papers were excluded" and "Finally, 1473 papers were included for bibliometric analysis."
- Methods, shares: "Frequencies and percentages of publications in each journal and each country were computed based on the publication years."

The text shares for the top countries, journals and domains, for example "About 45.42% (669/1473)" and "PLOS One published the most papers (57/1473, 3.87%)", use 1,473 as the denominator. The tables print different denominators for the same kinds of counts (1,400 in Table 1, 242 in Table 2, 1,368 in Table 3), each equal to the sum of that table's listed rows.

## Deterministic Forensic Verification

Eight checks are sealed in `proof.json`. Seven are contingency checks on printed counts with printed shares, and one is a claim check (a text-against-table match). Contingency checks recompute each share as the count divided by its printed denominator and round it to the printed decimals under both half-up and half-even rounding.

Contingency rows run: 60. Rows that reproduce: 59. Rows that fail: 1 (Table 1, United States citation share). The rows were grouped as follows: Table 1 output (10 rows, N = 1,400, pass); Table 1 citations other than the United States (9 rows, N = 21,123, pass); Table 1 United States citation (1 row, N = 21,123, fails); Table 2 output (10 rows, N = 242, pass); Table 2 citations (10 rows, N = 4,012, pass); Table 3 output (10 rows, N = 1,368, pass); Table 3 citations (10 rows, N = 74,749, pass). In every table, the counts in each column sum exactly to the printed N.

Claim checks run: one matched comparison, the text figure 1,408 against the Table 1 footnote N = 1,400, which fails by 8. The screening flow 5,235 = 32 + 3,730 + 1,473 sums correctly by hand but was not sealed, because its parts come from different screening stages and the flow check accepts only disjoint parts from a single stage.

The text contains no p values, F, t, chi-square, likelihood-ratio, rank-sum or regression statistics, so no inferential test was available to recompute. The table-wrap captions and footnotes were searched for such statistics and none were found.

Two findings are sealed as FINDING_CONFIRMED with headline_finding_impact set to does_not_affect_headline:

1. Table 1, United States citation share. 10,794 / 21,123 = 51.1007%, which rounds to 51.10. The printed value is 51.11. The gap is 0.0093 points, larger than the 0.005 half-unit at two decimals (tier 3).
2. Text against Table 1. The text states 1,408 papers from the ten leading countries (95.59% of 1,473). The ten Output counts in Table 1 sum to 1,400, which the footnote also prints as N. The gap is 8 papers (tier 2).

Shares that reproduce at their printed precision and were checked by hand but not sealed as separate checks: the text shares on 1,473 (for example 45.42%, 17.11%, 70.67%), the screening flow (5,235 - 32 - 3,730 = 1,473), and the Table 4 footnote (124 + 46 + 45 + 44 + 14 = 273, the printed cancer frequency).

Not sealed, with the reason for each:

- Table 1, Table 2 and Table 3 shares use N = 1,400, 242 and 1,368, while the text uses 1,473 for the same counts. Each table reproduces on its own printed N, which is its row sum, and the paper does not state why the tables use a different N. This is not a kernel failure.
- The growth rate of 42.67% for 2015 to 2019 (Results) and the growth rate of 45.1% for the past 5 years (Discussion) were not matched. The Abstract gives 45.15% for 2014 to 2019, so the Discussion value appears to refer to that span, and the Results value is a different period. The Discussion does not name its years.
- The average growth rate of 17.02% for 1995 to 2019 and the sub-period rates (6.33%, 23.02%, 42.67%) depend on annual publication counts that are shown only in Figure 2. The counts are not printed, so the growth formula cannot be tested.
- Table 4 sub-category counts sum to the cancer frequency (273), but the paper does not state that the sub-categories are mutually exclusive, so the sum was not sealed as a conservation check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the United States citation share, the printed value 51.11 is not reproduced by the printed count 10,794 over the printed column total 21,123. The exact share is 51.1007%. Under half-up and half-even rounding it rounds to 51.10. The half-unit at two decimals is 0.005, and the gap is 0.0093, so the printed value lies outside rounding tolerance. The ten citation counts in Table 1 sum to 21,123, so the printed total is the column total.

Two sensitivity tests were run. First, denominators from 21,118 to 21,121 each give a share that rounds to 51.11 (for example 10,794 / 21,120 = 51.1080%). None of those values is printed in the paper or equals a column or footnote total, so none is a benign explanation that the paper supports. Second, the count implied by the printed share on N = 21,123 is 10,795 (51.1054%), 10,796 (51.1102%) or 10,797 (51.1149%). Any of these would change the printed column sum to between 21,124 and 21,126, so none is consistent with the column total.

For the text against Table 1, the counts are integers. The text share 95.59% corresponds to 1,408 / 1,473 = 95.5872%, which rounds to 95.59. The Table 1 total of 1,400 would give 1,400 / 1,473 = 95.0441%. The gap is eight papers. The paper does not state an exclusion or a missing-country rule that would explain the gap. Because each paper counted in the text has at least one of the ten listed countries, the sum of the ten country rows cannot be smaller than the number of such papers. A sum of 1,400 therefore cannot hold 1,408 papers.

The headline conclusions of the paper concern the ranking of countries, journals and research domains and the growth of publications over time. The printed ranks in the tables depend on the counts, not on the shares, and neither discrepancy changes any printed count by more than eight papers, so the reported rankings are unaffected.

## Falsification Checks & Alternative Explanations

The falsification fields for each finding were checked as follows. For the Table 1 citation share, the table footnotes were read: footnote a gives N = 1,400 for the output column and footnote b gives N = 21,123 for the citation column. No missing-data footnote is printed for Table 1, and the text says nothing about excluded citation records. The alternative denominators considered were the ten-row sum (21,123, the printed value), the 21,118 to 21,121 range that would reproduce 51.11, and a larger all-country total, which would lower the share. No benign denominator that the paper supports reproduces 51.11.

For the text against Table 1, the matched context is that both values are the count of included papers attributed to the ten countries listed in Table 1. The footnote N = 1,400 equals the sum of the ten Output counts (669 + 183 + 113 + 82 + 74 + 73 + 63 + 49 + 48 + 46). The Methods say that country counts were identified from the affiliations of the listed authors, which means a paper with several listed countries is counted more than once. That rule can only raise the row sum, so it cannot explain a row sum below the text count. No alternative explanation in the table titles, column heads, footnotes, Methods or Results was found for the 8-paper gap.

The alternative of different populations was also considered. The text reports shares of 1,473 and the tables report shares of their own printed N. Those shares are different quantities, and the paper does not say why the tables use a different N. They are listed as unsealed above, not as findings. Each table's shares reproduce on its own printed N, so the tables are internally consistent.

The passing contingency checks were run on every row of the three count tables, and each printed share matched the exact value at its printed decimals. No row of Table 2 or Table 3 was reported as a finding.

## Limitations & Scope of Verdict

The verdict covers the arithmetic in the printed tables, the printed text and the screening flow as they appear in the PMC JATS XML retrieved on 2 January 2027. Figure values and the Multimedia Appendix were not read. The raw Web of Science records were not retrieved, so the counts were not re-derived from the database and are taken as printed. The growth-rate statements were not tested because the annual counts are not printed in the text or tables.

The verdict is FINDING_CONFIRMED. Two discrepancies were sealed: a 0.01-point difference in one printed citation share, and an 8-paper difference between the text and Table 1. Both are stated with their recomputed values, their tiers and their headline impact. Neither was found to change a printed rank or the paper's headline conclusions. The analysis of which findings matter to the paper's argument is not part of this verdict.
