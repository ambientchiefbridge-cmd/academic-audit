# Audit Report: Accurate recognition of colorectal cancer with semi-supervised deep learning on pathological images.

- Work ID: `ml-pmc8563931`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-021-26643-8`
- PMCID: `PMC8563931`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8563931 (`pmc_pmc8563931`, kind `jats_xml`, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8563931&retmode=xml`, SHA-256 `5211dd400a7b474c750b94f07b0abc706db3233e5ef6c8c8fe8d5af8e6fb2fe0`). The editorial metadata in the record gives a received date of 2020-09-10, an accepted date of 2021-10-12, and a published date of 2021-11-02.

The paper trains semi-supervised (mean teacher) and supervised Inception V3 classifiers for colorectal cancer patches. The patch-level training and test data (Dataset-PATT) are drawn from 842 whole slide images (WSIs) of Xiangya Hospital. The full CRC collection is reported as 13,111 WSIs from 8,803 subjects across 13 sources (Table 1). The study also reports patient-level tests on 12 centers, a human-AI competition, and extended experiments on lung images (LC25000) and lymph node images (PatchCamelyon).

The printed values used in this audit are the Table 1 cells, the Table 2 and Table 3 cells and their printed percentages, and the patch and image totals stated in the Results and Methods text. Table 1 column sums and row sums were derived by the auditor. Both the subject total (8,803) and the slide total (13,111) reproduce from the printed cells. The NCT-UMM row contributes 86 slides with no class split, so the class-level slide sums (9,786 and 3,239) cover 13,025 slides.

## Audited Claims & Verbatim Quotes

The audited claims are the split proportions reported for the patch-level experiments and the lung experiments. The Table 2 caption reads: "Table 2 Training and testing set for CRC patch-level models. Model Class Dataset-PATT Dataset-PAT Training set Testing set Labeled Unlabeled a Model-5%-SSL". The Table 3 caption reads: "Table 3 Training and testing set for lung models. Model Class Dataset-lung Training set Testing set Labeled Unlabeled Lung-5%-SSL Adenocarcinoma".

The Methods state the Dataset-PATT split: "The Dataset-PATT was randomly divided into training set and testing set according to the proportions shown in Table 2 , and the patches from the same subject/WSI would not be in different sets, to ensure independence". The Results state the patch total and class totals: "Dataset-PATT included 62,919 patches (cancer 30,056, non-cancer 32,863) from 842 subjects (cancer 614, non-cancer 228, Table 1". The lung split is stated as: "The 20% images were used for testing, while the remaining 80% for training. A small number of labels (5%, 20% of 15,000 patches) together with a large number of unlabeled".

## Deterministic Forensic Verification

Five contingency checks were run on the printed split tables. In each check the printed cells were summed down each column and compared with the printed column total, and each printed percentage was recomputed as the count divided by the stated denominator and rounded to the printed precision. The denominators are derived from the printed values: 62,919 is the sum of the Table 2 Model-5%-SSL column totals (3,150 + 40,950 + 18,819), which matches the patch total stated in the Results text. The lung denominator of 15,000 is stated in the Methods (15,000 lung images, 5,000 per class) and equals the sum of the printed Table 3 totals (750 + 11,250 + 3,000).

Check chk-1 (Table 2, Model-5%-SSL). The labeled column sums to 1,645 + 1,505 = 3,150, the unlabeled column sums to 21,390 + 19,560 = 40,950, and the testing column sums to 9,828 + 8,991 = 18,819. The computed percentages are 3,150 / 62,919 = 5.006% (printed 5%), 40,950 / 62,919 = 65.084% (printed 65%), and 18,819 / 62,919 = 29.910% (printed 30%). All three reproduce.

Check chk-2 (Table 2, Model-10%-SSL). The labeled column sums to 3,290 + 3,010 = 6,300, the unlabeled column sums to 19,745 + 18,055 = 37,800, and the testing column sums to 18,819. The computed percentages are 6,300 / 62,919 = 10.013% (printed 10%), 37,800 / 62,919 = 60.077% (printed 60%), and 18,819 / 62,919 = 29.910% (printed 30%). All three reproduce.

Check chk-3 (Table 2, Model-70%-SL). The labeled column sums to 23,035 + 21,065 = 44,100 and the testing column sums to 9,828 + 8,991 = 18,819. The computed percentages are 44,100 / 62,919 = 70.090% (printed 70%) and 18,819 / 62,919 = 29.910% (printed 30%). Both reproduce.

Check chk-4 (Table 3, Lung-5%-SSL). Each class row sums to 250 + 3,750 + 1,000 = 5,000, matching the stated 5,000 per class. The labeled column sums to 750, the unlabeled column to 11,250, and the testing column to 3,000, for a total of 15,000. The computed percentages are 750 / 15,000 = 5.00% (printed 5%), 11,250 / 15,000 = 75.00% (printed 75%), and 3,000 / 15,000 = 20.00% (printed 20%). All three reproduce.

Check chk-5 (Table 3, Lung-20%-SSL). Each class row sums to 1,000 + 3,000 + 1,000 = 5,000. The column totals are 3,000 (labeled), 9,000 (unlabeled), and 3,000 (testing), summing to 15,000. The computed percentages are 20.00%, 60.00%, and 20.00%, against printed values of 20%, 60%, and 20%. All three reproduce.

All percentages in the five checks are derived by the auditor from printed counts. None was read from a figure image. The printed percentages were compared at their printed precision only. The patch counts in Table 2 carry a footnote stating that they are approximate because the patch count per WSI varies; the reproductions above use the printed counts as given.

The AUC and accuracy values, the Wilcoxon signed-rank p values, and the patient-level results were not recomputed. The per-run AUC values appear only as plotted points in Figures 2, 5, and 6 and in Supplementary Data 1, and the Wilcoxon statistic is not printed, so the reported p values cannot be recomputed from the text.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism checked here is the rounding relation between printed counts, the stated denominator, and printed percentages. A printed percentage at 0 decimals reproduces when the denominator lies in the interval given by its rounding half-unit. For the 65% cell (40,950 patches), the interval derived from the printed rounding is 62,519.1 to 63,488.4, and the denominator 62,919 lies inside it. For the 75% lung cell (11,250 images), the interval is 14,900.7 to 15,100.7, and 15,000 lies inside it. These intervals are derived from the printed rounding and were not asserted from the paper.

The sensitivity of each computed percentage to a half-unit change in a printed count is small. At a denominator of 62,919, a half-unit change in a count moves the percentage by 0.00079 percentage points. At 15,000 the corresponding shift is 0.00333 percentage points. Neither shift changes any printed percentage.

No counterfactual value is asserted for any reported statistic. The audit does not claim that a different split, count, or denominator would have produced the printed AUC values.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the printed percentages were computed on a different base. The interval results above show that the reproductions hold only for denominators in the stated ranges. For each Table 2 percentage, the denominator of 62,919 lies inside the interval derived from its rounding, so the reproduction holds for that base and is not an artifact of an arbitrary choice.

The second alternative is that the Table 2 counts are approximate. The footnote states that the patch numbers are estimated from the extraction proportion. The printed 5% labeled count of 3,150 differs from 5% of 62,919 (3,146) by 4 patches, which is consistent with the footnote. The reproduction uses the printed cells and does not depend on the approximation.

The third check concerns repeated tuples. The three class rows of Table 3 (Lung-5%-SSL and Lung-20%-SSL) and the two class rows of Table 4 are identical tuples. These rows follow from the stated balanced design of 5,000 per class and contain no test statistics, so the whole-row duplication rule does not apply.

The following discrepancies were observed and not counted as findings:

- Patch class totals. The Results and Methods text give 30,056 cancer patches and 32,863 non-cancer patches for Dataset-PATT. The Table 2 cancer rows sum to 32,863 (for example 1,645 + 21,390 + 9,828 at 5%) and the non-cancer rows sum to 30,056. The per-WSI averages stated in the text (49 and 144 patches) follow from the text totals. The two statements are each internally consistent, and the printed values alone do not establish which class label is correct.
- Lymph node testing set. The lymph node Results state a testing set of 36,728 patches. Table 4 prints 32,768 testing patches for every row (16,384 per class), and the same paragraph says 32,768 validation patches were not used. The text value does not match the table.
- Lymph node total. The Results give 294,912 lymph node images. The Methods give "up to 300,000 patches". The printed training total (262,144) and the 32,768 validation patches sum to 294,912 (derived).
- Table 1 examination percentages. The examination-type entries in Table 1 (for example 80%/20% for XH-Dataset-PT) describe examination type and cannot be checked against the subject counts. They were not counted.

The following reconciliations were verified as printed-count sums but were not counted as checks because they carry no printed percentage: the Dataset-PT total of 12,183 WSIs (the Table 1 slides for every row whose dataset usage includes PT, which is 13,111 less the 842 XH-PATT slides and the 86 NCT-UMM slides), the Dataset-HAC totals of 1,634 slides and 1,576 subjects, the seven-set total of 11,290 WSIs, and the group totals of 501 and 392 WSIs.

## Limitations & Scope of Verdict

The verdict covers the five contingency reconciliations above and nothing else. It does not assess model accuracy, AUC, p values, patient-level performance, the human-AI comparison, or the biological claims of the paper. Those values depend on per-run data that is plotted in figures or deposited in Supplementary Data 1, which was not retrieved. No value in this report was read from a figure image. The Table 2 and Table 3 cells were used as printed in the JATS table markup, with no re-typing from the rendered page.

The text-to-table mismatches listed above are reported as discrepancies only. The verdict is REPRODUCED_CLEAN for the split tables and does not extend to the mismatched statements.
