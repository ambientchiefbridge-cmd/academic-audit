# Committed emissions from existing energy infrastructure jeopardize 1.5 °C climate target.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6697221/) in Nature (2019, [DOI 10.1038/s41586-019-1364-3](https://doi.org/10.1038/s41586-019-1364-3)) with the authors’ [public deposit](https://pmc.ncbi.nlm.nih.gov/articles/PMC6697221/#associated-data). The files used here are `NIHMS1529140-supplement-Supp_Tables.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How much future carbon dioxide would existing energy equipment emit if operators kept using it at historical rates? I checked the central estimate and the increment from proposed power stations. The quantities refer to cumulative emissions in billions of tonnes of carbon dioxide. They exclude the effects of future changes in operating policy.

## Audited Claims & Verbatim Quotes

The selected passages include “existing infrastructure and proposed power plants total 846 Gt CO 2” and “existing infrastructure, if operated as historically, will be 658 Gt CO 2”. The methods anchor reads “existing infrastructure, if operated as historically, will be 658 Gt CO 2”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations use the published research files.

- Total with proposed plants. The paper gives 846. The calculation gives 845.8996.
- Existing assets. The paper gives 658. The calculation gives 657.603.
- Additional power plants. The paper gives 188. The calculation gives 188.2966.
- Electricity. The paper gives 358. The calculation gives 357.619.
- Industry. The paper gives 162. The calculation gives 161.728.
- Transport. The paper gives 64. The calculation gives 63.87.
- Buildings and other energy. The paper gives 74. The calculation gives 74.386.
- Proposed coal. The paper gives 97. The calculation gives 96.77725.
- Other proposed fuels. Printed 91. Adding the three non-coal categories gives 91.51937. Using the two rounded subtotal cells gives 91.
- Electricity share. The paper gives 54. The calculation gives 54.3822.
- Industry share. The paper gives 25. The calculation gives 24.59356.
- Transport share. The paper gives 10. The calculation gives 9.712547.

## Deterministic Forensic Verification

I opened the supplementary workbook at Tables S1 and S2. The first provides eight types of existing equipment, including three transport columns. I added the columns in the world row and independently combined the eight regional entries. For proposed projects I added the four fuel categories and compared them with the regional totals. The script checks that both routes agree before calculating the combined quantity. Shares use the unrounded total for existing equipment.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The study uses a remaining carbon budget range of 420 to 580 billion tonnes for its stated warming target. Excluding every proposed unit still leaves about 77.6 billion tonnes above the high end of that range under the historical operating assumptions. Scaling all remaining emissions from existing assets down by about 11.8 percent would put that total at 580. This is a proportional sensitivity calculation, without specifying which plants would retire or how their output would be replaced.

## Falsification Checks & Alternative Explanations

The input subset here consists of two subtotal cells instead of the three direct fuel entries. The table notes rounding, but does not specify how the non-coal entry was obtained. Subtracting 97 from 188 recovers 91. The difference is consistent with maintaining an additive display. This concerns only the choice of rounded cells, with no evidence of omitted plants. The country detail repeats regions already represented in the summary rows. Including both would double count assets. The proposed capacity total is kept separate until the final addition. The totals printed in whole units also have less precision than the individual spreadsheet cells. Adding rounded values before calculating shares can shift a percentage near a rounding boundary.

## Limitations & Scope of Verdict

These comparisons cover aggregation and the relation to the historical budget quoted in the paper. I did not reconstruct the plant inventory, the survival distributions, utilization trajectories or the budget itself. The values are conditional estimates for the study period and should not be interpreted as a current carbon budget.

The one-unit difference in the breakdown leaves both the overall estimate and the comparison with the historical budget unchanged.
