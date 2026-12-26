# Audit Report: Global Evolution of Research in Artificial Intelligence in Health and Medicine: A Bibliometric Study.

- Work ID: `psyc-pmc6463262`
- Track: `psych-behavior`
- DOI: `10.3390/jcm8030360`
- PMCID: `PMC6463262`
- Journal: Journal of clinical medicine

## Target Work & Canonical Source Anchors

The audited article is a bibliometric study of 27,451 research articles on artificial intelligence in health and medicine, retrieved from the Web of Science database and dated 1971 to 2018 in the Methods. The canonical source is the JATS XML full text from PubMed Central, anchored as `pmc_pmc6463262` in `source_snapshot.json`. The printed items audited are Table 1 (four blocks: year of publication, number of authors, number of subject categories and number of countries in authorship), Table 2 (the 20 most productive countries) and Table 3 (25 disease rows with AI-technique counts and totals), together with numeric statements in the Abstract and Results text. Supplementary Tables S1 to S3 and the figures were not retrieved, so the supplementary journal list and the Scopus and Web of Science trend figures were not checked.

## Audited Claims & Verbatim Quotes

The Results text states that "the number of papers with more than 10 authors accounts for only 6.25% (n = 1724)", and Table 1 prints 1724 with 6.28 for the same row. The text states that "China was ranked second with 2671 papers (7.6%)", and Table 2 prints 2617 with 7.6 for China. The text states that "Most of the papers (80.0%) were assorted into one ( n = 14,756; 53.6%) or two ( n = 7225; 26.4%) subject categories", while Table 1 prints 53.75 and 26.32 for the same two rows. The text also gives journal shares, including "1462 (86.9%) journals published four or more", and names "Journal of Biomedical Informatics ( n = 269; 1.00%)". The Abstract gives "27,451 papers" and "84.6% were dated 2008 to 2018". Each quotation was taken with the PubMed Central source tool and bound to its printed token in `proof.json`.

## Deterministic Forensic Verification

Every printed percentage with a printed count and denominator in Table 1 and the journal paragraph was run through the contingency kernel at the printed decimals. Of 35 such items (27 in Table 1, eight in the Results text), 10 do not reproduce: 61.62, 22.97, 0.64 and 0.06 in the year block; 40.05 and 19.07 in the authors block; 2.30 in the subject-category block; 0.06 in the countries block; and 86.9 and 1.00 in the Results text. The 8.2 percent for the one-paper journal row is printed as words and was not bound. Four text-versus-table comparisons were run with the matched claim-consistency mode and all four fail: 6.25 against 6.28; 2671 against 2617; 53.6 against 53.75; and 26.4 against 26.32.

Twenty-one checks were sealed. Fifteen record a confirmed discrepancy: chk-2 to chk-5, chk-7, chk-8, chk-10, chk-12, chk-14, chk-16 and chk-17 to chk-21. Six reproduce: chk-1 (year block, with a row total of 27,451), chk-6 (authors), chk-9 (subject categories), chk-11 (countries), chk-13 (journals 848 and 490) and chk-15 (four named journals). Passing rows were grouped; failing rows were sealed as separate checks. Every row was run, including the rows not sealed, and the unsealed items are listed below.

The document-type split does not add up (chk-21). The Results text gives "27,451 research results (24,758 Article and 2849 reviews)", and the two parts add to 27,607, which is 156 more than the total. The total agrees with three blocks of Table 1, so the split is the part that is out of line.

The Table 1 counts sum to the printed total of 27,451 for the year, authors and subject-category blocks. Table 3 row sums and column totals reconcile exactly, but these are count-only sums and are not sealed. The Table 2 percentages share one denominator between 34,434 and 34,546, which the paper does not print, so they were back-solved and not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing table row, the printed count divided by 27,451 gives an exact value that rounds to a different two-decimal figure than the one printed. Year 2018-2014: 16,913 gives 61.6116 (printed 61.62). Year 2013-2009: 6,303 gives 22.9609 (printed 22.97). Year 1993-1989: 174 gives 0.6339 (printed 0.64). Year <1989: 23 gives 0.0838 (printed 0.06); the printed 0.06 is consistent with 16 or 17 papers at this denominator. Authors 4-6: 10,992 gives 40.0423 (printed 40.05). Authors 7-10: 5,237 gives 19.0776 (printed 19.07). Subject categories above 5: 629 gives 2.2914 (printed 2.30). Countries above 10: 18 gives 0.0656 (printed 0.06). Journal of Biomedical Informatics: 269 gives 0.9799 (printed 1.00). The printed values imply the following counts at 27,451: 16,914 to 16,916; 6,305 to 6,306; 175 to 177; 10,993 to 10,995; 5,234 to 5,236; 631 to 632; 16 to 17; and 274 to 275.

Benign denominators were tested. A denominator of 27,446 reproduces 61.62, 22.97 and 40.05, but it does not reproduce the printed 29.45 for the 2-3 authors row (8,085 gives 29.4578) or the printed 0.64 (174 gives 0.6340). No single denominator reproduces every Table 1 row, so the rows are not explained by one unstated base. The journal figure 86.9 is the remainder of the other printed shares (100 - 8.2 - 3.09 - 1.78 = 86.93), not the share of 1,462 papers, which is 5.33 percent of 27,451 or 28.91 percent of the 5,057 journals named in the same sentence.

For the text-versus-table comparisons, the matched gap is 0.03 points for authors above 10, 54 papers for China, 0.15 points for the one-category share and 0.08 points for the two-category share. The China gap is consistent with the digits 1 and 7 being transposed (2617 and 2671).

## Falsification Checks & Alternative Explanations

Each failing contingency check was rerun under the alternative denominators listed above, and under half-up and half-even rounding. Half-even rounding gives the same results on every row, because no printed value falls on an exact tie. No footnote, missing-data statement or methods sentence in the paper states a different denominator for these percentages. Table 1 has no footnotes; the Methods sentence "27,451 research results (24,758 Article and 2849 reviews) were included" is the only denominator statement and is quoted in each contingency check.

The text-versus-table checks compare the same quantity in the same population, with matching endpoint, time, population, adjustment, scale and unit. The gaps are larger than the combined rounding tolerance in every case.

For chk-21, the parts exceed the total, so missing records cannot explain the gap. A record counted under both document types could, but the paper does not say this happens.

Items not sealed, with reasons:

- Countries in authorship (Table 1): the ten counts sum to 25,134, not 27,451. The shortfall is 2,317 papers (8.44 percent of 27,451). The printed shares sum to 91.55 percent, and the paper prints no missing-data count, block total or completeness statement for this block, so the shortfall is listed here and not sealed.
- "One to three countries (85.9%)" in the Results text: the printed shares for one, two and three countries sum to 89.66 percent. Table 1 does not print the 85.9 figure, so no matched comparison applies.
- "(14.0%)" for global collaboration: the printed shares for two or more countries sum to 32.49 percent, and for four or more to 1.90 percent. Neither equals 14.0.
- "Most of the papers (80.0%)": the printed shares 53.75 and 26.32 sum to 80.07, which rounds to 80.1, not 80.0. The figure is derived, so it was not sealed.
- "2257 journals (8.2%)" printed as words: 2,257 divided by 27,451 is 8.22 percent, consistent with 8.2 at that denominator, but the count cannot be bound.
- Period labels: the Results text says "dated between 2008 and 2017 (16,913 articles)", while Table 1 labels that row 2018-2014. The Abstract says papers were published "between 1977 and 2018", while the Methods say "from 1971 to 31 December 2018".
- "Double compared with the previous time range": 16,913 divided by 6,303 is 2.68, not 2.
- Table 2 "Cite Rate": the metric is not defined. The United States total citations divided by total papers is 232,669 divided by 10,623, or 21.9, which is not the printed 3.4.
- Scopus 65.0 percent and Web of Science 97.7 percent: no table or supplement was retrieved.
- "Israel and Singapore ... nearly 70%": Table 2 prints 69.8 for Israel and 66.2 for Singapore.
- Table 3 contains two rows labelled "Headache disorders" (values 5 and 1), which the paper does not explain. The row and column totals reconcile.
- "204 papers (0.7%)" for ethics keywords: 204 divided by 27,451 is 0.74, consistent with 0.7 at one decimal; the figure is not in a table.

## Limitations & Scope of Verdict

The verdict covers the arithmetic of the printed tables and the Results-text numbers that repeat them, computed from the cached full-text XML. It does not test the bibliometric method, the search strings, the database coverage, the citation statistics or the regression on publication growth, because those depend on data that are not printed. The supplementary tables and figures were not retrieved, and the Scopus results were not analysed. The verdict is a finding of printed-value discrepancies; the 15 sealed items are small in magnitude except for the journal share of 86.9 percent, the China paper count and the document-type split, and the headline statements about the growth of research and the rank order of countries are not changed by them. Items without a printed quantity to bind are listed above as unsealed and are not counted toward the verdict.
