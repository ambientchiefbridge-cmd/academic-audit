# Audit Report: Social Antecedents to the Development of Interoception: Attachment Related Processes Are Associated With Interoception.

- Work ID: `psyc-pmc6491743`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2019.00712`
- PMCID: `PMC6491743`
- Journal: Frontiers in psychology

**Correction (2026-12-23):** this audit was first published as reproducing cleanly; two analysis of variance results, one correlation p value, one regression p value and one pair of table cells that conflict with each other are now sealed as confirmed findings. The first version had described the four p value mismatches only in prose and did not mention the table cells. The three reproduced correlations are unchanged.

## Target Work & Canonical Source Anchors

The article is Oldroyd, Pasupathi and Wainryb (2019) in Frontiers in Psychology. The canonical source is the PMC JATS XML recorded in `source_snapshot.json`. Study 1 surveyed 135 students about attachment style and awareness of bodily signals. Study 2 examined 108 youths and their mothers. All values used here are printed in the article text or in Tables 3 to 5.

## Audited Claims & Verbatim Quotes

Study 1 assigned participants to narrative conditions and checked that questionnaire scores were balanced. The article says: "All of the questionnaires listed were scored and an ANOVA run on each one to make sure that scores did not differ by assigned narrative condition." It then reports: "MAIA: F (3,129) = 11.96, p = 0.41 and ECRS: F (3,131) = 42.20, p = 0.94."

The Study 1 Results report correlations with 133 degrees of freedom, including "trust, r (133) = -0.26, p < 0.001." The Study 2 Results state: "R 2 for the overall model was 8.4% with an adjusted R 2 of 4.7%. The model was statistically significant, F (1,107) = 2.92, p = 0.05." Table 4 prints a full correlation matrix, including these two rows:

- "Emotion coaching -0.01 1 -0.15 0.18* -0.31** -0.06 -0.12"
- "Gender -0.08 -0.22* 0.19* 0.08 0.09 -0.10 1"

## Deterministic Forensic Verification

Five checks confirm a discrepancy.

1. MAIA balance test (`chk-maia-anova-f-p`). F(3,129) = 11.96 gives p = 0.0000006. The article prints p = 0.41.
2. ECRS balance test (`chk-ecrs-anova-f-p`). F(3,131) = 42.20 gives a p value of about 4 in 10 to the 19th power. The article prints p = 0.94.
3. Attachment avoidance and trust (`chk-avoidance-trust-r-p`). r(133) = -0.26 gives a two-tailed p of 0.0023, or 0.0019 to 0.0028 allowing for rounding. The text prints p < 0.001. Table 3 marks the same value as p < 0.01, which is consistent.
4. Study 2 overall regression (`chk-study2-model-f-p`). F(1,107) = 2.92 gives p = 0.090. The article prints p = 0.05 and calls the model statistically significant.
5. Table 4 (`chk-t4-coaching-gender-symmetry`). The correlation between emotion coaching and gender is printed as -0.12 in one cell and -0.22 in its mirrored cell.

Three checks reproduce. The correlations -0.43 (p < 0.001), 0.18 (p < 0.05) and -0.20 (p < 0.05), each with 133 degrees of freedom, agree with their printed p values.

## Counterfactual Mechanism & Sensitivity Analysis

![Printed statistics compared with recomputed p values](diagrams/mechanism.svg)

For the balance tests, p = 0.41 would need an F of about 0.97, and p = 0.94 would need an F of about 0.13. Changing the residual degrees of freedom to any value from 100 to 10,000 leaves both recomputed p values below 0.000001. The two possibilities have different meanings. If the p values are right, the groups were balanced as the article says and the F values are misprinted. If the F values are right, questionnaire scores differed strongly between conditions.

For the regression, the model had four predictors and 108 pairs, which implies degrees of freedom of (4,103). With those, F = 2.92 gives p = 0.025, which agrees with the star in Table 5. However, the printed R squared of 8.4 percent implies F of about 2.36 and p of about 0.058. The article's numbers therefore support either side of the 0.05 level, depending on which printed value is used.

## Falsification Checks & Alternative Explanations

A copied output column is a possible explanation for the balance tests. Analysis of variance tables print the mean square beside F, and 11.96 and 42.20 are plausible mean squares for these scores. In that case the article's statement of balance would stand. This would explain how the mismatch arose, but the printed F and p values would still contradict each other. No correction for multiple tests is described for these lines, and none of plausible size would close the gap.

For the trust correlation, a one-tailed test gives p = 0.0012, and only the extreme of the rounding range falls below 0.001. The article does not mention one-tailed tests. The Bonferroni statement in the Methods concerns the significance threshold and does not change the raw p value. For Table 4, rounding allows a difference of 0.01 at most, and missing data would affect both mirrored cells equally.

The abstract calls the link between parental rejection and congruence positive, although its last sentence and all the results describe it as negative. It also gives r = -0.24 with 108 degrees of freedom, while Table 4 gives -0.26. These points have no sealed check because the samples may differ.

## Limitations & Scope of Verdict

The audit uses printed statistics only. No raw data or supplement was available, so it cannot establish which member of each conflicting pair is wrong. The correlations that support the Study 1 conclusions remain significant at 0.05 in every case tested. The effect on the headline is recorded as unclear, because the balance of the narrative conditions and the significance of the Study 2 model depend on which printed values are correct. The figure was not digitized.
