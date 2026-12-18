# Temperature and precipitation affect the water fetching time burden in Sub-Saharan Africa.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11993627/) in Nature communications (2025, [DOI 10.1038/s41467-025-58780-9](https://doi.org/10.1038/s41467-025-58780-9)) with the authors’ [public deposit](https://github.com/abharv52/Water_fetching_climate). The files used here are `41467_2025_58780_MOESM4_ESM.xlsx`, `spatial_first_differences.R`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does the estimated response of water collection time to rainfall use a consistent unit? I checked the duration and depth units in the abstract, the Figure 4 caption, the results text and the analysis code. I compared both electricity groups and the temperature estimates for the shortest and longest periods.

## Audited Claims & Verbatim Quotes

The selected passages include “(-5.9 versus 0.03 min/cm” and “0.2 min decrease in walk time,”. The methods anchor reads “minute/centimeter/week)”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Electricity, min per cm. Printed 0.03. The common centimetre conversion gives 0.3185895. Leaving this slope in millimetres gives 0.03185895.
- No electricity, min per cm. The paper gives -5.9. The calculation gives -5.885331.
- Daily rain, 7 days. Printed 0.2. One additional centimetre every day gives 1.263028. One additional centimetre per week gives 0.1804325.
- Daily rain, 365 days. Printed 3.5. One additional centimetre every day gives 24.82357. One additional centimetre per week gives 3.546225.
- Weekly rain, 365 days. The paper gives 3.5. The calculation gives 3.546225.
- Heat, 7 days. The paper gives 0.47. The calculation gives 0.4677765.
- Heat, 365 days. The paper gives 0.76. The calculation gives 0.7618923.

## Deterministic Forensic Verification

I reran the weekly scaling step from spatial_first_differences.R in R, then checked the deposited Figure 4a estimates independently. The script divides total precipitation by the number of weeks in each window. I selected north to south comparisons for each window using the latitude direction and all 1000 replicates summarized in each row. Multiplying the rainfall coefficient by ten converts the change per millimetre to the change per centimetre. A temperature degree needs no such conversion.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The daily wording implies seven times the weekly change at a constant rate. This is a dimensional comparison. Extrapolating to that large a rainfall increase could go beyond the data. The rural estimate without electricity rounds to minus 5.9 minutes per centimetre. The estimate with electricity remains much closer to zero. The alternate longitude comparison gives about minus 0.20 minutes with electricity, so the sign of that smaller estimate depends on the spatial comparison.

## Falsification Checks & Alternative Explanations

The figure labels rainfall per week, consistent with the divisor in the R script and with the abstract. The results prose says daily for both windows. Leaving the electricity slope at 0.03186 reproduces the printed value, while applying the factor of ten used for the other group yields 0.31859. The comparison uses the same direction, duration and rainfall variable in both groups.

## Limitations & Scope of Verdict

This review starts from fitted coefficient summaries. It does not rematch households, refit all spatial regressions or establish a causal effect of electricity access. The annual temperature estimate refers to mean daily maxima over the window. I did not test how the source choice regressions or any future climate forecasts would change under a different specification.

The weekly estimate and main temperature association survive. The unit corrections change magnitudes in the text while retaining the smaller rainfall response among households with electricity.
