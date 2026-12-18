# Cascading negative feedbacks stemming from marine heatwaves erode coral reef resilience.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13794283/) in Ecology (2026, [DOI 10.1002/ecy.70586](https://doi.org/10.1002/ecy.70586)) with the authors’ [public deposit](https://zenodo.org/records/22663326). The files used here are `Cascading-negative-feedbacks-on-coral-reefs-v2.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How much hard coral cover did Heron Reef lose between the peak survey in 2016 and September 2024? I checked the two averages, their standard errors and all eight site changes in the public transect data. The comparison covers sampled locations on the reef.

## Audited Claims & Verbatim Quotes

The selected passages include “from a high of 42.9% (±6.1) in 2016” and “to a low of 24.3% (±4.1) in 2024”. The methods anchor reads “Between 2016 (when coral cover was at its peak) and 2024, all sites experienced relative declines in coral cover,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- 2016 standard error. The paper gives 6.1. The calculation gives 6.083287.
- 2024 standard error. The paper gives 4.1. The calculation gives 4.058716.
- DL relative change. The paper gives -82.0. The calculation gives -82.02934.
- FP5m relative change. The paper gives -55.3. The calculation gives -55.26499.
- FP8m relative change. The paper gives -54.5. The calculation gives -54.45023.
- HB5m relative change. The paper gives -37.0. The calculation gives -36.96305.
- HB8m relative change. The paper gives -33.4. The calculation gives -33.36911.
- RC relative change. The paper gives -49.8. The calculation gives -49.80842.
- RF relative change. Printed -65.6. The full precision cover values gives -65.5291. Rounding each cover to one decimal before division gives -65.60648.
- SL relative change. The paper gives -57.9. The calculation gives -57.90232.
- September 2016 mean cover. The paper reports 42.9. The script returns 42.3901. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside RF relative change.
- September 2024 mean cover. The paper reports 24.3. The script returns 22.00806. The difference exceeds the rounding allowance. This comparison is asserted in the signed reproduction script alongside RF relative change.

## Deterministic Forensic Verification

I reran the authors’ hard coral sum, standard error and relative change expressions in R using base R grouping in place of the notebook’s package calls. The signed Python script independently reads the column list from the archived notebook. Both count hard coral in nine categories, including the corresponding bleached records. Each site has three transects in both September surveys. For each transect I took the change divided by its starting cover and then averaged the three ratios at each site.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The reported means imply a relative loss of about 43.4 percent. Using the deposited September data gives about 48.1 percent. May 2024 was a separate survey with mean cover 26.02 percent. Combining both visits with equal weight gives 24.01 percent, which still misses 24.3. The decline is evident using either visit. The deepest lagoon loss and the smallest decline at the deeper Harry’s Bommie site retain their ordering.

## Falsification Checks & Alternative Explanations

I checked the date lists in the R notebook against the archive and retained every matched transect. The two site-wide standard errors reproduce, but both averages differ outside rounding. No documented reweighting accounts for those differences. At the reef flat rounding each input to tenths before division gives minus 65.606 percent versus minus 65.529 at full precision. This alternative demonstrates sensitivity to precision without identifying the original reporting process.

## Limitations & Scope of Verdict

The workbook and code comparison addresses changes in measured cover. I did not refit the models of temperature variability or estimate a separate causal effect for any disturbance. The sampling design gives equal weight to transects. These means need not estimate total hard coral area across all unsurveyed habitats.

The mean cover values and one displayed site change differ. The recovered 48 percent loss and declines at all eight sites support the central conclusion.
