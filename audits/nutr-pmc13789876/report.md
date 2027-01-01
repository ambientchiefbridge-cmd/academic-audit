# Audit Report: Multi-analyte liquid biopsy characterization of metastatic inflammatory breast cancer: comparison with non-inflammatory breast cancer.

- Work ID: `nutr-pmc13789876`
- Track: `nutrition-epi`
- DOI: `10.1038/s41523-026-01024-w`
- PMCID: `PMC13789876`
- Journal: NPJ breast cancer

## Target Work & Canonical Source Anchors

- `pmc_pmc13789876` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13789876&retmode=xml` (SHA-256: `785144fc8219a24918e121e132a2411ff445c69de8377a1ef32615318d0b008b`)

The paper is a retrospective cohort of 341 patients with metastatic breast cancer: 83 with inflammatory breast cancer (IBC) and 258 with non-IBC. The patients come from a prospective, non-interventional investigator-initiated protocol at one centre. Circulating tumor cells, clusters, dual-positive cells and tumor-derived extracellular vesicles were counted by CellSearch in all 341 patients. Guardant360 ctDNA results were available for 59 IBC and 110 non-IBC patients, 169 in total. A separate validation cohort of 39 patients with metastatic IBC is described for the prognostic model.

The cached source is the JATS full text. The main text contains one table (Table 1, clinicopathologic features). The remaining results are in figures or in Supplementary Tables 1 to 12 and Supplementary Figures 1 to 9. The supplementary material was not retrieved, so every count that appears only there was not tested. Figure images were not read, so no value in this report was read off a figure. Every number below is printed in the text or Table 1, or was computed from those printed numbers.

## Audited Claims & Verbatim Quotes

The quotes below are taken from the flattened JATS text. Spaces before closing parentheses come from the XML.

1. Table 1, total row: "Total ( N = 341) 83 (24.3%) 258 (75.6%)".
2. Table 1, subtype block: "Subtype HR-positive/HER2-negative 26 (31.3%) 151 (58.5%) < 0.001".
3. Results, genomic alterations: "The frequency of TP53 sequence variants (SVs, including SNVs and indels) was 63% ( n = 37) in IBC and 46% ( n = 50) in non-IBC ( p = 0.04)".
4. Results and Figure 2 caption: "ctDNA data were available for 59 IBC and 110 non-IBC patients".
5. Results, PIK3CA: "PIK3CA SVs was 17% ( n = 10) in IBC and 37% ( n = 41) in non-IBC".
6. Results, Coxnet model: "we considered the 58 IBC patients as a training cohort".
7. Results, ctDNA survival: "The HR for high vs. low-risk patients was 6.01 (95% CI 2.78-15.71, p < 0.001)". The source prints an en dash in this range; the en dash is restored in the bound quote.

The audited claims are the Table 1 percentages and p values, the percentages and counts in the genomic results text, the hazard and odds ratios with their 95% intervals in the ctDNA results, and the ctDNA denominators stated in the text and caption.

## Deterministic Forensic Verification

Thirty checks were run: 21 contingency checks and 9 log-ratio midpoint checks. Twenty-seven pass. Three discrepancies are sealed as FINDING_CONFIRMED, all in tier 3 (minor rounding).

The contingency checks cover 97 printed percentage cells (90 in the seventeen blocks of Table 1, 2 in the total row, 4 in the genomic text, and 1 in the cohort text). The Table 1 blocks are subtype, HER2 status, histotype, grading, de novo metastasis, number of metastatic sites, visceral, non-visceral, bone, node, skin/soft tissue, lung, liver, CNS, bone-only, skin/nodes-only and line of therapy. Thirteen printed p values were tested with the contingency kernel. All thirteen reproduce as uncorrected Pearson chi-square values at the printed precision. The nine ratio checks cover the hazard and odds ratios printed in the ctDNA survival text and the logistic model text; all nine pass.

Sealed discrepancy 1, check t1-total-row-pct. The total row prints 258 (75.6%) of N = 341. The exact value is 258/341 = 75.66%, which rounds to 75.7% at one decimal. The gap of 0.06 exceeds the half-unit of 0.05. No whole-number denominator between 200 and 400 gives 75.6% from 258 at one decimal, so the printed value cannot be reproduced by changing the denominator. The printed 24.3% and the counts 83 and 258 reproduce. The printed 75.6% is the value a truncation of 75.66% would give, and the two printed percentages sum to 99.9.

Sealed discrepancy 2, check f-tp53-sv-nonibc-pct. The text prints 46% (n = 50) for TP53 sequence variants in non-IBC patients. The ctDNA denominator for non-IBC is 110, so 50/110 = 45.45%, which rounds to 45% at zero decimals. The gap of 0.55 exceeds the half-unit of 0.5. The IBC figure, 37 of 59 = 62.7%, rounds to the printed 63% and is consistent.

Sealed discrepancy 3, check t-her2low-ibc-pct. The text gives HER2-low status in 21% of IBC patients. Table 1 prints 17 (20.5%) of 83. The exact value is 20.48%, which rounds to 20% at zero decimals. Rounding the printed 20.5% a second time gives the printed 21%. The other whole-number percentages in the same paragraph round correctly from their counts.

Passing checks. The printed p values of the thirteen sealed blocks and the nine ratio rows are listed in the check records. Every ratio row passes under the kernel's asymmetry rule. The sealed passing Table 1 checks are listed with their check IDs in the examination inventory.

Items not sealed, with the reason for each:

- P values for the HER2-status (0.007), histotype (0.004), visceral (0.174) and non-visceral (0.160) blocks. Each block has an Unknown row. With that row included, Pearson chi-square gives 0.0099, 0.0166, 0.286 and 0.269. With it left out, Pearson gives 0.0070, 0.0084, 0.174 and 0.160, and Fisher's exact test gives 0.0036 for histotype, where one expected count is 2.2. The table note names Pearson's or Fisher's test, so leaving out the Unknown row and using Fisher for the sparse block reproduces all four printed values. The paper does not state that Unknown rows were left out, so the four rows are listed here rather than sealed as passes, and they are not findings.
- HER2 and subtype cross-count. In IBC, HER2-negative plus HER2-low is 13 + 17 = 30, and HR-positive/HER2-negative plus TNBC is 26 + 32 = 58. The HER2 block has 29 unknown IBC patients and the subtype block has one. The paper does not state how subtype was assigned for these patients, so the two blocks cannot be reconciled from the printed numbers.
- Myc pathway and MYC gene hazard ratios. The text prints HR 5.55 (2.15-14.33) for MYC CNVs and HR 5.55 (2.25-14.33) for the Myc pathway. The two rows differ only in one digit of the lower limit. The log midpoint is 5.55 for the first and 5.68 for the second. They are labelled as different quantities and both pass the kernel's interval test, so nothing is sealed.
- Training cohort count. The Results state "the 58 IBC patients as a training cohort," while the ctDNA cohort is stated as 59 IBC patients (Results and Figure 5a). The text does not name the excluded patient. The matched-claim mode allows a gap of one at integer precision, so no kernel result was sealed. Both values are reported.
- TP53 and PIK3CA p values in the genomic text (p = 0.04 and p < 0.01). The 2x2 tables need the non-printed cells (22 and 60 for TP53; 49 and 69 for PIK3CA). With those cells derived from the printed totals, Fisher's exact p values are 0.037 and 0.008, which agree with the printed values. The cells cannot be bound to printed tokens, so no kernel check was sealed.
- IBC hazard ratio in the ctDNA cohort, 1.06 (95% CI 0.67-1.67), p = 0.82. No standard error is printed. Under the rounding bounds of the ratio and the interval limits, the implied Wald p lies between 0.785 and 0.820, so the printed 0.82 is at the edge of the range and is consistent.
- Log-ratio midpoints that fall below the kernel's asymmetry threshold. For the training-cohort HR 6.01 (2.78-15.71), the log-scale midpoint is 6.61 and the asymmetry z is 0.21. For the Myc pathway HR 5.55 (2.25-14.33), the midpoint is 5.68 and z is 0.05. For the PIK3CA OR 0.44 (0.19-0.96), the midpoint is 0.427 and z is 0.07. For the Myc OR 2.45 (0.89-6.89), the midpoint is 2.476 and z is 0.02. The kernel requires z of at least 0.35 before it reports a midpoint discrepancy, so these rows pass. The paper does not state the interval method, and an asymmetric interval (profile likelihood or exact) would account for these differences. They are listed for review and not sealed.
- Clopper-Pearson intervals for the percentages in the ctDNA text. Each interval was recomputed from its count and denominator. TP53 37/59 gives 49.1 to 75.0 (printed 49-75); PIK3CA 17 of 59 gives 17.8 to 42.1 (printed 18-42); MYC 10 of 59 gives 8.4 to 29.0 (printed 8-29); CCNE1 6 gives 3.8 to 20.8 (printed 4-21); ESR1 and FGFR1 5 give 2.8 to 18.7 (printed 3-19); ERBB2 and GATA3 4 give 1.9 to 16.5 (printed 2-17); CCND1 2 gives 0.4 to 11.7 (printed 0-12). All agree at the printed precision. No kernel mode tests single-rate intervals.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For the total row, the printed 75.6% cannot be produced by any integer count out of 341, because the values 257.6 to 257.9 contain no integer. The count 258 gives 75.66%, which rounds to 75.7%. Under the half-unit rule, the printed value would reproduce only if the paper's percentage were 75.7. The discrepancy is therefore a single printed digit in the percentage, and the counts are unaffected.

For the TP53 percentage, the printed 46% of 110 implies a count of 51 under half-up rounding, since 51/110 = 46.4% and 50/110 = 45.5%. The printed p value distinguishes the two counts. Fisher's exact test on 37/59 versus 50/110 gives p = 0.037, which rounds to the printed 0.04. The same test on 37/59 versus 51/110 gives p = 0.053. The printed count of 50 therefore agrees with the printed p value, and the printed percentage is the value that does not match. Denominators of 108 or 109 would also give 46%, but the Figure 2 caption states 110 non-IBC patients with ctDNA results, so these alternatives are excluded by the paper.

For the HER2-low percentage, 18 of 83 would be 21.7% and would print as 22%, so no whole count of 83 gives 21%.

No sealed discrepancy changes a count, a denominator or a p value that the kernel could test. The analysis would change only if the printed counts themselves were wrong, which the counts in Table 1 and the ctDNA caption do not indicate. Sensitivity to rounding is stated in the check records: the half-unit at one decimal is 0.05 and at zero decimals is 0.5.

## Falsification Checks & Alternative Explanations

Alternative explanation for the total row: the printed 75.6% matches truncation of 75.66% rather than half-up rounding. The kernel tests half-up and half-even rounding, and the paper states no rounding convention. Under truncation, the remaining printed value 24.3% is also consistent, since 24.34% truncates to 24.3%. The paper does not state which rounding convention it used, so the sealed check applies the convention the kernel uses, and the report states the truncation alternative.

Alternative explanation for the TP53 percentage: a different denominator, such as 108 or 109 non-IBC patients with ctDNA results. The Figure 2 caption states 110. No footnote or text states an exclusion. Alternative explanation: a different count, 51, which would give 46%. The printed p value favors 50 by Fisher's test (0.037 versus 0.053 for 51), so the count 51 does not explain the printed p. Neither alternative is a listed genuine non-finding, so the discrepancy stays sealed.

For the ratio rows below the kernel threshold, the alternative explanation is an asymmetric interval method that the paper does not name. The kernel's asymmetry rule depends on the interval method, and the paper does not state it. The rows are therefore reported as unsealed and not treated as findings.

For the unsealed Table 1 p values, the alternative explanation is that the paper excluded the Unknown category from the tests. This reproduces all four printed values, with Fisher's exact test for histotype. The paper does not state it, so it remains an inference.

## Limitations & Scope of Verdict

The verdict covers the main-text Table 1, the genomic and survival results stated in the text, and the ratio rows in the ctDNA text. The supplementary tables and figures were not retrieved, so the cell counts of Supplementary Table 2, 3, 7, 10 and 12 were not tested. The Kaplan-Meier curves, log-rank tests, eigenvector centralities, network co-occurrence statistics and the Elastic Net coefficients were not recomputed, because the underlying event data and model files are not publicly available (the paper states that data and code are available on reasonable request).

Three discrepancies are sealed. All are percentages in tier 3. None changes a count or a p value that could be tested. The sealed verdict addresses only whether the printed numbers reproduce from the printed counts; it does not judge whether any result is correct. The validation cohort of 39 patients was not recomputed from any source.

Rows run: 30 checks (21 contingency, 9 ratio). Rows passed: 27. Sealed discrepancies: 3. Unsealed items are listed above, with the reason for each.
