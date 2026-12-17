# Early environments and exploration in the preschool years

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11164363/) in PloS one (2024, [DOI 10.1371/journal.pone.0305353](https://doi.org/10.1371/journal.pone.0305353)) with the authors’ [public deposit](https://osf.io/gdqnk/). The files used here are `EnvironmentsExploration_AnalysisScript.ipynb`, `EnvironmentsExploration_Data_Masked.xlsx`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Do older children try a wider range of actions on a toy? Does exploration vary with the income and education of the neighborhood? I checked both correlations, then tested whether attention to the demonstrated feature relates differently to exploration across areas. That last question requires a direct comparison between groups.

## Audited Claims & Verbatim Quotes

The selected passages include “remained significant ( r (192) = -.206, p = .004). 10.1371/journal.pone.0305353.g002” and “unique actions performed: r (270) = .168, p = .005 (see Fig”. The methods anchor reads “we also ran a partial correlation between income and unique actions while controlling for age,”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Age-adjusted degrees of freedom. Printed 192. Selecting the adjusted model gives 191. Selecting the unadjusted model gives 192.
- Age and unique actions. The paper gives .168. The calculation gives 0.1684776.
- Age probability. The paper gives .005. The calculation gives 0.005340446.
- Area income and unique actions. The paper gives -.193. The calculation gives -0.1933963.
- Area income probability. The paper gives .007. The calculation gives 0.00689556.
- After adjustment for age. The paper gives -.206. The calculation gives -0.2064176.
- Focus and variability, lower group. The paper gives -.339. The calculation gives -0.3392043.
- Lower group degrees of freedom. The paper gives 119. The calculation gives 119.
- Higher group probability. The paper gives .58. The calculation gives 0.5833056.
- Interaction probability. The paper gives .088. The calculation gives 0.08752728.
- Age degrees of freedom. The paper gives 270. The calculation gives 270.
- Income degrees of freedom. The paper gives 192. The calculation gives 192.

## Deterministic Forensic Verification

I ran the correlation loops and interaction regression from the public Python notebook on its Outliers Dropped worksheet. The separate replay reads that sheet directly from the workbook and uses its normalized measures. For the adjusted analysis I removed the fitted linear relationship with age from each variable before correlating the residuals. Both income fits use 194 complete observations. The age analysis has 272.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

For the binary education split the lower group has 121 children with both measures and the higher group has 64. Their correlations are −0.3392 and −0.0699 respectively. Comparing a small probability in one group with a larger one in the other cannot establish different slopes. I fitted the notebook model including both predictors and their product. The product probability of 0.08753 supports the authors’ caution.

## Falsification Checks & Alternative Explanations

I checked pairwise exclusions, age availability and the distinction between the two model outputs. Both fits use the same 194 children. Selecting the unadjusted result gives 194 minus two, exactly the printed count. Controlling one additional predictor costs one more degree of freedom. No 195th complete case is available. The data establish the numerical match without establishing the source of the reported label.

## Limitations & Scope of Verdict

I used the supplied normalized variables and did not recode behavioral videos or reconstruct the geographic measures. Neighborhood averages cannot stand in for the resources of any particular family. Other individual-level predictors and all exploratory comparisons remain outside the verdict.

The age-adjusted association still meets the paper’s .008 cutoff with 191 degrees of freedom. The direction and the caution about differences across education groups are unchanged.
