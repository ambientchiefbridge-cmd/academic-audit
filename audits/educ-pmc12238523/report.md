# Math anxiety and science anxiety are associated with spatial cognition and STEM interest in deaf, hard of hearing, and hearing people

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12238523/) in NPJ science of learning (2025, [DOI 10.1038/s41539-025-00336-z](https://doi.org/10.1038/s41539-025-00336-z)) with the authors’ [public deposit](https://osf.io/c83t6/). The files used here are `Pizzie_MASAStudy_Analyses.R`, `Pizzie_2025_MASAStudy_N=121.csv`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Are math and science anxiety associated with more errors on mental rotation tasks and less interest in studying STEM? I checked the two regressions, focusing on who entered them. Gender is analyzed elsewhere in this study, but neither of these regressions has gender as a predictor.

## Audited Claims & Verbatim Quotes

The selected passages include “Table 2 Regression results using mental rotation commission error rate as the criterion Predictor b b 95% CI [LL, UL] sr 2 sr 2 95% CI [LL, UL] (Intercept) 32.78** [29.62, 35.94] Spatial Anxiety 0.84 [-1.83, 3.50] 0.00 [-0.01, 0.02] Math Anxiety 4.31** [1.47, 7.16] 0.07 [-0.02, 0.15] Science Anxiety 3.31* [0.53, 6.10] 0.04 [-0.02, 0.11] Spatial Habits -0.75 [-3.75, 2.24] 0.00 [-0.01, 0.02] Visualizer -0.39 [-3.13, 2.35] 0.00 [-0.01, 0.01] ASL-Experience -0.14 [-3.58, 3.29] 0.00 [-0.00, 0.00] Hearing Status -0.93 [-7.56, 5.69] 0.00 [-0.01, 0.01] Overall Fit: R 2 = 0.221**, 95% CI [0.05,0.31]. Spatial Anxiety, Math Anxiety, Science Anxiety, Spatial Habits, and the Visualizer subscale were all Z-scored for this analysis. For questionnaire descriptions” and “Table 3 Regression results using STEM Interest as the criterion Predictor b b 95% CI [LL, UL] sr 2 sr 2 95% CI [LL, UL] (Intercept) 2.04** [1.64, 2.44] Spatial Anxiety -0.12 [-0.27, 0.03] 0.01 [-0.02, 0.05] Math Anxiety -0.45** [-0.62, -0.29] 0.16 [0.05, 0.26] Science Anxiety -0.20* [-0.36, -0.04] 0.03 [-0.02, 0.08] Spatial Habits 0.13 [-0.03, 0.30] 0.01 [-0.02, 0.05] Visualizer 0.04 [-0.11, 0.19] 0.00 [-0.01, 0.01] ASL-Experience -0.13 [-0.32, 0.06] 0.01 [-0.02, 0.04] Hearing Status -0.05 [-0.42, 0.32] 0.00 [-0.01, 0.01] Mental Rotation Comm. Error Rate 0.00 [-0.01, 0.02] 0.00 [-0.01, 0.02] Fit: R 2 = 0.461**, 95% CI[0.27,0.54]. Spatial Anxiety, Math Anxiety, Science Anxiety, Spatial Habits, and the Visualizer subscale”. The methods anchor reads “Our sample of DHH/hearing groups for analysis had n = 115 participants.”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Rotation science anxiety. Printed 3.31. Retaining the gender nonresponse gives 3.739763. Applying the extra filter gives 3.314573.
- STEM interest science anxiety. Printed -0.20. Retaining the gender nonresponse gives -0.2067077. Applying the extra filter gives -0.2005456.
- Rotation intercept. Printed 32.78. Retaining the gender nonresponse gives 33.00396. Applying the extra filter gives 32.77798.
- Rotation spatial anxiety. Printed 0.84. Retaining the gender nonresponse gives 0.9190017. Applying the extra filter gives 0.836392.
- Rotation math anxiety. The paper gives 4.31. The calculation gives 4.308986.
- Rotation spatial habits. Printed -0.75. Retaining the gender nonresponse gives -0.518097. Applying the extra filter gives -0.7524259.
- Rotation visualizer. Printed -0.39. Retaining the gender nonresponse gives -0.4597414. Applying the extra filter gives -0.3926063.
- Rotation sign language experience. Printed -0.14. Retaining the gender nonresponse gives 0.0115662. Applying the extra filter gives -0.142851.
- Rotation hearing status. Printed -0.93. Retaining the gender nonresponse gives -0.891544. Applying the extra filter gives -0.9348453.
- Rotation R squared. Printed 0.221. Retaining the gender nonresponse gives 0.230185. Applying the extra filter gives 0.220704.
- STEM interest intercept. The paper gives 2.04. The calculation gives 2.044179.
- STEM interest spatial anxiety. The paper gives -0.12. The calculation gives -0.1207771.
- STEM interest math anxiety. The paper gives -0.45. The calculation gives -0.4494834.
- STEM interest spatial habits. The paper gives 0.13. The calculation gives 0.1315752.
- STEM interest visualizer. The paper gives 0.04. The calculation gives 0.04108825.
- STEM interest sign language experience. The paper gives -0.13. The calculation gives -0.1343833.
- STEM interest hearing status. The paper gives -0.05. The calculation gives -0.05492057.
- STEM interest error rate. The paper gives 0.00. The calculation gives 0.004434907.
- STEM interest R squared. Printed 0.461. Retaining the gender nonresponse gives 0.4629105. Applying the extra filter gives 0.4606758.
- Science anxiety by hearing status. t (75.18) = 2.02, p = 0.04 gives p = 0.046947. Rounding permits 0.046418 to 0.047481. The printed probability lies outside this range.
- Spatial habits by hearing status. t (61.48) = −1.19, p = 0.23 gives p = 0.23862. Rounding permits 0.23668 to 0.24058. The printed probability lies outside this range.

## Deterministic Forensic Verification

I ran the data transformations, two published model formulas and group tests from the archived R code. Python independently reconstructs the hearing comparison, standardizes the questionnaire measures, averages the three sign language indicators and fits both regressions. The archive has 121 observations. Applying the documented hearing categories leaves 115, and the subsequent gender filter leaves 114. Outcome and predictor missingness then reduces the two regression samples to 111 and 109.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

I retained the hearing restriction and removed just the gender filter. This adds one usable record to each regression and also changes the means and standard deviations used to scale the measures. The fraction of rotation variance explained moves from 0.221 to 0.230. The fraction explained for STEM interest moves from 0.461 to 0.463. Both academic anxiety coefficients stay positive for errors and negative for interest.

## Falsification Checks & Alternative Explanations

The stated hearing exclusions are retained in both fits. A comment in the R script identifies the additional restriction with the gender comparison. The article discloses one gender nonresponse. I found no separate rule excluding this person from the other models. The archived Welch tests give .04694 and .23717, compatible with truncating to .04 and .23. Neither crosses .05.

## Limitations & Scope of Verdict

The data are observational and include self-reports. The model cannot establish whether anxiety produces differences in performance or interest. I did not reconstruct the task from individual key presses, verify the recruitment flow independently, or test every alternative regression listed in the script.

The restriction affects specific coefficients and sample sizes. The main anxiety associations retain their signs and the two group comparisons remain on their original sides of .05.
