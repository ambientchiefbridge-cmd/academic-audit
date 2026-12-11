# Audit Report: γδ T cell-stromal networks modulate matrix composition and vascularity in foreign body response.

- Work ID: `prec-pmc13272810`
- Track: `preclinical-bio`
- DOI: `10.1038/s41467-026-71540-7`
- PMCID: `PMC13272810`
- Journal: Nature Communications (2026)

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC13272810, recorded as the single source in the audit snapshot. The study uses a volumetric muscle loss model with a polycaprolactone implant in mice fed a low-fat or high-fat diet. It reports flow cytometry, bulk RT-qPCR, single-cell RNA and TCR sequencing, and proteomics. The audited material is the Figure 3 legend, which prints group sizes (n) for each panel, and the Results text, which prints a mean and standard deviation for each group. The Figure 3 panels D, F and A carry significance star markers. The exact P values are stated to be in a Source data file that was not retrieved, so no check depends on it. The paper contains no printed tables in the XML, so the statistics available for recomputation are the summary values in the text.

## Audited Claims & Verbatim Quotes

The first audited claim concerns the cell count of gamma-delta T cells per muscle. The Results state that the population "significantly increased within the fibrotic PCL environment in mice fed with HFD, both in terms of cell count (LFD: 318.9 ± 117.5 cells/muscle, HFD: 1165 ± 551.2 cells/muscle) and proportion of CD3 + T cells (LFD: 6.1 ± 1.6%, HFD: 18.7 ± 5.5%) (Fig. 3D". The Figure 3 legend gives n = 5 for LFD and n = 13 for HFD in panel D. The star marker printed over the cell-count comparison in panel D is two asterisks, and the marker over the proportion comparison is three asterisks, as read from the figure image.

The second audited claim concerns the gamma-delta IFN-gamma and IL-17 subsets in panel F. The Results state that the proportion of gamma-delta IFN-gamma cells "significantly decreased in mice fed with HFD (LFD: 15.6 ± 3.5%, HFD: 4.5 ± 1.5%), whereas γδ17 significantly increased in both proportion (LFD: 84.6 ± 3.0%, HFD: 94.8 ± 1.5%)". The legend gives n = 5 for LFD and n = 13 for HFD in panel F. Both panel F comparisons carry four-asterisk markers as read from the figure image.

The legend states that data are "mean ± SD" and were "analyzed using unpaired two-tailed Student's t test" for panels C to H.

## Deterministic Forensic Verification

Four `nhst` checks were run. Each recomputes a pooled two-sample Student t statistic from the printed group means, standard deviations and legend group sizes, with 16 degrees of freedom, and then compares the two-tailed p value with the significance band marked by the figure star.

Check chk-1 (panel D, cell count, marked two asterisks, p below 0.01). The derived t statistic is 3.3430 and the recomputed two-tailed p value is 0.00413. Rounding the printed means and standard deviations by half of the last printed digit gives |t| between 3.3405 and 3.3455 and p between 0.00411 and 0.00415. The band is satisfied across the full range.

Check chk-2 (panel D, proportion of CD3 positive cells, marked three asterisks, p below 0.001). The derived t statistic is 4.9574 and the recomputed p value is 0.000143. Under rounding, |t| lies between 4.8708 and 5.0457 and p between 0.000119 and 0.000170. The band is satisfied across the full range.

Check chk-3 (panel F, gamma-delta IFN-gamma proportion, marked four asterisks, p below 0.0001). The derived absolute t statistic is 9.6782 and the recomputed p value is 4.3e-8. Under rounding, |t| lies between 9.3929 and 9.9750 and p between 2.8e-8 and 6.5e-8. The band is satisfied across the full range.

Check chk-4 (panel F, gamma-delta 17 proportion, marked four asterisks, p below 0.0001). The derived t statistic is 9.7681 and the recomputed p value is 3.8e-8. Under rounding, |t| lies between 9.4471 and 10.1041 and p between 2.4e-8 and 6.0e-8. The band is satisfied across the full range.

All derived t values and p values were computed from the printed means and standard deviations and the legend group sizes. The star markers are read off the figure image and are labelled as figure-read in this report. The per-mouse data were not retrieved, so the check confirms only that the printed summary values and the printed stars agree with a pooled t test on those summaries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed summary values to the recomputed p value and then to the star band. The printed values are the 8 group means and 8 group standard deviations used across the four checks, together with the legend group sizes of 5 and 13. The derived values are the four t statistics, the degrees of freedom of 16, and the rounding bounds listed above. The star markers are figure-read values.

The sensitivity analysis varies each printed mean and standard deviation by plus or minus half of its last printed digit, which is 0.05 for one-decimal values and 0.5 for the integer count of 1165. The resulting t range is narrow relative to the thresholds used, because the smallest band margin among the four checks is a t statistic of 3.3405 against the threshold implied by p = 0.01 at 16 degrees of freedom. No counterfactual value of any group mean was required, because every check passes under the full rounding range.

## Falsification Checks & Alternative Explanations

The required falsification field for a REPRODUCED_CLEAN nhst verdict, methods_quote, is satisfied by the legend sentence "Data analyzed using unpaired two-tailed Student's t test" in each check.

Several alternative explanations were considered. The printed stars could come from a Welch test, a Mann-Whitney test, or a test on per-mouse replicates after outlier removal. The legend names the unpaired two-tailed Student test, so the Welch alternative is not the stated method, but a different test could still produce the same star band. The Methods text states that outliers were removed by the ROUT method in one dataset, and the removal in the flow-cytometry groups is not quantified in the printed summary, so a difference in group size between the summary and the tested data is possible. A third alternative is that the group size of 13 for HFD refers to mice while the tested unit is a well or a replicate; the legend states n as mice, so this is treated as the stated unit. Each alternative would change the recomputed p value and is not resolved here.

The precheck flagged two within-figure duplication leads in Figure 3 and Figure 6. On visual inspection of the cropped panels, the flagged pairs are different measurements with different bar heights and point clusters: the Figure 3 pair compares panel D total gamma-delta counts with panel E Vg1-Vg4- counts, and the Figure 6 pair compares percent of live cells with absolute counts. This inspection is a visual judgment and not a deterministic check, so no subpanel duplication check was counted.

## Limitations & Scope of Verdict

This verdict covers only the printed summary values in the Results text and the Figure 3 legend, and the figure-read star markers. The per-mouse data, the Source data file with exact P values, and the Supplementary Tables were not retrieved. The paper contains many other mean and standard deviation values, but the legend group sizes printed for panels other than D, E, F, G and H were not located for every comparison, so only the four comparisons with both printed means and legend group sizes were checked. The Figure 3A body-weight comparison was not checked because its legend sentence could not be matched verbatim.

Discrepancies seen but not counted: the Figure 3 panel A n values of 10 and 20 are printed in the legend but the matching quote could not be verified. The HFD gamma-delta count mean of 1165 is printed without a decimal place, which limits the rounding bound. The two precheck duplication leads are examined above and are not counted.

The REPRODUCED_CLEAN verdict is limited to the four star-band consistency checks. It does not assess the biological interpretation, the single-cell analyses, the proteomics, the choice of statistical unit, or whether the experimental design supports the stated causal conclusions. Those questions depend on data and methods outside the deterministic scope of this audit.
