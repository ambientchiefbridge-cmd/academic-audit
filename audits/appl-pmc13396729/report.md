# Economic specialization and heterogeneous temperature-economy relationships suggest net costs of climate change in Europe.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13396729/) in Nature communications (2026, [DOI 10.1038/s41467-026-73341-4](https://doi.org/10.1038/s41467-026-73341-4)) with the authors’ [public deposit](https://zenodo.org/records/19691941). The files used here are `intermediate.zip`, `02_estimation.R`, `04_plot_costs.py`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does the baseline chosen for historical temperatures affect the projected European growth cost? I compared the years given in Methods and Results, checked the climate model list and reconstructed the sign changes in the deposited marginal effects. I also refit the main growth specification locally to assess the size of the difference.

## Audited Claims & Verbatim Quotes

The selected passages include “final ensemble of 15 models” and “cold regions (0 to 14 °C)”. The methods anchor reads “15 individual climate models of the CMIP6 ensemble.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Climate models. The paper gives 15. The calculation gives 15.
- Lower sign change in Celsius. The paper gives 0. The calculation gives -0.4933789.
- Upper sign change in Celsius. The paper gives 14. The calculation gives 13.59074.
- Results use 1980 to 2014. Methods specify 1985 to 2014 twice. The former window contains five additional years for the same projection.

## Deterministic Forensic Verification

The signed replay intersects the model lists in the cost script and checks all 435 regional projection filenames. I linearly interpolated the two zero crossings on the archived half degree grid of marginal effects. The independent text comparison matches the scenario, projection years and end of the historical period. Separately I used the full data archive for a local weighted cubic spline refit with precipitation and squared precipitation, district and year effects, and district trends. The original Python grouping and weighting logic uses 2019 GDP.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The local model uses 45954 complete rows. Applying one degree of uniform warming to recent district temperatures gives a loss of 0.192 percentage points. For the climate projections I interpolated the fitted curve at each annual temperature, averaged within district and scenario and weighted differences by district output. Using all historical observations yields a median loss of 0.197 points. Excluding years before 1985 reduces the estimated loss by about 0.011 points. Neither comparison reverses direction.

## Falsification Checks & Alternative Explanations

The archived climate years run from 1980 through 2014 and 2070 through 2099. The plotting code also labels maps with the shorter historical period. I counted 1494 distinct UNIT_ID values in 54784 rows before fitting, with no missing district identifiers, across 33 countries. This additional count discrepancy concerns the supplied panel. It may reflect version differences. The local data.zip SHA256 is dcbe2e548265bcf54fc0edc722bda4fbd495b806e9a50131d44ac61eeb9fd237.

## Limitations & Scope of Verdict

The 473535016 byte data.zip exceeds the public verifier’s file limit. The full model, panel count and baseline sensitivity are separate local results. The signed kernel covers the article comparison, marginal series and ensemble membership. I did not estimate clustered uncertainty or refit the industry or country variants. The upper tail of the marginal series contains very few points above twenty degrees and cannot establish a reversal there.

The archived 1980 baseline recovers the headline 0.20 point estimate. Using the shorter baseline still implies an average loss of about 0.19 points.
