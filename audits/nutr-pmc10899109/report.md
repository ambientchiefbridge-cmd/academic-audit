# Audit Report: The Molecular Twin artificial-intelligence platform integrates multi-omic data to predict outcomes for pancreatic adenocarcinoma patients.

- Work ID: `nutr-pmc10899109`
- Track: `nutrition-epi`
- DOI: `10.1038/s43018-023-00697-7`
- PMCID: `PMC10899109`
- Journal: Nature cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc10899109` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10899109&retmode=xml` (SHA-256: `c69bd35771ef4e0d8b9d039aef4ae5ffb6866f9da0278b916ff22b1813ea8f27`)

The article is a 2024 research paper on machine-learning models that predict disease survival after surgery for pancreatic ductal adenocarcinoma. The discovery cohort (MT-Pilot) has 74 patients with resected tumours, 45 of whom were recorded as deceased (61%) at the analysis date of 21 October 2021. Models were evaluated with leave-one-out cross-validation in that cohort and then tested on four external datasets (TCGA, JHU cohort 1, JHU cohort 2 and MGH). The JATS record gives received 2022-08-31, accepted 2023-11-30 and published 2024-01-22. The cached source contains two tables. Table 1 gives counts (true and false positives and negatives), sample numbers and feature numbers for the discovery cohort, with accuracy, PPV, sensitivity and specificity. Table 2 gives validation performance with sample numbers but no counts. The supplementary tables (Supplementary Tables 1 to 14), the Extended Data figures and the main-text figure images were not retrieved, so no value read from them is tested here.

## Audited Claims & Verbatim Quotes

The checked claims are the accuracy and PPV values with 95% limits stated in the Results, the total feature count stated in the multi-omic section, and the printed counts in Table 1.

- Multi-omic model: "an accuracy of 0.85 (95% CI 0.73-0.96) and PPV of 0.87 (95% CI 0.75-0.99)". Table 1 prints the same values. Reproduced.
- Plasma proteins, Results sentence (sealed as chk-3): "PPV of 0.80 (95% CI 0.68-0.90)". Table 1 prints the upper limit as 0.92, and a second Results sentence on the same analyte prints 0.68-0.92.
- DNA CNVs, Results sentence (sealed as chk-4 and chk-5): "an accuracy of 0.65 (95% CI 0.57-0.80)". Table 1 prints 0.65 (0.54-0.76) for accuracy and 0.68 (0.57-0.80) for PPV.
- Feature total (sealed as chk-2): "The 6,363 individual features from the single-omic sources were combined". Table 1 prints 6,363 for the multi-omic row and the eleven analyte rows print 257, 29, 1,130, 406, 331, 2,000, 819, 648, 126, 611 and 1 features.

## Deterministic Forensic Verification

Five checks are sealed. Check chk-1 is a contingency check over all 12 Table 1 rows. It binds the 48 printed counts and the 12 printed No. of samples to the table and confirms that each row sum equals its printed total. All 12 row sums reproduce. The 48 percentages (accuracy, sensitivity, specificity and PPV for each row) were recomputed by hand from the same counts and reproduce at the printed precision; they are not sealed as a kernel check, because the printed proportions cannot be bound to the percentage field the contingency check uses. Checks chk-2 to chk-5 are the four mismatches listed below.

| Check | Claim | Printed | Recomputed or second printed value | Result |
| --- | --- | --- | --- | --- |
| chk-1 | Table 1 row sums (sealed); 48 percentages (by hand) | printed counts and No. of samples; 2-decimal proportions | row sums; exact count ratios | row sums reproduce; percentages reproduce at printed precision |
| chk-2 | 11 analyte feature counts vs multi-omic total | total 6,363 | sum 6,358 (6,357 without CA 19-9) | gap of 5 features |
| chk-3 | plasma protein PPV upper limit | Results 0.90; Table 1 0.92 | second Results sentence 0.92 | mismatch of 0.02 |
| chk-4 | DNA CNV accuracy lower limit | Results 0.57; Table 1 0.54 | Wald limit from 47/72 is 0.543 | mismatch of 0.03 |
| chk-5 | DNA CNV accuracy upper limit | Results 0.80; Table 1 0.76 | Wald limit from 47/72 is 0.763 | mismatch of 0.04 |

Text against table: the Results report accuracy and PPV with 95% limits for 12 analytes, giving 24 estimates and 72 printed values. Of these, 22 estimates match Table 1 on all three printed values. The two estimates with a failing limit are the plasma protein PPV and the DNA CNV accuracy, which is counted once in chk-4 and once in chk-5.

Interval recomputation: the Table 1 intervals for accuracy and PPV were recomputed as Wald intervals from the printed counts (estimate plus or minus 1.96 times the standard error of a proportion). Twenty-three of the 24 printed intervals reproduce at two decimals. The exception is the CA 19-9 PPV interval, discussed below. No kernel check recomputes a proportion interval from counts, so this recomputation is reported and not sealed.

Table 2: the validation table prints no counts, so its accuracy, PPV, sensitivity and specificity cannot be recomputed. Its intervals do not reproduce as Wald intervals on the printed validation sample numbers. The TCGA first row gives accuracy 0.96 (0.88-1.00) with 109 validation samples, where the Wald interval is 0.92-1.00. The JHU cohort 2 first row gives 0.98 (0.83-1.00) with 47 samples, where the Wald interval is 0.94-1.00. The method is not stated, so Table 2 is listed as unsealed.

Arithmetic in the text that was recomputed and found consistent: 45 of 74 deaths is 61%; 47 plus 27 patients is 74; 39 plus 40 significant transcripts is 79; 63 nuclear characteristics times 13 order statistics is 819 features; 2,908 regions over 71 slides is about 41 per case; 345,038 nuclei over 71 slides is about 4,860 per case; and the TCGA model with 3,423 features matches the Table 2 row with that feature count.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each mismatch, the counterfactual is the value that would make the two printed statements agree. For chk-3, an upper limit of 0.90 would require the table to print 0.90; it prints 0.92, and the Wald upper limit for 32 of 40 is 0.924, which rounds to 0.92. The second Results sentence on the same analyte also prints 0.92. The tolerance for two printed values at two decimals is 0.005 plus 0.005, that is 0.01, and the gap is 0.02, so the mismatch is outside the rounding tolerance.

For chk-4 and chk-5, the Wald accuracy interval for 47 of 72 is 0.543 to 0.763, which rounds to the table values 0.54 and 0.76. The text values 0.57 and 0.80 are the printed PPV interval for the same row, computed as 0.568 to 0.798 from 43 of 63. Neither text value changes the reported point estimate of 0.65. The gaps are 0.03 and 0.04, against a tolerance of 0.01.

For chk-2, the eleven analyte counts sum to 6,358. The total printed in the multi-omic row and in the text is 6,363, a difference of 5 features, about 0.08 percent. The counts are integers, so rounding cannot close the gap. Two digits differ between 6,358 and 6,363, so no one-digit transposition or change closes it. Excluding CA 19-9 gives 6,357, still 6 short. Overlap between analytes would lower the combined total below the sum, so it cannot explain a total above the sum.

The headline accuracy and PPV values for the multi-omic model (0.85 and 0.87) and the ranking of single-omic analytes by accuracy and PPV are not changed by any sealed mismatch.

## Falsification Checks & Alternative Explanations

Chk-3 has a second Results sentence on plasma proteins that prints 0.92, so the paper itself is not consistent on this limit. Chk-4 and chk-5 are the same sentence and row; the paper states no different interval method for accuracy, and the matching of the text interval to the printed PPV interval for the same row is noted without a stated cause. Chk-2 has no benign arithmetic alternative: the paper states that the features were combined, and the analyte list in Table 1 is exhaustive for the single-omic sources the text names.

Unsealed items, with the reason for each:

1. CA 19-9 PPV interval (Table 1): printed 0.40-0.65. The Wald interval from 17 of 32 is 0.36-0.70, and the Wilson interval is 0.36-0.69. The printed half-width implies about 61 positive predictions. No kernel check recomputes proportion intervals from counts.
2. Clinical row class totals: TP plus FN is 50 and TN plus FP is 24 for 74 samples. The Results give 45 deaths of 74. The positive class is not defined in the table or the text, so the two cannot be paired.
3. Computational pathology row: TP plus FN is 47 for 71 samples, while the Results give DS=1 n=28 and DS=0 n=43 for the same slides. The same reason applies.
4. Sequencing counts: the Results state whole-transcriptome sequencing on 72 of 74 samples, and the RNA section and Table 1 state 57. No exclusion step is given for the difference.
5. CA 19-9 across time points: the Results give accuracy 0.59-0.64 (95% CI 0.47-0.76) and PPV 0.52-0.61 (95% CI 0.40-73). The interval "0.40-73" cannot be read as printed, and the time-point table (Supplementary Table 6) was not retrieved.
6. PPV range in the Results ("by 7-19%"): the largest PPV gap between the multi-omic model (0.87) and a single-omic model is 21 points (DNA SNVs, 0.66). The same model's accuracy gap, 21 points, falls within the printed accuracy range of 10 to 21. Percentage points are assumed here; the relative reading does not reproduce either range.
7. Hazard ratios in the RNA validation: HR 2.17 (1.28-3.66) gives a Wald z of 2.89 and p of 0.0038, against the printed log-rank P of 0.0031. A log-rank test is not a Wald test, and the Cox model is not stated in the cached text. HR 0.74 (0.49-1.12) gives Wald p of 0.153 against the printed 0.15.
8. Table 2 as described above: no counts, and intervals that do not reproduce on the printed sample numbers with a stated method.
9. Figure values (accuracy 0.85 and PPV 0.85 at 589 features in Figure 5a): read from a figure whose image was not retrieved.
10. Test p-values from t-tests in the computational pathology section (0.3 and 0.257): no test statistic or degrees of freedom are printed.
11. Accuracy and PPV ranges for drop-column analysis (0.85-0.83; 0.84-0.83): drawn from Supplementary Table 9, not retrieved.

## Limitations & Scope of Verdict

The verdict covers the printed numbers in the cached full-text XML: Table 1, the Results text, and the arithmetic stated in the text. Table 2 counts are not printed, so the validation results are outside the sealed checks. The supplementary material and figures were not retrieved, and values from them are not tested. The methods text in the cache does not state the interval method, so the Wald reproduction is a recomputation and not a stated method. The positive class for the confusion matrix is not defined, which limits the class-total comparisons to the unsealed list. The three sealed text mismatches and the feature total are small in size and do not alter the point estimates that carry the headline claims. This report describes printed values and what they reproduce to, and makes no claim about any other matter.

Counts: 12 table rows run in chk-1 (48 printed counts and 12 row totals), of which all 12 row sums reproduced, and 48 percentages recomputed by hand, all reproduced at printed precision. Text-against-table estimates run: 24, of which 22 match fully. Sealed checks: chk-1 (contingency, reproduced), chk-2 (denominator conservation, mismatch), chk-3, chk-4 and chk-5 (matched claims, mismatch). Unsealed items: 11, listed above.
