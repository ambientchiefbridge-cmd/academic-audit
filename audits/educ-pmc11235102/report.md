# Few LGBTQ+ Science and Engineering Instructors Come Out to Students, Despite Potential Benefits

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC11235102/) in CBE life sciences education (2024, [DOI 10.1187/cbe.23-10-0181](https://doi.org/10.1187/cbe.23-10-0181)) with the authors’ [public deposit](https://github.com/carlybusch/Few-science-engineering-instructors-come-out). The files used here are `study2_analysis_figures.R`, `study2_deid_data.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Study II randomly assigned a teaching video. The central question is whether assignment to the version with disclosure increased reported rapport. I compared the model in the article with the archived analysis and [supplementary results](https://pmc-oa-opendata.s3.amazonaws.com/PMC11235102.1/cbe-23-ar17-s001.pdf), especially Table S5 on pages 15 and 16.

## Audited Claims & Verbatim Quotes

The selected passages include “Treatment (reveal) 0.137 0.061 0.107 0.047 0.025” and “Treatment (reveal) 0.178 0.092 0.092 0.048 0.053”. The methods anchor reads “we first assessed whether there was an effect of treatment while controlling for gender”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Rapport, two-sided p. Table S5 gives 0.025. Using all complete cases gives 0.3731047. Applying the two exclusions in the public code gives 0.02458195.
- Rapport, coefficient. Table S5 gives 0.137. Using all complete cases gives 0.05071816. Applying the two exclusions in the public code gives 0.1367347.
- Competence, coefficient. Table S5 gives 0.178. Using all complete cases gives 0.02195514. Applying the two exclusions in the public code gives 0.177662.
- Hireability, coefficient. Table S5 gives 0.125. Using all complete cases gives -0.00079384. Applying the two exclusions in the public code gives 0.124774.
- Likeability, coefficient. Table S5 gives 0.201. Using all complete cases gives 0.09894865. Applying the two exclusions in the public code gives 0.2007416.
- Homophily, coefficient. Table S5 gives 0.018. Using all complete cases gives -0.04084167. Applying the two exclusions in the public code gives 0.01758402.
- Approachability, coefficient. Table S5 gives -0.064. Using all complete cases gives 0.04308167. Applying the two exclusions in the public code gives -0.06350253.
- Study II, assigned students. The paper gives 666. The calculation gives 666.
- The prose gives p = 0.01, while Supplemental Table S5 gives 0.025. The intervals permitted by the two displayed precisions do not overlap.

## Deterministic Forensic Verification

I ran the two row filters and the main regression formula from the deposited R code in R. I repeated the fits without those filters. Independent Python least squares with an intercept, treatment, one gender indicator, two religion indicators and one LGBTQ+ indicator gives the same coefficient estimates and two-sided t probabilities. The printed comparison is the unstandardized coefficient column in S5. The standardized rapport estimate in that table is 0.107. The article instead gives 0.15 and a probability of 0.01. Neither reported S5 coefficient rounds to 0.15.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each comparison. The verifier runs the script and compares each target separately. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

The first filter drops 39 of 326 controls who checked disclosure. The second drops 110 of 340 assigned to disclosure who did not check it. These leave 517 records before handling missing covariates. A complete-case regression on the assigned sample has 574 observations for rapport. Applying both filters leaves 443. The 149 records removed at the start and the difference of 131 in the fitted sample describe different stages. The other five treatment tests remain above 0.05 with or without the filters. The table entries support a common change in sample across outcomes.

## Falsification Checks & Alternative Explanations

I tested only the two exclusions written in the R script, without searching for other subsets. The public code shows the rule explicitly. I found no corresponding restriction in the article’s regression methods or S5. Restricting attention to students who recognized the assigned condition can answer a different question. Because this selection occurs after assignment and differs by arm, the resulting contrast need not retain the randomized comparison.

## Limitations & Scope of Verdict

This is a sensitivity analysis of Study II, not a reassessment of the instructor survey in Study I. Missing covariates still prevent a full analysis of all 666 assignments. A positive point estimate with a larger p value does not establish a zero effect. The recruitment paragraph also prints 18.1 percent for two of eleven instructors, which gives 18.18 percent and rounds to 18.2. That small difference has no bearing on the treatment comparison.

The evidence for increased rapport weakens when all complete cases are retained. The reported advantage is specific to the filtered analysis. There is no demonstrated reversal.
