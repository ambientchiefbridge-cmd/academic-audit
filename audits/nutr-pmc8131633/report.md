# Audit Report: Circulating amino acids and amino acid-related metabolites and risk of breast cancer among predominantly premenopausal women.

- Work ID: `nutr-pmc8131633`
- Track: `nutrition-epi`
- DOI: `10.1038/s41523-021-00262-4`
- PMCID: `PMC8131633`
- Journal: NPJ breast cancer

## Target Work & Canonical Source Anchors

The target is a nested case-control study within the Nurses' Health Study II. It compares 1,057 breast cancer cases with 1,057 matched controls, predominantly premenopausal at blood collection, and relates more than 200 pre-diagnostic plasma amino acid and amino acid-related metabolites to breast cancer risk using conditional logistic regression, lasso, elastic net and random forest models. The canonical source is the PMC JATS XML for PMC8131633 (SHA-256 800929db996fc16a0b5a1eb4f217b18703d8636381648b3fa49791e809a3bf89). The main text, Tables 1 to 3, the abstract and the Methods were audited from that file. Supplementary Tables 1 to 4 and the figshare metadata record were not downloaded, so every statement that depends on them is untested. Figures 1 and 2 were not used as numerical sources.

## Audited Claims & Verbatim Quotes

Claim A (Results, study population): "Women were an average 53 years old and predominantly premenopausal (80%) at the time of blood collection." Table 1 prints age at blood collection as 44.7 (SD 4.5) for cases and 44.8 (SD 4.4) for controls.

Claim B (Methods, restricted analysis): "We performed analyses restricting to premenopausal women at blood collection (838 cases and 838 controls)." Table 1 prints premenopausal status at blood collection as 80.2% of cases, with n = 1,057 cases in the column header.

Further claims checked and found consistent: the mean interval between blood collection and diagnosis, 8.0 years (SD 4.4) in Table 1 and in the text; the 42% and 46% premenopausal and postmenopausal status at diagnosis, against printed 42.0% and 46.4% for cases; the 1,015 medical-record and 42 verbal confirmations, which sum to 1,057; the BMI strata, 635 and 422 cases (sum 1,057) and 578 and 479 controls (sum 1,057); the eleven metabolites in Table 2, which matches the count in the Results and Discussion; and the metabolite screening counts (259 measured, 33 excluded, 226 analysed, 19 with 10% or more missing values, 207 retained), which add up.

## Deterministic Forensic Verification

Kernel rows sealed: 1. It is a discrepancy, so the overall verdict is FINDING_CONFIRMED.

chk-1, claim_consistency (matched): text value 53 against Table 1 cases value 44.7, both as age at blood collection in years. The computed difference is 8.3 years. The tolerance for a matched comparison is the two half-units added together, 0.5 plus 0.05, so the check fails. Sealed as CLAIM_CONSISTENCY_MISMATCH.

Premenopausal count, not sealed: 838 divided by 1,057 is 79.28%, against a printed 80.2% that implies 848 cases. The printed 79.7% of controls implies 842. The paper prints 838 as the size of a restricted analysis and does not say that it is the count behind the 80.2%. The study is pair-matched, and a restriction to pairs in which both women were premenopausal would give equal numbers of cases and controls, no larger than 842, which is what 838 and 838 look like. The two figures can therefore both be correct.

Hand checks that were run and are not sealed, with the reason for each:

1. Odds ratios with printed confidence intervals against Table 3 p-values. Ten rows have a printed OR and CI in the text or abstract, five simple and five adjusted. For each row, the log-scale Wald p implied by the CI was bounded over the rounding of the OR and both CI limits. Every printed p lies inside its bound. Example: adjusted piperine, OR 0.84 (0.77 to 0.92), printed p 2.79E-04, bound 2.1E-05 to 5.1E-04. No kernel mode tests a p against a CI without a printed standard error or z, so these rows are untested rather than sealed.
2. Table 1 parity block, controls. The five categories sum to 97.5%; cases sum to 100.1%. The block has no unknown row, prints no total, and the paper does not say the data are complete. A shortfall in a block that participants can leave unanswered is listed here and not sealed.
3. Matched-factor percentages. The Methods state exact matching on menopausal status at blood collection, race and fasting status. Under that design the case and control counts should be equal. The printed percentages imply 848 against 842 premenopausal, 134 against 138 postmenopausal, 75 against 77 unknown, 1,027 against 1,040 Caucasian, and 726 against 790 fasting for more than 8 hours. No kernel mode tests matched-category counts from printed percentages, so these are inconclusive.
4. Stratum controls. The ER-positive and ER-negative strata each print 1,057 controls. The Methods assign each control the ER status of its matched case, which implies 585 and 126 controls. This conflicts with the printed values, and no kernel mode covers it.
5. Medical-record confirmation. The Methods print 1,015 of 1,057 cases confirmed by medical record, which is 96.0%. The text describes a 99% rate for the cohort. The denominator for 99% is not stated.
6. Count of significant metabolites. The Results say eleven metabolites were significant in the simple model, and later that creatine has q greater than 0.2 in the simple model. This is a text statement with no kernel quantity.
7. Permutation p-values. Lasso and elastic-net p-values are multiples of 1/250 and random forest p-values are multiples of 1/100, as the stated permutation counts require. Consistent.
8. Percentages at n = 1,057. Every one-decimal percentage fits some integer count at this n, so these cannot fail a GRIM-type check and are not substantive.

Totals: 1 kernel row sealed. Hand checks: 10 CI rows, 1 block sum, 5 matched-factor categories, and 3 text statements, all listed above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, a printed text value of 53 would need a Table 1 mean between 52.5 and 53.5. The printed cases value is 44.7, with rounding bounds of 44.65 to 44.75. No rounding explanation exists. The value of 53 is close to the cases mean age plus the mean interval to diagnosis, 44.7 plus 8.0, which gives 52.7. That is a possible source of the text value, and it is reported as an alternative reading, not as a rounding result.

For the unsealed premenopausal count, 80.2% of 1,057 cases requires 848. The restricted analysis has 10 fewer cases and 4 fewer controls than the Table 1 percentages imply. Pairs with different menopausal status, or incomplete pairs, would account for differences of this kind; the paper does not state the rule.

The sealed discrepancy does not involve an odds ratio. The restricted-analysis odds ratios were not recomputed, because the paper does not print the per-metabolite counts behind them.

## Falsification Checks & Alternative Explanations

For chk-1, the alternative reading is that the text intended age at diagnosis. The Methods and Table 1 provide no age at diagnosis, and the sentence explicitly names the time of blood collection, so the printed text and table disagree on the quantity they state. This alternative does not clear the check.

For the premenopausal count, the pair-restriction alternative described above fits both printed arms and cannot be excluded from the text, so the row is reported and not sealed.

Missing data: the Methods describe imputation for metabolites with less than 10% missing values. They do not describe missing menopausal status or covariates, so no missing-data footnote clears the sealed check. Table 1 has an unknown row for menopausal status, which is reported as a category and not as an exclusion.

## Limitations & Scope of Verdict

The verdict covers the arithmetic and internal consistency of the printed numbers in the abstract, main text, Methods, and Tables 1 to 3. It does not cover the supplementary tables, the figshare metadata, the analysis code (which the paper states is available on request and was not retrieved), or any figure values, because none were read off images. The verdict does not assess the causal interpretation, the biological discussion, or the choice of metabolites and models.
