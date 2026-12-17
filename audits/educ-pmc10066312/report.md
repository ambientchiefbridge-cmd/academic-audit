# Retrieval practice is costly and is beneficial only when working memory capacity is abundant

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10066312/) in NPJ science of learning (2023, [DOI 10.1038/s41539-023-00159-w](https://doi.org/10.1038/s41539-023-00159-w)) with the authors’ [public deposit](https://osf.io/thu36/). The files used here are `day2_3_formatted.csv`, `WMTEmodel_B0_calculation.R`, `WMTEmodel.py`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Does the benefit of practice testing depend jointly on working memory and prior exposure? I separated the behavioral evidence for this pattern from the initial settings used in the simulation. The correction published on September 7, 2023 concerns the PDF version of Figure 3. The analyses here use the numerical results and deposited trial data. See the [correction](https://doi.org/10.1038/s41539-023-00185-8).

## Audited Claims & Verbatim Quotes

The selected passages include “between Condition, Frequency, and WM capacity ( b = -0.83, z = -2.44, p = 0.015).” and “significant testing effect ( b = 0.23, z = 2.29, p = 0.022)”. The methods anchor reads “The random effect was the participant-specific intercept.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Three-way interaction. The paper gives -0.83. The calculation gives -0.8323543.
- Interaction z. The paper gives -2.44. The calculation gives -2.436017.
- Interaction probability. The paper gives 0.015. The calculation gives 0.01485.
- Testing effect. The paper gives 0.23. The calculation gives 0.2284626.
- Testing effect z. The paper gives 2.29. The calculation gives 2.288741.
- Testing probability. The paper gives 0.022. The calculation gives 0.02209438.
- Frequency coefficient. The paper gives 0.15. The calculation gives 0.149111.
- Capacity coefficient. The paper gives 0.51. The calculation gives 0.5098526.
- Frequent stimulus strength. The paper gives 0.91. The calculation gives 0.9066416.
- Infrequent stimulus strength. The paper gives 0.46. The calculation gives 0.458898.

## Deterministic Forensic Verification

I fitted both logistic models in R with lme4. The replay groups identical design rows within participant into sets of sixteen trials and uses a Laplace approximation for the random intercept. The resulting 120 counts preserve all 30 participants and both experimental contrasts. The calculation centers working memory for numerical stability and estimates the uncertainty from the curvature of the likelihood. I also ran the R strength function on its nine-day schedule and compared the results at three weeks with the Python simulation inputs.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Centering working memory changes the lower order contrasts in an interaction model. The highest order term is invariant. On the original scale R gave −0.8311 with a probability of 0.01490. The independent optimization gives −0.8324 and 0.01485. For the simulation, testing one day earlier would give strengths of about 0.924 and 0.472, so elapsed time matters for the rounded comparison.

## Falsification Checks & Alternative Explanations

The final phase is identified by the procedure column, which distinguishes it from practice and restudy. Combining practice trials with the final test would give unequal opportunities to observe a response. Reversing one binary contrast would reverse the sign of the interaction. Here a positive contrast means testing versus restudy and frequent versus infrequent stimuli.

## Limitations & Scope of Verdict

These are fitted associations in a small sample. This check does not distinguish all possible psychological mechanisms. It covers the initialization of the simulation, leaving the full simulation fit and the corrected graphic outside the comparison.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
