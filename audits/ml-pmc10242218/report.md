# Audit Report: A foundational vision transformer improves diagnostic performance for electrocardiograms.

- Work ID: `ml-pmc10242218`
- Track: `ml-compbio`
- DOI: `10.1038/s41746-023-00840-9`
- PMCID: `PMC10242218`
- Journal: NPJ digital medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10242218` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10242218&retmode=xml` (SHA-256: `62da9d21dca038ac2457780067984b4660eb315c17c88d783d485d822630794a`)

The target is a 2023 machine learning paper that pre-trains a vision transformer (HeartBEiT) on ECG images and fine-tunes it for three outcomes: low left ventricular ejection fraction (LVEF), hypertrophic cardiomyopathy (HCM) and ST-elevation myocardial infarction (STEMI, PTB-XL data). The main text has one table (Table 1, dataset sizes and outcome prevalence). The article was received on 2023-01-13, accepted on 2023-05-05 and published on 2023-06-06. The automated pre-screen found one table, five figures, no printed p values and no retraction or correction notices. Supplementary Tables 1 and 2 and Supplementary Figures 2 to 12 were not downloaded, so the AUROC and AUPRC values that appear only there were not checked. The MSHS ECG records are not public and were not retrieved.

## Audited Claims & Verbatim Quotes

The audited claims are the sample sizes and outcome prevalences that the results text states alongside Table 1, the dataset total for the PTB-XL (STEMI) data, and the percentage gains that the text computes from printed AUROC and AUPRC values.

Four rows of text against table do not agree and are sealed. The results text states "The prevalence of HCM in the training set was 38%", and Table 1 prints 37.4 for the HCM fine-tuning column. The text states "3,859 ECGs from a holdout set of patients from Morningside were used for external validation (Table 1)", and Table 1 prints 13,859 in the HCM external column. The LVEF results state "20,448 samples from MSHS in testing", and Table 1 prints 128,687 for the Low LVEF testing column. The PTB-XL paragraph states "The PTB-XL dataset contains 21,799 total ECGs from 18,869 patients: 17,449 ECGs were used for fine-tuning and 4352 to test the model", and Table 1 prints 17,449 and 4,352 for those two sets.

Ten further text-against-table pairs agree within tolerance and are not sealed. These cover the LVEF prevalence (18% against 18.4), the LVEF internal-testing prevalence (18.5% against 18.6), the STEMI prevalences (5.7% and 5.4%), the LVEF external count (1,480), the HCM testing count (20,448), the HCM fine-tuning count (78,831), the STEMI fine-tuning and testing counts (17,449 and 4,352) and the HCM internal-testing prevalence (38.8%).

## Deterministic Forensic Verification

Rows run and counted after the final seal: 13 `claim_consistency` matched comparisons of a text value against its Table 1 value, of which 10 passed and 3 failed; 1 `supplement_conservation` denominator check, which failed; and 15 percentage gains recomputed from printed values, of which all 15 lie within rounding bounds. Sealed checks: 4 (3 matched, 1 denominator). The sealed count matches the checks list printed by the verification step.

The matched comparisons use the kernel tolerance, which is half a unit at each side's printed decimals added together. The HCM training prevalence gap is 0.6 against a tolerance of 0.55, so it fails. The HCM external count and the LVEF testing count differ by 10,000 and 108,239 at zero decimals, so both fail. The LVEF internal-testing prevalence gap is 0.1 against a tolerance of 0.1, which is at the edge and passes, so it is not sealed.

The PTB-XL denominator check sums the two printed subgroup counts to 21,801 (17,449 + 4,352, derived) against a printed total of 21,799. The parts exceed the total by 2 ECGs (derived).

Percentage gains recomputed from printed values (derived; printed value in brackets, rounding bounds from the printed two-decimal AUROC or AUPRC values): LVEF AUROC gain over ViT-B/16 28.4% [derived 28.36; bounds 26.67 to 30.08], over EfficientNet-B4 5.2% [derived 4.88; bounds 3.64 to 6.13], over ResNet-152 2.4% [derived 2.38; bounds 1.18 to 3.59]; LVEF AUPRC gains 90.3% [90.32], 22.9% [22.92] and 13.5% [13.46]; HCM AUPRC gains 36.7% [36.74], 6.3% [6.35] and 4.7% [4.69]; HCM external AUROC gains 21.3% [21.31], 7.2% [7.25] and 8.8% [8.82]; STEMI AUPRC gains 107.4% [107.41], 19.1% [19.15] and 40.0% [40.00]. Each printed gain is consistent with the printed inputs at the stated precision. The three values marked near a boundary (6.3, 7.2 and 19.1) sit within 0.01 of a rounding threshold and are listed here for that reason.

Other derived checks: 1% of 511,491 LVEF ECGs is 5,114.9, and the printed 5,114 is the rounded-down figure. Pre-training of 300 epochs at about 6 hours per epoch is 1,800 hours, or about 2.46 months, consistent with "around 2.5 months". The 224-pixel input with 16-pixel patches gives 14 by 14 = 196 patches. The 1,000-by-1,000 pairs in the Wasserstein procedure give 10^6 pairs. The Discussion prevalence of 5.6% for STEMI matches the pooled prevalence of the two printed sets, which is 5.64% (derived, weighted by the two printed counts).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the HCM training prevalence, the printed 37.4 rounds to 37 at zero decimals. Even at the full rounding interval of 37.35 to 37.45, the smallest possible gap to the text value, whose interval is 37.5 to 38.5, is 0.05 points (derived). No value compatible with the printed table gives 38%.

For the HCM external count, the gap of 10,000 equals the text value with a leading 1 inserted. If the table value were the true count, the text would need to read 13,859. If the text value were true, the table would need to read 3,859. The paper does not state which is correct, so the sensitivity of the external CIs to this count is unknown.

For the LVEF testing count, the text value 20,448 equals the printed HCM testing count in Table 1. If 128,687 were correct, the LVEF testing set would be about six times the size the text states. Neither value is reproduced elsewhere in the paper for the LVEF set.

For the PTB-XL total, the two subgroup counts sum to 21,801. To reach the printed total, one subgroup would need to be 2 ECGs smaller, for example 17,447 or 4,350 (derived). Either change alters only the last digit of a printed count, so a small copying slip is possible. The paper states no excluded or missing ECGs, so no declared exclusion was entered into the check.

## Falsification Checks & Alternative Explanations

For each matched comparison, the two values were tested as a same-population claim. The text and Table 1 use the same labels for the same cohorts in every sealed pair, so a different population does not explain the gap. The paper does not state any exclusion, split or alternative denominator for these counts, so none was applied.

For the PTB-XL sum, the check was rerun with no declared exclusion. An undeclared exclusion cannot explain the gap, because leaving ECGs out would make the parts sum to less than the total, and here they sum to more. The Methods state that no patient was in both training and testing data, so overlap between the two sets does not explain it either. The Methods repeat the total of 21,799. The check remains sealed as a mismatch.

Two open screening leads name ResNet-152 estimates (0.68 against a printed 95% CI of 0.68 to 0.69 for HCM external validation, and 0.47 against 0.46 to 0.47 for STEMI AUPRC at 1% of training data). In each case the printed estimate equals one printed CI limit at two decimals. Using the stated half-unit tolerance (0.005 at two decimals), the estimate lies inside the interval, so neither is a kernel failure. The screening pairs each estimate with the nearest interval in its sentence, which explains the lead. Neither value was sealed.

Other items are not sealed. The STEMI AUPRC of HeartBEiT is printed as 0.56 with a 95% CI of 0.56 to 0.66, so the estimate lies on the lower limit of its own interval. An estimate on the limit of its interval is still inside it, and a bootstrap interval need not be symmetric, so the interval was not treated as a finding. The comparator CI for ViT-B/16 is printed as "0.26-37" with no leading zero on the upper limit. It is read here as 0.26 to 0.37 and contains the printed estimate 0.27. Neither reading changes the recomputed gain.

The text states that HeartBEiT's STEMI AUPRC is "non-significantly lower" than EfficientNet-B4 at 100% of training data. No p value or test statistic is printed, so that statement could not be tested.

The text gives "approximately 20.3%, 1.1%, and 2.2%" gains at 100% of STEMI training data and several gains at 1% of HCM data. These values are derived from supplementary AUROC values that were not downloaded, so they were not checked.

## Limitations & Scope of Verdict

The verdict covers the main-text printed counts, prevalences and recomputable percentage gains. It does not cover the supplementary tables or figures, the bootstrap CIs (which were not recomputed from data), the Grad-CAM figures, the code repository linked in the paper (not retrieved) or the MSHS data (not public). The three text-against-table mismatches and the PTB-XL total are counts as printed in this version of the article. They show that the printed values do not agree with one another. They do not establish which value is correct, and they do not show any effect on the reported classification results. The two sample-size mismatches do not affect the headline. The headline compares models scored on the same test sets, and no printed AUROC or AUPRC is calculated from these counts.
