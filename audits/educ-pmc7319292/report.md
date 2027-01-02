# Audit Report: Physical exercise and chronic pain in university students

- Work ID: `educ-pmc7319292`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0235419`
- PMCID: `PMC7319292`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The audited article is a cross-sectional analysis of the SHoT2018 national survey of full-time students in Norway, with 36,625 respondents who completed the GRIP pain instrument (24,600 women and 12,025 men, as printed in the Results text). The analysis reports chronic pain by body-mass index category (Table 1), odds ratios for chronic pain and for moderate-to-severe chronic pain by three physical-exercise measures, stratified by sex (Tables 2 and 3), and pain-location counts (Figure 2).

The canonical source is the PubMed Central JATS XML for `pmc_pmc7319292` (`jats_xml`), retrieved from the NCBI efetch endpoint. Every quotation in this bundle was taken from that cached XML with the verification tool that the bundle contract requires. Table cells are quoted as they appear in the XML. Where the XML prints a numeric range with an en dash, the en dash is kept in the quotation.

Publication timeline: the article was published in 2020. The article's peer-review correspondence is included in the cached XML; it does not change any printed number reviewed here. No retraction or expression of concern was found in the precheck for this article.

## Audited Claims & Verbatim Quotes

Nine checks were sealed as kernel failures. They describe seven separate printed defects: checks 1 and 3 test the same printed cell (424), and checks 2 and 4 test the same printed cell (7904), once against the row total and once against the cell's own percentage. Each check is listed below with the printed values it uses.

1. Table 1, Underweight row: women 973, men 424, total 1215. The two sex-specific counts sum to 1397, which is 182 more than the printed total (derived). Quote: "Underweight 973 (4.1%) 424 (2.1%) 1215 (3.4%)".
2. Table 1, Obese row: women 2189, men printed as 7904 followed by 7.7%, total 3090. The sum of the two sex-specific cells is 10093 (derived), against the printed total of 3090. Quote: "Obese 2189 (9.2%) 7904 7.7%) 3090 (8.7%)".
3. Table 1, Underweight men: count 424 printed with 2.1 percent. The men's n printed in the Results text is 12025. At that n, 424 is 3.53 percent (derived).
4. Table 1, Obese men: count 7904 printed with 7.7 percent. At the printed men's n of 12025, 7904 is 65.73 percent (derived).
5. Results text against Table 2: the sentence "(OR = 0.85, 95% CI: 0.77–0.83)" is compared with Table 2, Women, Almost every day, fully adjusted model, printed as 0.85 (0.77–0.93). The estimates match. The text's upper bound 0.83 does not match the table's 0.93.
6. Table 2, Men, "I push myself so hard", fully adjusted model: 0.85 (0.76–0.86). Quote: "3232 (41.8) 0.82 (0.73-0.92) 0.84 (0.75-0.94) 0.85 (0.76-0.86)".
7. Table 3, Men, "Almost every day", adjusted model: 0.74 (0.60–0.81).
8. Table 3, Men, "30 minutes to 1 hour", adjusted model: 0.75 (0.59–0.86). The unadjusted column of the same row prints 0.75 (0.59–0.95).
9. Table 1, Immigrant status: the printed counts (women 22644 and 1956, men 11056 and 969) give a chi-square p of 0.723 (derived). The table prints .292.

The Results text also states that 54.2 percent of students reported at least one chronic pain location, that 19.1 percent reported three or more, that 67.2 percent were women, and that the mean age was 23.2 years. These were compared with Table 1 and are consistent with the printed totals, except where noted in the Falsification section below.

## Deterministic Forensic Verification

Table 1 was checked in four ways. First, each sex-specific count pair was summed and compared with the printed total: 19 count rows were run, 17 reproduce, and 2 do not (the Underweight and Obese rows, checks 1 and 2). Second, every printed percentage in Table 1 (57 values across the sex and total columns) was recomputed. Each body-mass index, marital, immigrant, economic and chronic-pain percentage was taken against its block's printed-count sum for the same column; the depression row, which is a single count, was taken against the sex-specific or overall n from the Results text. 53 reproduce within half a unit of the printed decimal. The four men's body-mass index percentages do not. Two of them, 2.1 percent for underweight and 7.7 percent for obese, are sealed as impossible at the printed men's n of 12025, because a denominator no larger than 12025 cannot give them (checks 3 and 4). The other two, 61.6 percent for normal weight and 28.6 percent for overweight, are not sealed: they reproduce at a men's denominator near 11,735 (derived), which is consistent with the listwise deletion the paper discloses. Third, for the blocks whose counts are complete in print, the chi-square p-values were recomputed. Marital status, economic activity, depression and both chronic pain blocks give p < .001 as printed. Immigrant status does not: the counts give 0.723 uncorrected, 0.738 with the Yates correction and 0.727 by Fisher exact test (derived), against .292 (check 9). Fourth, weighted means were examined, as described below.

Tables 2 and 3 were checked with the log-scale midpoint test for odds ratios. 28 rows with three model columns each (84 odds-ratio triples) were screened. No printed estimate lies outside its printed interval. Five triples fell outside the screen's tolerance. The kernel confirmed three of them (checks 6, 7 and 8). The other two, Women, Once a week, fully adjusted, 0.96 (0.90–1.00), and Men, Almost every day, adjusted, 0.65 (0.59–0.74), returned REPRODUCED_CLEAN from the kernel and are not sealed.

The text sentence in check 5 was tested with the matched-claim mode. Only the upper bound differs between text and table: text 0.83, table 0.93, a difference of 0.10 against a combined half-unit tolerance of 0.01.

Weighted means were tested for the age and AUDIT rows of Table 1. The paper discloses listwise deletion and prints no n for the overall value, so the weighted mean of the sex-specific means is not a deterministic test. Age: women 23.2 with n 24600 and men 23.6 with n 12025 give a weighted mean of 23.33 (derived), against the printed 23.2. AUDIT: women 6.7 and men 8.1 give 7.16 (derived), against the printed 7.3. Both are listed as inconclusive and are not sealed.

Row counts run and sealed, counted from the bundle: Table 1 count-sum rows, 19 run, 2 sealed. Table 1 percentages, 57 run, 4 failing against their block sums, 2 sealed. Table 1 chi-square p-values, 6 run, 1 sealed. Table 2 and Table 3 odds-ratio triples, 84 screened, 5 outside the screen's tolerance, 3 sealed. Text-against-table comparisons, 1 run, 1 sealed. The total number of sealed checks is 9.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the flow from the printed values to the nine checks. For the Table 1 rows, the counterfactual is the printed value that would reproduce the row's own total or percentage. Underweight men's count would need to be about 242 to give the printed total of 1215 (derived, 1215 minus the printed women's 973) and a men's percentage near 2.1 at a denominator near 11,735 (derived). The obese men's count would need to be 901 to give the printed total of 3090 (derived, 3090 minus the printed 2189), and 901 is 7.7 percent of a denominator near 11,735 (derived). In both rows the total and the percentage therefore agree with each other and disagree with the printed men's count, which points to a misprinted count in each row and not to a wrong total or percentage.

For the odds-ratio intervals, the counterfactual is the upper bound that makes the printed estimate the log-scale midpoint of its interval. For Table 2, Men, "I push myself so hard", that upper bound is about 0.96 (derived, midpoint 0.8541). For Table 3, Men, "Almost every day", it is about 0.91 (derived). For Table 3, Men, "30 minutes to 1 hour", the unadjusted column's printed upper bound of 0.95 reproduces the estimate (derived midpoint 0.7490), which suggests that the adjusted upper bound of 0.86 is the value in question.

None of these counterfactuals is a recovered value. Each shows which printed number would be needed for internal consistency; the paper itself has to confirm which is correct.

## Falsification Checks & Alternative Explanations

Table 1 margins (checks 1 and 2). The paper discloses listwise deletion. Listwise deletion lowers each column's count, so it cannot make a subgroup sum exceed its total. The Table 1 footnote covers only the p-value method. Alternative explanation tested: a total that excludes some respondents. Even under that reading, women plus men cannot exceed the total, so the reading does not remove the discrepancy.

Table 1 men's percentages (checks 3 and 4). The alternative denominators were tested: the printed men's n of 12025, the sum of the printed men's body-mass index counts (18917, derived, which includes the printed 7904), and the overall n of 36625. Every one gives a percentage that differs from the printed value for both cells. The denominator bound at 12025 is the only one needed for the argument, because missing data can only lower the denominator.

Immigrant status p-value (check 9). The footnote names an overall chi-squared analysis, and all three common versions of the test give a p above 0.72. The block's counts sum to 24600 women and 12025 men (derived), which is the full printed sample, so missing data cannot explain the gap. The conclusion of no significant gender difference is the same under either value.

Text against Table 2 (check 5). The text's 0.85 matches the fully adjusted column and not the adjusted column (0.81). The text sentence attributes the estimate to adjustment for confounders, which is consistent with the fully adjusted model. No alternative table column reproduces the text's 0.83 upper bound.

Odds-ratio intervals (checks 6 to 8). The rerun with the asymmetric-method flag set would clear each check. The methods name logistic regression in SPSS 25 with 95 percent confidence intervals and do not name a profile-likelihood or other asymmetric interval. On that basis the symmetric log-scale assumption applies, and the flag was not set.

Inconclusive items (no sealed verdict). The age and AUDIT weighted means (above) rest on a listwise deletion that the paper discloses and does not quantify for the overall values. The Women, Once a week, fully adjusted row (0.96, 0.90–1.00) and the Men, Almost every day, adjusted row (0.65, 0.59–0.74) were returned as REPRODUCED_CLEAN by the kernel at 2 decimals, so they carry no sealed check.

## Limitations & Scope of Verdict

This audit covers the printed tables, the Results and Methods text, and the cached XML for the article. Supplementary files and the underlying survey data were not retrieved, so no value was recomputed from microdata. Table 1 sex-specific counts could not be checked against the raw survey, so the two impossible cells are identified only from printed values.

The verdict is FINDING_CONFIRMED because nine kernel checks fail on printed values. The checks do not establish the cause of any discrepancy. For the Table 1 cells, the printed values may be typesetting or transcription issues, and the agreement between each row's total and percentage favours an error in the printed count; the printed material cannot prove it. The findings do not change the direction of the reported association or the significance of the odds ratios in Tables 2 and 3. They are recorded with headline impact does_not_affect_headline.

The items listed as inconclusive have no sealed verdict; each is recorded above with its printed values and the reason it was not sealed. Passing rows were not sealed in full; only rows that fail a kernel check are sealed, and the counts above give the number of rows run.
