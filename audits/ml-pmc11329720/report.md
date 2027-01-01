# Audit Report: Harnessing the power of longitudinal medical imaging for eye disease prognosis using Transformer-based sequence modeling.

- Work ID: `ml-pmc11329720`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-024-01207-4`
- PMCID: `PMC11329720`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

The target is a 2024 npj Digital Medicine article on a transformer model that takes sequences of longitudinal fundus photographs and outputs time-varying risks of late age-related macular degeneration (AREDS) and primary open-angle glaucoma (OHTS). Its only printed table is Table 1, which describes the two longitudinal datasets. The canonical source is the PMC full-text JATS record (`pmc_pmc11329720`), whose SHA-256 is listed above. Supplementary files were not downloaded, so the full concordance tables that the text cites are not examined.

The article carries a published Author Correction dated 2024-09-09 (DOI 10.1038/s41746-024-01243-0). Read in full, the notice changes one author affiliation and no number, so it is recorded in `prior_scrutiny` and is not treated as a correction to any result here.

## Audited Claims & Verbatim Quotes

Three dataset figures in the text were compared with Table 1. Each quote below was taken from the cached source and verified against it.

- Introduction: "49,452 images from 4274 participants from the Age-Related Eye Disease Study (AREDS)". Table 1 prints "Images, n 49,592" for the AREDS total, and the data description prints "The AREDS data consisted of 49,592 images from 4274 unique patients and 7818 unique eyes".
- Data description, OHTS: "Approximately 11.9% of eyes developed glaucoma (88.1% censored) in an average of 7.22 years." Table 1 prints "Censored cases, n (%) 2830 (88.8)" for the OHTS total and "Years to disease, mean (sd) 7.38 (3.52)" for the same column. The training column prints 1966 (88.1) and 7.22 (3.61).
- Table 1 footnote: "The number of visits and years observed are reported per eye since each eye can possess a distinct disease status. The censoring rate is reported as a percentage of the number of unique eyes in the dataset, and the number of years to develop the disease is computed only from uncensored eyes."

The text also gives AREDS censoring of 87.8 percent (12.2 percent developed) and a mean time to event of 5.27 years, which match the AREDS total column. The OHTS sentence giving 9.70 visits and 9.20 years matches the OHTS total column. The split sizes in the text (70, 10 and 20 percent of patients) reproduce from the printed patient counts (AREDS 69.98, 9.99 and 20.03 percent; OHTS 69.94, 10.02 and 20.04 percent).

## Deterministic Forensic Verification

Precheck and the lead script reported no count or estimate leads, so the rows below were chosen from the table and text directly. In total 11 rows were run. Of these, 8 reproduced within the kernel tolerance and 3 did not. Nine checks are sealed: the three failures and six passing checks. Two passing weighted-mean rows (years to disease, AREDS and OHTS) were run and reproduced but are not sealed, because their sample sizes are derived by subtraction (eyes minus censored eyes) rather than printed.

Failing checks, all `claim_consistency` in `matched` mode with their own quotes:
1. AREDS image count, introduction 49,452 against Table 1 49,592 (difference 140 images). Sealed as a tier 2 discrepancy.
2. OHTS censoring, text 88.1 percent against Table 1 total 88.8 percent (difference 0.7 points at one decimal). Sealed as tier 2.
3. OHTS mean years to disease, text 7.22 against Table 1 total 7.38 (difference 0.16 years). Sealed as tier 2.

Passing checks, sealed as `REPRODUCED_CLEAN`: `subgroup_weighted_mean_conservation` for AREDS and OHTS visits and years observed (four rows, run with each split's n, mean and SD against the printed total). Recomputed weighted means were AREDS visits 6.344 (printed 6.34), AREDS years observed 6.471 (6.47), OHTS visits 9.704 (9.70) and OHTS years observed 9.197 (9.20); each is within the kernel's allowance of two half-units. The kernel's pooled-SD identity also holds for each of these four rows, with feasible total SD ranges of 3.2267 to 3.2369 (printed 3.23), 3.4282 to 3.4383 (3.43), 3.6741 to 3.6843 (3.68) and 3.6915 to 3.7018 (3.70). `contingency` for the censored counts of each dataset (two rows, three partitions each): every count and printed percentage reproduces, for example 4777 of 5461 eyes is 87.47 percent, printed 87.5.

Run but not sealed: the years-to-disease weighted means. AREDS gives 5.264 against printed 5.27 (inside tolerance), and OHTS gives 7.387 against printed 7.38 (inside tolerance). Their denominators are 956 and 358, uncensored eyes by subtraction, and the pooled-SD ranges (3.1683 to 3.1787 and 3.5046 to 3.5152) contain the printed 3.18 and 3.52.

Counts of leads from the lead script: 0 count or percentage leads and 0 estimate leads. Total rows run: 11. Total passed: 8. Total sealed: 9 (three failing, six passing).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the AREDS image count, 49,592 is the only value that reproduces the introduction's own dataset: the splits 34,399 + 5,129 + 10,064 sum to it, and the data description prints it too. A value of 49,452 would require the split counts to sum to 140 fewer images, which no printed figure shows. For OHTS censoring, 88.8 percent is the printed total; 88.1 percent is the printed training column (1966 of 2231). For OHTS years to disease, 7.38 is the total and 7.22 the training column. Each text value is therefore reproduced by exactly one printed column, and the rounding allowance at one decimal for a percentage is 0.05 points, so the 0.7-point gap lies far outside it. The derived figures are the OHTS developed share of 11.23 percent (358 of 3188 eyes) against the text's 11.9 percent, and the subtraction-derived uncensored denominators of 956 and 358 eyes.

## Falsification Checks & Alternative Explanations

Alternative reading for OHTS: the sentence could describe only the training partition. Two facts argue against it. The sentence reports the full-dataset visit and year values first, and it precedes the partitioning sentence. The AREDS sentence, written in the same form, matches the AREDS total column. The paper does not state which subset the OHTS figures describe, so the sealed discrepancies are stated as printed, and the reader can resolve them by reading the training column.

Alternative reading for the OHTS image count: the Methods report that 37,399 OHTS images were used and that final-visit images and repeat images were then removed, leaving 30,932. That explained reduction is not a finding, and it is not sealed. The AREDS Methods also describe removal of final-visit images, and the paper prints 66,060 AREDS images in the data used before that removal. Neither 66,060 nor any split count equals 49,452, so the 140-image gap in the introduction is not explained by any printed number and is sealed.

Rounding allowances: the half-unit tolerances used were 0.005 for two-decimal means, 0.05 for one-decimal percentages and 0.5 for integer counts. All passing rows lie inside them. Not sealed, and not treated as findings, are the weighted means whose denominators are subtraction-derived, and the bootstrap concordance estimates, which are listed below as untested.

Prior scrutiny: the Author Correction concerns one affiliation. It does not change Table 1 or the text figures above, so it does not account for the three discrepancies.

## Limitations & Scope of Verdict

The verdict covers the dataset description and Table 1 only. It does not cover the concordance indices, their bootstrap 95 percent intervals or the Welch t-test P values, because the resampled values and the test statistics are not printed. The intervals contain each printed point estimate, which is a containment check and not a recomputation. The attention-weight percentages (about 96 percent last visit, medians 0.864 and 0.812) cannot be recomputed from printed counts. Supplementary tables were not downloaded. No figure pixels were read. The three sealed discrepancies are descriptive, and the paper's headline prediction comparison is not judged by them. Nothing here addresses whether the model's design or its evaluation is appropriate.
