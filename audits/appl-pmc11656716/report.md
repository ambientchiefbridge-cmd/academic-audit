# Immediate Effect of Floating Solar Energy Deployment on Greenhouse Gas Dynamics in Ponds.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11656716/) in Environmental science & technology (2024, [DOI 10.1021/acs.est.4c06363](https://doi.org/10.1021/acs.est.4c06363)) with the authors’ [public deposit](https://github.com/nray17/Floating_Solar_GHGs_2022_2023). The files used here are `floating_solar_ghg_data.xlsx`, `floating_solar_GHG_stats - response to review.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How does installing floating solar panels change greenhouse gas emissions from ponds? I focused on the reported change in daily carbon dioxide equivalents and the separate contributions from gas diffusion and methane bubbles. I also checked how uncertainty was summarized in Figure 6.

## Audited Claims & Verbatim Quotes

The selected passages include “26.8 ± 20.2%” and “23.6 ± 7.50%”. The methods anchor reads “more GHGs than ponds without FPV”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Total increase. The paper gives 26.8. The calculation gives 26.78559.
- Total increase SE. The paper gives 20.2. The calculation gives 20.19003.
- Diffusive CO2 decrease. The paper gives 23.6. The calculation gives 23.57207.
- Diffusive CO2 decrease SE. The paper gives 7.50. The calculation gives 7.502397.
- Diffusive methane decrease. The paper gives 17.5. The calculation gives 17.47853.
- Diffusive methane decrease SE. The paper gives 25.1. The calculation gives 25.07039.
- Bubble methane increase. The paper gives 57.2. The calculation gives 57.20203.
- Bubble methane increase SE. The paper gives 37.0. The calculation gives 37.00132.

## Deterministic Forensic Verification

I paired the open and panel observations for each day of year in the archived fig5b worksheet. I divided the difference by the open pond value on that day. All nine percentages match the total changes on the fig5a sheet, which supplies the three component series. I reran the mean and standard error expressions from the R analysis by gas using base R grouping. The independent script calculates sample standard deviations with one fewer degree of freedom than observations, then divides by the square root of the count.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Averaging the nine daily percentage changes weights a low emission date as much as a high emission date. Dividing the sum of the nine panel values by the sum of the nine open values gives an increase of 20.89 percent. That alternative gives more weight to dates with large open pond emissions. It preserves the direction. The individual daily changes range from a decrease of 58 percent to an increase of 135 percent.

## Falsification Checks & Alternative Explanations

The archived figure numbering differs from the final article. I matched variables and values across both sheets before calculating the totals. The methane bubble series has eight entries, while the other groups have nine. I used the observed count for each series and preserved the reported direction when expressing decreases as positive magnitudes.

## Limitations & Scope of Verdict

The deposit supports a check on the aggregation of daily fluxes. I did not rebuild the gas transfer model, estimate independent treatment effects at each pond or calculate emissions per unit of delivered electricity. Observations from the same ponds on different dates can be related. These standard errors describe the published calculation and do not measure every source of uncertainty in a full year.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish whether the model applies beyond the stated conditions, or rule out alternative explanations for a pattern in the data.
