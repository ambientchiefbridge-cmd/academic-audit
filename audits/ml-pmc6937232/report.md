# Audit Report: Sensitive detection of EBV microRNAs across cancer spectrum reveals association with decreased survival in adult acute myelocytic leukemia

- Work ID: `ml-pmc6937232`
- Track: `ml-compbio`
- PMCID: `PMC6937232`

## Target Work & Canonical Source Anchors

- `pmc_pmc6937232` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6937232&retmode=xml` (full-text JATS XML retrieved for this audit)

The article applies a bioinformatics pipeline for EBV miRNA detection to miRNA-seq data of 8,955 tumor samples across 27 tumor types, mostly from TCGA and TARGET, plus 19 EBV-associated endemic Burkitt lymphoma tumors. Samples are classed as negative (10 counts per million or fewer of viral miRNA and EBER expression), positive (10 CPM or more), and within positive samples as medium (10 to 10,000 CPM) or high. The summary is Table 1, which prints a total, negative and positive count, and medium and high counts for each cancer type, with percentages in parentheses. Table 2 reports a multivariable Cox regression for adult AML. The Results text repeats some Table 1 values for gastric tumors.

Every number below is either printed in the article (quoted from the JATS XML) or derived by the auditor from printed values with Python. No value was read from a figure image. Supplementary material is referenced in the Methods and was not retrieved, so no supplementary value is used.

## Audited Claims & Verbatim Quotes

The Methods and abstract state the sample size: 8,955 tumor samples across 27 tumor types. The 27 printed row totals in Table 1 sum to 8,955 (derived), which agrees with that figure.

The Results text describes gastric tumors: "Interestingly, 68% (n = 321) of gastric cancers fall within the medium category". A later sentence reads: "Gastric tumors were interesting in that a majority (69.5%) fall within in the medium category". Table 1 prints the Stomach Adenocarcinoma row as 456 total, 105 negative (23%), 351 positive (76%), 317 medium (68.5%) and 34 high (7.5%).

The Results text also gives three totals over all samples: "EBV positive samples ≥ 10 CPMs total viral miRNAs and EBERs were detected in 10.1% (n = 903) of all tumor samples", "Overall, 10% (n = 898) of our samples fell within this category" for the medium level, and "88% (n = 7863) of samples screened had low to absent EBV miRNA expression levels". Table 1 prints no total row, so each was compared with the sum of its Table 1 column.

## Deterministic Forensic Verification

Table 1 has 27 rows and four count columns (negative, positive, medium and high). The printed percentages were recomputed against the printed row Total, which reproduces for every row. The footnote's phrase "the percent of the latter samples" does not name a denominator; the row Total was used because it reproduces the large majority of printed percentages, and no other denominator in the same row reproduces the failing cells.

Negative plus positive equals the printed Total in all 27 rows (derived). Of the 83 printed percentage cells, 68 reproduce on the row Total when rounded half-up or half-even to the printed decimals. The Lung Squamous medium cell (63 of 504, exactly 12.5%) is printed as 12%, which is the half-even rounding and is accepted as a tie. These 68 cells are sealed in one passing contingency check, with the negative and positive counts summing to each row Total.

Fifteen printed percentages do not reproduce, and each is sealed as a separate contingency check:
(1) Bladder Carcinoma negative: 412 of 456 is 90.35%, printed 9%.
(2) Bladder Carcinoma positive: 44 of 456 is 9.65%, printed 1%.
(3) Colon Adenocarcinoma negative: 368 of 462 is 79.65%, printed 8%.
(4) Colon Adenocarcinoma positive: 94 of 462 is 20.35%, printed 2%.
(5) Colon Adenocarcinoma medium: 94 of 462 is 20.35%, printed 2%.
(6) Lung Adenocarcinoma positive: 35 of 522 is 6.70%, printed 6%.
(7) Lung Adenocarcinoma medium: 35 of 522 is 6.70%, printed 6%.
(8) Rectal Adenocarcinoma positive: 41 of 161 is 25.47%, printed 33%.
(9) Rectal Adenocarcinoma medium: 40 of 161 is 24.84%, printed 24%.
(10) Sarcoma positive: 3 of 124 is 2.42%, printed 1%.
(11) Stomach Adenocarcinoma positive: 351 of 456 is 76.97%, printed 76%.
(12) Stomach Adenocarcinoma medium: 317 of 456 is 69.52%, printed 68.5%.
(13) Testicular Cancer positive: 4 of 134 is 2.99%, printed 2%.
(14) Thyroid Cancer negative: 501 of 503 is 99.60%, printed 99.5%.
(15) Thyroid Cancer medium: 2 of 503 is 0.40%, printed 0.5%.

Several of the failures are a single digit or a trailing zero (for example 90 printed as 9, and 10 printed as 1, in the Bladder row, and 80 and 20 printed as 8 and 2 in the Colon row). For each cell, no other printed denominator reproduces the value: the row Total is the only count that the row prints, and the other cells in those rows reproduce on it. No failing cell reproduces on an integer denominator within the printed row.

Medium plus high equals positive in 24 rows (derived). The footnote defines positive as 10 CPM or more, and the Results text defines medium as 10 to 10,000 CPM, so the medium and high levels partition the positive samples. Those 24 rows are sealed as one passing check. Three rows do not add up and are each sealed as a separate count-sum check: Liver Carcinoma (medium 12 plus high 0 against positive 11, one sample over); Lung Squamous Carcinoma (medium 63 against positive 62, one sample over); and Rectal Adenocarcinoma (medium 40 plus high 0 against positive 41, one sample short).

Results text against Table 1, gastric medium-level counts. The text gives n = 321 and 68% for the medium category; Table 1 gives 317 and 68.5%. Both are sealed as matched claims (two claim_consistency checks, one for the count and one for the percentage). The count gap is 4 samples against a matched tolerance of 1.0 (derived). The percentage gap is 1.0 point against a tolerance of 0.1 (derived). Within the article, the Results text itself gives 68% and 69.5% for the same quantity; the derived value 317/456 = 69.52% matches the 69.5% sentence and not the printed table value.

Text totals against Table 1 columns. The 27 row totals sum to 8,955 (derived), the full sample, so each column sum covers every sample. The Positive column sums to 914, against 903 in the text (gap 11). The Medium column sums to 866, against 898 (gap 32). The Negative column sums to 8,041, against 7,863 (gap 178). The text and the table use the same thresholds: 10 CPM or more for positive, 10 to 10,000 CPM for medium, and below 10 CPM for low or negative. Each gap is sealed as a conservation check. The three text totals also fail to agree with each other: 903 positive plus 7,863 low is 8,766 (derived), not 8,955.

The gastric sentence was also tested on its own count. 321 of the 456 stomach samples is 70.39% (derived), which prints as 70 and not the printed 68. It is sealed as a contingency check.

Sentences not sealed. (a) "the 10% at high levels" in the gastric paragraph: the sentence does not state whether it refers to the gastric high-level share (printed 7.5%) or to a different quantity. (b) High-level samples are given as "0.52% of the total samples", with no count; the High column sums to 49, which is 0.55% (derived). No kernel mode compares a percentage with an unprinted column sum. (c) "average of 336 samples per cancer": 8,955 divided by 27 is 331.7 (derived); no kernel mode tests a mean of counts. (d) Table 2: coefficients and p values are printed without standard errors, so no statistic can be recomputed.

Totals: printed rows run were 27 in Table 1 (83 printed percentage cells, plus 27 count-sum rows for negative and positive and 27 for medium and high). Sealed checks: 24. Of these, 1 passes across all rows, 1 passes across 24 medium/high rows, 13 are percentage findings covering the 15 failing cells (the Colon medium and positive cells, and the Lung Adenocarcinoma medium and positive cells, share identical counts and are sealed as one two-row check each, because identical checks are rejected), 3 are single-row count-sum findings, 2 are text-to-table claim findings, 3 are text totals against column sums, and 1 is the gastric percentage in the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each sealed finding, the counterfactual value is the single printed-input recalculation that reproduces the printed number in its row. Bladder, Colon, Lung Adenocarcinoma, Sarcoma, Testicular and Thyroid cells would reproduce at the value listed above (for example 90% for the Bladder negative cell). For Rectal, the medium value 25% and the positive value 25% reproduce. For the three count-sum rows, the printed medium or positive counts would need to be one sample different: Liver positive 12 instead of 11, or medium 11 instead of 12; Lung Squamous positive 63 instead of 62; and Rectal positive 40 instead of 41. For the gastric paragraph, 69.5% reproduces the table count of 317 on the printed Total of 456, and 68.5% does not.

Rounding: printed percentages were tested at their printed decimals. The half-up and half-even variants both count as a reproduction, per the kernel's rounding convention. The Lung Squamous medium cell is an exact tie (12.5%) and passes under half-even rounding.

Sensitivity to denominator: for each failing percentage, the row Total was the only printed count in that row, and the other printed percentages of the same row reproduce on it (derived). Dividing the failing counts by the overall total of 8,955 gives values far from the printed numbers (for example 412/8,955 = 4.6%, derived), so the overall total is not the denominator. The article's total of 8,955 is the sum of the printed row totals.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested for each sealed finding. (1) Different denominator: no other printed count in the same row, and no overall total, reproduces a failing value. (2) Missing data: Table 1 states no missing-data handling and the row counts sum to the printed Total, so no excluded category was found for the sealed cells. (3) Category definitions: the medium and high categories are defined by CPM thresholds in the Results text and footnote, so positive samples partition into medium and high. Three rows violate that partition by one sample; the article does not state a separate category for these samples, so the count-sum findings are reported as printed. (4) Text totals: the three overall counts could come from an earlier version of the data or a slightly different threshold, but the article prints the same thresholds in both places and describes no second sample set. (5) Gastric text versus table: the gastric text pair (68%, n = 321) and the figure-discussion pair (69.5%) disagree with each other, and the derived value supports 69.5%. The Table 1 cell is the discrepant printed value. (6) Ties: the Lung Squamous medium cell is an exact tie and was not sealed as a finding.

Falsification fields for each contingency finding quote the footnote wording on percentages ("the percent of the latter samples"), which does not name a denominator, and state that the table gives no missing-data rule. Claim-consistency findings record the matched context (same quantity, same dataset, same denominator) and the alternative that the text refers to a different subset, which the article does not describe.

## Limitations & Scope of Verdict

The verdict covers the printed values of Table 1 and the Results sentences that restate gastric and overall counts, as retrieved from the publisher's JATS XML. Table 2 and the survival analysis were not testable because standard errors are not printed. Supplementary material was not retrieved. The article's sequence data and analysis code were not checked, so no pipeline output was reproduced. The verdict is limited to internal arithmetic consistency among printed values. It makes no statement about the detection pipeline, the CPM thresholds, the biological interpretation, or the survival association. Fifteen percentage cells, three count-sum rows, two gastric text-table claims, three overall text totals and one gastric percentage in the text are sealed as discrepancies. None of them bears on the AML survival result reported in the abstract.
