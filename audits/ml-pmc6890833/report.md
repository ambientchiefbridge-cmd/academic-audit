# Audit Report: ASD-DiagNet: A Hybrid Learning Approach for Detection of Autism Spectrum Disorder Using fMRI Data.

- Work ID: `ml-pmc6890833`
- Track: `ml-compbio`
- DOI: `10.3389/fninf.2019.00070`
- PMCID: `PMC6890833`
- Journal: Frontiers in neuroinformatics

## Target Work & Canonical Source Anchors

The target study is a 2019 machine-learning paper that classifies autism spectrum disorder from resting-state fMRI functional connectivity using an autoencoder and a single-layer perceptron. The canonical source is the PMC JATS XML record for PMC6890833, fetched from the NCBI efetch endpoint and cached at SHA-256 `76d0754a5ceecb5674b813e9bf9a98235e07d06d54f747f958186cdc909bc424`. The text states that the evaluation uses 505 subjects with ASD and 530 healthy controls, 1,035 in total, from 17 ABIDE-I sites. Phase 1 applies 10-fold cross-validation to the whole dataset, and Phase 2 applies 5-fold cross-validation within each site. Tables 4 and 5 repeat the whole-dataset evaluation with the AAL and TT parcellations, and Table 6 reports a subset of subjects below age 15. The paper lists a code repository in its data-availability metadata, which was not retrieved for this audit.

## Audited Claims & Verbatim Quotes

The sample-size sentence in the methods section reads that the set "consists of 505 subjects with ASD and 530 healthy control from all the 17 sites." Table 1 lists per-site ASD and healthy-control counts together with male and female counts. Table 2 reports 10-fold accuracy, sensitivity, and specificity for ASD-DiagNet at 70.3, 68.3, and 72.2 percent. Table 4 reports the AAL-atlas analogue at 67.5, 63.4, and 71.5 percent. The Phase 2 text states that the method "achieves the highest accuracy in most cases (10 out of 17 sites)." The quotes above were extracted with `desk.py quote` and are reproduced in the proof file as verified source locators.

## Deterministic Forensic Verification

Three checks were run. All values below are either printed in the paper or derived from printed values by the stated arithmetic. No value was read from a figure image.

Check 1 (contingency, Table 1): the 17 ASD counts sum to 505 and the 17 healthy-control counts sum to 530, a derived total of 1,035. Each site's ASD plus healthy-control count equals the same site's male plus female count, which is a derived sum of two printed rows. All 17 site-level matches hold, and the grand total equals the stated 1,035. The check is clean.

Check 2 (classification metric algebra, Table 2 ASD-DiagNet row): with prevalence p = 505/1035 = 0.48792, the pooled identity accuracy = p times sensitivity plus (1 minus p) times specificity gives 70.30 percent at the printed values. Propagating the printed rounding intervals of plus or minus 0.05 points for sensitivity and specificity gives an implied accuracy between 70.247 and 70.347 percent. The printed 70.3 has a rounding interval of 70.25 to 70.35, so the two intervals overlap. The tool's internal tolerance is 0.8 points, which is wider than these bounds, so the bounds are the operative statement.

Check 3 (classification metric algebra, Table 4 ASD-DiagNet row): with the same prevalence, the printed sensitivity 63.4 and specificity 71.5 give an implied accuracy between 67.498 and 67.598 percent. The printed 67.5 has a rounding interval of 67.45 to 67.55, so the intervals overlap.

Two further observations were recorded and not counted as findings. First, the Table 3 average row recomputes from the 17 printed site values as 63.84, 60.69, 56.13, 62.61, and 58.55 for the five columns. These round to the printed 63.8, 60.7, 56.1, 62.6, and 58.6. Second, counting the sites where ASD-DiagNet has the highest printed value among the five columns gives 9 of 17 (CMU, KKI, Leuven, OHSU, OLIN, Pitt, Stanford, UCLA, Yale). The bold markup in the source XML marks the same nine ASD-DiagNet cells. The text reports 10 sites.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the three checks and their inputs. The mechanism is a rounding-interval test. Each printed rate is treated as a value somewhere in its rounding interval, and the pooled identity is evaluated at the interval endpoints. If the printed accuracy interval did not overlap the implied interval, the printed triple would be inconsistent with the stated class totals under pooled counting. For the ASD-DiagNet rows the intervals overlap, so no counterfactual adjustment was needed.

Two other rows are not consistent under the same strict bounds. The Table 2 Heinsfeld row implies accuracy between 65.200 and 65.300 percent, while the printed 65.4 has an interval of 65.35 to 65.45. The Table 5 ASD-DiagNet (TT) row implies 65.142 to 65.242 percent, while the printed 65.3 has an interval of 65.25 to 65.35, a gap of under 0.01 points. A search of the integer confusion-matrix space with P = 505 and N = 530 found no integer pair (TP, TN) that reproduces the printed Table 2 ASD-DiagNet triple, and the same search for the no-augmentation row also found none. A single pooled confusion matrix is therefore not the source of these figures, which is consistent with metrics averaged over folds. The paper does not state its aggregation method, so these rows are reported as unresolved and are not counted.

## Falsification Checks & Alternative Explanations

The principal alternative explanation for the two non-overlapping rows is fold-level averaging. When per-fold accuracy, sensitivity, and specificity are averaged, the averaged triple need not satisfy the pooled identity exactly, and the per-fold class counts can differ from the overall totals. A second explanation is ordinary rounding of the reported decimals in the source typesetting. A third is a transcription difference in the source record. The 10-of-17 site count is the clearest discrepancy. It may reflect a counting error in the text, a different comparison set, or a tie-handling rule, but none of those is stated in the paper.

The AAL table shows ASD-DiagNet and SVM tied at 67.5 percent accuracy. The paper's sentence on the AAL parcellation names both methods as outperforming the others, which is consistent with the printed values. The TT table shows SVM at 66.4 percent above ASD-DiagNet at 65.3 percent. Table 6, the age-below-15 subset, was not checked with the prevalence identity because its subject counts are not printed, so only the bounds test would apply, and it was not run.

## Limitations & Scope of Verdict

The verdict covers three deterministic checks on printed tables and text in the cached JATS record. It does not cover the linked code repository, the per-fold outputs, or the raw ABIDE-I data, none of which was retrieved. The overall verdict REPRODUCED_CLEAN reflects that the three checks reproduce within rounding bounds. It does not assess the validity of the classification approach, its generalization to other cohorts, or the choice of cross-validation design. The unresolved items are the 10-of-17 site count and the two rows outside strict pooled-identity bounds, which are reported here for review and are not counted as defects. No value was read from a figure image.
