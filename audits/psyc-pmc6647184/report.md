# Audit Report: Food for thought: association between dietary tyrosine and cognitive performance in younger and older adults.

- Work ID: `psyc-pmc6647184`
- Track: `psych-behavior`
- DOI: `10.1007/s00426-017-0957-4`
- PMCID: `PMC6647184`
- Journal: Psychological research

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC6647184 (`pmc_pmc6647184`, SHA-256 `e40c19aad6aae928033cd0049002ba575630357be67c8c8ddc34584b9f6ab5c8`). The study is a cross-sectional multi-group structural equation analysis of habitual dietary tyrosine (food frequency questionnaire) and three latent cognitive factors (working memory, episodic memory, fluid intelligence) in 1724 Berlin Aging Study II participants: 1383 older adults and 341 younger adults, as printed in the abstract and Methods. The original sample of 2200 was reduced to participants with food-intake data. Table 3 is a regression table whose footnote prints a different total. Supplementary material was not retrieved; no supplementary file is listed in the cached record.

## Audited Claims & Verbatim Quotes

Four sample-size statements were compared with the Table 3 footnote, which reads "Total N = 1728; n young = 343, n older = 1385". The abstract reads "from 1724 participants ... (1383 older adults, 341 younger adults)". Three t statistics were checked: "t (1717) = 1.20, p = 0.23" (daily tyrosine), "t (1722) = - 1.59, p = 0.11" (food intake) and "t (1712) = - 13.64, p < 0.001" (body mass index). One correlation was checked: "r (338) = 0.868, p < 0.001" (tyrosine with meat products, young group). The verbatim quotations are stored in the `source_locator` and `additional_locators` fields of each check in `proof.json`.

## Deterministic Forensic Verification

Rows run: three sample-size pairs (total, younger, older), each compared between the abstract and the Table 3 footnote; three t tests; one correlation; nine Table 1 group-difference t values; four chi-square difference tests in the invariance and path-constraint paragraphs; and nine Table 2 intercept-to-mean pairs. Rows sealed: seven checks. Three are FINDING_CONFIRMED (the sample-size mismatches) and four are REPRODUCED_CLEAN (the t tests and the correlation).

Sealed findings. The analysed sample is printed as 1724 (abstract and Methods) and as 1728 in the Table 3 footnote. The difference is 4 participants (derived; a matched tolerance of 1.0 applies to whole-number counts). The younger-group count is 341 against 343 (difference 2, derived) and the older-group count is 1383 against 1385 (difference 2, derived). The two group differences sum to the total difference (2 + 2 = 4, derived). The printed df of the text tests (1717, 1722, 1712) imply analysed totals of 1719, 1724 and 1714 (derived), none of which is 1728. The Methods state that the sample is the set of participants with food-intake data, and the paper names no added cases that would raise the regression count above that set.

Sealed non-findings. The t test for tyrosine recomputes to p = 0.2303 from t = 1.20 with df 1717 (derived), which rounds to the printed 0.23. The t test for food intake recomputes to p = 0.1120 from t = -1.59 with df 1722 (derived), which rounds to 0.11. The BMI t test recomputes to p = 2.7e-40 from t = -13.64 with df 1712 (derived), consistent with p < 0.001. The correlation with df 338 (N - 2 with N = 340, derived) recomputes far below 0.001 and is consistent with the printed p. The standardized coefficient for older-group episodic memory (beta = 0.11, SE = 0.05) gives z = 2.20 and two-tailed p = 0.028 (derived). Its rounding bounds give z from 1.91 to 2.56 and p from 0.011 to 0.056, so the printed p = 0.02 lies inside the bounds. The young-group episodic memory p (0.17 over 0.07, z = 2.43, p = 0.015 derived) is also inside its bounds.

Not sealed, with reasons. Table 1 t values: the per-task sample size and the test variant (pooled or Welch) are not printed, so the t values cannot be tested. With the abstract group sizes, the pooled values are 12.21 for letter updating (printed 13.24) and the Welch values are 13.36 (letter updating), 24.58 (number n-back, printed 24.60), 27.93 (spatial updating, printed 27.74), 27.17 (verbal learning, printed 27.05), 26.47 (face profession, printed 23.91), 11.17 (scene encoding, printed 12.15), 25.39 (figural analogies, printed 25.18), 22.48 (letter series, printed 22.30) and 12.51 (practical problems, printed 12.49). Face profession and scene encoding differ by more than the rounding of the printed means and SDs would allow under Welch, but the paper does not state the per-task n, so these rows are unsealed.

Chi-square difference tests (sealed). Recomputed with the chi-square distribution (derived): 3.59 on 2 df gives p = 0.166 (printed 0.17, reproduces); 0.50 on 2 df gives p = 0.779 (printed 0.64); 0.89 on 2 df gives p = 0.641 (printed 0.91); 9.19 on 6 df gives p = 0.163 (printed 0.30). The last three fail and are sealed as findings. The printed differences are plain subtractions of the printed model chi-squares (155.97 - 125.75 = 30.22; 224.47 - 155.97 = 68.50; 224.47 - 169.09 = 55.38; 271.54 - 262.35 = 9.19, all derived). A scaled difference test would not equal the plain subtraction, and the Methods name full information maximum likelihood with no scaling. All printed and derived values are above 0.05.

Table 2 intercepts against Table 1 young-group means. The model implies that the young-group intercept equals the young mean when the young factor mean is fixed at zero. Printed pairs: letter updating 46.9 against 46.96 (rounds to 47.0 at one decimal), figural analogies 17.1 against 17.15, face profession 0.54 against 0.55, scene encoding 0.40 against 0.38 (derived from the printed means). Number n-back, spatial updating, verbal learning, letter series and practical problems agree within printed rounding. The four disagreeing pairs are unsealed because the paper does not state the sample or missing-data treatment used for Table 1.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three sealed sample-size comparisons against the text. Each finding moves a count by 2 or 4 participants, and the sign and size of each difference are derived from the printed values. Printed values: 1724, 341 and 1383 (abstract and Methods); 1728, 343 and 1385 (Table 3 footnote). No value was read from a figure image. The effect of any reconciliation on the coefficients was not computed, because the regression output is not printed beyond standardized weights. A count of 1724 in the Table 3 footnote would make its own parts sum to 1724 only if the group split were 341 and 1383, which is the text split.

## Falsification Checks & Alternative Explanations

For the three count mismatches, the principal alternative is that the Table 3 footnote describes a different analysed set, for example one that includes cases with missing covariates handled under full-information maximum likelihood. The Methods state that the analysed participants are those with food-intake information, and the printed df of the three t tests imply totals of 1714 to 1724, so the footnote's 1728 cannot be explained by those tests either. A second alternative is a transcription error in either place; the audit cannot decide which. Both alternatives leave the count mismatch as stated.

The five REPRODUCED_CLEAN checks rely only on the printed statistic and df and the printed p value, so they do not depend on the unstated model. The t and r checks use the two-tailed test, which the paper does not name; a one-tailed reading would halve every p value and would not change any printed significance decision recorded here. The correlation check assumes Pearson r, which the paper does not name in the text.

For the three chi-square p values, a scaled difference test was considered. It is ruled out for the omnibus test by the plain subtraction, and the paper describes the other two in the same way.

Unsealed rows (Table 1 t values, Table 2 intercepts) rest on information the paper does not state: per-task n, test variant and the Table 1 missing-data treatment.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on the sample-count mismatch (three checks) and three chi-square difference p values. All six are rated tier 2 table arithmetic with no effect on the headline finding, which concerns the association of tyrosine with cognition and the absence of an age-group difference in those associations. The audit did not recompute the standardized regression coefficients, the factor loadings, the model fit indices or the BIC values, because the full covariance matrix and model input are not printed. Supplementary files were not retrieved. The Mplus output was not retrieved, so model settings beyond the Methods statement are unknown. Figure 1 was not read beyond its legend. Verdict scope: the printed arithmetic checked here; the study design, the causal reading and the food-frequency measurement are outside the scope of a deterministic audit.
