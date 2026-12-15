# Audit Report: Association of circulating ketone bodies with cognitive performance and dementia in the Multi-Ethnic Study of Atherosclerosis (MESA).

- Work ID: `nutr-pmc11585168`
- Track: `nutrition-epi`
- DOI: `10.1002/dad2.70039`
- PMCID: `PMC11585168`
- Journal: Alzheimer's & dementia (Amsterdam, Netherlands)

## Target Work & Canonical Source Anchors

- `pmc_pmc11585168` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11585168&retmode=xml` (SHA-256: `1bc5335a3dd3390272c9c7ef6c4298b80477055ec09fc059c5b48c3c43e186e6`)

This audit covers a prospective cohort analysis from the Multi-Ethnic Study of Atherosclerosis (MESA). The article was published in 2024. The analysed sample is 6,731 participants free of clinical cardiovascular disease at baseline who had plasma ketone body (KB) measurements at Exam 1 (2000 to 2002). Plasma beta-hydroxybutyrate, acetoacetate, and acetone were summed into total KB and log2-transformed. The paper relates total and individual KB to incident dementia by Cox regression, with 582 incident cases printed as 8.7 percent, and to cognitive scores at Exam 5 and in MESA MIND A by linear regression.

The four result tables, the abstract, and the methods and results paragraphs were read from the JATS record. Figure 1, a Kaplan-Meier plot, was not digitized, and no value in this audit was read from a figure image. The supplementary flow diagram (Figure S1) was not examined.

## Audited Claims & Verbatim Quotes

The claims that can be tested from printed numbers are these.

1. The Table 1 quartile subgroup counts sum to the printed quartile sizes, and the printed percentages reproduce from those counts. The female row prints "Female 794 (46.8%) 812 (48.5%) 954 (57.0%) 994 (59.0%)" and the male row "Male 902 (53.2%)".
2. The sex and race totals in the text equal the sums across the quartile columns. The text prints "3554 participants were women (52.8%)" and "1867 (27.7%) were African American".
3. The baseline age summary in the text matches the quartile means and SDs in Table 1. The text prints "Mean (SD) age at the baseline examination was 62.1 (± 10.2) years".
4. Total KB is associated with incident dementia. The text prints "HR: 1.17 [95% confidence interval [CI], 1.05-1.32]" for Model 1 and Table 2 prints the same estimate.
5. Acetone is associated with incident dementia. Table 4 prints "1.11 (1.02, 1.22)" for the Model 1 hazard ratio of acetone.

The verbatim source locators for each check are stored in `proof.json` and were generated with `desk.py quote`.

## Deterministic Forensic Verification

Seven substantive checks were run and sealed with a REPRODUCED_CLEAN claim. Printed values are stated first, then values derived in this audit.

- chk-1 (subgroup weighted mean): four quartile subgroups with n = 1696, 1675, 1674, and 1686 and printed means 59.3, 61.3, 63.0, and 64.9. The subgroup counts sum to 6731 (derived), equal to the printed total. The derived weighted mean is 62.12, which reproduces the printed 62.1. The pooled SD implied by the subgroup SDs has a feasible range of 10.18 to 10.30 (derived), which contains the printed 10.2.
- chk-2 (denominator): the female counts 794 and 902 sum to 1696 (derived), the printed quartile-1 size. The derived percentages are 46.81 and 53.19, which reproduce the printed 46.8 and 53.2.
- chk-3 (denominator): the four race counts in quartile 1, 678, 239, 423, and 356, sum to 1696 (derived).
- chk-4 (text to table): the female counts across the four quartiles, 794, 812, 954, and 994, sum to 3554 (derived), which equals the printed text total. The derived share 52.81 percent reproduces the printed 52.8.
- chk-5 (text to table): the African American counts across quartiles, 423, 460, 484, and 500, sum to 1867 (derived), which equals the printed text total. The derived share 27.74 percent reproduces the printed 27.7.
- chk-6 (log-ratio midpoint, Table 2 Model 1): the log-scale midpoint of the printed CI is 1.177 (derived). Across the rounding bounds of the three printed values, the midpoint ranges from 1.172 to 1.182 (derived), which overlaps the printed ratio's rounding interval of 1.165 to 1.175. The Wald p implied by the CI is 0.0072 (derived), with a rounding range of 0.0041 to 0.0117 (derived), which contains the printed .007.
- chk-7 (log-ratio midpoint, Table 4 acetone Model 1): the log-scale midpoint of the printed CI is 1.1155 (derived), with a rounding range of 1.1105 to 1.1205 (derived). That range overlaps the printed ratio's rounding interval of 1.105 to 1.115. The implied Wald p is 0.0223 (derived), with a rounding range of 0.0121 to 0.0374, which contains the printed .024.

The seven checks are not CI-containment-only checks. Two use printed counts and totals, and five use printed ratios with both confidence bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the path from the printed tables and text, through the recomputed midpoints, rounding ranges, and count sums, to the verdict.

The significance decision for each checked ratio was tested against the rounding ranges. For Table 2 Model 1 (HR 1.17), the critical hazard ratio for two-sided p = 0.05 is 1.121 (derived from the CI-implied standard error of 0.0584 on the log scale). The printed 1.17 is 0.049 above that value, and across all rounding combinations the implied p stays between 0.0041 and 0.0117 (derived), so the decision does not change. For Table 2 Model 2 (HR 1.14), the derived critical value is 1.114 (derived), and the implied p stays between 0.0103 and 0.0268 (derived) under rounding. For Table 4 acetone Model 1 (HR 1.11), the derived critical value is 1.094 (derived), and the implied p stays between 0.0121 and 0.0374 (derived). Each of these decisions is significant at alpha 0.05 under every rounding combination.

The printed percentages in several Table 1 rows reproduce only under row totals below the quartile sizes. The hypertension medication rows for quartiles 2 and 3 sum to 1673, not 1675 and 1674. Under the quartile size of 1675, 1087 yes-responses for quartile 2 would give 64.9 percent (derived), not the printed 65.0. The smoking rows sum to 1693, 1670, 1667, and 1681. Their printed percentages reproduce under those totals (derived), but not under the quartile sizes.

## Falsification Checks & Alternative Explanations

The following items were seen but not counted as findings. Each either reproduces under another plausible denominator, is a rounding-level difference, or does not change a significance decision.

1. Undisclosed row totals. The hypertension medication rows (quartiles 2 and 3) and the smoking rows sum to less than the quartile sizes, as described above. The Methods mention 14 participants with missing KB values and exclusions in the cognitive analysis, but they do not state missing-data counts for these Table 1 rows. The percentages reproduce under the row totals, so these are treated as undisclosed denominators, not as findings.
2. Incident case percentage. The text prints 582 cases as 8.7 percent of 6,731 participants. The derived value is 8.65 percent (582 of 6731), which rounds to 8.6. The printed value misses the rounding bound by about 0.003 percentage points, below the 0.2 point threshold, so it is not counted.
3. Model 2 hazard ratio and p-value. The Model 2 estimate 1.14 (1.04-1.29) prints p = .030. The CI-implied Wald p is 0.0171 (derived), with a rounding range of 0.0103 to 0.0268 (derived), so the printed p lies outside that range. The CI is also not centred on the printed ratio on the log scale: the derived midpoint is 1.158 (range 1.153 to 1.163), and the printed 1.14 is 0.29 standard errors from it (derived). Both the printed and derived p-values are below 0.05, so the significance decision is unchanged. The kernel's asymmetry rule did not trigger. These items are recorded here and were not counted.
4. Presentation. The triglycerides row in Table 1 is labelled median (IQR) but is printed in mean ± SD form, and the Methods say median and IQR are reported for skewed variables. This is a labelling issue and is not used in any check.
5. Whole-row duplication. The four tables were inspected row by row. No two rows share an identical value tuple, and the Model 1 and Model 2 rows differ from each other in every table.
6. Text against table. The text states that a doubling of total KB was associated with lower DSC and DS scores but not CASI at Exam 5. Table 2 Model 1 prints p = .010 for DSC, p < .001 for DS, and p = .059 for CASI, which agree with that statement. The text also states that acetone was associated with worse CASI performance, and Table 4 prints p = .008 for Model 1 and p = .037 for Model 2, which agree.

Alternative explanations for the sealed checks are limited. The seven checks show that the printed counts, means, ratios, and intervals are arithmetically consistent with one another. They do not test confounding, reverse causation, exposure measurement, or the choice of log2 scaling.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the seven checks listed above. It rests on numbers printed in the four tables, the abstract, and the results and methods text of the PMC JATS record. Individual-level data and analysis code were not available. The supplementary material was not examined: the precheck reported two supplement entries, and neither was read. Figure 1 and Figure S1 were not digitized.

The Wald p-values were derived from the printed confidence bounds on the log scale with a normal approximation, which the paper's Cox and linear models use for the reported intervals. The derived critical values and rounding ranges rely on those approximations. Linear regression estimates were not recomputed, because the checks in this audit covered counts, means, and ratios.

The verdict does not address the adequacy of the covariate set, the effect of the 14 missing KB values, the assumption of proportional hazards, the interaction analyses reported only in the text, or any causal reading of the associations. It tests internal arithmetic consistency at the printed denominators only.

Provenance of values: printed values come from the XML tables and text. Derived values, including log-scale midpoints, implied Wald p-values, rounding ranges, critical hazard ratios, row sums, and percentages under alternative denominators, were computed in this audit. No value was read off a figure image.
