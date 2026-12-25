# Audit Report: Objective User Engagement With Mental Health Apps: Systematic Search and Panel-Based Usage Analysis.

- Work ID: `psyc-pmc6785720`
- Track: `psych-behavior`
- DOI: `10.2196/14567`
- PMCID: `PMC6785720`
- Journal: Journal of medical Internet research

## Target Work & Canonical Source Anchors

- `pmc_pmc6785720` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6785720&retmode=xml` (SHA-256: `e5bf71d7ecd9d27576c721248d4c72254b0a4fced4e07bfe471f6fe9480f2d31`)

The target is a 2019 descriptive usage study. Its authors searched the Google Play Store in November 2018, kept 93 apps with at least 10,000 installs, and report usage metrics from a panel covering August 1, 2017 to July 31, 2018. The analysis rests on four printed tables (Tables 1 to 4) and on numbers in the Results text and abstract. Every value in this report comes from the JATS full text at the anchor above. The five figure images were not used for any value. The three supplementary files listed in the precheck were not read.

## Audited Claims & Verbatim Quotes

The audit covered the printed counts and percentages of Table 2 (technique distribution, N=93), the percentages in the Results paragraph on app categories, and the two chi-square statistics in the retention paragraph. Quotes used as locators:

- Table 2, Peer support row: "Peer support 2 (2) 7 (8) 9 (1) a The technique is saliently presented in the app but is not considered a primary technique."
- Results, Table 2 text: "Overall, 60 of 93 (65%) apps had a primary incorporated technique, and 33 (36%) apps had two or more incorporated techniques, none of which were primary."
- Results, app categories: "The mental health focus of 59 (63%) apps was a mental health problem."
- Results, retention: "(χ 2 2 =2.1, P= .36) and primary incorporated techniques (χ 2 4 =3.8, P =.44)."
- Methods: "To examine dependencies in the distribution of categorical values in relevant cases, we used chi-square tests."

## Deterministic Forensic Verification

Six checks were run and sealed. Four are contingency checks on printed percentages and two are chi-square p-value checks. Four of the six passed. Two failed: check chk-2 (Table 2, peer support, Total column) and check chk-4 (text, 33 of 93 printed as 36%).

Printed values and derived values are kept separate. Printed values are the counts and percentages in the paper. Derived values are my recomputations: each percentage is count divided by 93, rounded to the printed decimals. Exact values were 27.96, 15.05, 43.01, 23.66, 30.11, 53.76, 7.53, 21.51, 29.03, 3.23, 37.63, 40.86, 2.15, 7.53 and 9.68 (Table 2), and 64.52 (60), 63.44 (59), 35.48 (33). Chi-square p-values were recomputed from the printed statistic. Because the statistic is printed to one decimal, the kernel also evaluated the statistic at plus and minus 0.05. For chi2(2)=2.1 the range is 0.341 to 0.359, which contains the printed 0.36. For chi2(4)=3.8 the range is 0.427 to 0.441, which contains the printed 0.44.

Two Kruskal-Wallis results in the same paragraph were recomputed by hand against the chi-square distribution and not sealed: H(2) = 1.88 gives p = 0.391 (printed .39), and H(5) = 11.31 gives p = 0.0456 (printed .046). Both reproduce.

Table 2 row sums were checked by hand. Primary plus cotechnique equals the total column in every row. Table 1 was recomputed by hand: each added-percentage value and each cumulative sum reproduces to the printed decimals. Table 1 has no printed overall row, so no count-sum check was sealed. Tables 3 and 4 print medians and IQRs from aggregated data, so they cannot be recomputed here.

Cells that sit near a rounding boundary, all of which reproduce: Breathing exercise, cotechnique, 20 of 93 is 21.51, which is 0.01 above the 21.5 boundary and prints 22; Breathing exercise, primary, and Peer support, cotechnique, 7 of 93 is 7.53, which is 0.03 above the 7.5 boundary and prints 8. No checked cell falls exactly on a boundary. The chi-square statistics sit within the rounding of their printed statistic, as described above.

Discrepancies not sealed, with reasons:

- Results, Mann-Whitney comparison of the top five apps: "(z=1.68, P ≤.05)". The two-sided p for z=1.68 is 0.093 and the one-sided p is 0.047. The text does not state the tail or direction of the test, so the result depends on something the paper does not state and was not sealed.
- Table 1 and the Results text: the text reports "386 apps with 10,000 installs or more" from the search. The rows of Table 1 with 10,000 installs or more sum to 257 (2+6+21+23+69+33+103), and all eight rows sum to 323. The text calls Table 1 a preliminary analysis of identified apps, but does not state which stage or population Table 1 counts. Both values are reported; the matching population is unstated.
- Table 4 labels the rows "Number of primary techniques" (2 techniques: 17; 3 or more: 16). The text describes the same 33 apps as having two or more incorporated techniques with none primary. The counts agree (17 + 16 = 33); the labels do not match.
- Table 3: the sub-rows Anxiety (19), Depression (4) and Happiness (8) plus Mindfulness (26) sum to 57, while the Mental health problems row reads 59. The text names only 19 anxiety and 4 depression apps, so the sub-rows are not stated as a partition and no check was sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Peer support, Total column. The printed count is 9, which equals the row sum 2 + 7 and is consistent. The printed percentage is 1. Nine of 93 is 9.68%, which prints as 10. A printed 1% at N=93 corresponds to one app (1/93 = 1.08%). Sensitivity: a denominator between 601 and 1800 would print 9 as 1%. The paper prints N=93 in the Table 2 title, so those denominators are not the stated population. Rounding mode does not change the result, because no checked cell falls on an exact .5 boundary. The Total column of this row is therefore inconsistent with its own count.

Text, 33 of 93 with two or more techniques. The printed 36% matches no integer count out of 93. The nearest counts are 33, which prints as 35%, and 34, which prints as 37%. Denominators of 91 or 92 would print 36%, but the same sentence states 60 of 93 with a primary technique, and 60 + 33 = 93 gives the paper's own partition. I checked the candidate denominators directly, and the kernel's any-integer-denominator option was set for this cell so that the result is recorded in the bundle.

Both failures are one-cell percentage misprints. Neither changes a count, and neither changes any p-value or any comparison reported in the paper. The significance decisions in the text are unaffected by either failed cell.

## Falsification Checks & Alternative Explanations

The Table 2 footnote (a) defines the cotechnique column and does not mention missing data. The Methods state "All apps had complete metrics on app usage by daily active users." No missing-data footnote is printed for the technique distribution. The 93 apps are the full analysed sample, so a subset denominator is not indicated.

Alternative explanations considered. First, rounding mode: half-up and half-even give the same results for every checked cell, since none falls on an exact .5. Second, alternative denominators: for the peer row, 601 to 1800 would reproduce 1%, and for the 36% text value, 91 or 92 would reproduce 36%. Neither is consistent with the paper's stated N=93 and its own 60 + 33 partition. Third, stated percentages computed from a different count: the peer row's printed count 9 agrees with its components, so the disagreement is in the printed percentage. Fourth, the statistic rounding for the chi-square tests: both printed p-values fall inside the range given by the printed statistic rounded to one decimal, so the chi-square results were not flagged.

The Mann-Whitney result with z=1.68 was not sealed because the paper does not state the tails or the direction of the test. The Table 1 and Results population mismatch was not sealed because the population of Table 1 is not stated.

## Limitations & Scope of Verdict

The verdict covers only printed arithmetic that the deterministic kernel can test: contingency percentages and counts in Table 2 and in four text sentences, and two chi-square p-values. It does not evaluate the study design, the choice of apps, the data source, or any conclusion drawn by the authors. The usage data are panel data that the paper describes but does not publish; no raw data were available, so no usage metric was recomputed. Medians and IQRs in Tables 3 and 4 were not testable. The figure images and the supplementary appendices were not read for numbers. The sealed checks count six; four are substantive passing checks and two are failing checks. The verdict is FINDING_CONFIRMED: two printed percentages do not reproduce from their counts, and both are recorded with headline impact stated as not affecting the headline result. The severity tier is table arithmetic because the defects are in printed table cells.
