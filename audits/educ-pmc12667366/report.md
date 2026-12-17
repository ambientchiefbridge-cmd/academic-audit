# Nine Undergraduate Biology Instructors Revealing their LGBTQ+ Identities in Class Resulted in Benefits for their LGBTQ+ Students and Students with Other Marginalized Identities.

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12667366/) in CBE—Life Sciences Education (2025, [DOI 10.1187/cbe.24-10-0254](https://doi.org/10.1187/cbe.24-10-0254)) with the authors’ [public deposit](https://github.com/carlybusch/Impact-instructor-LGBTQ-disclosure). The files used here are `lgbtq_post_survey_analysis_july2024.R`, `lgbtq_post_survey_deid_july2024.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

This study asks how students respond when a biology instructor shares an LGBTQ+ identity. Two questions have different eligible samples. I checked responses about personal impact separately from judgments of appropriateness, then examined the course ranges to see if a pooled estimate masked a different pattern in any one class.

## Audited Claims & Verbatim Quotes

The selected passages include “32.1% ( n = 579)” and “66.6% ( n = 1201)”. The methods anchor reads “All participants, both those who did and did not recall”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Positive course impact (%). The paper gives 32.1. The calculation gives 32.11314.
- Neutral course impact (%). The paper gives 66.6. The calculation gives 66.6112.
- Negative course impact (%). The paper gives 1.3. The calculation gives 1.275652.
- Recalled disclosure (%). The paper gives 88.2. The calculation gives 88.16626.
- Considered appropriate (%). The paper gives 89.7. The calculation gives 89.73105.
- Lowest course approval (%). The paper gives 80.7. The calculation gives 80.6867.
- Highest course approval (%). The paper gives 95.0. The calculation gives 94.95268.
- Lowest course positive (%). The paper gives 21.8. The calculation gives 21.81818.
- Highest course positive (%). The paper gives 43.6. The calculation gives 43.63057.
- Lowest course neutral (%). The paper gives 56.4. The calculation gives 56.36943.
- Highest course neutral (%). The paper gives 76.4. The calculation gives 76.36364.

## Deterministic Forensic Verification

I reran the table commands from the archived R script in R. They count nonmissing responses for recall, course impact and appropriateness. I then independently counted the same responses in Python and grouped the observations by the instructor field to recover the lowest and highest percentages. The two calculations agree. Student identifiers are used only to test uniqueness.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each comparison. The verifier runs the script and compares each target separately. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Dividing 579 by all 2,045 students would give 28.3 percent rather than the observed 32.1 percent among those who recalled the disclosure. That calculation would answer a different question. The survey routing explains why the two samples differ. Even the class with the lowest approval rate has more than four in five respondents choosing that answer.

## Falsification Checks & Alternative Explanations

I checked whether missing impact entries coincided with students lacking recall. I also tested the unweighted denominators by counting unique records and compared the extremes within instructors. The agreement of the pooled percentages alone would not establish that the file preserves differences across classes.

## Limitations & Scope of Verdict

I did not rerun the ordinal mixed models for demographic and regional differences, code the open responses or compare against courses without disclosure. These figures describe reactions in nine participating classes. They do not isolate an effect on academic performance.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
