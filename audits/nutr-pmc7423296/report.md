# Audit Report: Treatment Outcomes in Adult Tuberculous Meningitis: A Systematic Review and Meta-analysis

- Work ID: `nutr-pmc7423296`
- DOI: `10.1093/ofid/ofaa257`
- PMCID: `PMC7423296`
- Journal: Open Forum Infectious Diseases (2020)

## Target Work & Canonical Source Anchors

The canonical source is the JATS full-text XML for PMC7423296 (`pmc_pmc7423296`, `jats_xml`), which carries the Results text and Table 1 (39 included studies). The audit covers the printed Results text, the Table 1 rows and the footnotes. The paper reports 39 included studies, 5,752 adults and pooled mortality and disability estimates. Forest plots (Figures 2 to 4) and supplementary appendices were not read as data. Pooled estimates are therefore not recomputed.

## Audited Claims & Verbatim Quotes

- Study count and scope: "Thirty-nine studies met our eligibility criteria for inclusion and analysis".
- Total adults: "Our meta-analysis includes reported treatment outcomes for 5752 adults".
- Classification subset: "A total of 37 studies (n = 5623 participants) reported the classification".
- Regional split: "A total of 26 (67%) studies were conducted in Asia".
- Asian share of mortality studies: "(n = 27; 70%)".
- HIV split: "Seven studies included 1078 HIV-positive patients: 302 (28%) from Africa".
- Probable TBM: "21% (1013/5623) with probable tuberculous meningitis".
- Five-year mortality: "2% (1/39) reported 5-year mortality".
- Drug resistance: "10 studies included patients with multidrug-resistant tuberculosis (n = 49)" and "isoniazid resistance (n = 112 participants)".
- Table 1 cells: for example "1 (0.1) 10 (8)" (Mai 2018) and "98 (61) probable, 42 (27) possible" (Li 2017).

## Deterministic Forensic Verification

Rows run: 137 printed percentage cells in Table 1 (134 round to the printed value under half-up or half-even rounding; 3 do not), and 26 percentages in the Results text (23 round correctly; 3 do not: 27 (70%), 2% (1/39) and 21% (1013/5623)). That makes 163 rows run and 6 failing. Thirteen checks were sealed: twelve `FINDING_CONFIRMED` checks for the failing rows and totals, and one passing check covering all 134 passing Table 1 cells.

Failing rows and totals sealed as findings:
1. Kalita 2014 (n = 34), confirmed cell "34 (34)". 34 of 34 is 100%.
2. Li 2017 (n = 154), probable-suspected cell "98 (61)". 98 of 154 is 63.6%.
3. Mai 2018 (n = 120), MDR cell "1 (0.1)". 1 of 120 is 0.83%, which rounds to 0.8.
4. Results, "2% (1/39)". 1 of 39 is 2.56%, which rounds to 3%.
5. Results, "27 (70%)". 27 of 39 is 69.2%. No integer denominator from 38 to 40 gives 70%; the window for a denominator giving 70% is 38.3 to 38.8, which contains no integer.
6. Regional split. Results print 26 Asian, 5 European, 5 African and 2 American studies, a sum of 38 against 39 included. Table 1 has 27 Asian rows, which sums to 39.
7. Total adults. Results print 5,752. The 39 Table 1 study sizes sum to 5,692; the gap is 60 and no exclusion is declared.
8. Classification subset. Results print 5,623 for 37 studies. The 37 Table 1 sizes (excluding Chen and Sheu, which do not report classification) sum to 5,563; the gap is again 60.
9. Africa HIV-positive count. Results print 302. The five African rows print 54, 106, 15, 106 and 3, a maximum of 284. No subset can reach 302.
10. MDR patients. Results print 49. The MDR column (14 printed cells, 10 non-zero) sums to 48.
11. Total adults in the Discussion. The Discussion says the review covers ">6000 adults". The Results print 5,752 and Table 1 sums to 5,692, both below 6,000.
12. Probable TBM share. Results print 21% of 5,623 with 1,013 cases. 1,013 of 5,623 is 18.0%.

Passing rows: 134 Table 1 percentage cells sealed as one passing check (`REPRODUCED_CLEAN`), and 23 text percentages checked by hand, including 10 (26%), 21 (54%), 8 (21%), 24 (62%), 15 (38%), 26 (67%), 5 (13%), 2 (5%), 6 (15%), 3 (8%), 7 (18%), 5 (13%), 28% (1354/4761), 48% (2302/4761), 20% (967/4761), 40% (2243/5623), 49% (2741/5623), 12% (663/5623), 302 (28%), 776 (72%) and 10/39 (26%). Near thresholds: Marais 2018 "3 (3)" is exactly 2.5 before rounding and passes only under half-up; Wasay "1 (0.2)" is 0.25 before rounding; Zhang "1" is 1.496 before rounding; Torok 2011 "158 (62)" is 62.45 before rounding.

Not sealed, with reasons:
- Isoniazid-resistant patients. Results print 112 patients in 10 studies. The INH column prints values for only 8 studies, and these sum to 110. The two studies not shown could hold the 2 missing patients, so the comparison is not like for like.
- Confirmed-TBM sum. The 36 printed confirmed cells sum to 2,225; the text prints 2,243 for 37 studies. The gap of 18 is equal to the blank Doganay confirmed cell, which is not printed as zero, so it cannot be tested.
- Functional outcomes. The text gives 10 studies using MRS (n = 6) or Barthel (n = 5), which is 11 if the sets are disjoint, and 10 + 10 + 5 = 25 against 24 prespecified studies. Overlap between tools is not stated, so the comparison is not deterministic.
- MRC grade shares. Grades I to III (1,354, 2,302 and 967) sum to 4,623 against a denominator of 4,761. The 138 patients (2.9%) without a printed grade are not described, so no partition can be asserted. Each share reproduces on its own.
- Probable-TBM counts by study. Only three rows print probable counts (44, 98 and 35), so the 1,013 total cannot be rebuilt from Table 1.
- Pooled mortality and disability estimates, subgroup pooled estimates and CI bounds. They depend on per-study event counts that the paper does not print in the text or Table 1 and on forest plots. They are not recomputed.
- Heemskerk 2016 suspected cell "214 (26) 174 (21)". Two numbers with no labels; the cell cannot be assigned.
- Narrative "3-fold higher mortality". Pooled values of 57% and 16% give a ratio of 3.56. This is a wording choice and is not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each failing percentage, the printed value and the count-and-denominator that would reproduce it are computed from the printed numbers. Printed values are the paper's numbers. Derived values are computed here. No value was read from a figure image.

- Kalita 2014, confirmed cell: 34 of 34 is 100%. No integer count out of 34 rounds to 34%; 11 of 34 is 32.4% and 12 of 34 is 35.3%. The printed 34% would reproduce under denominator 100, which is not the printed No.
- Li 2017, probable-suspected cell: the printed 61% is reproduced by 94 of 154 (61.0%), or by 98 of a denominator between 160 and 162. The printed count is 98 of 154, which gives 63.6%.
- Mai 2018, MDR cell: printed 0.1% with count 1 requires a denominator between 952 and 1,053. The printed No. is 120, which gives 0.83%.
- Results "2% (1/39)": a count of 1 gives 2% only with a denominator between 41 and 66. The printed denominator 39 gives 2.56%. Truncation rather than rounding would give 2%; truncation is not a listed rounding convention for this kernel and is not treated as a clearing assumption.
- Results "27 (70%)": a count of 27 gives 70% only at a denominator between 38.3 and 38.8. The gap between printed and derived values is 0.8 percentage points against a half-unit tolerance of 0.5.
- Probable TBM: 21% of 5,623 is about 1,181 (a 20.5% to 21.5% window gives 1,153 to 1,209). The printed count of 1,013 gives 18.0%. The printed 21% matches 1,013 of 4,761 (21.3%), the MRC grade denominator, but the paper prints 5,623 as the denominator for this sentence.
- Regional split: adding Table 1's 27 Asian studies to 5, 5 and 2 gives 39, which resolves the sum but not the printed 70% for the Asian share. The text value of 26 and the Table value of 27 both appear in the paper.
- Total adults and classification subset: both gaps are 60. No single printed study size would close the gap if it were removed, but a study of 60 patients absent from Table 1 would close both gaps exactly. The paper does not describe such a study.
- MDR count: a single patient separates the printed and summed values (49 against 48). The text counts 10 studies with MDR cases and the column has 10 non-zero cells, so the same studies are being compared.
- Discussion total: "about 6,000" would fit 5,752, but ">6000" does not.
- Africa HIV-positive count: 302 exceeds the 284 maximum, so no change in which African study is included can reconcile the printed value with Table 1 as printed. The gap is 18 patients.

## Falsification Checks & Alternative Explanations

For each `FINDING_CONFIRMED` row, the table footnotes were checked. Footnote b states that some participants were counted as both suspected and confirmed TBM, which could change denominators for classification cells but does not change the printed No. or the printed percentage denominators. The footnote on missing-data handling is quoted for the Table rows. For the Results text rows, the methods quote is the eligibility sentence; the HIV-data sentence was used for the HIV and MDR checks.

Alternative explanations tested and why they do not clear the findings:
- Alternative denominators. Rows 2, 5, 12 and the Mai cell were rerun under the denominators that would reproduce the printed percentage (see the counterfactual section). The paper does not state those denominators, and a denominator change is not one of the listed non-findings, so the rows remain findings. The alternatives are reported so that a reader can judge them.
- Truncation instead of rounding. Under truncation, row 4 (2.56 truncates to 2) would reproduce the printed 2%, while row 5 (69.2 truncates to 69) would still not reproduce the printed 70%. Row 4 is reported as a finding with this alternative stated.
- Study overlap in functional-outcome counts. The paper does not say whether the tool groups overlap, so those counts were not sealed. The isoniazid count was not sealed because two of its studies are not shown in Table 1.
- Blank Doganay cell. The confirmed-TBM total gap of 18 matches a blank cell, so it is not sealed.

The passing Table 1 check uses the printed No. as the denominator for every cell. It does not use any totals or p-values, because the rows are not a true partition.

## Limitations & Scope of Verdict

This audit reads the JATS XML text and Table 1 as printed. The PDF, the forest plots, the supplementary appendices and the included-study source papers were not read. Pooled estimates, I-squared values and subgroup estimates are not recomputed because the per-study event counts are not printed in the text. The verdict covers only the printed counts and percentages listed above. Whether any finding affects the paper's headline conclusions is marked `unclear` for the HIV count and `does_not_affect_headline` for the others, based on the printed claims only; no reviewer judgment is recorded here. The number of sealed checks is taken from the `verify` output.
