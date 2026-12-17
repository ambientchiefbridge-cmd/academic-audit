# Testing the role of symbols in preschool numeracy: An experimental computer-based intervention study

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC8592431/) in PloS one (2021, [DOI 10.1371/journal.pone.0259775](https://doi.org/10.1371/journal.pone.0259775)) with the authors’ [public deposit](https://osf.io/7s6g4/). The files used here are `TRN_DATASET_PLOS_SHARE10.29.21.txt`, `TRN_DATASET_annotationnotes.txt`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Which early math skills improved more after training with symbols? The first planned comparison combines the symbolic arms and compares them with training using sets or sequences alone. I distinguished those differences from overall changes between visits. A child could improve between visits under either form of training.

## Audited Claims & Verbatim Quotes

The selected passages include “one-to-one correspondence (F(1,158) = 7.851, p = .006, partial eta squared” and “t(160) = 4.619,”. The methods anchor reads “We tested for training effects using ANCOVAs with the planned combinations of training variants entered as categorical independent variables and the post-test scores as the dependent measure.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- One-to-one adjusted F. The paper gives 7.851. The calculation gives 7.850623.
- One-to-one probability. The paper gives .006. The calculation gives 0.005716066.
- One-to-one overall gain t. The paper gives 4.619. The calculation gives 4.618984.
- Arithmetic adjusted F. The paper gives 6.260. The calculation gives 6.260391.
- Arithmetic probability. The paper gives .013. The calculation gives 0.01329165.
- Arithmetic overall gain t. The paper gives 3.679. The calculation gives 3.678851.
- Comparison adjusted F. The paper gives 1.982. The calculation gives 1.982144.
- Comparison probability. The paper gives .161. The calculation gives 0.1606575.
- Comparison overall gain t. The paper gives 1.209. The calculation gives 1.209455.
- Counting adjusted F. The paper gives 0.003. The calculation gives 0.002753009.
- Counting probability. The paper gives .958. The calculation gives 0.9582043.
- Counting overall gain t. The paper gives 9.716. The calculation gives 9.716189.
- Knower level adjusted F. The paper gives 0.003. The calculation gives 0.003232959.
- Knower level probability. The paper gives .955. The calculation gives 0.9547139.
- Knower level overall gain t. The paper gives 8.593. The calculation gives 8.593297.

## Deterministic Forensic Verification

I reconstructed these analyses from the data and annotation file. After applying the inclusion flag, I retained children with both scores for each outcome. I predicted the post-test score from a constant, its corresponding baseline and the binary training contrast. Squaring the coefficient divided by its standard error gives the one-degree F test. I independently calculated the paired change divided by its standard error for the combined groups.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The number of available pairs varies from 161 for one-to-one correspondence to 215 for counting proficiency. Counting improved markedly across children while showing little difference between groups. A test of change alone would therefore give a misleading answer to the intervention question. Keeping the same adjustment but switching the group reference reverses the coefficient sign while leaving each F test unchanged.

## Falsification Checks & Alternative Explanations

Each adjusted comparison uses three fitted parameters. Its error degrees of freedom therefore differ by two from the corresponding paired change test. The published denominators follow precisely this pattern. I also checked that the significant differences favor the symbolic group under the documented coding. Multiple outcomes and the possibility that some scores are selectively missing still matter for interpretation.

## Limitations & Scope of Verdict

The repository supplied data and coding notes for this reconstruction. I did not locate an original analysis script there. This checks the main symbolic comparison and pooled changes. The later contrasts among specific forms of training, educational settings and additional tests in the supplement remain outside the replay.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
