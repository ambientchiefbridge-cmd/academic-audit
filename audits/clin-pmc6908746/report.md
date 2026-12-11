# Audit Report: Brain regulation of emotional conflict predicts antidepressant treatment response for depression. 

- Work ID: `clin-pmc6908746`
- Track: `clinical-trials`
- DOI: `10.1038/s41562-019-0732-1`
- PMCID: `PMC6908746`
- Journal: Nature Human Behaviour (2019 publication)

## Target Work & Canonical Source Anchors

- `pmc_pmc6908746` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6908746&retmode=xml` (cached full text; the precheck and quote tools read this source)

The target is a secondary analysis of the EMBARC placebo-controlled trial of sertraline in depression. The article relates pre-treatment fMRI activity during an emotional conflict task to change in the 17-item Hamilton Depression Rating Scale (HAMD17), using whole-brain mixed models and a cross-validated relevance vector machine. The article reports no tables and five figures. The precheck flagged one marginal F statistic (F(1,1471) = 4.6, exact p = 0.032) and identified no other numerical leads. No figure image was read in this audit; the figures contain values, such as number-needed-to-treat and per-region effect sizes, that were not checked.

## Audited Claims & Verbatim Quotes

The Results report that "a linear mixed model on our primary clinical outcome ... revealed a small advantage of sertraline (n=122) over placebo (linear mixed model treatment arm x time effect: F(1,1471)=4.6, p=0.032; Cohen's d=0.27, 95% confidence intervals = 0.02, 0.52)". The Results report the machine-learning correlation as "r=0.49, p<0.001, permutation testing-verified using 1000 permutations p<0.001" for the sertraline arm and "r=-0.06, p=0.48" for the placebo arm. The Results report a Fisher z comparison of "z=4.5, p<0.001". The Methods state that the imaging analyses were restricted to participants with "sertraline N=115, placebo N=122".

## Deterministic Forensic Verification

Two checks were run, and both reproduced their printed p-values.

The treatment-by-time F statistic was tested with the F kernel using numerator df 1 and denominator df 1471, the degrees of freedom printed in the article. The recomputed p-value at F = 4.6 is 0.03214, which rounds to the printed 0.032. Rounding bounds from F between 4.55 and 4.65 give p between 0.03122 and 0.03308, which contain the printed value.

The sertraline machine-learning correlation was tested with the correlation kernel. Using the Methods sertraline N of 115, df is 113 and the two-sided p-value for r = 0.49 is 2.7e-08, below the printed bound of 0.001. With the Results label of 122, the p-value is 1.0e-08. The bound holds for either sample size. The permutation p-value was not recomputed.

Derived values, not checks. The Cohen's d of 0.27 is consistent with the F statistic: the two-group t equals the square root of 4.6, or 2.145, and d = t times the square root of (1/122 + 1/129) = 0.271. The standard error of d, about 0.127, gives a 95% interval of 0.02 to 0.52, matching the printed interval. The reaction-time effect, M = 58.3 ms and SD = 40.8, gives d = M/SD = 1.429, matching the printed 1.43.

The three Fisher z comparisons were recomputed with the independent-correlations formula. With sertraline N = 115 and placebo N = 122, the sertraline-versus-placebo z is 4.53 (printed 4.5). The I-C versus iI-cI comparison gives 3.99 (printed 4.0) and the demographic versus iI-cI comparison gives 3.41 (printed 3.4), both with N = 115 for the sertraline arm. With the Results labels of 122 and 129, the sertraline-versus-placebo z is 4.66, which does not round to the printed 4.5.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the F-test check: the printed F statistic and degrees of freedom give the recomputed p-value, which is compared with the printed value at three decimals. The sensitivity to the statistic's rounding is shown in the rounding bounds above. The correlation check is insensitive to the choice between N = 115 and N = 122, because both give p below 0.001.

The Fisher z values are sensitive to which sample size is used. The three printed z values reproduce under N = 115 for the sertraline arm. Rounding bounds on the two printed correlations (0.485 to 0.495 and -0.065 to -0.055) give a z range of 4.44 to 4.62 under N = 115 and 122, which contains the printed 4.5. Under the Results labels of 122 and 129, the same bounds give a z range of 4.57 to 4.75, which does not contain 4.5.

The placebo correlation of r = -0.06 with printed p = 0.48 was also recomputed. The central two-sided p-value is 0.512 with N = 122 and 0.499 with N = 129. A printed value of 0.48 lies inside the rounding bounds of r between -0.065 and -0.055, but it does not match the central value at two decimals. This is not counted as a check.

## Falsification Checks & Alternative Explanations

The article labels the sertraline machine-learning sample as n = 122 in the Results and as N = 115 in the Methods. The Fisher z values reproduce under N = 115, so the machine-learning analyses appear to use 115 sertraline participants, while the text labels the same analysis as 122. The likely explanation is that the labels in the Results refer to the full randomized arm and the Methods refer to the imaging subsample, but the article does not state this. The discrepancy is recorded and not counted as a defect, because the correlations remain significant under either size.

The reaction-time one-sample t of 25.6 with d = 1.43 implies a sample of about 320, with rounding bounds of approximately 317 to 324. The article states 309 randomized participants and does not state the sample for this test. The article also includes healthy controls, whose number is not given in the text, so the reaction-time sample cannot be checked against the stated figures.

The placebo correlation p-value is not counted, as described above. The F statistic's denominator degrees of freedom of 1471 is consistent with the reported F and p-value but is not explained in the article.

Alternative explanations for the sample-size labels include a different analyzed subset for each analysis, an updated count after imputation, or a labeling convention. None can be confirmed from the article.

## Limitations & Scope of Verdict

The verdict rests on two deterministic checks: the treatment-by-time F test and the sertraline machine-learning correlation. Both reproduce the printed values. The verdict does not cover the cross-validated machine-learning pipeline, the permutation tests, the whole-brain voxel-level FDR results, or the figure values, because the cached source contains text only for the statistics and the imaging data are not public. The sample-size inconsistency between Methods and Results affects the Fisher z comparisons and the reaction-time sample; these are reported for review and do not change the two checks. The verdict is REPRODUCED_CLEAN on the two checks listed; the discrepancies above are reported for review and are not treated as defects.
