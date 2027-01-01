# Audit Report: Parental perspectives on children's social learning in four cultures.

- Work ID: `appl-pmc13294349`
- Track: `applied-econ`
- DOI: `10.3389/fpsyg.2026.1845262`
- PMCID: `PMC13294349`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

- `pmc_pmc13294349` (`jats_xml`): cached full text of PMC13294349; the JATS XML was the only source used for quotations and table values. Its SHA-256 is recorded in `source_snapshot.json` for this bundle.

The study reports free-list and open-ended answers from 303 parents or guardians in four communities: BaYaka and Bandongo in the Republic of the Congo, Scots in Tayside (United Kingdom) and Chinese Americans in the Greater Seattle Area (United States). Table 1 gives the community sizes (88, 67, 95 and 53), the percentage of women in each community, and the mean and maximum number of responses to the peer-focused and adult-focused free-list questions. The analyses use a Bayesian multilevel logistic regression, a cultural-consensus salience index computed with the AnthroTool package, and TF-IDF text analysis. The results of the regression and salience analyses are presented in figures and a supplementary file. Neither the figures nor the supplementary file was retrieved for this bundle, so the results that appear only there were not checked.

The precheck found no retraction, correction or public-scrutiny notice for this work, and no p values or test statistics are printed in the text or tables.

## Audited Claims & Verbatim Quotes

Table 1, as printed in the JATS XML: "Bandongo 88 (48.9) 5.77 13 5.45 12 BaYaka 67 (62.7) 5 8 4.69 9 Scots 95 (60) 4.53 13 6.24 22 Chinese Americans 53 (84.9) 3.02 7 3.08 7."

Abstract: "303 parents/guardians answered free-list and open-ended questions." Participants text: "303 parents/guardians (62% women, 38% men)."

Interrater reliability, Methods: "n = 290, 85% agreement; Gwet's AC1 = 0.89, 95% CI [0.85, 0.92]" for the free-list codes, and "n = 180, 87% agreement; Gwet's AC1 = 0.82, 95% CI [0.75, 0.89]" for the open-ended categories.

Results: "Smith's salience values for peer- and adult-focused free lists, N = 298." Regression: "N = 294."

## Deterministic Forensic Verification

Seven passing GRIM checks are sealed. Each tests whether the printed two-decimal mean of the free-list response counts can be produced by a whole-number total of responses divided by the community size printed in Table 1. The community sizes are taken as the n for each mean, because the paper does not state the n behind the means.

- Bandongo, peer-focused mean 5.77 (n = 88): a total of 508 gives 5.7727, which rounds to 5.77. Passes.
- Bandongo, adult-focused mean 5.45 (n = 88): a total of 480 gives 5.4545. Passes.
- BaYaka, adult-focused mean 4.69 (n = 67): a total of 314 gives 4.6866. Passes.
- Scots, peer-focused mean 4.53 (n = 95): a total of 430 gives 4.5263. Passes.
- Scots, adult-focused mean 6.24 (n = 95): a total of 593 gives 6.2421. Passes.
- Chinese Americans, peer-focused mean 3.02 (n = 53): a total of 160 gives 3.0189. Passes.
- Chinese Americans, adult-focused mean 3.08 (n = 53): a total of 163 gives 3.0755, which rounds to 3.08. Passes.

The BaYaka peer-focused mean is printed as 5 with no decimals. At that precision the test cannot discriminate, so it was not sealed. A total of 332 gives 4.955, which rounds to 5 at zero decimals.

Rows run and counted by script after the final edit: 8 means in Table 1 were run. Seven passed and were sealed, and one (BaYaka, peer-focused, zero decimals) was run and passed without being sealed. Four percentages of women were run by hand, and all four reproduce with whole counts (43 of 88, 42 of 67, 57 of 95 and 45 of 53). They were not sealed: the conversion to a proportion needs the constant 100, which the paper does not print in any passage. The two interrater agreement percentages were run by hand and reproduce (246 or 247 of 290 gives 84.8% or 85.2%, which rounds to 85; 156 or 157 of 180 gives 86.7% or 87.2%, which rounds to 87). The community sizes sum to 303 (88 + 67 + 95 + 53), matching the abstract. The four women percentages give 187 women (61.7%, printed as 62%) and 116 men (38.3%, printed as 38%), matching the participants sentence.

The regression and salience results were not checked. The text prints no salience value and no regression estimate, and the figures and supplementary tables that contain them were not retrieved.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The GRIM tests have low power at these sample sizes, and the sensitivity of each pass should be read from the fraction of two-decimal means that a whole total can produce. Within half a unit either side of each printed mean, the share of two-decimal values that a whole total can produce is 88% for n = 88, 95% for n = 95, 67% for n = 67, and 53% to 54% for n = 53. A pass at n = 53 therefore leaves roughly half of all nearby values possible, so these checks confirm arithmetic consistency with the printed sizes rather than support for a particular figure.

If the means were computed on a different base, the results could change. The text reports 298 participants for the free-list salience analysis and 294 for the regression, and it does not say which base the Table 1 means use. The seven passes show that each printed mean is consistent with the community size in Table 1. They do not show which participants contributed to it.

## Falsification Checks & Alternative Explanations

Each sealed mean was tested at the community size printed in Table 1. The paper prints no alternative base for these means, so no alternative denominator was run. Each printed mean is reproduced by a whole total at that base.

The community sizes (88, 67, 95 and 53) sum to the 303 participants named in the abstract. The paper prints no total in Table 1, so the reconciliation is a count-only sum and was not sealed as a substantive check.

The analysis sizes differ across sections: 303 in Table 1 and the abstract, 298 for the free-list salience values and 294 for the regression. The text gives no reason for the gaps. Possible explanations include missing responses or excluded participants, but neither is stated, so the gap cannot be tested from the paper. It is listed as inconclusive.

The interrater agreement values have stated denominators (290 and 180). The agreement percentages fit those denominators. The AC1 coefficients and their intervals depend on the code distribution, which is not printed, so they were not tested.

## Limitations & Scope of Verdict

The verdict covers only the arithmetic of the printed values in Table 1 and the interrater percentages. It does not assess the coding frame, the translation procedure, the sampling, or the conclusions about cultural regularities.

The figures (including Figures 2 to 4) and the supplementary file (Tables S1 to S3 and the category definitions) were not retrieved. The salience values, the regression estimates and the TF-IDF terms were therefore not checked. The verdict rests on seven GRIM checks and on hand checks of the percentages, whose power is limited as described above.

The paper prints no table of regression coefficients or credible intervals in the text, so the Bayesian model cannot be recomputed from this bundle. The sample-size differences between analyses (303, 298 and 294) are not explained in the text and are not resolved here.
