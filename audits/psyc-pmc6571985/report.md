# Audit Report: Depression among Patients with HIV/AIDS: Research Development and Effective Interventions

- Work ID: `psyc-pmc6571985`
- Track: `psych-behavior`
- DOI: `10.3390/ijerph16101772`
- PMCID: `PMC6571985`
- Journal: International journal of environmental research and public health

## Target Work & Canonical Source Anchors

The target is a bibliometric and content analysis of Web of Science records on depression in people living with HIV/AIDS, published in 2019. The canonical source is the PMC JATS XML (SHA-256 recorded in `source_snapshot.json`). Figure 1 gives the selection flow: 250,270 HIV/AIDS papers, of which 4,872 contained one of the terms "depression", "depressed", "anxiety" or "mood" in the title or abstract. The abstract and the Results text both print the total of 4,872 publications from 1990 to 2017. Table 1 gives yearly paper counts, citations and usage; Table 2 gives counts and percentages of papers by country of study setting; Table 3 lists 50 research domains with frequencies and a percentage labelled "%cases". The supplementary search strategy (Table S1) was not retrieved into this bundle, so no check uses it. Figure 1 is read from the published figure image; its values are not in the article text and are marked as figure-only below.

## Audited Claims & Verbatim Quotes

Three statements were tested against their tables. First, the Results text states "In total, there were 1791 cases in 60 countries" for Table 2. The 60 printed frequencies sum to 1,791, so the counts agree with the text. Second, the abstract and Results state "a total of 4872 publications published from 1990-2017". The 28 yearly paper counts in Table 1 sum to 4,855. Third, Table 2 prints a percentage for each country under the heading "%". Neither the table nor the text says what the percentage is a share of.

Quotes used for binding are taken from the cached JATS XML with the verified quote tool. The Table 2 row quotes carry the printed count and percentage, and the total quote is the sentence "In total, there were 1791 cases in 60 countries."

## Deterministic Forensic Verification

The supplement conservation check `chk-t2-count-sum` adds the 60 printed frequencies in Table 2. They sum to 1,791 (derived), which matches the text, and the check is sealed as REPRODUCED_CLEAN.

The 60 printed percentages were then recomputed on 1,791. Of these, 35 reproduce at one decimal place and 25 do not. The first failing rows are the United States (432, printed 22.7%, against 24.1%), South Africa (203, printed 10.7%, against 11.3%), Uganda (102, printed 5.4%, against 5.7%) and China (89, printed 4.7%, against 5.0%). Every failing value is below the recomputed one. All 60 percentages reproduce on a single base between 1,899 and 1,904 (derived from the rounding interval of each row), and they sum to about 94 percent. That pattern fits a base that includes roughly 110 cases outside the 60 listed countries. The paper does not state the base of this column, so the result depends on something it does not say, and the percentages are left unsealed.

The supplement conservation check (`chk-t1-years`) compares the 28 yearly counts in Table 1, which sum to 4,855 (derived), with the printed total of 4,872. The gap is 17 (derived). No single edit to one printed cell closes it, and no adjacent-digit transposition in one cell closes it. The check fails on denominator conservation.

Counts run: 60 Table 2 frequencies and 28 Table 1 year counts were added and compared with their stated totals, and 60 Table 2 percentages were recomputed. Checks sealed: 2 in total, the passing Table 2 count sum and the failing Table 1 total. The Table 1 citation and usage rates (84 printed values) were recomputed by hand and all reproduce within rounding; no kernel mode takes a ratio of two printed counts without an interval, so they are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the Table 2 percentages, the United States row shows the effect of the base: 432 is 24.1% of 1,791 and 22.7% of 1,900. Changing the base from 1,791 to about 1,900 reproduces every row without changing any count, so the percentages are consistent with one another.

For the Table 1 total, the counterfactual is that one year's count is understated by 17 or that the total of 4,872 includes 17 papers not assigned to a year. No printed cell can be changed by one digit to close the gap, so the discrepancy is not a single-digit typo.

The Figure 1 flow is not sealed. Read from the figure image, 371,656 records minus 120,187 excluded gives 251,469 (derived), which is 1,199 more than the printed 250,270. The figure values are not in the article text, so they cannot be bound to a quote. The figure also labels one exclusion group "Year 1907", which is presumably a typographical error in the image; this is reported as read from the image only.

## Falsification Checks & Alternative Explanations

For the Table 2 percentages, the printed numbers 4,872, 4,855 and 250,270 were also tried as the base, and none fits. The single unprinted base near 1,900 does fit all 60 rows. Cases set in countries below the listing cut-off, or with an unassigned setting, would produce it, and the paper does not rule that out. This is why the column is reported without a sealed check.

For Table 1, the only alternative explanations are an unprinted exclusion or an unprinted correction to the yearly counts. The Methods describe exclusion of unoriginal reviews, non-HIV papers and non-English papers, but state that these steps happened before the 4,872 selection. The paper gives no per-year explanation for the 17 papers, so the gap stands as stated.

Table 3 percentages (%cases) have no stated denominator. The implied base varies by row from about 4,870 to 12,798 (derived), so Table 3 percentages are not tested and are listed as inconclusive in the examination inventory. The table's frequencies are not tested against the text.

## Limitations & Scope of Verdict

The audit covers the article text, Tables 1 to 3 and the flow chart read from the figure image. The supplementary search strategy (Table S1) and the supplementary files were not retrieved, so nothing in them is tested. The bibliometric database itself (Web of Science downloads) is not available for recomputation, so the source counts are not tested beyond the article's own arithmetic. Figure 1 values were read from the image and are not bound to a quotation.

The verdict is limited to internal arithmetic: the Table 1 yearly counts do not sum to the printed total. This finding does not change the descriptive rankings or the year-by-year trends reported in the paper. The verdict does not assess the validity of the search strategy, the term selection, or the exploratory factor analysis in Table 3.
