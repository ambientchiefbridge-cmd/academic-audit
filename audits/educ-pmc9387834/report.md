# Evaluating open-note exams: Student perceptions and preparation methods in an undergraduate biology class

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC9387834/) in PloS one (2022, [DOI 10.1371/journal.pone.0273185](https://doi.org/10.1371/journal.pone.0273185)) with the authors’ [public deposit](https://github.com/aeb0084/Evaluating-Open-Note-Examinations). The files used here are `merged_formatted2.csv`, `OpenNoteCode_Github_currated.Rmd`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Which study habits predict performance on open-note exams? This audit focuses on three reported associations and the distinction between a score model and a model of which study behaviors students report. For the first two comparisons, agreement of the displayed probabilities concerns rounding only.

## Audited Claims & Verbatim Quotes

The selected passages include “(F (1,229) = 3.85, p = 0.05;” and “(F (1,229) = 4.34, p = 0.04;”. The methods anchor reads “included all nine study habit codes”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- External resources, sequential p. The paper gives 0.05. The calculation gives 0.05145192.
- Understanding, sequential p. The paper gives 0.04. The calculation gives 0.04445235.
- Within-student residual df. The paper gives 229. The calculation gives 229.
- The article models exam score with nine study habits. The supplied R models 5, 7 and 8 put a study habit on the left and exam score, final grade and final exam on the right. The Python replay checks those formulas in the hashed script.
- Perceived score. F (1,202) = 13.78, p < 0.0001 gives p = 0.00026575. Rounding permits 0.00026509 to 0.00026642. The printed probability lies outside this range.
- Anxiety. F (1,202) = 4.62, p = 0.0005 gives p = 0.03279. Rounding permits 0.032697 to 0.032884. The printed probability lies outside this range.
- Study time. F (1,202) = 4.63, p = 0.0005 gives p = 0.032604. Rounding permits 0.032512 to 0.032697. The printed probability lies outside this range.
- Preparing notes. F (1,229) = 14.93, p = 0.0001 gives p = 0.0001453. Rounding permits 0.00014494 to 0.00014567.
- Understanding. F (1,229) = 4.34, p = 0.04 gives p = 0.038337. Rounding permits 0.038226 to 0.038447.
- External resources. F (1,229) = 3.85, p = 0.05 gives p = 0.050957. Rounding permits 0.050808 to 0.051107.
- The counts of 157, 147 and 105 add to 409, compared with 445 stated complete responses.
- The excluded share is 65 of 347, or 18.73 percent to two places. The text gives 18.68 percent.

## Deterministic Forensic Verification

I ran the posted zero-score exclusion and the R mixed models for the three highlighted habits in nlme. For example, the posted model for external resources gives an exam-score test of F = 4.683 on 1 and 237 degrees of freedom. That is a different outcome and adjustment set. I therefore fit the article model in R and independently in Python, minimizing the restricted likelihood for a student random intercept. Both give a student variance near 91.06 and residual variance near 106.35. In the order listed in the article the three sequential F values are 12.842, 4.084 and 3.834. The article gives 14.93, 4.34 and 3.85.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

Adjusting each coefficient for the other eight gives increases of 5.48, 4.20 and 10.32 score points with p about 0.00052, 0.02882 and 0.05045 respectively. For external resources, even the reported F of 3.85 gives a probability just above 0.05. Rounding can explain its printed probability. The six positive records make that estimate especially sensitive. Across every ordering of the nine predictors, sequential F for external resources ranges from 3.19 to 4.53, crossing the decision boundary. For preparing notes it ranges from 10.73 to 14.18. Ordering alone cannot recover the printed 14.93.

## Falsification Checks & Alternative Explanations

The first three F comparisons concern perceptions and use the printed one numerator degree of freedom. The prose refers to Likert categories. A different test with more numerator degrees of freedom could have a different probability. The separate Tukey comparisons cannot be substituted for the fixed effects. For the study habits I compared sequential tests, marginal tests and both model directions. The R script is pinned by digest and checked directly before fitting.

## Limitations & Scope of Verdict

The merged file has 429 rows before the four zero scores are removed. The nine binary codes do not distinguish every absence of a response from not mentioning a behavior. I retained the deposited coding. Other file versions or an additional model script could explain the discrepancies. No causal effect of changing study habits was established.

The external-resources claim is sensitive to model specification. The estimate stays positive but evidence weakens. Preparing notes and understanding retain support in the fully adjusted model.
