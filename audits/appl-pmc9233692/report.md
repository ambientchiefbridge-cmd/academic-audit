# Environmental trade-offs of direct air capture technologies in climate change mitigation toward 2100.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9233692/) in Nature communications (2022, [DOI 10.1038/s41467-022-31146-1](https://doi.org/10.1038/s41467-022-31146-1)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC9233692/#associated-data). The files used here are `41467_2022_31146_MOESM3_ESM.zip`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How does the option of removing carbon directly from air affect projected United States electricity generation? I checked the scenario comparison in Figure 3, the plant demand reported with Figure 2 and the distinction between the electricity used by the equipment and the net change across the entire power system.

## Audited Claims & Verbatim Quotes

The selected passages include “-160 TWh/year or” and “35 TWh/year of additional electricity”. The methods anchor reads “red line represents the net difference in annual power generation subtracting the SSP2-RCP1.9 w/o DACCS from the w/ DACCS scenario (primary y -axis).”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- 2080 net change, TWh. Printed -160. Summing full precision bars gives -159.2916. Rounding the thirteen bars before addition gives -160.
- 2100 net change, TWh. The paper gives 35. The calculation gives 34.75821.
- 2080 net change (%). The paper gives -2.3. The calculation gives -2.307108.
- 2080 biomass CCS, TWh. The paper gives 420. The calculation gives 419.9328.
- 2100 biomass CCS, TWh. The paper gives 113. The calculation gives 112.5715.
- Direct capture capacity, Gt. The paper gives 0.85. The calculation gives 0.8454954.
- 2100 direct demand, TWh. The paper gives 352. The calculation gives 352.29.
- 2100 demand share (%). The paper gives 5. The calculation gives 4.850095.
- Bioenergy storage, Gt. The paper gives 1.3. The calculation gives 1.324033.

## Deterministic Forensic Verification

I reran the annual sum from the deposited R plotting analysis on the thirteen generation categories. The signed replay also reads the two separate electricity production workbooks. I summed US generation with and without direct capture and subtracted the latter total. The two methods agree at both dates. For the equipment demand share I used total generation in the scenario with direct capture. I read capacity from the operational worksheet and bioenergy storage from the sequestration workbook.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the allowance is half of one unit in the final displayed place per rounded term. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The generation difference in 2080 is small relative to the total of about 6904 terawatt hours in the scenario without direct capture. The choice of rounding changes the displayed difference by one whole unit. Applying the same early rounding in 2100 gives 36, while the unrounded total gives 34.76 and therefore rounds to the published 35. There is no evidence of a uniform rounding rule across both years.

## Falsification Checks & Alternative Explanations

I checked the sign of the subtraction and the region and year filters. The two independent totals and the full precision red line in the source workbook agree. Rounding the bars first recovers the text. Rounding the net change to the nearest ten would also explain the difference. The script cannot distinguish these reporting choices.

## Limitations & Scope of Verdict

This calculation starts from scenario output. I did not rerun the integrated assessment model or rebuild inventories for the life cycle impact categories. The net electricity change includes responses across technologies and sectors, so the direct demand of 352 terawatt hours in 2100 can coexist with a much smaller economy wide net increase. Both values describe conditional projections.

The whole unit difference leaves the 2.3 percent reduction in 2080 and the subsequent reversal intact. It does not change the comparison of energy system responses.
