# Audit Report: Human microglia show unique transcriptional changes in Alzheimer's disease.

- Work ID: `ml-pmc10353942`
- Track: `ml-compbio`
- DOI: `10.1038/s43587-023-00424-y`
- PMCID: `PMC10353942`
- Journal: Nature aging

## Target Work & Canonical Source Anchors

- `pmc_pmc10353942` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10353942&retmode=xml` (SHA-256: `3690adf827f907b5e8fda641bc475d6fef50018d739883ff11327f14c21742a6`)

The paper is a single-nucleus RNA-seq study of microglia from postmortem dorsolateral prefrontal cortex. It reports 22 donors: 12 with Alzheimer's disease pathology (ADNC 2-3) and 10 with low or no pathology (ADNC 0-1). Its only printed table is Table 1, the postmortem sample demographics, which gives sex counts, average age at death, average postmortem interval (PMI), ADNC score, and APOE genotype counts for the control group, the AD group and the total. The main results (cluster proportions, differential expression, regulon and trajectory analyses) are presented in figures and supplementary data that were not retrieved for this audit. The supplementary data sets hosted on Synapse were not downloaded, and the Extended Data figures were not read.

## Audited Claims & Verbatim Quotes

Table 1 (Tab1) as printed in the cached JATS XML: "Ctrl 4 6 85.9 5.53 0-1 2 7 1 AD 3 9 86.5 4.67 2-3 6 5 1 Total 7 15 86.23 5.42 2 13 6 1". The table footnote defines "Avg. PMI, average postmortem interval in hours."

Methods, Statistics and reproducibility: "No data were excluded from the analyses." Methods, Human brain tissue: "Patients (n = 12) were confirmed postmortem to have AD pathology" and "Control individuals (n = 10) had low or no neuropathology postmortem". Methods, Human brain tissue, criteria: "Criteria for inclusion included PMI <= 10 h".

Results, FANS section: "The PU.1 sorted dataset contained 20× more microglia nuclei defined by high expression of C3, CD74, C1QB, CX3CR1 and SPI1 (23,310 microglia nuclei) than the unsorted dataset (1,032 microglia nuclei)." The section heading reads "FANS for PU.1 expression enriches microglia nuclei 20-fold".

Results, cohort section: "The initial dataset consisted of 205,226 nuclei, with 200,948 nuclei (98%) passing quality control and doublet removal." and "Thus, of the 200,948 nuclei, 127,371 were identified as microglia ..., with an average of 5,790 nuclei per individual."

Results, APOE section: "Because most (13/22) of our samples were homozygous for the APOE ε3 allele, we generated a subset of our dataset that consisted entirely of APOE ε3/ε3 individuals (seven controls and six AD pathology, nine females and four males; 75,018 microglia nuclei)."

Results, AD section: "cluster 6 had more AD nuclei than would be expected in our dataset (adjusted P = 0.006)", with the figure 5 legend giving "chi-square FDR-corrected P = 0.0064".

## Deterministic Forensic Verification

Rows run and sealed: two table_ratio_and_subgroup checks were run on Table 1 (weighted-mean conservation of the Avg. PMI column and of the Avg. age column). Both were sealed. One fails and is sealed as a finding; one reproduces.

Failing row (sealed as FINDING_CONFIRMED, tier 2, does not affect the headline). Printed group means are 5.53 h (Ctrl, n = 10) and 4.67 h (AD, n = 12). The n-weighted mean is (10 x 5.53 + 12 x 4.67) / 22 = 5.061 h, with rounding bounds 5.056 to 5.066 h. The printed Total Avg. PMI is 5.42 h, with bounds 5.415 to 5.425 h. The two intervals do not overlap. The gap is 0.359 h, against a 2-decimal tolerance of 0.010 h. Values are printed (5.53, 4.67, 5.42, n = 10 and 12 derived from the printed sex counts in each row, 22 from the Total row); the weighted mean and the gap are derived.

Passing row (sealed, REPRODUCED_CLEAN). The Avg. age column gives (10 x 85.9 + 12 x 86.5) / 22 = 86.227 years, with bounds 86.222 to 86.232. The printed Total of 86.23 falls inside those bounds.

Sibling variables and count sums (run by hand, not sealed). Table 1 count rows were all summed. Males 4 + 3 = 7 and Females 6 + 9 = 15 match the Total row; Ctrl 4 + 6 = 10 and AD 3 + 9 = 12 sum to 22. Genotype columns reconcile in each row: Ctrl 2 + 7 + 1 + 0 = 10, AD 0 + 6 + 5 + 1 = 12, and the Total column gives 2, 13, 6 and 1, which equal the sums of the two group rows. These are count-only reconciliations with no printed percentages, so they are not substantive and were not sealed. The ADNC column has no counts.

Text-against-table comparisons (by hand). The text's "13/22" APOE ε3 homozygotes matches the Total E3/3 cell (13). The "seven controls and six AD" in the ε3/ε3 subset matches the E3/3 cells (7 and 6). The "nine females and four males" in that subset sums to 13, but no genotype-by-sex table is printed, so the split cannot be tested. The 22, 12 and 10 donor counts match Table 1.

Derived values from the Results text (by hand, not sealed). 127,371 / 22 = 5,789.6, which rounds to the printed 5,790. 200,948 / 205,226 = 97.9%, which rounds to the printed 98%. 127,371 / 200,948 = 63.4%, which rounds to the printed 63%. These are consistent.

Text ratio not sealed. The Results text states "20× more microglia nuclei" for the PU.1-sorted dataset (23,310 microglia nuclei) against the unsorted dataset (1,032 microglia nuclei). The printed counts give 23,310 / 1,032 = 22.6. The ratio of the two sorted and unsorted microglia proportions (23,310 / 41,488 against 1,032 / 46,085) is 25.1. Neither equals the printed 20. No kernel mode tests a ratio of two printed counts that has no printed confidence interval, so this row is listed unsealed with these values.

Not testable with the printed material. The cluster-level chi-square FDR p values (cluster 6 P = 0.0064; cluster 10 P = 0.0006; subcluster 1.5 P = 6.2936 x 10^-13; subcluster 1.4 P = 0.0194) depend on per-cluster counts of AD and control nuclei. Those counts are shown only in figures, which were not read, so these p values are not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

The sealed finding has a single mechanism: the printed overall PMI is 5.42 h, while the printed group means and sizes imply 5.06 h. To reach 5.42 h from the two printed group means, the Ctrl share would need to be 0.872 (about 19.2 of 22 donors), but the table prints 10 controls. The unweighted mean of the two group means is 5.10 h, which does not give 5.42 either. The printed group sums are 111.34 h-donors, and the printed total implies 119.24, a shortfall of 7.90 h-donors. The table does not indicate which value is in error, and the audit does not identify one.

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity bounds come from rounding only. Each printed mean carries a half-unit of 0.005 h, which moves the weighted mean by at most 0.005 h, giving 5.056 to 5.066 h. The printed total carries the same half-unit, giving 5.415 to 5.425 h. No rounding choice closes the 0.349 h gap beyond tolerance.

## Falsification Checks & Alternative Explanations

Missing data. The Methods state "No data were excluded from the analyses", and no missing-PMI count is printed. The Total row sums the printed subgroup counts to 22, so the denominator for the overall mean is 22. Because missing_data_disclosed was set to false, the kernel check was not turned off.

Subset denominators. Any subset of the printed donors must have at most 10 controls and 12 AD donors. A weighting that gives 5.42 needs about 19.2 controls, so no subset of the printed donors reproduces the printed overall PMI from the printed group means.

Averaging scheme. The unweighted mean of the two group means is 5.10 h, not 5.42 h. The median is not printed, so it cannot be recomputed.

Units and rounding. Both columns are in hours, as the table footnote states. Rounding to two decimals accounts for at most 0.010 h, not 0.349 h.

Age column. The same weighted-mean check on Avg. age reproduces, so the group-weighting arithmetic is sound for that column. The failure is specific to the PMI column.

Text claims not sealed. The 20-fold enrichment statement is not sealed because no kernel test applies (see the Deterministic section). The cluster chi-square p values are not sealed because the per-cluster counts are not printed in the cached text or tables.

## Limitations & Scope of Verdict

This verdict covers only the arithmetic of Table 1 and the printed counts and percentages in the Results and Methods text. It does not assess the single-nucleus clustering, the differential expression, the regulon inference, the trajectory analysis, or the immunostaining. The Extended Data figures, Figure 5a and 5b cluster bar counts, and the supplementary data sets (Supplementary Data 1 and 2 on Synapse) were not retrieved, so the chi-square p values and cluster counts could not be recomputed. The sealed finding concerns a demographic summary value and does not change any reported analysis result. Whether the 5.42 h value is a transcription or calculation error in the table, or reflects a quantity not described in the paper, cannot be determined from the printed material. The verdict is limited to the checks listed in proof.json.
