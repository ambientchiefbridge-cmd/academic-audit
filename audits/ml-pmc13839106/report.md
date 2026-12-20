# Audit Report: Model-guided discovery of bat coronaviruses and paramyxoviruses in contemporary natural history collections.

- Work ID: `ml-pmc13839106`
- Track: `ml-compbio`
- DOI: `10.1038/s41467-026-78789-y`
- PMCID: `PMC13839106`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

This audit examines the Nature Communications paper on model-guided screening of frozen bat tissue held at the Field Museum of Natural History for coronaviruses and paramyxoviruses (published 2026-12-04). The canonical source is the PMC JATS XML record, source ID `pmc_pmc13839106` (`jats_xml`), retrieved from `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13839106&retmode=xml` with SHA-256 `ea79bf8e118bc9ae6f296c243b168bb19750922719b051c2498d30fbefc7211c`.

The main text reports a coronavirus screen of 1,330 samples and a paramyxovirus screen of 491 samples, with 16 and 3 RT-PCR-positive samples respectively. The paper contains two tables (Table 1, positive samples; Table 2, BLAST results) and four figures. Supplementary Tables S1, S3 and S4 and the supplementary data files are cited in the text but were not retrieved, so they were not examined. No figure image was read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

The audit covers the sample-count statements in the Results. Each statement below was extracted with `desk.py quote` and is stored as a Gate-A-verified locator in `proof.json`.

1. Coronavirus screening split and total. The text states that 69 predicted-host species (774 samples) and an additional 516 samples of other bat species were screened, and that this "constituted 1330 samples".
2. Coronavirus tissue-type breakdown. The text lists heart (n = 81), liver (n = 156), lung (n = 1), kidney (n = 15), colon (n = 193), muscle (n = 29), bone fragment (n = 2), testes (n = 2), mixed tissue (n = 264) and fecal (n = 11) samples, and states unspecified tissue type as n = 576.
3. Coronavirus preservation breakdown. The text lists DMSO (n = 35), DNA/RNA Shield (n = 172), ethanol (n = 61) and flash-frozen without buffer (n = 1031), and states unspecified buffer as n = 31.
4. Paramyxovirus screening groups. The text lists Epomops franqueti (n = 20), Epomophorus wahlbergi (n = 19) and M. minimus (n = 89), an additional 363 specimens, and states "In total, we screened 491 samples".
5. Paramyxovirus tissue and preservation breakdowns. The text lists colon (n = 197), liver (n = 106), spleen (n = 40) and mixed tissue (n = 139), DNA/RNA Shield (n = 206) and flash-frozen without buffer (n = 257), with nine samples of unspecified tissue type and 28 samples in an unspecified buffer.

Table 1 and Table 2 were also read. Table 1 lists 19 positive samples, 16 for coronavirus and 3 for paramyxovirus, each with a unique catalogue number. Table 2 lists one BLAST result per sequence, also with unique catalogue numbers.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Rows released: 0.

| Check | Kernel | Printed values | Result |
|---|---|---|---|
| chk_cov_screen_split_vs_total | claim_consistency, flow | 774 + 516 vs total 1,330 | CLAIM_CONSISTENCY_MISMATCH (sum 1,290, gap 40) |
| chk_cov_tissue_conservation | supplement_conservation, denominator | 754 listed + 576 unspecified vs 1,330 | Reproduced (sum 1,330) |
| chk_cov_preservation_conservation | supplement_conservation, denominator | 1,299 listed + 31 unspecified vs 1,330 | Reproduced (sum 1,330) |
| chk_pmx_tissue_conservation | supplement_conservation, denominator | 482 listed + 9 unspecified vs 491 | Reproduced (sum 491) |
| chk_pmx_preservation_conservation | supplement_conservation, denominator | 463 listed + 28 unspecified vs 491 | Reproduced (sum 491) |
| chk_pmx_screen_split_conservation | claim_consistency, flow | 20 + 19 + 89 + 363 vs 491 | Reproduced (sum 491) |

The sibling rule was applied to each table family. Within the coronavirus screen, the tissue breakdown, the preservation breakdown and the screening split were all run, and the screening split is the only one that does not reconcile. Within the paramyxovirus screen, the tissue, preservation and screening splits were all run, and all three reconcile.

The single sealed finding is the coronavirus screening split. The two printed groups, 774 and 516, sum to 1,290. The printed total for the same screen is 1,330. The printed tissue breakdown (754 listed plus 576 unspecified) and the printed preservation breakdown (1,299 listed plus 31 unspecified) both sum to 1,330, so the total is supported by two other partitions of the same set. The gap is 40 samples, and the check fails under the claim-consistency flow kernel.

Computed values (derived, not printed): the sums 754, 1,299, 482, 463, 491, 1,290; the alternative sums 1,307 and 1,666 (see the falsification section).

Printed percentages that were recomputed and reproduce at the printed precision: 9/48 = 18.75%, printed 19%; 1/3 = 33.3%, printed 33%; 1/15 = 6.7%, printed 7%; 1/22 = 4.5%, printed 5%; 1/9 = 11.1%, printed 11%; 1/19 = 5.3%, printed 5%; 8 of 16 = 50%, printed 50%. The denominators 48, 3, 15, 22, 9 and 19 appear only in the text, not in the tables. Table 2 means were also recomputed. The ten Alphacoronavirus identities average 89.55% (range 87.72 to 96.74), matching the printed 89.55%. The six Betacoronavirus identities average 98.64% (range 95.01 to 100.00), matching the printed 98.64%. Eight of 16 coronavirus identities are below 90%, matching the printed 50%. These were not counted as kernel checks because the identities are two-decimal BLAST values, not integer samples.

Rows that miss or sit near a threshold: none of the six rows misses its exact integer sum. The 1/22 prevalence (4.545%) sits close to the 4.5% rounding boundary, but it rounds to 5% and matches the printed value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the coronavirus screening split (774 and 516) against the printed total (1,330) and the two other printed partitions of that total. All counts are integers, so no rounding bound applies to the sums. The sensitivity question is whether the 40-sample gap would change the printed prevalence. At the printed denominator, 16/1,330 = 1.203%. At the arithmetic denominator implied by the split, 16/1,290 = 1.240%. Both round to 1.2% at one decimal place, so the printed prevalence statement is not changed by the choice of denominator.

The values that would reconcile the split with the total are either a total of 1,290 (which the tissue and preservation breakdowns do not support) or a group 40 larger (814 or 556). The audit does not assign a cause to the gap. The paper does not disclose an exclusion, duplicate or third group that would account for it.

## Falsification Checks & Alternative Explanations

The finding was rerun under each alternative grouping that the paper's text makes possible.

- A third group of 17 samples from unlikely-host species, counted separately: 774 + 516 + 17 = 1,307. This does not reproduce 1,330.
- A third group of 376 known-host samples, counted separately: 774 + 516 + 376 = 1,666. This does not reproduce 1,330.
- An undisclosed overlap between the 774 and 516 groups would lower the sum, not raise it, so it cannot reproduce 1,330 from 1,290.

No disclosed exclusion or grouping reconciles the split with 1,330. The required falsification fields for CLAIM_CONSISTENCY_MISMATCH (matched context and alternative explanation) are recorded in the sealed check.

Discrepancies seen but not counted (listed in report only, per the single-count rule):

- The Results state 69 screened coronavirus species. The same paragraph gives 65 other predicted species plus three positive predicted species, which sums to 68, and the Discussion states "Three of 68 screened suspected coronavirus hosts." This is a one-unit difference in a species count, not a sample-count sum, and it is not counted.
- The paramyxovirus Results describe the model as distinguishing hosts "with up to 92% accuracy (AUC = 0.92...)." Accuracy and AUC are different statistics and are reported with the same figure. This is a terminology conflation and is not a numeric check.
- The generalized linear model coefficients (beta = 3.40, p = 0.39 for coronavirus; beta = 10.2, p = 0.10 for paramyxovirus) are given without standard errors or model specification, so no recomputation was possible.

No whole-row duplication was found in Table 1 or Table 2, so no cloned-tuple finding was considered.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic reconciliation of the sample counts printed in the main text and in Tables 1 and 2. It does not assess the machine-learning models, the RT-PCR or sequencing methods, the phylogenetic analyses, or whether the positive amplicons are viral. The supplementary tables and data files were not retrieved and were not examined. No figure image was read.

The single finding is a sum mismatch in the printed text: the two coronavirus screening groups total 1,290, and the paper's total is 1,330. The text alone does not show whether the cause is a reporting error in one of the three numbers or a sample set that is not described. The finding is sealed as FINDING_CONFIRMED with headline impact recorded as does_not_affect_headline, because the 40-sample gap changes the denominator but not the printed prevalence at one decimal place and does not change which specimens were positive.

Scope of the verdict is limited to these six rows, with six of six sealed.
