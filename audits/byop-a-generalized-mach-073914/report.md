# Counting the experimental reference points in an ionic conductivity screen

## Target Work & Canonical Source Anchors

Pratik Dhakal and Jindal K. Shah studied the prediction of ionic conductivity in ionic liquids. The requested paper appeared in Molecular Systems Design & Engineering in 2022, DOI 10.1039/D2ME00046F. [Crossref](https://api.crossref.org/works/10.1039/d2me00046f) links the paper to [ChemRxiv 10.26434/chemrxiv-2022-nzrr3](https://doi.org/10.26434/chemrxiv-2022-nzrr3). The timestamped proof uses the Cambridge-hosted manuscript linked in the source snapshot. Its figure and page numbers below refer to that file.

The [revised author manuscript at the Royal Society of Chemistry](https://pubs.rsc.org/en/content/getauthorversionpdf/d2me00046f) also gives five experimental liquids and 21 predictions in the screening discussion. It labels the corresponding plot Figure 4. I could check the text of that version, but only the Cambridge copy supplied independently retrievable figure bytes for this calculation. This distinction matters if the publisher changed the plotted series between versions.

## Audited Claims & Verbatim Quotes

The comparison concerns how many experimental liquids exceed a conductivity of 2.0 S/m near room temperature. The Cambridge manuscript describes “only five ionic liquids” above this threshold on page 19. Figure 5 on the same page gives a temperature of “298.15 K”. Orange circles denote experiments and blue circles denote predictions.

The abstract and data preparation section agree on 2,869 observations and 397 distinct liquids over the full temperature range. The screening discussion reports 337 experimental liquids at the reference temperature. These counts have different scopes. An external evaluation also distinguishes 30 measurements from 27 unique liquids. Several temperatures for one liquid could explain that difference.

## Deterministic Forensic Verification

I isolated the plot's original 5,400 by 3,600 pixel image. The reproduction script reads its color and opacity channels directly. It finds six equally spaced ticks on the left. With row numbers increasing downward, the zero tick is at row 2,748, and the five-unit tick is at row 208. Each S/m corresponds to 508 pixels. The cutoff therefore falls at row 1,732.

The script identifies orange components with visible pixels and excludes the orange symbol in the upper-right legend. Six separate full circles sit above the cutoff. Two occur in the pyrrolidinium column, three in imidazolium and one in ammonium. Their approximate conductivities in descending order are 5.01, 4.22, 3.60, 2.83, 2.69 and 2.32 S/m. The proof passes their measured centers into the plot checker. The kernel identifies a count difference of one against the stated five.

![Six isolated experimental symbols above the conductivity cutoff, grouped by ion family](diagrams/mechanism.svg)

The script also multiplies 214 cations by 68 anions, reproducing the stated 14,552 possible pairings. In the best-performing columns of Table 1, the test root mean squared errors are 0.322 for linear regression, 0.161 for random forest and 0.094 for XGBoost on the logarithmic scale. The corresponding absolute errors are 0.204, 0.087 and 0.047. Every row satisfies the required ordering of those errors. XGBoost also has the highest printed test R squared. These are checks on the reported metrics. They do not reconstruct the training pipeline.

## Counterfactual Mechanism & Sensitivity Analysis

Using six visible observations as the comparator changes the numerical difference from 16 to 15 against the stated 21 predictions. The ratio would be 3.5 instead of 4.2. Neither difference measures the number of successful new experiments. The two sets can overlap and some candidate pairs may be solid at the target temperature.

The closest orange center sits 163 pixels above the cutoff. Even moving it down by the full diameter of one marker would leave it above the threshold. The upper-right legend is outside every experimental column. Including that symbol would add a spurious seventh point. The count of six already excludes it.

## Falsification Checks & Alternative Explanations

Coincident markers can hide observations. They cannot account for six separated circles if each of five liquids is drawn exactly once. A repeated measurement, a mislabeled series, or a difference in eligibility between the plotted sample and the prose could reconcile the counts. The caption describes unique liquids. A table linking points to identifiers and temperatures could distinguish those explanations. The visible count is a lower bound on plotted observations, and the plot alone cannot establish six distinct chemical identities.

The internal classification accuracy of 92% agrees across the results and conclusion. The external classification figure is 63%. The latter addresses transfer to a different set and should be kept separate. The paper's description of a random split also leaves open whether complete liquids were held out across temperatures.

## Limitations & Scope of Verdict

The discrepancy affects the experimental comparison. It leaves the printed test-set ranking and size of the combinatorial screen intact. The reported 21 predictions agree across two passages, but overlapping blue symbols prevent a reliable independent enumeration from the plot. The external prediction tables, complete model output, original split identifiers and training code were unavailable in the verified source. The calculation establishes neither a revised prediction count nor a laboratory validation of the proposed candidates.
