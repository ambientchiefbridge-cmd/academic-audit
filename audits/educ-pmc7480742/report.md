# Audit Report: A systematic review of research on online teaching and learning from 2009 to 2018

- Work ID: `educ-pmc7480742`
- Track: `education-policy`
- DOI: `10.1016/j.compedu.2020.104009`
- PMCID: `PMC7480742`
- Journal: Computers & education

## Target Work & Canonical Source Anchors

- `pmc_pmc7480742` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7480742&retmode=xml` (SHA-256: `a5720d7acd597f49606c93467afe5e8f87fb4d3f976e15eb1b020da4ddf2c008`)

Martin, Sun, and Westine (2020) conducted a systematic review of empirical online learning research published between 2009 and 2018 across 12 peer-reviewed journals in educational technology and distance education. Searching Education Research Complete yielded 3,332 initial records. Restricting to the 12 target journals removed 2,579 records, leaving 753 candidate articles. Abstract screening removed 134 articles, producing a final coded sample of 619 empirical studies analyzed in MAXQDA across 12 research themes, four educational settings, and three methodology types.

Editorial metadata in PMC records receipt on 2020-04-10, acceptance on 2020-09-02, and publication on 2020-09-09 (145-day turnaround; volume issue date 2020-12-01). The JATS full-text XML contains 10 tables (Tables 1 to 8 plus Appendix Tables A and B) and four figures, with no clinical trial registrations, no deposited raw datasets, and no linked code repositories.

## Audited Claims & Verbatim Quotes

Screening and final sample size (`.//sec[@id='sec3']`):

> "The search in the database Education Research Complete yielded an initial sample of 3332 articles. Targeting the 12 journals removed 2579 articles. After reviewing the abstracts, we removed 134 articles based on the inclusion/exclusion criteria. The final sample, consisting of 619 articles, was entered into the computer software MAXQDA (VERBI Software, 2019) for coding."

Journal counts and sample percentages in Table 4 (`.//table-wrap[@id='tbl4']`):

> "International Review of Research in Open and Distributed Learning 152 24.40 22.55 Internet & Higher Education 84 13.48 26.58 Computers & Education 75 12.04 18.84 Online Learning 72 11.56 3.25 Distance Education 64 10.27 25.10 Journal of Online Learning & Teaching 39 6.26 11.71 ... Educational Technology 19 3.05 1.93 Educational Technology Research & Development 19 3.05 10.80 Australasian Journal of Educational Technology 14 2.25 2.31 Total 619 100.0 8.06 Note. Journal's Total Article count excludes reviews and editorials."

Settings and methodology claims in the Results narrative (`.//sec[@id='sec4']`):

> "As shown in Table A in the appendix, the vast majority of the publications used higher education as the research setting (n = 509, 67.6%). Table B in the appendix shows that approximately half of the studies adopted the quantitative method (n = 324, 43.03%), followed by the qualitative method (n = 200, 26.56%). Mixed methods account for the smallest portion (n = 95, 12.62%)."

Appendix Table A and Table B column headers (`.//table-wrap[@id='dtblA']`, `.//table-wrap[@id='dtblB']`, and `.//table-wrap[@id='tbl6']`):

> "Table A Research Theme Higher Ed (n = 506) Continuing Education (n = 58) K-12 (n = 53) Corporate/Military (n = 3) Engagement 153 15 12 0 Presence 46 2 3 0"
> "Table 6 ... Presence Learning experience through social, cognitive, and teaching presence. 50 8.08"
> "Table B Research Theme Mixed Method (n = 95) Quantitative (n = 324) Qualitative (n = 200) Engagement 32 78 69"

## Deterministic Forensic Verification

Five deterministic `contingency` checks in `proof.json` evaluate margin and percentage conservation across the review's main tables, Results prose, and appendix cross-tabulations against the canonical JATS XML:

1. `chk-1` (`CONTINGENCY_MARGIN_IMPOSSIBILITY` — Table 4): The 12 journal article frequencies (`152, 84, 75, 72, 64, 39, 36, 24, 21, 19, 19, 14`) sum to `619`, matching the `Total = 619` row. Tested against denominator `619`, all 12 reported `Percent of Sample` entries (`24.40, 13.48, 12.04, 11.56, 10.27, 6.26, 5.78, 3.85, 3.37, 3.05, 3.05, 2.25`) fail percentage conservation, and their sum is `99.36%` rather than the printed `100.0%`.
2. `chk-2` (`CONTINGENCY_MARGIN_IMPOSSIBILITY` — Results narrative): Table B partitions all `619` articles into Mixed Method (`95`), Quantitative (`324`), and Qualitative (`200`), summing to `619`. Against denominator `619`, the prose shares (`12.62%`, `43.03%`, `26.56%`) all fail conservation (actual `15.35%`, `52.34%`, `32.31%`) and sum to `82.21%` instead of `100.0%`. The preceding sentence also reports higher education as `n = 509` (`67.6%`), diverging from Table A's `n = 506`.
3. `chk-3` (`CONTINGENCY_MARGIN_IMPOSSIBILITY` — Appendix Table A): The four setting column headers in Table A (`506, 58, 53, 3`) sum to `620`, exceeding the stated sample `N = 619` by 1. Row-level verification against Table 5 and Table 6 isolates the `+1` discrepancy to Engagement (`153 + 15 + 12 + 0 = 180` vs. `179` in Table 5) and its sub-theme Presence (`46 + 2 + 3 + 0 = 51` vs. `50` in Table 6), while the remaining 11 main themes match Table 5 exactly.
4. `chk-4` (`REPRODUCED_CLEAN` — Table 5): All 12 research theme frequencies (`179, 134, 32, 38, 35, 34, 30, 27, 21, 33, 29, 27`) sum to `619`, and all 12 reported percentages (`28.92%` down to `4.36%`, summing to `99.99%`) match `count / 619 * 100` to two decimal places.
5. `chk-5` (`REPRODUCED_CLEAN` — Appendix Table B): All 12 theme rows across Mixed Method (`95`), Quantitative (`324`), and Qualitative (`200`) sum exactly to their Table 5 totals, and column totals sum to `619`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each confirmed discrepancy traces deterministically to a specific unstated or mismatched denominator:

- In Table 4 (`chk-1`), every single one of the 12 journal percentages equals `count / 623 * 100` rounded to two decimal places (for example, `152 / 623 = 24.398% -> 24.40%`, `84 / 623 = 13.483% -> 13.48%`, `14 / 623 = 2.247% -> 2.25%`). Dividing `619` by `623` yields `99.358%`, reproducing the exact `99.36%` sum of the column. Under the stated sample `N = 619`, the shares range from `24.56%` (`152 / 619`) to `2.26%` (`14 / 619`), shifting every row by `+0.01` to `+0.16` percentage points. The integer `623` appears nowhere in the manuscript, consistent with four subsequently excluded articles remaining in the spreadsheet denominator when Table 4 percentages were computed.
- In the Results narrative (`chk-2`), all four stated percentages equal `count / 753 * 100`, where `753 = 3,332 - 2,579` is the pre-abstract-screening pool before excluding `134` articles: `324 / 753 = 43.028% -> 43.03%`, `200 / 753 = 26.560% -> 26.56%`, `95 / 753 = 12.616% -> 12.62%`, and `509 / 753 = 67.596% -> 67.6%`. This understates quantitative studies by `9.31` percentage points (`43.03%` vs. `52.34%`, which explains why the prose describes `324` as "approximately half" even though `43.03%` is printed), qualitative studies by `5.75` points (`26.56%` vs. `32.31%`), and mixed methods by `2.73` points (`12.62%` vs. `15.35%`). The omitted `17.79%` equals `134 / 753`.
- In Appendix Table A (`chk-3`), changing the single Presence cell from `46, 2, 3, 0` (`51`) to match Table 6 (`50`) brings Engagement to `179` and the table grand total to `619`. Using `506 / 619` (`81.74%`) or `506 / 620` (`81.61%`) for Higher Ed gives a value `14` percentage points higher than the `67.6%` (`509 / 753`) reported in the text.

## Falsification Checks & Alternative Explanations

Rounding tolerance and floating-point conventions were ruled out first. Every discrepancy exceeds half-ULP rounding bounds by `0.01` to `9.31` percentage points, and the exact alternative denominators (`623` for Table 4 and `753` for Results prose) match every tested cell to two decimal places.

Table footnotes and Methods descriptions were inspected for missing-data rules or non-exclusive coding. Table 4's sole footnote states only that the journal total article count excludes reviews and editorials, which applies to column 4 rather than column 3 (`Percent of Sample`), and the Total row prints `619` and `100.0`. For the Results narrative, dividing mutually exclusive methodology counts summing to `619` (`95 + 324 + 200`) by `753` cannot be explained by missing data or multiple coding because the `134` excluded abstracts were never coded into Table B.

For Appendix Table A (`chk-3`), one benign alternative explanation was evaluated: if a single Presence article spanned two educational settings (for instance, Higher Education and K-12), non-exclusive setting coding could produce `620` setting assignments across `619` articles. However, the Methods section and Table A provide no note indicating multi-setting coding, and the Results text simultaneously reports `n = 509` for Higher Education rather than `506`, showing an unresolved count discrepancy alongside the `620` vs. `619` total. Even setting Table A aside, the denominator discrepancies in Table 4 (`623` vs. `619`) and the Results prose (`753` vs. `619`) remain mathematically irreconcilable with the stated sample.

## Limitations & Scope of Verdict

This audit verified internal arithmetic, margin conservation, and cross-table consistency across the canonical JATS XML (`PMC7480742`). No underlying MAXQDA coding database, article list, or supplementary spreadsheet was archived with the article, so primary classification accuracy for the `619` coded studies and the hand-counted journal denominators in column 4 of Table 4 could not be independently re-tabulated. Figures 1 to 4 (conceptual framework, selection flowchart, MAXQDA screenshot, and annual bar chart) and reference metadata beyond the canonical XML were not audited. All confirmed findings concern internal denominator mismatches and count-conservation errors in published summary percentages and tables rather than any inference about intent.
