# Audit Report: Measuring Women's Empowerment in Sub-Saharan Africa: Exploratory and Confirmatory Factor Analyses of the Demographic and Health Surveys.

- Work ID: `psyc-pmc6018402`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2018.00994`
- PMCID: `PMC6018402`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

This audit covers a 2018 Frontiers in Psychology article that uses Demographic and Health Survey (DHS) data from 19 sub-Saharan African countries to build regional factor structures for women's empowerment. The canonical source is the PMC JATS XML, retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6018402&retmode=xml` with SHA-256 `65c758f758d58c8a485d299618a99744a78828af289584dd9f9f82e9707646a5`. The article has two tables and two figures in the main text. The PMC S3 manifest lists one supplement file, `Table_1.doc`, which was not opened in this audit.

The article's sample is described in the Methods. The text states that 167,163 partnered women remained after excluding single, widowed, divorced and separated women, that listwise deletion left a complete-data prevalence of 66.6 percent, and that the final analysis used 111,368 partnered women (Table 1). Precheck reported a PubPeer thread (one comment, last dated 2018-06-29) as public scrutiny. The thread was not read in this audit, and it is recorded in `prior_scrutiny` in `proof.json` from the precheck lead only.

Precheck reported `nhst_scanned=0`. Opening the tables showed that Table 1 holds counts and totals, so the paper was not released at the precheck step. Table 2 lists variable names by domain and region. Figure 2 (factor loadings) is an image; its values were not read for this audit.

## Audited Claims & Verbatim Quotes

Claim 1, Table 1 all-countries row: "All countries Sub-Saharan Africa 247,888 111,368". The 247,888 figure is the printed total women sample. It is the subject of the sealed check.

Claim 2, Methods: "Of the remaining 167,163 partnered-women, those with missing entries on variables included in this study were excluded from the study using listwise deletion. The prevalence of women with complete data after listwise deletion was 66.6%."

Claim 3, Methods: "Overall, the final analysis was limited to 111,368 partnered-women with complete information on the variables used in the study (Table 1 )."

All three quotes were extracted with `desk.py quote` against the cached JATS XML.

## Deterministic Forensic Verification

Rows run: 1 sealed check (`claim_consistency`, mode `flow`: the 19 country rows against the printed all-countries total), plus hand reconciliations listed below. Rows sealed: 1. Only that one row is sealed, because it is the only one that fails a kernel check.

Printed values versus derived values. Printed: all 19 country rows (total women sample and selected women sample), the four regional selected totals (16,047; 11,993; 19,683; 63,645), 111,368, 247,888, 167,163 and 66.6 percent. Derived: the sums of the country rows (247,488 for total women sample; 111,368 for selected women sample), the implied percentage 111,368 / 167,163 = 66.62 percent, and the gap 247,888 - 247,488 = 400. No value was read off a figure image.

Count reconciliations (count-only, not substantive, not sealed). Selected-women column: Central (3 rows) 16,047, East (3) 11,993, Southern (4) 19,683, West (9) 63,645; each matches its printed regional n, and the four sum to 111,368, which matches the printed total. Total-women column: Central 34,667, East 30,518, Southern 49,345, West 132,958; these regional sums are derived and have no printed comparison. The 19-row total is 247,488, which does not match the printed 247,888 (see the sealed finding).

Percentage check (hand-verified, not sealed). 111,368 / 167,163 = 66.622 percent. The printed 66.6 percent lies in the interval [66.55, 66.65), and the derived value is 0.022 from the printed figure, inside the half-unit rounding tolerance. The counts are exact integers, so the only rounding uncertainty is the printed one-decimal percentage. No kernel mode binds a two-count proportion, so this check is not sealed and does not count toward a clean verdict.

Table 2 item counts (hand-counted, not sealed). Central 13, East 10, Southern 12, West 14. These match the text (West n = 14; Central n = 13; East n = 10; Southern n = 12). The paper's text also refers to "the 26 retained variables"; Table 2 lists 15 distinct variable names. The paper does not state how the 26 maps to the names, and no kernel check tests this count, so it is not sealed.

Near or failing rows. The failing row is the all-countries total (sealed, chk-1). The 66.6 percent row sits inside tolerance but is near the rounding boundary of its printed precision, so it is listed here. No other row misses or sits near a threshold.

Weighted or subgroup means: none are printed, so the sibling-split rule does not apply.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Printed all-countries total: 247,888. Sum of the 19 country rows: 247,488. Gap: 400, which is 0.16 percent of the printed total. Because the counts are exact integers, the half-unit rounding tolerance is 0.5 and the gap is far outside it.

A one-digit change closes the gap. Changing the hundreds digit of the printed total from 8 to 4 gives 247,488, which equals the row sum. A one-digit change to any single country row would also close the gap; the printed data cannot tell which of these is the typo. The total-row typo is the simplest explanation, but the paper does not state which number is wrong.

Sensitivity to the denominator. If the total were instead the 19-country sum plus the four excluded countries (Republic of Congo, Guinea, Liberia, Senegal), those four totals would have to sum to exactly 400. The paper does not print their counts, and 400 is well below the 5,329 to 38,948 range of the printed country rows, so this alternative is not supported by the printed values. The partnered-women denominator (167,163) does not reconcile either: 247,488 - 167,163 = 80,325, and the paper prints no matching exclusion.

Effect on the analysis: the factor analyses use 111,368 partnered women, which reconciles. The 400 gap is in the descriptive total column and does not feed the reported factor structure.

## Falsification Checks & Alternative Explanations

The supplement. The PMC S3 manifest lists `Table_1.doc` as a supplement. It was not opened in this audit, so its footnotes were not checked and no supplement-based check was run. If that file prints a different all-countries total, the sealed finding would need to be re-examined against it.

Matched context. The Methods state the listwise-deletion rule, the 111,368 analysis count, and 19 retained countries, which matches the 19 rows of Table 1. The sealed check uses only main-text values.

Benign alternatives. (1) A typo in one country row instead of in the total: both explanations close the gap, and the printed data cannot separate them. (2) Inclusion of excluded countries in the total: not supported by the printed values, as above. (3) A different denominator such as partnered women: does not reconcile, as above. (4) Rounding: counts are exact integers, so rounding does not explain a 400 gap. Under each benign alternative the gap either persists or requires a number the paper does not print, so the finding is provisional.

Factor-analysis outputs. The text reports a KMO of 0.80 and a Bartlett test significant at alpha = 0.01 without a printed chi-square value, and the variance explained (53.4 to 61.2 percent) is labelled "data not shown". No printed statistic in these results can be recomputed deterministically, so they are not sealed.

## Limitations & Scope of Verdict

The verdict covers the main-text tables, the Methods counts and the 66.6 percent statement. The supplement (`Table_1.doc`), the PubPeer thread and Figure 2 were not examined. The factor-analysis results (loadings, fit indices, and variance explained) cannot be recomputed from the printed values, so the audit does not assess them. The verdict is FINDING_CONFIRMED on one provisional table-arithmetic defect, a 400-woman gap between the printed all-countries total and the sum of the 19 country rows. The defect is in a descriptive total that the reported analyses do not use. The audit does not determine which printed number is wrong.
