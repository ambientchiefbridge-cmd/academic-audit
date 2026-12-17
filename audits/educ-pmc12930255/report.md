# Toward Causal Inferences in Discipline-Based Education Research: Using Regression Discontinuity Design to Understand the Effect of Classroom Interventions

## Target Work & Canonical Source Anchors

This audit compares the [published paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC12930255/) in CBE life sciences education (2026, [DOI 10.1187/cbe.25-03-0053](https://doi.org/10.1187/cbe.25-03-0053)) with the authors’ [public deposit](https://github.com/TheobaldLab/RegressionDiscontinuity). The files used here are `RD_WrokingData.csv`, `RegressionDiscontinuity.md`. The source snapshot records a digest for each file so that an updated deposit can be distinguished from the version examined here.

Students just below a cumulative grade threshold were eligible for outreach. How large was the fitted difference on the following exam at that threshold? The paper teaches an estimation strategy through an example. Its central comparison involves several windows around the same cutoff and a choice between common and separate slopes.

## Audited Claims & Verbatim Quotes

The selected passages include “Reached out (γ) 1.93 (1.38) a 3.68 (1.59) * 3.88 (1.96) * 4.48 (2.52) ∼ 4.76 (2.13) * 5.81 (2.22) **” and “*** 1.29 (.218) *** 1.33 (.141) *** 1.20 (.160) *** Reached out × Centered Cum Grade (ϑ) .562 (.335) Intercept”. The methods anchor reads “we selected 71.5 cumulative points as the threshold”. The proof links each numerical target to its own passage and identifies the quantity taken from that passage. The article supplies the comparison values. The calculations start from the deposited records.

- Table 2 model 1 outreach jump. The paper gives 1.93. The calculation gives 1.930597.
- Table 2 model 2 outreach jump. The paper gives 3.68. The calculation gives 3.684705.
- Table 2 model 3 outreach jump. The paper gives 3.88. The calculation gives 3.884602.
- Table 2 model 4 outreach jump. The paper gives 4.48. The calculation gives 4.475715.
- Table 2 model 5 outreach jump. The paper gives 4.76. The calculation gives 4.757929.
- Model 6 change in slope. The paper gives .562. The calculation gives 0.5622057.
- Model 1 sample size. The paper gives 3062. The calculation gives 3062.
- Model 1 intercept. The paper gives 60.4. The calculation gives 60.39289.
- Model 2 sample size. The paper gives 2380. The calculation gives 2380.
- Model 2 intercept. The paper gives 58.5. The calculation gives 58.5014.
- Model 3 sample size. The paper gives 1596. The calculation gives 1596.
- Model 3 intercept. The paper gives 58.5. The calculation gives 58.46006.
- Model 4 sample size. The paper gives 939. The calculation gives 939.
- Model 4 intercept. The paper gives 58.4. The calculation gives 58.42817.
- Model 5 sample size. The paper gives 1336. The calculation gives 1336.
- Model 5 intercept. The paper gives 58.0. The calculation gives 57.95994.
- Model 6 sample size. The paper gives 1336. The calculation gives 1336.
- Model 6 intercept. The paper gives 59.0. The calculation gives 58.96582.

## Deterministic Forensic Verification

I ran the authors’ R formula and bandwidth selection on the deposited example data, replacing the remote read with the archived CSV and using base R for selection. The independent Python fit centers Running anew, selects both endpoints inclusively and regresses Next on actual Reachout, the centered score and a constant. The final model adds their product. This estimates the jump at zero on the centered scale.

![Published values and independent calculations](diagrams/mechanism.svg)

The attached Python script reads the verified inputs in a temporary directory without network access. It returns a named numerical result for each data comparison. The verifier runs the script and compares each target separately. Any checks on printed test probabilities use the reported statistics and degrees of freedom. Counts must agree exactly. For rounded estimates the permitted difference is half of one unit in the final displayed place. More digits are shown here to allow readers to check rounding.

## Counterfactual Mechanism & Sensitivity Analysis

With all 3,062 observations the estimate is below two points. The three windows of widths 40, 30 and 20 give estimates around four. Restricting attention to 1,336 observations and permitting slopes to differ gives a fitted jump of 5.815850. The table shows 5.81, consistent with truncation but one final digit below nearest rounding. The change in slope is 0.562206. The archive illustrates the common-slope loop and a first-generation interaction, leaving the exact Table 2 interaction output unresolved.

## Falsification Checks & Alternative Explanations

I checked that the six sample sizes and all six intercepts agree. A bandwidth is the total span, so a width of 26 includes scores at most 13 points from the threshold. Using 26 on each side would select a different population. Imperfect compliance also makes actual contact distinct from assignment to contact. The positive fitted contrasts do not resolve whether contact alone explains the differences.

## Limitations & Scope of Verdict

Only the deposited teaching example is available for this calculation. The original unrounded grades and the exact formatting or export procedure for all six columns are unknown. The second slope estimate also sits near a rounding boundary at 1.235116 versus 1.23. These precision differences remain open. Standard errors, goodness of fit and the design assumptions are outside the verified targets.

The agreement applies to the specific outcomes and samples listed above. Reusing the same observations can reveal a difference in calculation or reporting. It cannot independently validate the collection of those observations, establish how people outside the sample would respond, or rule out alternative explanations for a pattern in the data.
