# Audit Report: Structure and trends of externalizing and internalizing psychiatric symptoms and gender differences among adolescents in the US from 1991 to 2018

- Work ID: `psyc-pmc8589095`
- Track: `psych-behavior`
- DOI: `10.1007/s00127-021-02189-4`
- PMCID: `PMC8589095`
- Journal: Social Psychiatry and Psychiatric Epidemiology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC8589095 (`https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=8589095&retmode=xml`, SHA-256 `637291266b2a0d0861ffd899ce121fc17fd7449aae5978f8a02e589933476e12`). The article analyses US Monitoring the Future cross-sectional surveys from 1991 to 2018, restricted to school-attending adolescents, and reports an exploratory two-factor solution for eight internalizing and seven externalizing symptom items. The sample counts that drive the sealed checks are printed in the Methods section (Sec2 of the JATS XML). A precheck notice records a Crossref correction dated 2023-04-04 (DOI `10.1007/s00127-023-02467-3`, PMC11836999). That correction states that supplementary table 3 was updated, and the corrected supplement was not audited here. Two supplementary files were identified and not fetched.

## Audited Claims & Verbatim Quotes

The sealed claims are the printed sample-flow counts and the percentages printed beside them.

- Sub-form sample and complete-data count: "The study sample was restricted to adolescents who received sub-forms" followed by "N = 403,647" and "320,783 (79.5% of the total sample)" (Methods, Sec2).
- Imputed and excluded counts: "n = 13,427, 3.3% of the total sample" and "n = 69,437 deleted due to missing 2 + items, 17.2% of the total sample" (Methods, Sec2).
- Imputed analytic sample: "bringing the overall analytic sample size to 334,210" (Methods, Sec2).
- Covariate exclusion and final sample: "missing covariate data ( n = 29,668; 7.3% of the total sample). Our final analytic sample was 304,542 adolescents, which was 94.9% of the sample who received sub-forms" (Methods, Sec2).
- Model statements: the AIC of 292,061 for the two-factor solution appears in the Results text and in Table 1, and the BIC of 292,369 appears in Table 1; the factor correlation is printed as r = 0.24 in the abstract and r = 0.242 in the Table 1 footer.

Table 1 prints pattern loadings for 15 items, a uniqueness value for each item, the factor correlation, and the AIC and BIC values. The text reports Cronbach alpha values of 0.87 for the eight internalizing items and 0.81 for the seven externalizing items.

## Deterministic Forensic Verification

Three kernel rows were run and two were sealed. Each sealed row uses integer counts printed in the text and a verbatim methods quotation. Both sealed rows are substantive: a three-way partition with printed percentages and a two-stage flow.

- chk-1 (`contingency`, one row, three cells): the counts 320,783, 13,427, and 69,437 sum to the printed total of 403,647. The printed percentages reproduce at one decimal: 320,783 / 403,647 = 79.47 percent, printed 79.5; 13,427 / 403,647 = 3.33 percent, printed 3.3; 69,437 / 403,647 = 17.20 percent, printed 17.2. Result: consistent.
- chk-2 (`claim_consistency`, flow): the imputed analytic sample of 334,210 splits into 304,542 retained and 29,668 excluded for missing covariate data, and 304,542 + 29,668 = 334,210. Result: consistent.
- Unsealed row (`contingency`, one cell, 94.9 percent): 304,542 / 320,783 = 94.94 percent, which prints as 94.9, but the text describes the 94.9 percent as a share of the sub-form sample of 403,647, and 304,542 / 403,647 is 75.45 percent. The row passes only when the denominator is changed from the one the text names, so it does not verify the sentence as printed and was removed from the sealed checks. The mismatch disappears under the complete-data denominator, so it is also not sealed as a defect; it is described below as a denominator wording mismatch.

Sibling reconciliations in the same Methods passage were also run. The 82,864 observations with any missing item equal 13,427 plus 69,437 (both one-item and two-or-more-item groups). The 403,647 total equals 320,783 plus 82,864. The 334,210 imputed analytic sample plus 69,437 excluded equals 403,647. All of these reconcile exactly. They re-express the counts already in chk-1 and chk-2, so they are not counted as additional checks.

The Table 1 loadings and uniqueness values were tested against the oblique identity, in which uniqueness equals 1 minus the sum of squared pattern loadings plus twice the factor correlation times the product of the two loadings. With the printed factor correlation of 0.242, the implied uniqueness is within 0.003 of the printed value for all 15 items. Under an orthogonal identity the match is worse (for example, 0.681 against 0.673 for "Frequently steal < $50"), which is consistent with the promax rotation the paper names. No sealed kernel mode tests this identity, so it is not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the sample funnel from the sub-form sample of 403,647 to the final sample of 304,542, with the printed counts and the three percentages that chk-1 reproduces. Every value in the diagram is printed in the article. The sums, shares, and the 334,210 and 82,864 subtotals are derived by the audit. No value was read off a figure image.

Three denominator readings were tested for the 94.9 percent statement. Against the 403,647 sub-form sample that the text defines, 304,542 is 75.45 percent. Against the 334,210 imputed analytic sample, it is 91.12 percent. Against the 320,783 complete-data sample, it is 94.94 percent, which prints as 94.9. Only the last reading reproduces the printed figure. The text describes the denominator as the sample that received sub-forms, which is the 403,647 group, so the figure does not match the text's own definition. Because the reproduction requires a denominator other than the one the text names, the 94.9 percent statement is treated as a wording mismatch in the article and is neither a sealed pass nor a sealed defect.

The 7.3 percent figure for covariate exclusion sits at a rounding edge. 29,668 / 403,647 = 7.34999 percent, which is just under the 7.35 boundary and therefore rounds to 7.3 at one decimal. The same count over the 334,210 denominator gives 8.88 percent, which does not match. The reproduction therefore depends on the 403,647 denominator, which is the one the text uses.

The BIC minus AIC difference printed for the two-factor solution is 308 (292,369 minus 292,061). For maximum-likelihood models the difference equals k times (ln N minus 2). With N = 304,542 this implies k of about 29.0. The usual unconstrained free-parameter count for a two-factor model with 15 items is 44, which would give a difference near 467.6. The software and parameter count are not stated in the paper, so the implied value cannot be assigned to a specific model. This is recorded as an unresolved methods question and not counted.

## Falsification Checks & Alternative Explanations

The conservation logic was checked on every sibling partition in the sample description. The complete-data, one-item-imputed, and two-or-more-item groups sum to 403,647. The one-item and two-or-more-item groups sum to 82,864. The imputed analytic sample of 334,210 less the covariate exclusion of 29,668 gives the final 304,542. Each reconciliation is exact.

Alternative explanations for the 94.9 percent figure were considered. If the denominator is the complete-data sample, the figure reproduces. The sentence itself, however, names the sample who received sub-forms, which is 403,647. The mismatch is therefore reported as a discrepancy in the denominator wording. It is not treated as a computational error in the counts, since every count in the flow reconciles.

A correction to the article was published in 2023 and states that supplementary table 3 was updated. The corrected supplement was not available for this audit, so any statement that depends on supplementary table 3 is outside the verdict. The precheck notice was recorded in the prior_scrutiny field.

Cronbach alpha values of 0.87 and 0.81 were checked for plausibility only. The alpha bounds mode needs the mean inter-item correlation, which is not printed, so the alpha values were not run through a kernel check.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN for the two sample-count checks above. It does not cover the factor loadings, the uniqueness values beyond the derived identity comparison, the factor correlation, the AIC and BIC values, the Cronbach alpha values, the time-varying regression models, or the gender-difference claims, because none of these can be recomputed from printed summaries without a kernel mode. The paper's regression tables and figures were not read, and no figure image was used. The supplementary files, including the corrected supplementary table 3 and the one-factor and three-factor statistics, were identified and not fetched. The raw Monitoring the Future microdata were not available to this audit, so the verdict is limited to internal consistency of the printed counts and percentages.
