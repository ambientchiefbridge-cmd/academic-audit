# Beyond Gender and Race: The Representation of Concealable Identities Among College Science Instructors at Research Institutions

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11235101/) in CBE life sciences education (2024, [DOI 10.1187/cbe.23-09-0170](https://doi.org/10.1187/cbe.23-09-0170)) with the authors’ [public deposit](https://github.com/carlybusch/Beyond-gender-and-race). The files used here are `CSI_role_model_calculations_August2023.R`, `beyondgenderrace_datasets2.csv`, `general_demographic_data.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This study distinguishes the fraction of instructors who have an experience from the fraction who share it with an entire class. The authors compare both fractions with student survey percentages. I checked the largest gaps and whether restricting the instructor group to those who disclose makes the absolute gaps larger.

## Audited Claims & Verbatim Quotes

The selected passages include “anxiety (35.4%),” and “depression (26.7%),”. The methods anchor reads “For each of the identities of interest, we calculated the percentage of instructors”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Anxiety, percent. The paper gives 35.4. The calculation gives 35.41667.
- Depression, percent. The paper gives 26.7. The calculation gives 26.68269.
- First generation, percent. The paper gives 29.0. The calculation gives 29.00641.
- Lower income, percent. The paper gives 19.3. The calculation gives 19.3109.
- Academic difficulty gap, points. The paper gives -29.9. The calculation gives -29.89667.
- Anxiety gap, points. The paper gives -25.0. The calculation gives -25.04333.
- Anxiety disclosure gap, points. The paper gives -54.8. The calculation gives -54.7709.
- Academic disclosure gap, points. The paper gives -38.7. The calculation gives -38.71077.
- Addiction ratio from rounded shares. The paper gives 32.1. The calculation gives 32.08333.
- Depression ratio from rounded shares. The paper gives 24.2. The calculation gives 24.19712.

## Deterministic Forensic Verification

I ran the four calculation lines from the original R comparison script on the posted comparison file. Its field names match the script although the archived filename differs from the read statement. I then recalculated instructor percentages from each count and the 1,248 rows in the demographic file. Because the deposited comparison is aggregated, I used the supplied undergraduate percentages without attempting to link anyone across files. Each percentage point difference uses instructor minus student prevalence.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The R calculation divides by an instructor percentage already rounded to two places. For the smallest disclosed fraction, 3 of 1,248 is 0.24038 percent. Dividing 7.70 by 0.24 gives 32.08, compared with 32.03 using the exact instructor share. That changes the final decimal without changing the ordering. The depression disclosure gap from the rounded inputs is exactly −48.25 points, on the boundary for reporting −48.2.

## Falsification Checks & Alternative Explanations

I checked absolute rather than signed differences in all ten rows. This matters for the low income category, where the compositional gap starts slightly positive and becomes negative when considering disclosure. An increase in its magnitude would not be captured by counting signed increases.

## Limitations & Scope of Verdict

I did not independently estimate undergraduate prevalence from responses in the earlier student study. The public files preserve aggregate categories. They cannot identify which instructors taught which respondents or establish that students actually perceived particular individuals as role models.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
