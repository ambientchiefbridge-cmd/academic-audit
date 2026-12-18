# Warming-driven shifts in global building energy use reshape climate mitigation planning.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13369767/) in Nature communications (2026, [DOI 10.1038/s41467-026-74289-1](https://doi.org/10.1038/s41467-026-74289-1)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC13369767/#associated-data). The files used here are `41467_2026_74289_MOESM4_ESM.xlsx`, `41467_2026_74289_MOESM6_ESM.xlsx`, `41467_2026_74289_MOESM7_ESM.xlsx`, `41467_2026_74289_MOESM8_ESM.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does accounting for projected temperatures produce the reported reduction in worldwide carbon dioxide emissions in 2100? The comparison is within each socioeconomic scenario. I also checked building energy demand under low and high warming against two detailed source files.

## Audited Claims & Verbatim Quotes

The selected passages include “Net emission reduction reaches 1600 Mt CO 2 in 2100 under SSP585,” and “reducing CO 2 emissions by 83-1600 Mt CO 2”. The methods anchor reads “The black circles represent net change of CO 2 emissions comparing CMIP scenarios with constant scenarios.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- High warming savings in million tonnes. Printed 1600. Subtracting the five sector levels in the two runs gives 121.7077. Summing separate change rows and rounding to hundreds of millions gives 1600.
- Lower endpoint in million tonnes. The paper gives 83. The calculation gives 82.90867.
- High warming cooling increase. The paper gives 79. The calculation gives 79.19195.
- High warming heating decrease. The paper gives 40. The calculation gives 39.64672.
- Low warming cooling increase. Printed 23. The Figure 2 energy rows gives 7.746966. The Figure 4 technology rows gives 23.43701.
- Low warming heating decrease. Printed 14. The Figure 2 energy rows gives 6.13664. The Figure 4 technology rows with the percentage truncated to an integer gives 14.
- Residential cooling in exajoules. Printed 7.3. Subtracting the residential totals at full precision gives 7.231282. Subtracting the two totals rounded to tenths gives 7.3.
- Commercial cooling in exajoules. The paper gives 7.1. The calculation gives 7.054373.
- Commercial heating in exajoules. The paper gives 6.5. The calculation gives 6.480813.
- Regional mean from levels in 2050. The paper gives 3.43. The calculation gives 3.425688.
- Regional mean from levels in 2100. The paper gives 3.93. The calculation gives 3.926056.
- Residential heating in exajoules. The paper gives 12.4. The calculation gives 12.41261.

## Deterministic Forensic Verification

For Figure 5 I selected the five sector totals for each pathway, using the column labeled 2100. I computed the difference between the two runs and separately summed the five rows labeled with the pathway alone. Multiplication by one thousand converts gigatonnes to millions of tonnes. In Figure 2 I added only rows labeled EJ to exclude residential subtotals. The reference for percentage changes is demand under constant temperatures. I repeated that calculation using the technology rows in Figure 4.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

In SSP585 the two runs total 78.330200 and 78.208493 gigatonnes. The difference implies a reduction of 121.7 million tonnes. The separate change entries give 1599.18 million, approximately the 1600 reported. Electricity increases by 880.15 million tonnes between levels, versus 316.28 million in the change row. Industry falls by 205.72 versus 631.82 million, and residential emissions fall by 487.01 versus 974.51 million. These three differences account for the gap. The sector comparisons agree across both routes for the other three pathways. On the levels calculation SSP370 has the largest cut, at 1139.4 million tonnes.

## Falsification Checks & Alternative Explanations

I held the year, units and five sectors fixed throughout. The separate SSP126 constant grand total also differs from its sectors, so I used sector sums consistently for all cases. Figure 6 provides 31 regional groups with five sectors each. Dividing the global SSP585 differences between levels by 31 gives 3.426 and 3.926 million tonnes per region in 2050 and 2100, matching the reported 3.43 and 3.93. Using the change rows gives 31.91 and 51.59 instead. The two global routes differ in every five-year projection from 2025 through 2100. As a further sensitivity check, the regional sheet labels the unit only as Mt. If it is mass of carbon, multiplying by 44/12 yields global reductions of 106.39 and 121.85 million tonnes of carbon dioxide. This assumption is separate from the two regional mean checks. The paired levels and the difference rows cannot both describe the same calculation. For low warming, Figure 2 yields a 7.75 percent cooling increase and a 6.14 percent heating decrease. The technology rows give 23.44 and 14.71 percent. Only truncation of the latter gives 14. The high warming residential cooling difference is 7.231 exajoules. Using 16.4 less 9.1 gives the printed 7.3. These alternative calculations describe sensitivity to source selection and precision. They do not demonstrate exclusions.

## Limitations & Scope of Verdict

I checked source tables, without rerunning the global model. The linked [model archive](https://zenodo.org/records/16518500) provides scenario configurations. These comparisons alone cannot establish which set of outputs represents the intended run. A matched export of the underlying simulations would resolve the question. The sensitivity exercise does not establish why different values appear in the workbooks.

The largest cut shifts from SSP585 to SSP370 using the paired sector levels. Both routes imply reductions. The size and ranking of the headline effect are weakened, with no reversal of direction.
