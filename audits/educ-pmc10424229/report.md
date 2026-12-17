# Biology Instructors See Value in Discussing Controversial Topics but Fear Personal and Professional Consequences

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10424229/) in CBE life sciences education (2023, [DOI 10.1187/cbe.22-06-0108](https://doi.org/10.1187/cbe.22-06-0108)) with the authors’ [public deposit](https://github.com/aeb0084/National-Instructor-IA). The files used here are `National_Survey_Quantitative_deident.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

How important do instructors consider the subject, and how much teaching time do they favor? I used the deidentified quantitative responses for the comparisons in Figure 2. The linked repository lists a statistical code section but I found no executable analysis there. I therefore calculated these quantities in R and independently in Python.

## Audited Claims & Verbatim Quotes

The selected passages include “(8.19 ± 0.39;” and “r (119) = 0.29,”. The methods anchor reads “All independent correlational measures are based on Pearson’s correlation coefficients.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Importance rating. The paper gives 8.19. The calculation gives 8.190083.
- Importance, interval half-width. The paper gives 0.39. The calculation gives 0.3911251.
- Importance and comfort. The paper gives 0.29. The calculation gives 0.2889029.
- Importance and explicit link. The paper gives 0.42. The calculation gives 0.4222757.
- Class time, percent. The paper gives 23. The calculation gives 23.36283.
- Time and explicit link. The paper gives 0.31. The calculation gives 0.3137947.
- Time and course mix, df. The paper gives 111. The calculation gives 111.
- Comfort. r (119) = 0.29, p = 0.001 gives p = 0.0012531. Rounding permits 0.0010208 to 0.0015326.
- Importance and explicit link. r (101) = 0.42, p < 0.001 gives p = 1.0029e-05. Rounding permits 7.6522e-06 to 1.3088e-05.
- Lower-division share. r (111) = 0.26, p = 0.0004 gives p = 0.0054174. Rounding permits 0.0045602 to 0.0064153. The printed probability lies outside this range.
- Time and explicit link. r (106) = 0.31, p = 0.0009 gives p = 0.0010948. Rounding permits 0.00089876 to 0.0013292.

## Deterministic Forensic Verification

I retained the available responses separately for each measure and used complete pairs for correlations. Of 128 rows, 121 contain the importance rating and 113 contain suggested class time. The time variable gives a mean of 23.36 percent. Its sample standard error is 1.790. A conventional 95 percent t interval extends 3.55 percentage points on either side, which does not recover the reported 1.91. For importance the same procedure yields 0.391, consistent with 0.39.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The lower-division association from 113 complete pairs is 0.26791. It rounds to 0.27, although truncating would give the printed 0.26. Using the displayed coefficient gives p about 0.00542. Using all available digits gives 0.00412. Neither computation supports 0.0004. Even a one-sided reference using the observed coefficient would yield about 0.00206.

## Falsification Checks & Alternative Explanations

The sample sizes vary with missing entries. The two explicit-link correlations use 103 and 108 observations respectively, consistent with the printed degrees of freedom. The importance and time columns are separate outcomes. I checked that switching the denominator to the full sample would not recover the claimed lower-division probability.

## Limitations & Scope of Verdict

The analysis cannot establish why the uncertainty for class time differs. The respondent file cannot represent the views of instructors who did not answer. I did not code open responses or test how teachers actually allocated time in their classrooms.

The probability and course-time interval require clarification. The direction and conventional significance of the relationship remain, and the high importance rating reproduces.
