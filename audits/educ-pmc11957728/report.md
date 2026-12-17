# Assessing white matter plasticity in a randomized controlled trial of early literacy training in preschoolers

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11957728/) in PloS one (2025, [DOI 10.1371/journal.pone.0309574](https://doi.org/10.1371/journal.pone.0309574)) with the authors’ [public deposit](https://github.com/SendyCaffarra/PREK-analysis). The files used here are `prek_3year.csv`, `Behav_analysis_to_be_shared.ipynb`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This randomized study compared a program targeting letters with a language program. Table 2 describes the groups before training. Table 4 uses changes over time to assess the intervention. Are the starting scores really from the first visit, and do the models for learning agree with the archived behavioral measurements?

## Audited Claims & Verbatim Quotes

The selected passages include “Alphabet Knowledge 64.3 (26.1) 67.2 (23.5) 0.567 0.572” and “Decoding 2.0 (4.1) 1.8 (4.0) 0.276 0.783”. The methods anchor reads “Two-tailed t-tests showed that Letter and Language groups did not differ in any behavioral measure prior to training”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Alphabet Knowledge baseline Letter. Printed 64.3. Using pre-training only gives 59.16667. Pooling both visits gives 64.3125.
- Alphabet Knowledge baseline Language. Printed 67.2. Using pre-training only gives 66.16667. Pooling both visits gives 67.1875.
- Alphabet Knowledge baseline |t|. Printed 0.567. Using pre-training only gives 0.9463351. Pooling both visits gives 0.5671033.
- Alphabet Knowledge baseline p. Printed 0.572. Using pre-training only gives 0.3489225. Pooling both visits gives 0.5719958.
- Decoding baseline Letter. Printed 2.0. Using pre-training only gives 0.375. Pooling both visits gives 1.979167.
- Decoding baseline Language. Printed 1.8. Using pre-training only gives 2.083333. Pooling both visits gives 1.75.
- Decoding baseline |t|. Printed 0.276. Using pre-training only gives 1.681943. Pooling both visits gives 0.2757657.
- Decoding baseline p. Printed 0.783. Using pre-training only gives 0.09935762. Pooling both visits gives 0.7833334.
- Phoneme Matching baseline Letter. Printed 10.1. Using pre-training only gives 10.375. Pooling both visits gives 10.08333.
- Phoneme Matching baseline Language. The paper gives 10.5. The calculation gives 10.45833.
- Phoneme Matching baseline |t|. Printed 0.865. Using pre-training only gives 0.1010265. Pooling both visits gives 0.8648666.
- Phoneme Matching baseline p. Printed 0.389. Using pre-training only gives 0.9199685. Pooling both visits gives 0.3893138.
- Phoneme Segmenting baseline Letter. Printed 1.5. Using pre-training only gives 1.217391. Pooling both visits gives 1.468085.
- Phoneme Segmenting baseline Language. Printed 1.9. Using pre-training only gives 2. Pooling both visits gives 1.893617.
- Phoneme Segmenting baseline |t|. Printed 1.131. Using pre-training only gives 1.418999. Pooling both visits gives 1.130781.
- Phoneme Segmenting baseline p. Printed 0.261. Using pre-training only gives 0.1629446. Pooling both visits gives 0.2610865.
- Expressive Vocabulary baseline Letter. Printed 83.2. Using pre-training only gives 81.66667. Pooling both visits gives 83.1875.
- Expressive Vocabulary baseline Language. Printed 85.9. Using pre-training only gives 84.04167. Pooling both visits gives 85.89583.
- Expressive Vocabulary baseline |t|. Printed 1.029. Using pre-training only gives 0.6113685. Pooling both visits gives 1.028952.
- Expressive Vocabulary baseline p. Printed 0.306. Using pre-training only gives 0.5439653. Pooling both visits gives 0.3061427.
- Story Complexity baseline Letter. Printed 11.8. Using pre-training only gives 10.66667. Pooling both visits gives 11.79167.
- Story Complexity baseline Language. The paper gives 13.0. The calculation gives 12.95833.
- Story Complexity baseline |t|. Printed 1.203. Using pre-training only gives 1.571206. Pooling both visits gives 1.202999.
- Story Complexity baseline p. Printed 0.232. Using pre-training only gives 0.1229888. Pooling both visits gives 0.2320303.
- Story Grammar baseline Letter. Printed 9.3. Using pre-training only gives 8.541667. Pooling both visits gives 9.270833.
- Story Grammar baseline Language. Printed 9.8. Using pre-training only gives 9.541667. Pooling both visits gives 9.791667.
- Story Grammar baseline |t|. Printed 0.815. Using pre-training only gives 1.112609. Pooling both visits gives 0.8149767.
- Story Grammar baseline p. Printed 0.417. Using pre-training only gives 0.271657. Pooling both visits gives 0.4171457.
- Alphabet Knowledge interaction estimate. The paper gives 0.822. The calculation gives 0.8224667.
- Alphabet Knowledge interaction SE. The paper gives 0.370. The calculation gives 0.3695304.
- Decoding interaction estimate. The paper gives 0.970. The calculation gives 0.9701253.
- Decoding interaction SE. The paper gives 0.326. The calculation gives 0.3261559.
- Phoneme Matching interaction estimate. Printed 0.344. The deposited coding gives -0.3439495. Reversing one contrast gives 0.3439495.
- Phoneme Matching interaction SE. The paper gives 0.267. The calculation gives 0.2667856.
- Phoneme Segmenting interaction estimate. The paper gives 0.080. The calculation gives 0.0795206.
- Phoneme Segmenting interaction SE. The paper gives 0.113. The calculation gives 0.1125071.
- Expressive Vocabulary interaction estimate. The paper gives 0.076. The calculation gives 0.07587602.
- Expressive Vocabulary interaction SE. The paper gives 0.716. The calculation gives 0.7156834.
- Story Complexity interaction estimate. The paper gives 0.494. The calculation gives 0.4940126.
- Story Complexity interaction SE. The paper gives 0.526. The calculation gives 0.5255164.
- Story Grammar interaction estimate. The paper gives 0.222. The calculation gives 0.2220666.
- Story Grammar interaction SE. The paper gives 0.289. The calculation gives 0.2890832.
- Table 2 reports 16 and 13 female participants among 24 per group. Pearson chi-square gives 0.784 and p = 0.37591, compared with 0.260 and 0.390. Yates and two-sided Fisher probabilities are 0.5550 and 0.5556.

## Deterministic Forensic Verification

I selected the 48 children in the archived notebook and excluded the one-year visit. There were 24 per arm. For each test I computed the means and the two-sided equal-variance t test on available baseline scores. I then applied the identical operation to both visits pooled, which reproduces the entire set of seven printed comparisons. In the alphabet row the source column sums upper and lower scores. The longitudinal notebook instead takes their average. That factor of two has no effect on the test statistic.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

I reran the seven behavioral mixed models with statsmodels, updating the category reordering syntax for current pandas. The Python replay separately estimates the two-visit covariance by restricted likelihood. The notebook applies imaging exclusions, retaining 82 visit records before outcome missingness. With the stated sum contrasts the two main interactions are 0.82247 and 0.97013. The other five have p above 0.05. For phoneme matching, both the saved output and the rerun give −0.344, while the printed magnitude is positive. Reversing one contrast recovers the positive sign, though that change would reverse the other outcomes too. The two-sided test is unchanged.

## Falsification Checks & Alternative Explanations

I kept the same children, removed missing values by outcome and used the notebook’s pooled-variance test. Rescaling the alphabet score cannot explain the probability changes. The numbers from the two-visit calculation match the saved test outputs as well as Table 2. The archived notebook references intermediate data frames whose construction is incomplete, so the early preparation steps were reconstructed from the listed participants and visits. All seven first-visit probabilities remain above 0.05.

## Limitations & Scope of Verdict

These checks address the behavioral data. The imaging conclusions require separate processing of scans and tracts. The model estimates use effect coding and should not be read as raw score gains. Pooling two visits treats repeated observations as separate rows. It is a diagnostic comparison and cannot serve as a valid description of initial balance.

The baseline comparisons mix visits, but the longitudinal fits independently support the reported alphabet and decoding effects. The phoneme sign change concerns an inconclusive interaction.
