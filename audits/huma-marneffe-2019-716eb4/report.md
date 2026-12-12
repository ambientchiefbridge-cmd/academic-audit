# Audit Report: The CommitmentBank: Investigating projection in naturally occurring discourse

- Work ID: `huma-marneffe-2019-716eb4`
- Track: `humanities`
- DOI: `10.18148/sub/2019.v23i2.601`
- PMCID: ``
- Journal: Proceedings of Sinn und Bedeutung

## Target Work & Canonical Source Anchors

- `pdf_huma-marneffe-2019-716eb4` (`oa_pdf`): `https://ojs.ub.uni-konstanz.de/sub/index.php/sub/article/download/601/456` (SHA-256: `2321e9ff4d226487eb4264357f250834bd97060e217ec1143cbf76d8b76f3991`)

The paper introduces the CommitmentBank, a corpus of 1,200 naturally occurring discourse segments drawn from the Wall Street Journal, the British National Corpus fiction component, and Switchboard. Each segment embeds a clause-embedding predicate under an entailment-canceling operator, and annotators rated how certain the speaker is that the embedded complement holds. The paper states that the 1,200 examples represent 48 predicates. After excluding examples with non-epistemic modals, the restricted dataset contains 982 discourses, with 100 from the WSJ, 461 from the BNC, and 421 from Switchboard, across 45 predicates.

The analysis relies on ordinal mixed-effects models with random by-annotator intercepts. The source is the open-access PDF cached by the desk tool. Table 1, the predicate-by-environment count table, was not transcribed cell by cell, because the text extraction of that table is not in a reliable column order and no page raster tool was available on this machine. The annotation data and model code are not part of the cached source, so the models were not refitted.

## Audited Claims & Verbatim Quotes

The fixed effect for factivity is reported as "b= 1.60,SE= 0.05,z= 34.69,p<0.001" on page 9, with the model described as including random by-annotator intercepts. A second model with random by-predicate intercepts reports "b= 1.57,SE= 0.30,z= 5.32,p<0.001" on page 10. The restricted dataset is described as "consists of 982 discourses (100 from WSJ, 461 from BNC, 421 from SWBD), with 45 different clause-embedding predicates" on page 8. These strings were verified with the desk quote tool against the PDF.

The text also reports Nagelkerke R-squared values, including 0.036, 0.228, 0.31, and 0.35, and percentages of 9, 74, and 17 percent for the 558 discourses with plausibility annotations. These quantities were not checked against the model output, because the R-squared values depend on the fitted models.

## Deterministic Forensic Verification

Five checks were run. Checks 1 and 2 use the `regression_consistency` kernel on the printed coefficient, standard error, and z statistic for the two models. Both returned REPRODUCED_CLEAN. The printed z values are consistent with the printed b and SE at their stated precision. The rounding range of b divided by SE is 29.0 to 35.7 for the first model, which contains the printed 34.69. For the second model the range is 5.13 to 5.34, which contains the printed 5.32. The printed z values differ from the point ratios of 32.0 and 5.23, so the agreement depends on rounding of the reported standard errors. The implied unrounded standard errors are 0.0461 and 0.2951, which fall inside the printed rounding intervals of 0.045 to 0.055 and 0.295 to 0.305.

Checks 3 and 4 use the `nhst` kernel with the same printed z statistics and the reported bound p less than 0.001. Both returned REPRODUCED_CLEAN, since a two-sided z of 34.69 or 5.32 is well below 0.001.

Check 5 uses the `contingency` kernel on the three source counts 100, 461, and 421 with the stated total of 982. The sum is 982, which matches the printed total, and the result returned REPRODUCED_CLEAN.

Two further values were derived by me outside the kernels. The printed percentages of 9, 74, and 17 percent for the 558 discourses are consistent with integer counts summing to 558. The admissible counts are 48 to 53 for 9 percent, 411 to 415 for 74 percent, and 93 to 97 for 17 percent, and a summing triple exists: True. This is a feasibility statement only and is not counted as a verified check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces how the printed coefficient and standard error produce the printed z statistic at the paper's rounding precision. The main sensitivity is the standard error. A coefficient of 1.60 with a standard error of 0.05 gives a ratio of 32.0, which differs from the printed 34.69 by about 8 percent. The printed z can only be reproduced if the unrounded standard error is about 0.0461 instead of 0.05. The same rounding allowance applies to the second model, where the printed 5.32 requires an unrounded standard error near 0.2951, at the lower edge of the interval implied by printing 0.30.

The restricted total of 982 depends on the exclusion of non-epistemic modal examples, which the paper describes in words. The count of excluded examples is 1,200 minus 982, or 218, but the paper does not print a per-environment breakdown from which that figure can be recomputed, so the exclusion was not reproduced. Had the excluded count been different, the partition check on the three source counts would still reconcile internally, so that check constrains only the internal sum.

The model-based values such as the Nagelkerke R-squared are not sensitive to rounding in any way that can be recomputed here, because they require the fitted likelihood. They are therefore left unverified.

## Falsification Checks & Alternative Explanations

A possible alternative explanation for the z statistics is that the printed standard errors were rounded to one decimal place in the wrong direction. The rounding-range check shows this is sufficient to reconcile both pairs at printed precision. A second alternative is that the z statistics come from a different test, such as a likelihood-ratio test. The paper describes these estimates as coefficients from ordinal mixed-effects models with z values, and the reported arithmetic is consistent with a Wald z, so no contrary evidence was found.

The partition of 982 discourses into 100, 461, and 421 sums exactly to the printed total. The 1,200 examples and 48 predicates are printed in the text but were not reconciled against Table 1, which was not transcribed.

## Limitations & Scope of Verdict

The verdict covers the arithmetic consistency of two printed coefficient triples and one printed source partition. It does not test the modeling choices, the annotation procedure, the exclusion rules, or the predicate-level results in Table 3, and it does not establish that the reported R-squared values are reproducible. Table 1 was not transcribed, so the count of 1,200 across 48 predicates is printed but not recomputed from the table cells.

The checks are internal arithmetic checks on printed values. They would not detect a misreported coefficient if the printed standard error and z were both consistent with each other, and the models were not refitted from data. The verdict should be read as covering only what is listed in the deterministic verification section.
