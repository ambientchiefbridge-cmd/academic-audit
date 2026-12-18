# Greenhouse gas emissions altered by the introduction of a year-long fallow to continuous rice systems.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12593278/) in Journal of environmental quality (2025, [DOI 10.1002/jeq2.70055](https://doi.org/10.1002/jeq2.70055)) with the authors’ [public deposit](https://github.com/XiaoZhangZhangRice/FallowRice_ContinuousRice_GHG_Carbon). The files used here are `All_Data_By_Sheet.xlsx`, `ANOVAS_13Sep.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does a year without a rice crop lower methane emissions when cultivation resumes in California? I compared the three summers of continuous rice with the three summers after fallow. I also checked how the winter gases contribute to the annual global warming potential in the fallow plots.

## Audited Claims & Verbatim Quotes

The selected passages include “2 out of 3 years, averaging a 33% reduction” and “higher GWP (13,937”. The methods anchor reads “Summer CH 4 emissions were lower in FR than CR”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Methane reduction (%). The paper gives 33. The calculation gives 33.21436.
- Summers with less methane. The paper gives 2. The calculation gives 2.
- Continuous annual GWP. The paper gives 13,937. The calculation gives 13937.
- After fallow annual GWP. The paper gives 9,236. The calculation gives 9236.364.
- Fallow annual GWP. The paper gives 413. The calculation gives 412.8725.
- Fallow winter share (%). The paper gives 94. The calculation gives 94.32877.
- Winter nitrous oxide share (%). The paper gives 95. The calculation gives 95.16532.
- CR methane 2021. The paper gives 477. The calculation gives 476.6949.
- FR methane 2021. The paper gives 264. The calculation gives 263.6359.
- CR methane 2022. The paper gives 394. The calculation gives 393.7915.
- FR methane 2022. The paper gives 425. The calculation gives 424.9033.
- CR methane 2023. The paper gives 558. The calculation gives 557.6817.
- FR methane 2023. The paper gives 265. The calculation gives 265.2719.
- CR methane Mean. The paper gives 476. The calculation gives 476.056.
- FR methane Mean. The paper gives 318. The calculation gives 317.9371.

## Deterministic Forensic Verification

I used the seasonal worksheet in the released workbook. In R I reran the summer methane linear model with treatment, period and their interaction, using the deposited column name with the unit suffix. The interaction has three degrees of freedom and F of 3.57 with 16 residual degrees of freedom. The signed calculation independently groups the observations by season and treatment. Each available combination of year and treatment contains three plots. I used unrounded kilograms per hectare throughout.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The average comparison depends on how the years are combined. Dividing the two summer means gives the stated reduction. The arithmetic mean of three separate percentage reductions would give roughly thirty percent. In 2022 methane increased from about 394 to 425 kilograms per hectare. Each of the other years shows a drop greater than 200 kilograms. The two lower years therefore outweigh the small increase.

## Falsification Checks & Alternative Explanations

Two winter percentages appear for fallow. I separated all winter emissions from the nitrous oxide component valued at 265 times its mass. Winter methane uptake reduces the combined warming potential, so the total winter share can be slightly smaller than the contribution from nitrous oxide alone. Both figures follow from the same annual denominator.

## Limitations & Scope of Verdict

This replay begins with integrated seasonal measurements. It does not reconstruct chamber concentrations, interpolation between sampling dates or the soil carbon analysis. There is no third winter in the released series. Adding a mean winter to a mean summer estimates a typical annual total across the available seasons. It is distinct from the average of the two complete annual pairs.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish whether the model applies beyond the stated conditions, or rule out alternative explanations for a pattern in the data.
