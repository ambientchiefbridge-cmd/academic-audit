# Audit Report: The Huanan Seafood Wholesale Market in Wuhan was the early epicenter of the COVID-19 pandemic.

- Work ID: `ml-pmc9348750`
- Track: `ml-compbio`
- DOI: `10.1126/science.abp8715`
- PMCID: `PMC9348750`
- Journal: Science

## Target Work & Canonical Source Anchors

- `pmc_pmc9348750` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9348750&retmode=xml` (SHA-256 recorded in `source_snapshot.json`)

The paper is a spatial and environmental-sampling analysis of early COVID-19 cases in Wuhan (Pekar and colleagues, Science, 2022). It uses kernel density estimates, median distances and center-points of December 2019 case locations, Sina Weibo check-in counts for markets and superspreader sites, and the spatial pattern of positive environmental samples at the Huanan market. The main text prints one table of live mammals observed at the market in November 2019 (Table 1). Its quantitative claims are mostly test statistics, p-values and distances, which cannot be recomputed from the printed text. The audit therefore concentrates on the printed percentages that pair a count with a printed base.

Prior scrutiny was flagged by the precheck. Crossref lists a correction dated 2024-03-14 and a PubPeer thread before this audit. The contents of those records were not read as part of this audit. The supplementary PDF listed in the PMC media manifest was not retrieved into the cache, and the audit did not read any supplement.

## Audited Claims & Verbatim Quotes

Seven printed percentages were checked. Each pairs a printed count with a printed base in the same sentence. Four percentages come from the Huanan market check-in comparison: 0.12% (120 of 98,146), 0.21% (206 of 98,146), 0.079% (206 of 262,233) and 0.04% (120 of 262,233). Three come from the spatial robustness test: 98 (63%) of 155 mapped cases, and 36 (30%) and 81 (68%) of the 120 cases not directly linked to the market. The quotations behind each check are stored in the `source_locator` and `additional_locators` fields of `proof.json`.

The Results paragraph on check-in shares states "The Huanan market accounted for 0.04% (120 of 262,233) of all social media check-ins to the >400 sites in Wuhan identified as especially likely to be potential superspreader locations." The same paragraph gives 0.12% for the market among markets with at least as many check-ins, and also gives 0.21% and 0.079% for the four live-animal markets combined.

## Deterministic Forensic Verification

Seven contingency checks were sealed, one per printed percentage. Each check gives the printed count, the printed base and the printed percentage to the kernel, which tests whether the printed value is a possible rounding of count divided by base at the printed number of decimals.

Six checks reproduce. The check-in share 120 of 98,146 is 0.12227%, which rounds to the printed 0.12%. The share 206 of 98,146 is 0.20989%, which rounds to the printed 0.21%. The share 206 of 262,233 is 0.07856%, which rounds to the printed 0.079%. The removal counts reproduce as well. Removing 98 of 155 cases is 63.23%, which rounds to the printed 63%. Removing 36 of 120 is 30.00%, matching the printed 30%. Removing 81 of 120 is exactly 67.5%, a tie that the kernel accepts as the printed 68% under half-up rounding.

One check does not reproduce. The printed 0.04% for 120 of 262,233 corresponds to an exact value of 0.04576%. Under the two-decimal rounding that the paper uses elsewhere, this rounds to 0.05%. The printed 0.04% accepts exact values from 0.035% to 0.045%, so the exact value lies 0.00076 percentage points above the upper bound of that window. The count consistent with the printed 0.04% lies between 92 and 118 (0.035% to 0.045% of 262,233). The printed 120 is outside that range.

Counts. This report ran seven printed-percentage comparisons, one per sealed check. Six reproduce and one does not. Table 1 was not run as a percentage check, because it prints species, families and orders with Y or N markers and no counts, totals or percentages. The spatial test statistics, medians and p-values were not run, because no kernel mode computes them from the printed text.

Discrepancies seen but not sealed. Each item below was recomputed and is recorded as unresolved, with the reason.

1. The Discussion describes "removing the two-thirds of the unlinked cases residing nearest the market." The printed removal figure is 81 of 120, which is 67.5%. The phrase "two-thirds" is an approximation of that figure, and no printed percentage is attached to it. The sealed check for 81 of 120 covers the printed 68%.
2. The Methods give 35 epidemiologically linked cases and 120 not linked, which sum to the 155 mapped cases. The sum is consistent. It is a count-only partition with no printed percentage that depends on it, so it is recorded here rather than sealed.
3. The lineage B and lineage A median distances and p-values (for example, median 8.30 km with p = 0.017 for eleven lineage B cases) cannot be recomputed from the printed text, because the underlying distances and test statistics are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

For the one sealed finding, the count that would reproduce the printed percentage was derived from the printed rounding window. The printed 0.04% accepts exact shares from 0.035% to 0.045%. Multiplied by the printed base of 262,233, that window gives 91.8 to 118.0 check-ins, so the count consistent with the printed share is between 92 and 118. The printed count of 120 is 2 above the top of that range. The printed 120 corresponds to 0.04576%, which is 0.00076 percentage points above the window.

The sensitivity of the finding to the base is small. The printed base is stated in the same sentence, and no other printed base in the paper gives 0.04% for a count of 120. The check-in share is a descriptive quantity, and the mismatch does not change any ranking or comparison that the paper draws from it.

![Mechanism diagram](diagrams/mechanism.svg)

## Falsification Checks & Alternative Explanations

For the 0.04% finding, two benign alternatives were rerun. First, truncation instead of rounding gives 0.04%. The paper's other check-in shares are not consistent with truncation: 0.20989% would be printed as 0.20%, not 0.21%, and 0.07856% as 0.078%, not 0.079%. The paper therefore uses rounding, and truncation is not its convention. Second, a different base is not plausible here, because the printed base of 262,233 is the number stated in the same sentence. The other printed base in the paper, 98,146, belongs to a different count, and 120 divided by 98,146 is the separate 0.12% share. No alternative base within the paper reproduces the printed 0.04%. The mismatch is small in size, and the kernel treats it as a finding, so it is recorded as one with a tier 3 severity.

The finding does not bear on the paper's main conclusions. The check-in share is a descriptive comparison of social media traffic. The paper's spatial conclusions rest on distances, density contours and relative risk statistics that this audit did not recompute.

The benign-alternative rerun for the removal percentages found no mismatch, so no finding is recorded for them. The 67.5% tie for 81 of 120 is consistent under half-up rounding, which the kernel accepted. Half-even rounding gives the same printed 68%.

## Limitations & Scope of Verdict

The verdict covers the printed text and the cached JATS XML. The Results contain test statistics and spatial figures that were not recomputed. The supplementary PDF was not retrieved and was not read, so data S1 and S2 and Tables S1 to S11 were not checked. No figure image was read. The Weibo check-in dataset, the public business registry and the environmental sample data were not obtained, so no value was recomputed from those sources.

The verdict is FINDING_CONFIRMED, with a severity tier of tier 3 and no effect on the headline. The sealed finding is a single rounding mismatch in one printed percentage. It is not evidence about the origin of SARS-CoV-2, about the validity of the spatial method, or about the conclusions the authors draw from the data.
