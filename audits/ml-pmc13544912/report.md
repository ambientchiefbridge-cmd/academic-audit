# Audit Report: Realistic coupling enables flexible macroscopic traveling waves in the mouse cortex.

- Work ID: `ml-pmc13544912`
- Track: `ml-compbio`
- DOI: `10.7554/elife.108208`
- PMCID: `PMC13544912`
- Journal: eLife

## Target Work & Canonical Source Anchors

The target is a 2026 eLife research article describing a three-dimensional computational model of one mouse cortical hemisphere. The network is built from a neuron-level connectome derived from the Zhuang-ABCA-1 dataset, and the paper reports how coupling strength and stimulus voltage shape macroscopic traveling waves. The audit used one canonical source, the PMC JATS XML record listed below.

- `pmc_pmc13544912` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13544912&retmode=xml` (SHA-256: `e5b6b889d7748c547abf501cb80af17e4da9812f03086829bb61c2b01f434212`)

The paper states a cortical network of 297,812 neurons with 300 connections on average and a network sparsity of around 0.1 percent. The sparsity figure is consistent with those printed values: 300 divided by 297,812 is about 0.10 percent. The same paper also reports a dataset of N = 1,050,440 neurons in one hemisphere, which is a different population and was not used in any check. The Poisson stimulation analyses use a coupling sweep of 10 values and a stimulus sweep of 12 values, giving 120 simulations per connectivity. The stimulus values are printed only as endpoints, 5 to 32.5 mV, so the step of 2.5 mV is derived from the count of 12 and was not printed directly. Each derived number is labelled as such in the sections below.

## Audited Claims & Verbatim Quotes

The audit covered two printed significance bounds on Pearson correlations between synchrony and wave amplitude, and between voltage and local field potential (LFP) estimates of the same wave measure. The first verified passage reads "Pearson r = 0.30 - 0.92" followed by "all p < 10 - 3", and states that synchrony and PGD are positively correlated in every band and connectivity across the 120-point grid. The second verified passage reads "Voltage and LFP max PGD are tightly correlated across the parameter grid (Pearson r = 0.78 - 0.89" followed by "p < 10 - 25", and states that this holds for every band.

The methods passage that fixes the sample size reads "grid (10 × 12 = 120 simulations per connectivity) is used for the Poisson-stimulation analyses in Figures 4 — 6". This passage was used as the methods quote for both checks. The figure legend for the synchrony and PGD scatter gives per-connectivity r values of 0.88 (Allen), 0.82 (local) and 0.71 (uniform) in the alpha band. Those legend values are printed, but no p-value is printed for them, so they were not counted as checks.

## Deterministic Forensic Verification

Both checks are nhst checks that recompute a two-sided p-value from a Pearson r and degrees of freedom df = N - 2, with N = 120 taken from the methods passage.

Check chk-1 uses the printed r = 0.30 with the printed bound p < 0.001. The recomputed two-sided p is 8.72 x 10^-4 (derived). This is below the printed bound, so the check is consistent. The check verdict is REPRODUCED_CLEAN.

Check chk-2 uses the printed r = 0.78 with the printed bound p < 10^-25. The recomputed two-sided p is 8.88 x 10^-26 (derived). This is below the printed bound, so the check is consistent. The check verdict is REPRODUCED_CLEAN.

The remaining correlations in the stated range (0.71 to 0.92) were not checked separately, because the paper prints only the range bounds and the legend values carry no p-value. Derived values at n = 120 for those r values are all far smaller than 10^-3, so they do not change the reading of the printed bounds. The correlation coefficients themselves were not recomputed, because the underlying scatter points exist only as figure images and were not read as numbers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram summarizes the two recomputations. The printed values enter as r and the grid size, the p-value is recomputed under a two-sided t-test with df = 118, and each result is compared with the printed bound.

Rounding bounds were computed for each printed r. For the printed r = 0.78, the true value lies in the interval 0.775 to 0.785 under standard rounding. Over that interval the derived two-sided p ranges from 2.7 x 10^-26 to 2.9 x 10^-25. The printed bound p < 10^-25 holds only if the true r is above about 0.7795. The printed value is therefore consistent with the bound, but the margin is narrow, and the result depends on n = 120. For the printed r = 0.30, the true value lies in 0.295 to 0.305, and the derived p ranges from 7.1 x 10^-4 to 1.07 x 10^-3. The printed bound p < 10^-3 holds for true r above about 0.2967.

Tail choice does not change either outcome. A one-sided test would give half of each two-sided value, namely 4.4 x 10^-4 for r = 0.30 and 4.4 x 10^-26 for r = 0.78 (derived), and both would still fall below their printed bounds. The significance decisions are the same under either convention.

Which values are printed, which are derived, and which were read from an image: the r values 0.30, 0.78, 0.88, 0.82 and 0.71, the p bounds 10^-3 and 10^-25, the grid sizes 10 and 12, the 120-point total, the neuron counts and the 0.1 percent sparsity are printed in the text or legend. The df of 118, the recomputed p values, the rounding intervals, the one-sided values, the 2.5 mV stimulus step and the 0.10 percent sparsity ratio are derived. No value in the checks was read off a figure image.

## Falsification Checks & Alternative Explanations

The first alternative is that the voltage and LFP correlation was computed on a different number of points. The methods passage ties the 120-point grid to the Poisson stimulation analyses in Figures 4 to 6, and Figure 6 is the figure that reports the voltage and LFP comparison, so n = 120 is the most direct reading. A different denominator would change the recomputed p, and the r = 0.78 bound is close to its threshold, so this reading matters. No smaller n is printed for that band.

The second alternative is that the grid points are not independent. The sweep is a regular two-dimensional grid, and neighbouring simulations share parameters, so an ordinary t-test on 120 points can overstate the effective sample size. The paper does not state a correction for this, so the check reproduces the nominal p-value as printed and does not evaluate dependence.

The third alternative concerns the correlation type. The text names Pearson r explicitly, so Spearman or rank-based p-values were not considered.

A fourth point concerns the Allen, local and uniform legend values. These are printed r values for the alpha band, and they are consistent with the stated range of 0.30 to 0.92, but they carry no p-value and were not counted.

No discrepancy was found that would be counted as a finding. The rounding analysis shows that the r = 0.78 bound is consistent only for true values near the upper half of its rounding interval, which is a boundary observation and not a mismatch. The 0.1 percent sparsity and the 120-point grid are consistent with their printed components.

## Limitations & Scope of Verdict

The verdict covers two printed p-value bounds and the sample-size reading that supports them. It does not assess the biophysical model, the choice of parameters, the construction of the Allen connectivity, the Kuramoto synchrony measure, or the claim that the wave behaviour is realistic. Those topics need domain review, and a reader should not take the clean verdict as a statement about them.

The correlation coefficients for individual bands and connectivities were not recomputed, because the scatter points are available only in figures and the figures were not read as numbers. The verdict therefore rests on the printed bounds and on derived p-values, and it would change if the paper's underlying data showed a different n for any band.

The methods passage does not state the exact procedure used to compute the printed bounds, so the two-sided t-test on n = 120 is the reading used for recomputation, and the one-sided alternative was checked to show that the outcome does not depend on it. The paper's supplementary material was not present in the cache, so no supplement was checked.
