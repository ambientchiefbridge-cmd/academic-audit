# Audit Report: A cross-national study of factors associated with women's perinatal mental health and wellbeing during the COVID-19 pandemic.

- Work ID: `psyc-pmc8059819`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0249780`
- PMCID: `PMC8059819`
- Journal: PLOS ONE

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8059819, held in the cache as `PMC8059819_fullText.xml`. The study is an anonymous online cross-sectional survey of 6,894 pregnant and postpartum women in 64 countries, fielded between 26 May and 13 June 2020. Its outcomes are elevated posttraumatic stress (IES-6 at or above 1.75), elevated depression or anxiety (PHQ-4 at or above 6), and elevated loneliness (UCLA-3 at or above 6). The printed tables are Table 1 (descriptive statistics by gestational stage), Table 2 (information seeking), Table 3 (COVID-19 worry factors) and Table 4 (prevention behaviours).

Precheck reported four tables, five figures, one editorial record, five supplement files, and no retraction or external scrutiny. The nhst scanner found no p-values to recompute, so the tables were opened before the audit continued. They hold printed counts, percentages and odds ratios, so the paper was audited rather than released.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts and percentages in Tables 1 to 4, the percentages stated in the Results and the abstract, and the odds ratios quoted in the text for very-worried respondents. A representative abstract sentence reads, verbatim: "Of the 6,894 participants, substantial proportions of women scored at or above the cut-offs for elevated posttraumatic stress (2,979 [43%]), anxiety/depression (2,138 [31%], and loneliness (3,691 [53%])."

The Results give the same count as "UCLA-3 (3,691 [54%])". Both statements use n = 6,894, so the two printed percentages cannot both be right. The recomputed value is 3,691 / 6,894 = 53.54%, which rounds to 54.

## Deterministic Forensic Verification

The routine ran 25 checks. Twenty-two are contingency checks covering 251 printed percentages, and three are log-scale odds-ratio midpoint checks. Twenty-four checks reproduce. One check fails: the abstract's loneliness figure (chk-22).

The Table 1 blocks were checked one block at a time, because each block is a partition whose rows must sum to the printed column n. Region, race/ethnicity, marital status, education, employment, testing, contact, diagnosis, and the IES-6, PHQ-4 and UCLA-3 score bands each sum to 1,276, 2,443, 1,993, 1,182 and 6,894 in every column, and every printed percentage reproduces at one decimal (chk-1 to chk-11). The medical coverage row prints only "Yes", so it is checked without a total (chk-12). Table 2's four frequency blocks each sum to 6,894 and reproduce (chk-13 to chk-16). Tables 3 and 4 are checked as one-column lists against the total population of 6,894 (chk-17, chk-18).

Results and abstract percentages: the four percentages in the Results (89%, 78%, 98% and 75%) reproduce (chk-19). The abstract's 43% and 31% reproduce (chk-20). The Results' 54% for loneliness reproduces (chk-21). The abstract's 53% does not (chk-22). The recomputed value is 53.54, which is 0.54 points from the printed value. The rounding tolerance is 0.5, so the printed integer is wrong by one unit.

Odds ratio midpoint checks: the kernel's log-scale midpoint test passes the three very-worried odds ratios quoted in the text: IES-6 4.75 (3.34 to 6.87), PHQ-4 1.51 (1.09 to 2.13) and UCLA-3 1.25 (0.90 to 1.72). These are chk-23 to chk-25.

Hand checks that are not counted. The 75 printed odds ratios in Tables 2 to 4 have no standard error or p-value printed. Each one was checked by hand: its log-scale midpoint, under rounding of the two CI bounds, reproduces the printed odds ratio, and each asterisk (p below 0.001) is consistent with its CI. The Table 4 hygiene IES-6 estimate (1.41, 1.93) has a CI that excludes 1 but carries no asterisk, which is consistent with the paper's stated threshold.

Rows run and sealed: 251 percentage cells in 22 contingency checks and 3 odds ratios in 3 ratio checks. Every printed row of Tables 1 to 4 was run.

Unsealed items, with reasons. (1) The text gives 667 excluded for missingness as "9%". The 9% depends on a total the paper does not state. 667 of 6,894 is 9.7%, and 667 of 7,561 is 8.8%. (2) The text says hygiene behaviours were "not related" to elevated symptoms. Table 4 prints an IES-6 estimate of 1.41 (1.04 to 1.93) without an asterisk. (3) The worry percentages (86%, 59%, 55%, 41%) are drawn from Fig 3 and S1B, which are not in the source.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the abstract's loneliness cell, the printed count of 3,691 over the analytic denominator of 6,894 gives 53.54%. Printed 53 requires an exact value in [52.5, 53.5). The exact value lies 0.04 points above that interval. The denominator that would print 53 from 3,691 lies between 6,899 and 7,030. The paper states neither value. The only other total in the paper is 7,561 (6,894 plus the 667 excluded), which gives 48.8%, not 53. The Results print 54% for the same count, so the difference sits between two printed values in the same paper.

The effect on the verdict is limited. The abstract figure is a descriptive percentage. The headline association is carried by the odds ratios in Table 2, which are not affected by this cell.

## Falsification Checks & Alternative Explanations

For the failing cell, the benign alternatives are a different denominator (none stated, and none reproduces 53 from 3,691 within the paper's own totals) or a rounding convention. Rounding half-to-even gives the same 54, because 53.54 is above the midpoint under any convention. A truncation convention would print 53, but the paper prints 54 in the Results, so truncation is not the paper's convention.

For the odds ratios in the text, the kernel's tolerance clears all three. My stricter hand check places the printed IES-6 value of 4.75 just outside the range that a symmetric (Wald-type) interval would produce from the printed CI, which is about 4.785 to 4.796. The printed PHQ-4 value of 1.51 sits just outside a range of about 1.518 to 1.529. The Methods do not state the CI method. The tables' own intervals are symmetric on the log scale, so the text values may differ from the tables' construction. The difference is under 1%, and the kernel's tolerance is 3%. The text values are therefore recorded as passing and not as findings, and this is disclosed here so a reviewer can revisit them.

The Methods say that a complete case analysis was conducted after excluding 667 respondents. Under that design the printed percentages in Table 1 should sum to the printed column totals, and they do, so the exclusions do not explain the abstract figure.

## Limitations & Scope of Verdict

This verdict covers the printed tables and text of the cached JATS source. The supplementary files (S1A to S1C, S2) and Figures 2 to 5 are not in the source, so their percentages were not checked. The regression estimates have no printed standard error or p-value and were not recomputed from counts. No individual-level data were available. The one failing cell is an abstract percentage that the Results text states correctly for the same count, so the verdict is confined to that rounding slip and to the three unsealed items listed above.
