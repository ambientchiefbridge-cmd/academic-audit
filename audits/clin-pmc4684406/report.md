# Audit Report: Graphic Warning Labels Elicit Affective and Thoughtful Responses from Smokers: Results of a Randomized Clinical Trial.

- Work ID: `clin-pmc4684406`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pone.0142879`
- PMCID: `PMC4684406`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4684406` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4684406&retmode=xml` (SHA-256: `036cff20fa08c123edc77eef73878c03e7fac6b68ed663ad991f53516aa477f8`)
- `ctgov_nct01782053` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01782053` (SHA-256: `3e687dcbf30712a858d75e28bc4ca66a1feb34ba45567d4b5aa7a737c656f49e`)

The target is a four-week randomized trial of graphic warning labels on cigarette packs (Evans and colleagues, PloS one, 2015). Of 293 adult smokers randomized to text-only, graphic-image, or graphic-image-plus-elaborated-text packs, 244 were analysed at week 6, and 169 completed a follow-up about one month later. The ClinicalTrials.gov record NCT01782053 (cached copy, last verified 2014-12) lists a primary outcome of 30-day intention to quit after four weeks of exposure, which matches the published primary outcome. The same record lists an actual enrollment of 245, which does not match the 293 randomized participants printed in the paper; the definition behind the registry count is not stated, so that difference is listed below and not sealed.

## Audited Claims & Verbatim Quotes

The audit covers the demographic table (Table 1), the smoking-behaviour table (Table 2), the outcome means (Table 3), the indirect-effects table (Table 4), the correlation table (Table 5), the structural-model fit statistics in the text and supporting-information captions, and the text statements that link them. The six failing checks quote the following printed passages.

Table 4, row "Affect Enhances Warning Credibility": the printed estimate is .018 (.010) and its printed interval is [.021, .140]. The quoted row is reproduced in the source locator of the first failing check. The footnote to the table states that bold marks a reliable indirect effect, and this row's estimate is not bolded while its interval is. The results text states that "All indirect paths in the final model were statistically significant, Table 4."

Results text, attrition section: "a relative χ2 of less than 2 (1.07)" for the imputed model, chi2(58) = 61.93. The supporting-information caption for the same imputed model prints "relative χ2 = 1.09".

Results text, alternative models: the second alternative model's AIC is printed as 8257.38 and its AICDifference as 41.56. The supporting-information caption for that model prints "AIC = 8251.73, BIC = 8433.37", the same pair printed in the caption of the first alternative model. The main text's BIC for the second model is 8439.02.

Table 1, education block: "χ² (8) = 6.31, p = .61", with the footnote "participants with a Master’s degree or higher were combined with participants who held a Bachelor’s degree to form a single high-education category."

Methods and results text: the Satorra-Bentler scaled difference test is printed as "χ2[1] = 3.70, p = .056".

## Deterministic Forensic Verification

The bundle seals 17 kernel checks: six fail and are sealed as findings, and eleven pass. The passing checks are F tests for the five Table 1 rows (age, cigarettes per day, years smoked, Fagerström score, carbon monoxide) and the two Table 2 rows (baseline and trial filter returns), the paired t statistic t(243) = 1.86 with p = .064, a contingency check on the printed gender counts, and chi-square checks on the printed race and ethnicity statistics. Each passing check recomputes the printed p value from the printed statistic and degrees of freedom, and each reproduces at the printed precision. The Table 2 F statistics were also recomputed from the printed group means, standard deviations and group sizes; their rounding ranges include the printed values.

The six sealed findings are these. First, the credibility-row estimate (.018) lies outside its printed 95% interval (.021 to .140), as tested by the containment check. Second, the Satorra-Bentler difference statistic 3.70 with one degree of freedom gives an upper-tail p of about .054, not the printed .056; the decision at .05 is unchanged. Third, the relative chi-square for the imputed model is 1.07 in the text and 1.09 in the caption; 61.93 divided by 58 is 1.068 (derived), so the text value is the one that follows from the printed chi-square. Fourth, the AIC in the second alternative model's caption (8251.73) duplicates the first alternative model's value, while the main text gives 8257.38 and an AIC difference of 41.56 that matches 8257.38 minus 8215.82 (derived). Fifth, the BIC in the same caption (8433.37) also duplicates the first alternative model's value, while the main text gives 8439.02; this sits beside the AIC error and probably has the same source. Sixth, the Table 1 education counts, with the two degree rows combined as the footnote states, give chi-square(8) = 5.93 and p = .66 (derived), not the printed 6.31 and .61.

Rows run, passed and sealed were counted from the final bundle: 17 run as kernel checks, 11 passed, 6 sealed as failing. Hand recomputations that were not sealed are listed below.

Table 3 omnibus partial eta-squared values were recomputed from the printed means, SDs and week-6 group sizes (n = 77, 85, 82). Seven rows agree with the printed values at two decimals, and the recomputed values fall inside the rounding ranges for every row. The follow-up row was not recomputed because the group sizes for its 169-person subsample are not printed. Table 5 has 45 pairs of correlations; 44 of them were recomputed, and the graphic-by-elaborated pair (r = -.01) was not transcribed. The star class of each recomputed pair matches the printed marks at n = 244, except the follow-up pair (label memory at week 6 with risk knowledge at follow-up, r = .17, marked *), which matches only for n = 169, the follow-up sample the text gives. Seven Table 4 indirect effects were checked for estimate/SE ratios. Six are consistent with their intervals; the credibility row is the one sealed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the paths of the hypothesized model that Table 4 reports. Negative affect at week 3 is the common step, and the sealed credibility path runs from negative affect through warning credibility to risk perceptions and quit intentions. The printed total indirect effect of graphic presence, .155, agrees with the sum of the four specific graphic paths (.050 + .079 + .009 + .018 = .156, derived) within the rounding tolerance of three decimals.

Sensitivity of the F tests to rounding was checked by varying each printed mean and SD by half a unit in the last printed place. The Table 1 Fagerström F ranges from .336 to .406 (derived), which includes the printed .36; its p value ranges from .667 to .715, including the printed .70. The trial-filter F ranges from .777 to .803, including the printed .79, with p between .449 and .461, including the printed .454. No printed F moves outside its rounding range.

Two further values depend on assumptions the paper does not print. The Table 2 confidence half-widths (for example, .805 for the baseline text-only mean) equal t(243) times SD divided by the square root of 244 (derived: .808). With the group sizes of 77 and 85 the half-widths would be about 1.46 and 1.56, so the printed intervals appear to use the pooled sample size. The paper does not state this, so the intervals are listed and not sealed.

## Falsification Checks & Alternative Explanations

The credibility-row defect has three candidate explanations: a copied interval, a bootstrap interval that excludes its estimate, or a typographical error in the estimate. The interval is identical to the one printed for the row above, and its bolding matches that row, which points to copying. A bias-corrected bootstrap can exclude its estimate only under strong skew, and here the lower bound sits .003 above the estimate against a printed SE of .010 (derived: 0.3 SE). The estimate itself may be the typing error; either way the printed pair cannot both be correct.

The Satorra-Bentler statistic is a scaled difference test, so the unscaled chi-square could differ. The check used the printed statistic as printed. Using the rounding range of the statistic (3.695 to 3.705), the upper-tail p ranges from .0542 to .0546 (derived), which excludes the printed .056. The decision at .05 is the same under either value.

The relative chi-square and AIC captions could reflect a different model version. The main text's own values agree with each other: its AIC difference of 41.56 matches its printed AICs, and its relative chi-square of 1.07 matches its printed chi-square of 61.93 on 58 df. The captions are therefore the values that disagree with the rest of the paper.

The education chi-square was tested against the footnoted row merging and against the unmerged block. The merged table has the printed 8 df but gives 5.93; the six-row table gives 7.82 on 10 df. The education rows sum to 84 (graphic) and 80 (elaborated text) against group sizes of 85 and 82. Participants with no education value would be left out of the test, so they do not account for the gap between 5.93 and 6.31. A misprinted cell could. The conclusion of no education difference holds under both p values.

Not sealed, with reasons. The three participants missing from the education rows are unsealed, because skipped answers would explain them and the table prints no missing row.

The Table 3 superscripts mark text-only against graphic risk scrutiny as significantly different at p < .05. At the printed values the pooled t test gives p = .054 and the Welch test p = .055. Across the rounding range of the printed means and SDs, the pooled p runs from .047 to .061 (derived), so the printed values cannot settle the superscript claim. The post hoc procedure is not stated, so this is unsealed. The other eleven superscript pairs agree with the recomputed tests.

The follow-up contact rate of 60.8 percent implies a denominator of about 278 for the 169 contacted participants (derived: 169 / 0.608). No printed figure gives that denominator (293 randomized, 248 retained at week 6, 244 analysed), so the denominator is not determined by the paper and the percentage is unsealed. The retention figure of 84.6 percent does match 248 of 293 (derived: 84.64 percent).

## Limitations & Scope of Verdict

This audit is limited to the printed values in the cached full text and the cached registry record. The trial's raw data were not available, so no model was refitted, and the structural-equation results are checked only for internal consistency and the printed statistics. The supplementary files were examined only through their captions. The registry's enrollment of 245 is not reconciled with the paper's 293 randomized participants because the registry's counting rule is not stated. Claims about the direction of the affect effects are not tested beyond the printed path estimates. The verdict is FINDING_CONFIRMED on six sealed kernel failures. None of the six is a reported headline decision. The credibility-row defect affects the paper's statement that every indirect path is significant, and it is listed as unclear for the headline.
