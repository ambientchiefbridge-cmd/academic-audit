# Audit Report: A serotonergic axon-cilium synapse drives nuclear signaling to alter chromatin accessibility.

- Work ID: `appl-pmc9789380`
- Track: `applied-econ`
- DOI: `10.1016/j.cell.2022.07.026`
- PMCID: `PMC9789380`
- Journal: Cell

## Target Work & Canonical Source Anchors

- `pmc_pmc9789380` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9789380&retmode=xml` (SHA-256: `5a4f1fe7fa50b893b9334d960e447f4574d67d4dec140964eeec5ef521dc0716`)

The paper is a cell and molecular biology study. It combines focused ion beam scanning electron microscopy of mouse hippocampus, immunolabeling, cilia-targeted serotonin and RhoA sensors imaged in cultured cells and neurons, and ATAC-see chromatin accessibility labeling. The statistics are presented as estimation statistics with bootstrap confidence intervals (5000 resamples) and permutation or Mann-Whitney p-values. The cached JATS XML was the only source used. Figure images, supplementary figures, and supplementary videos were not retrieved, so statistics that appear only in those are not tested here. The Key Resources Table is the only table in the XML.

## Audited Claims & Verbatim Quotes

Six checks were sealed. Four are percentages printed with a count and a denominator in the Results text. Two are confidence intervals printed in figure legends, where the point estimate is checked against its own interval.

- Contact fraction: "We found that most cilia have contact sites with axonal processes (80%, 25/31)."
- P14 FIB-SEM: "Indeed, axo-ciliary synapses are evident in FIB-SEM images of P14 mouse brain ( Figures S2A and S2B , 83%, 10/12 cilia)."
- Two datasets: "In these two datasets, 18/27 neuronal cilia (67%"
- Apposition: "This showed that 35% (426/1,209) of cilia are in close apposition to serotonergic axons"
- Optogenetic panel D: "Mean difference between ChR and non-ChR by estimation statistics = -0.10, 95% CI = -0.14 to -0.70"
- Contact panel D: "Mean difference between contact and non-contact by estimation statistics = -0.09, 95% CI = -0.14 to -0.05"

## Deterministic Forensic Verification

Four percentage rows were run with the contingency kernel. Three reproduce from their printed counts (83%, 67%, 35%). The 80% row does not reproduce. The exact values are 25/31 = 80.65%, 10/12 = 83.33%, 18/27 = 66.67%, and 426/1,209 = 35.24%.

Two confidence intervals were run with the regression-consistency containment check, which tests whether the printed point estimate lies inside its printed 95% interval. The contact comparison passes (-0.09 inside -0.14 to -0.05). The optogenetic comparison fails: the printed point estimate of -0.10 is not inside the printed interval of -0.14 to -0.70, because -0.10 lies above the interval's upper bound of -0.14. The containment check is not a substantive check, so it does not count toward the minimum, but the failure is sealed as a finding.

The overall verdict is FINDING_CONFIRMED. The sealed count is six checks: three substantive passing percentage rows, one substantive failing percentage row, one passing containment row, and one failing containment row. The sealing step resolved both findings' headline impact as does_not_affect_headline, as set in proof.json.

The other printed mean differences in the figure legends were read by hand and each lies inside its own interval, for example -0.06 (-0.10 to -0.03) and -0.07 (-0.11 to -0.04).

Six percent-change statements were recomputed by hand from the printed mode values. No kernel mode tests a percent change, so none was sealed. The ATAC/Hoechst mode values of 0.34 and 0.70 are described as a 51% increase, but 0.70/0.34 - 1 = 106%, and the rounding range of the two values gives 101% to 110%. The printed 51% equals the change divided by the larger value (0.36/0.70 = 51.4%). The H4K5ac values of 2.16 and 1.73 in the knockout panel are described as a decrease of about 24%, but the change from 2.16 is 19.9%; dividing by the smaller value gives 24.9%. The increase of about 60% (1.10 to 1.76) and the decrease of about 68% (0.82 to 0.26) match. The 70% reduction (0.20 to 0.06) and the 52% reduction (0.50 to 0.24) match the printed values exactly (70.0% and 52.0%).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the 80% row, the printed count and denominator give 80.65%, which rounds to 81% at zero decimals. The printed 80% is 0.65 percentage points below the exact value, which is more than the 0.5 half-unit of a zero-decimal printed value. No integer denominator gives 80% from a count of 25 at zero decimals, because 25/x rounds to 80 only for x between 31.06 and 31.45. The printed 80% is reproduced exactly by 24/30, which changes two digits of the printed pair. The sensitivity of the result to rounding is therefore not in question, since the gap exceeds the rounding tolerance under both half-up and half-even rounding.

For the optogenetic interval, the printed bounds run from -0.14 to -0.70. Under either reading of the bounds, the point estimate of -0.10 lies outside the interval. If the lower bound were read as -0.70 and the upper as -0.14, -0.10 is still above -0.14. A typographical error in a bound would therefore explain the mismatch, but it would not change the conclusion that the printed interval does not contain the printed estimate.

## Falsification Checks & Alternative Explanations

The 83%, 67% and 35% rows reproduce exactly at the printed precision, and they are the substantive checks of this audit. The 80% row is a finding under the kernel tolerance. The benign alternatives considered were another denominator and a different rounding convention. No whole-number denominator gives 80% from a count of 25, and neither half-up nor half-even rounding does. Truncation would give 80 from 80.65, but it would also give 66 for 18/27, which the paper prints as 67%.

For the optogenetic interval, the method is not stated beyond 5000 bootstrap resamples. A bootstrap interval for a mean difference would not ordinarily exclude the sample mean difference by this margin, and the containment failure does not depend on the interval method, because the printed bounds themselves fail to bracket the printed estimate under either reading. The check is sealed as a finding for that reason.

Items examined and not sealed:

1. The p-values of 0.0002 and 0.0009 for the optogenetic comparison, and 0.005 and 0.008 for the contact comparison, have no printed test statistic or sample size in the XML, so no kernel check applies.
2. The approximate values (about 67% to 80% of cilia, about 50% of FIB-SEM synapses, about 150% sensor increase, up to 40% increase per cilium) are described with approximation markers or lack printed counts, and are not deterministic.
3. The 94% of 5-HTR6 signal described as ciliary has no printed count.
4. The 35 mg yield (83%) of compound S3 has no printed molar amount, so the yield cannot be recomputed.
5. The ATAC/Hoechst 51% increase and the H4K5ac decrease of about 24% are inconsistent with their printed values, as described above, but no kernel mode tests a percent change between two printed group values.

## Limitations & Scope of Verdict

The audit covers the Results text, the Key Resources Table, and the figure legends present in the cached XML. Figure images, supplementary figures, the supplementary videos, and the cell and mouse counts shown only in figures were not retrieved. The verdict is a neutral statement about the printed percentages and intervals listed above. It does not assess the biological conclusions, the imaging methods, or the reagent identities. The abstract prints no counts or statistics, so no abstract claim was checked against a kernel.
