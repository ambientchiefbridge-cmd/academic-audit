# Audit Report: Older Age Is Associated With Long-Term Retention in Buprenorphine Treatment for Opioid Use Disorder.

- Work ID: `nutr-pmc12968371`
- Track: `nutrition-epi`
- DOI: `10.1111/jgs.70274`
- PMCID: `PMC12968371`
- Journal: Journal of the American Geriatrics Society

## Target Work & Canonical Source Anchors

- `pmc_pmc12968371` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12968371&retmode=xml` (SHA-256: `db41b2f43707164ed51e560a4711a12d9b6d64a0533c8bb71efc7254fd736c8d`)

This is a retrospective cohort study of 239 adults who started office-based buprenorphine treatment at one Bronx community health center between June 2015 and December 2017. The printed age groups are under 40 (n = 83), 40 to 49 (n = 62), 50 to 59 (n = 70) and 60 and older (n = 24). The primary outcome is retention in buprenorphine treatment, analysed with Cox models (Table 2) and with logistic models at 30 days, 90 days, 6 months, 1 year and 2 years (Table 3). The paper was published online on 2026-01-24 and the JATS full text was used as the canonical source. Supplementary Tables S1 and S2 were not retrieved, so the sensitivity analyses they contain were not read. Figure 1 (time-to-dropout curves) was not used for any value in this report.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline percentages and counts in Table 1, the printed hazard ratios in Table 2, the printed odds ratios in Table 3, and the abstract's statement of the 1-year adjusted odds ratio for age 50 to 59. The Table 1 quotes are taken from the JATS table body. The cohort footnotes read "a Missing = 63. b Missing = 67. c Missing = 68." The abstract states "aOR 2.23, 95% CI, 1.15-4.67" for 1-year retention, while the Results text states "1 year: aOR of 2.32; 95% CI, 1.15-4.67". The Results text states that age 50 to 59 was associated with "a 27%" decreased likelihood of discontinuation "(aHR of 0.63; 95% CI, 0.42-0.95)", and the Discussion repeats the 27 percent figure. The abstract's Conclusions say "more than 25%" instead.

## Deterministic Forensic Verification

Precheck found three tables, one figure and no printed test statistics suitable for the NHST kernel. The table cells were therefore checked as contingency and denominator reconciliations. In total, 75 Table 1 percentage cells were examined (15 rows by 5 columns). Of these, 52 reproduce from their printed count and denominator, 9 do not, and 14 cannot be tested because the subgroup denominators of the four footnoted rows are not printed.

The 9 failing cells are sealed as separate checks (chk-2 to chk-10). Three overall race percentages (Latinx 57 of 239 gives 23.85 percent, not 61; non-Latinx Black 26 of 239 gives 10.88 percent, not 28; non-Latinx White or Other 11 of 239 gives 4.60 percent, not 12) are checks chk-2 to chk-4. Four single cells fail a 1-unit rounding test on their printed column N: uninsured aged 60 to 72 (2 of 24 is 8.33 percent, printed 9; chk-5), any psychiatric history aged 22 to 39 (61 of 83 is 73.49 percent, printed 74; chk-6), cannabis use aged 40 to 49 (22 of 62 is 35.48 percent, printed 36; chk-7) and cocaine use aged 40 to 49 (17 of 62 is 27.42 percent, printed 28; chk-8). Two cells cannot be reproduced for any whole-number denominator: stable housing aged 40 to 49 (27 of at most 62 is never 65 percent; chk-9) and prior methadone treatment aged 60 to 72 (10 of at most 24 is never 58 percent; chk-10).

The race counts are sealed as a margin failure (chk-1). The three age-group columns of the race rows sum to 170 Latinx, 41 Black and 28 other, which is 239 in total and matches the column N values. The printed Overall column gives 57, 26 and 11, which sum to 94. The printed overall percentages (61, 28, 12) reproduce on 94 and not on 239. No footnote or sentence states a race-specific exclusion, so the Overall column cannot be reconciled with its own age columns. The Results sentence "Participants were 61% Latinx and 28% non-Latinx Black" repeats the same overall values; on the age-column sums the figures would be 71 percent and 17 percent.

One further discrepancy is listed but unsealed, because it rests on denominators the paper does not print. The prior buprenorphine overall value 79 (45) reproduces on the non-missing denominator 176 (239 minus the printed 63). The four age-column percentages reproduce on denominators of 72 or 73, 43, 51 and 17. Those sum to 183 or 184, which implies 55 or 56 missing cases across the four columns, not 63. No overall denominator from 174 to 177 reproduces the printed 45 percent and also agrees with a subgroup sum of at least 183, so the gap of 7 or 8 is not closed by a different overall denominator. The four age-column denominators are inferred from rounded percentages, so this comparison is not counted in the verdict.

The abstract's 1-year adjusted odds ratio for age 50 to 59 is sealed as a claim mismatch (chk-12). The value 2.23 in the abstract differs from the 2.32 in Table 3 and in the Results text by 0.09. The tolerance for two printed two-decimal values is 0.01, so the gap is far outside rounding. The confidence intervals of both statements are identical (1.15 to 4.67).

The remaining cells reproduce. The 48 printed cells of the 11 rows without footnotes that are not listed above are sealed as one clean check (chk-13). The four overall percentages of the footnoted rows (45, 60, 66 and 75 percent) reproduce on the denominators 176, 176, 172 and 171. Those denominators are derived from the printed footnote counts and are not printed, so these four cells are reported here and not sealed. The primary Table 2 adjusted hazard ratio for age 50 to 59 (0.63, 95% CI 0.42 to 0.95; chk-14) and the primary Table 3 one-year odds ratio for age 50 to 59 (2.32, 95% CI 1.15 to 4.67; chk-15) are sealed as clean checks in the log-ratio midpoint kernel. The other 19 printed intervals (5 in Table 2 and 14 in Table 3) were run through the same kernel and also lie within rounding of their point estimates on the log scale; they are not sealed separately, because the tables print no standard error, t statistic or p value that could fail independently of the interval.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The mechanism diagram shows how the sealed findings connect. The Overall race column fails on the printed column N and on its own age columns; the single-cell failures fail on their own column N. No sealed item changes a printed significance decision, because the Table 2 and Table 3 estimates and intervals were not altered by any failing cell.

The rounding sensitivity was computed for each failing cell. For the four 1-unit misses, the printed value is reproduced only if the denominator is one unit different: 23 for the uninsured cell (2 of 23 is 8.70 percent), 82 for the psychiatric history cell (61 of 82 is 74.39 percent), 61 for the cannabis cell (22 of 61 is 36.07 percent) and 60 or 61 for the cocaine cell (17 of 60 is 28.33 percent and 17 of 61 is 27.87 percent). For the uninsured cell, the printed insurance rows in that column (19, 3 and 2) sum to 24, so 23 is not the printed partition. For the other three, the paper states no missing data for those rows while the other rows in the same column reproduce on the printed N.

For the two impossible cells, no integer denominator produces the printed value. Truncation instead of rounding would turn 10 of 17 (58.82 percent) into 58 and 27 of 41 (65.85 percent) into 65. The paper does not use truncation: 79 of 176 is printed as 45 (44.89 percent) and 113 of 172 is printed as 66 (65.70 percent), so truncation is not the printed convention. Using the denominator implied by the footnote for stable housing (42 for the age 40 to 49 column), 27 of 42 is 64.29 percent, which still does not print as 65.

The abstract odds ratio mismatch has one benign alternative that cannot be excluded from the text alone: the abstract could describe a sensitivity model reported in Table S2, which was not retrieved. Against that reading, the abstract's confidence interval equals the main-model interval exactly, and the Results text uses 2.32 for the same main model.

## Falsification Checks & Alternative Explanations

The sealed checks were rerun under each benign alternative that the paper does not rule out. The race margin and race percentages do not depend on any missing-data assumption, because the age-group columns of the race rows sum exactly to 239 and the printed overall counts sum to 94; no reading of the footnotes produces 94 counted people in an Overall column that contains 239 participants. The four 1-unit misses are not explained by any footnote, and the alternative denominators listed above are either not the printed partition or are not stated by the paper. The unsealed prior buprenorphine gap depends on inferred age-column denominators, and the paper prints no column-level missing counts that would test it.

The 27 percent statement in the abstract and Results text was not sealed. Since the printed adjusted hazard ratio is 0.63, the implied reduction in hazard is 37 percent (1 minus 0.63). No kernel mode tests a percentage derived from a hazard ratio, so this item is reported here as unsealed. It is the reason the headline impact is recorded as unclear.

Table 1 p values (chi-squared or Fisher exact, stated in the Methods only as "where appropriate") were not recomputed, because the test used for each row is not stated and the choice changes the result. The median treatment durations (197, 145, 310 and 170 days) and the 1-year and 2-year retention percentages in the Results text were not checked, because no denominator for those retention estimates is printed. The sample size of each Cox or logistic model is not printed, so the model denominators cannot be reconstructed.

## Limitations & Scope of Verdict

This verdict covers the printed content of the JATS full text, the printed tables and the abstract. Supplementary Tables S1 and S2 were not retrieved and were not read. The denominators used for the four footnoted rows were derived from the printed footnote counts (for the overall columns) or from rounding bounds of the printed subgroup percentages (for the unsealed prior buprenorphine comparison); the derived values are stated where they are used. The sealed findings are deterministic arithmetic and text-to-table consistency checks. They do not establish how any value was produced, and they do not assess whether the study design or its analysis is appropriate. The headline impact is recorded as unclear for the reason given in the falsification section.
