# Audit report: nutr-pmc12968741

## Target Work & Canonical Source Anchors

The mechanism diagram is at diagrams/mechanism.svg.

The audited article is a retrospective cohort study that uses the MIMIC-IV database to test whether serum ferritin and the neutrophil-to-lymphocyte ratio (NLR) add prognostic value to the Sequential Organ Failure Assessment (SOFA) score for 30-day mortality in adult patients with sepsis. The analysed cohort has 1954 patients, of whom 1426 survived 30 days and 528 died. The checks below were run against the full JATS text of the article, its five printed tables (Tables 1 to 5) and the figure captions. The four figures were not re-derived, because no plotted data were supplied. Supplementary files were not retrieved.

The checks cover three kinds of printed statement. First, counts and percentages in the baseline, distribution and mortality tables. Second, hazard ratios with 95% confidence intervals and P values in the Cox analyses. Third, the area under the receiver operating characteristic curve (AUROC) reported for each model, which is stated both in Table 5 and in the Results text.

## Audited Claims & Verbatim Quotes

Forty-five checks were run. Thirty-seven examine whether a printed hazard ratio, confidence interval and P value agree on the log scale, or whether a printed mean agrees with the weighted mean of its survivor and death subgroups. Eight examine percentages and P values against counts.

The Table 2 claim that the overall ferritin mean is 1480.9 ng/mL was tested against the survivor mean (1196.4, n = 1426) and the death mean (2223.5, n = 528). The weighted mean of those two subgroup means is 1473.9, a gap of 7.0 ng/mL, which exceeds the rounding bound of plus or minus 0.05. The Table 2 platelet mean of 217.3 x 10^3/uL was tested the same way. The weighted mean of 228.9 (survivors) and 186.8 (deaths) is 217.5, a gap of 0.2, which also exceeds the rounding bound.

The Table 2 P value for sex is printed as 0.364. The table footnote states that the P values are chi-square tests across categories. The printed counts (male 778 survivors and 304 deaths; female 648 and 224) give a Pearson chi-square P of 0.233 and a Yates-corrected P of 0.254. A Fisher exact test gives 0.239. None reproduces 0.364.

The Table 2 P value for source of infection is printed as 0.019, and the Results text repeats it. The printed five-by-two counts give a Pearson chi-square P of 0.0033 and a likelihood-ratio P of 0.0028. A Monte Carlo exact permutation test with 20000 draws gives about 0.003.

The Results text states that the SOFA plus ferritin AUROC is 0.655 with a 95% confidence interval of 0.627 to 0.682. Table 5 prints the same estimate with an upper limit of 0.628. That upper limit lies below the estimate itself, so the Table 5 interval cannot be the interval for the same estimate. This comparison was made by hand. The kernel's claim-consistency check could not bind either interval bound, because every bound in this paper is written after a hyphen and the binding rule rejects such numbers, so the item is reported here and not sealed.

## Deterministic Forensic Verification

Every percentage in Tables 2 and 3 that has a printed count and a printed denominator was recomputed. The Table 2 percentages were checked for all patients, survivors and deaths. The Table 3 distribution counts were checked against the total of 1954, and the in-hospital and 30-day mortality percentages were checked against each row total. All of these reproduce within the one-decimal rounding bound.

The 18 hazard ratios in Table 4, unadjusted and adjusted, were tested for log-scale midpoint symmetry and for consistency between the printed P value and the printed interval. Each reproduces within the rounding bound. The Results text values for the ferritin Q1 (HR 0.71, 0.57 to 0.90, P = 0.005), the NLR Q1 (HR 0.73, 0.59 to 0.91, P = 0.006) and the combined lowest quartile (HR 0.56, 0.42 to 0.74) match the printed Table 4 entries.

The AUROC for the three-marker model, 0.656 with interval 0.629 to 0.683, is reproduced identically in the abstract, the Results text and Table 5. Only the SOFA plus ferritin row fails.

Four findings were sealed as confirmed kernel failures. The ferritin and platelet weighted means were sealed as subgroup arithmetic impossibilities, at Tier 2 and Tier 3 respectively. The sex and source-of-infection P values were sealed as contingency margin impossibilities. The kernel assigns that verdict to a printed P value that differs from the chi-square value computed from the printed counts when the significance decision does not change. The SOFA plus ferritin interval discrepancy was checked by hand and is not sealed, for the reason given below.

## Counterfactual Mechanism & Sensitivity Analysis

A pooled ferritin mean of 1473.9 ng/mL, rather than the printed 1480.9, would change the overall summary by about 7 ng/mL, a relative difference of about 0.5 percent. This does not alter the direction or size of the survivor-death contrast, which is more than 1000 ng/mL in both the printed and recomputed versions, so the discrepancy does not affect the headline comparison.

The sex P value does not change the adjusted Cox result for sex. Table 4 reports the female adjusted hazard ratio as 1.11 (0.93 to 1.32, P = 0.258), so the unadjusted Table 2 comparison and the adjusted Table 4 model are separate analyses. Replacing 0.364 with the recomputed 0.233 leaves the non-significant conclusion intact. The printed 0.364 equals the unadjusted female hazard ratio P in Table 4, but whether that value was carried over cannot be determined from the paper.

The source-of-infection P value changes from 0.019 to about 0.003. The printed decision, that the difference is significant at 0.05, is unchanged under either value, so this discrepancy does not alter the stated conclusion for that comparison.

The Table 5 interval discrepancy, which is not sealed, is the only item that could affect a headline statement. The abstract AUROC for the three-marker model is reproduced, but the SOFA plus ferritin interval is not. Whether the reported ferritin gain over SOFA is robust therefore depends on which interval is correct, and that cannot be settled from the printed information.

## Falsification Checks & Alternative Explanations

For each failing check, the alternative explanations were tested before sealing. For the ferritin and platelet means, a different overall denominator would be needed to close the gap, and the printed overall n of 1954 equals the sum of the two subgroup sizes, so a different denominator is ruled out. For the sex P value, no adjustment is named in the table, and the footnote specifies an unadjusted chi-square test across categories. Fisher exact and both continuity-corrected chi-square variants were also run and none reproduces 0.364.

For the source-of-infection P value, a Monte Carlo exact test and the likelihood-ratio test were run and both agree with the chi-square result near 0.003. The printed 0.019 therefore does not follow from any of the tests the footnote implies.

For the Table 5 interval, which is not sealed, the upper limit could be a transcription error of 0.682 with its digits reordered. The paper does not state a different interval method for that row. No benign reading makes an upper limit of 0.628 consistent with an estimate of 0.655.

Several other items were examined and not sealed. The BMI P value of 0.107 matches neither the Welch test (0.078) nor the Student test (0.083) on the printed means and standard deviations. The Methods name the independent t-test or the Mann-Whitney U test for continuous variables, without saying which was used for BMI, and a Mann-Whitney P value cannot be recomputed from means. The diabetes P value of 0.079 differs from the Pearson chi-square P of 0.077 but equals the likelihood-ratio chi-square P (0.0793), so it reproduces under one form of the named test. The same likelihood-ratio form does not reproduce the sex or source-of-infection values.

The optimism-corrected AUROC values also differ between the Results text and Table 5. The text gives 0.648 for SOFA plus ferritin and 0.650 for the three-marker model, while Table 5 prints 0.649 for both. Each gap is 0.001, which equals the inclusive tolerance of the matched-claim check at three decimals, so neither was sealed. The Results text describes the continuous ferritin and NLR effects as both statistically significant, while Table 4 prints P values of 0.072 and 0.908 for continuous NLR. This is a wording difference and is reported without a check.

## Limitations & Scope of Verdict

The verdict covers only what is printed in the article. Supplementary files were not retrieved, so no supplementary table was checked. The four figures were not re-derived, and the Kaplan-Meier and calibration results were not tested. The verdict makes no claim about the underlying MIMIC-IV data, and the findings describe internal consistency of the printed numbers only.

The bootstrap correction itself and the net reclassification index values were not recomputed, because the resampling and the category definitions were not printed in enough detail to recompute them. Table 1 contains typographical errors in its SOFA thresholds (for example "Creatinine 12-1.9"), which were recorded but not treated as statistical findings.
