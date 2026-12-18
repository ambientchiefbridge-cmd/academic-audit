# Global soil profiles indicate depth-dependent soil carbon losses under a warmer climate.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489695/) in Nature communications (2022, [DOI 10.1038/s41467-022-33278-w](https://doi.org/10.1038/s41467-022-33278-w)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC9489695/#associated-data). The files used here are `41467_2022_33278_MOESM4_ESM.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does adding the average carbon in the two shallower soil layers give the average for the entire upper metre? I examined stocks and projected changes at each warming level. A separate comparison uses the field experiments offered as a check on the global projections.

## Audited Claims & Verbatim Quotes

The selected passages include “The experimental duration ranged from 0.42 to 25 years with a mean of 4.7 years,” and “the warming magnitude ranged from 0.1 to 7°C with a mean of 1.92 °C.”. The methods anchor reads “the warming magnitude ranged from 0.1 to 7°C with a mean of 1.92 °C.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Mean duration in years. The paper gives 4.7. The calculation gives 4.743346.
- Shortest experiment. The paper gives 0.42. The calculation gives 0.42.
- Longest experiment. The paper gives 25. The calculation gives 25.
- Smallest warming. The paper gives 0.1. The calculation gives 0.1.
- Largest warming. The paper gives 7. The calculation gives 7.
- Stock in Table 1. The adjacent layers sum to 2084.6 Pg from 903.6 and 1181.0, versus 2134.5 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.
- Change at 1 °C warming in Table 1. The adjacent layers sum to -586.9 Pg from -208.4 and -378.5, versus -620.3 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.
- Change at 2 °C warming in Table 1. The adjacent layers sum to -665.3 Pg from -242.4 and -422.9, versus -700.4 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.
- Change at 3 °C warming in Table 1. The adjacent layers sum to -708.1 Pg from -264.5 and -443.6, versus -742.4 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.
- Change at 4 °C warming in Table 1. The adjacent layers sum to -770.4 Pg from -295.4 and -475.0, versus -805.5 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.
- Change at 5 °C warming in Table 1. The adjacent layers sum to -808.1 Pg from -314.1 and -494.0, versus -843.2 Pg in the combined row. All three rows carry footnote b. Even 0.15 Pg of combined rounding cannot close the gap.

## Deterministic Forensic Verification

The first three rows of interest carry the same footnote identifying three input maps. I preserved negative signs on losses and used only the point estimates. Confidence limits cannot be summed without accounting for dependence. As a separate check I read the duration and temperature columns alongside the paired soil measurements in the second sheet of Supplementary Data 1.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

At one degree the lower part of the upper metre loses 281.0, 215.6 and 739.1 petagrams across the three maps. Their arithmetic mean is 411.9, compared with 378.5 printed for that layer. Including the surface gives a mean loss of 620.3 from the six map cells. At two degrees the corresponding six numbers give 700.37, consistent with 700.4. Using the two printed average layers instead gives 665.3. This choice changes the estimated amount while preserving the direction.

## Falsification Checks & Alternative Explanations

I excluded the deeper layer because its footnote specifies two maps. A change of coverage or weighting between depths could break additivity, but no such difference is specified for the three rows marked b. Direct arithmetic on the individual maps supports the combined upper metre estimates at one and two degrees. The field experiment discrepancies concern a different comparison and cannot explain the table arithmetic.

## Limitations & Scope of Verdict

The global profile matching and forest model were not rerun. In the independent field comparison, the sheet has 257 paired rows versus 261 observations described in the paper. The unweighted mean treatment difference is 1.9582 degrees versus 1.92 stated. A row need not correspond to one analytic observation. Without a mapping of the experiment weights and individual contrasts, the exact field sample and that mean remain unresolved.

The mismatch affects absolute amounts in Table 1. Correcting these averages leaves the headline proportional losses from matched profiles and their direction unchanged.
