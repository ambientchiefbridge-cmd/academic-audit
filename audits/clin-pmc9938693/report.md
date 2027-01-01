# Audit Report: An open label, non-randomized study assessing a prebiotic fiber intervention in a small cohort of Parkinson's disease participants.

- Work ID: `clin-pmc9938693`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-023-36497-x`
- PMCID: `PMC9938693`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is a 2023 open-label, non-randomized study of a 10-day prebiotic fiber bar in 20 people with Parkinson's disease: 10 newly diagnosed and not taking medication, and 10 treated (Table 4). The primary outcome is tolerability and the secondary outcome is safety, with exploratory biological outcomes for short-chain fatty acids, intestinal barrier markers, inflammation, neurofilament light chain and stool microbiome. The canonical source is the full-text JATS XML retrieved from the PubMed Central open-access S3 copy (PMC9938693, version 2), with its SHA-256 recorded in `source_snapshot.json`.

The XML prints four tables. Table 1 holds the tolerability survey (n = 20), the gastrointestinal symptom scores and their subgroup rows. Table 2 holds biological outcomes for the 20 participants (n = 18 or 19 where noted). Table 3 holds Spearman correlations with P and q values. Table 4 holds demographics for the two groups of 10. The source lists four figures and four supplements. The registered record for this study (NCT04512599, cached with the audit) shows an actual enrollment of 20 and a primary outcome of tolerability after 10 days. Precheck found no retraction, expression of concern, or prior public scrutiny.

The sample size of 20 is stated in the abstract and in the table headers, and the group sizes of 10 and 10 are stated in Table 4 and in the Table 1 subgroup rows. These printed counts are the denominators used in the checks below.

## Audited Claims & Verbatim Quotes

- Tolerability: the results text states that 55% of participants were highly likely to keep taking the bar, 10% likely, 35% somewhat likely, and 0% unlikely (Table 1). The Table 1 rows print the same percentages.
- Ease of eating: the Table 1 rows "Ease of eating 1 bar" (14 of 20 easy, 70%) and "Ease of eating 2 bars" (6 of 20 easy, 30%).
- Demographics: Table 4 prints "Sex, n (%) Men 5 (50%) 6 (60%) 1.00 Women 5 (50%) 4 (40%)".
- Gastrointestinal symptoms: Table 1 prints "All PD ( n = 20) Total score, mean (SD) 35.85 (25.91) 27.65 (23.16) 0.09", with the two groups of 10 beneath it. The results text states that the treated group improved in total GI score (paired t test, P = 0.01).
- Biological outcomes: the text reports a Wilcoxon signed-rank P = 0.006 for plasma total short-chain fatty acids, and Table 2 prints the corresponding means and SDs.
- Correlations: the text describes zonulin with Escherichia coli (Spearman q = 0.014) and with Parabacteroides merdae (q = 0.047), and Table 3 prints R, P and q values for these pairs.

## Deterministic Forensic Verification

The bundle holds 6 checks, all of which reproduce: four contingency checks and two subgroup weighted-mean checks. Counted from the bundle after the final build:

- Tolerability and ease-of-eating rows (Table 1): 15 rows in three blocks, each summing to the printed n of 20. All reproduce at zero decimals.
- Sex by group (Table 4): 4 percentage rows in one 2 x 2 table, each with a denominator of 10. All reproduce. The printed p of 1.00 matches Fisher's exact test on the 2 x 2 table (derived, two-sided p = 1.00).
- Total GI score means (Table 1): 4 subgroup rows in two checks (baseline and after the intervention). Both n-weighted means reproduce exactly (35.85 and 27.65, derived). The pooled SDs from the printed subgroup values are 25.905 (printed 25.91) and 23.156 (printed 23.16), derived; both are inside the half-unit rounding.

Sibling rows were also considered, as the rule for subgroup checks requires. The only other rows of Table 1 that could be conserved are the constipation and bowel-movement rows, which are medians with IQRs and have no printed total, so no conservation check applies to them.

The p values in Table 4 that are consistent with a two-sample Student t test with 18 degrees of freedom (derived) are not sealed, because the test used for Table 4 is not named in the paper. For the record, the derived p values are 0.446 for age (printed 0.45), 0.631 for age at onset (0.63), 0.0103 for disease duration (0.01), 0.192 for the Bristol Stool Score (0.19) and 0.242 for UPDRS motor (0.24).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The checked tables are internally consistent. Each count block sums to the printed denominator, each printed percentage equals its count divided by that denominator at the printed decimals, and the total GI means equal the n-weighted average of the two group means. The diagram shows the flow of the checks: the Table 1 and Table 4 counts feed the percentage checks, and the Table 1 group rows feed the total-mean checks.

Sensitivity to rounding: every percentage was recomputed at the printed decimals, and none needed more than half a unit of slack. The pooled SDs are 25.905 and 23.156 before rounding, so the printed 25.91 and 23.16 sit within half a unit of the derived values. Sensitivity to the denominator: every percentage in the Table 1 blocks reproduces with the printed n of 20, and the Table 4 percentages reproduce with the printed group n of 10. No other denominator was needed to reproduce a printed value.

Sensitivity to the test used in Table 2 and the text: these p values cannot be recomputed from the printed summaries, so no counterfactual value is given for them. The paper does not print the SD of the within-person differences that a paired t test needs.

## Falsification Checks & Alternative Explanations

Alternative 1, a different denominator for the Table 1 blocks. Each block reproduces at n = 20. If the survey had a different base for some participants, the printed percentages would not match the counts at n = 20, and they do. No alternative denominator was needed.

Alternative 2, the Table 4 sex p value from a different test. The paper does not name its test. The printed p of 1.00 is reproduced by Fisher's exact test (derived, two-sided 1.00) and by a chi-square test with Yates correction (derived, 1.00). An uncorrected chi-square test on the same table gives p = 0.65 (derived), which does not match the printed value. The check therefore records Fisher's exact test as the test used.

Alternative 3, subgroup means computed on different groups. The total-score mean equals the n-weighted average of the two printed groups of 10 at both time points, and the pooled SDs reproduce at two decimals. This shows the printed total is arithmetically consistent with the printed groups; the check does not test which participants were assigned to each group.

Alternative 4, the Table 3 P values. The footnote states that P values were corrected by the Benjamini-Hochberg method. For the pairs in Table 3, the raw two-sided p values implied by the printed R values, using the t approximation for a correlation, lie between about 0.00003 and 0.0048 (derived at n = 19 or 20). The printed P values are larger than these, which fits an adjusted column, and an adjusted p cannot fall below the raw p. The printed R values and the printed P values therefore agree in direction. Because the footnote makes the P column an adjusted value, nhst is not applied to it, and the row is listed here without a finding.

Alternative 5, the text p values from other tests. Several text p values are Wilcoxon, Mann-Whitney or Type III F results with no printed statistic. They cannot be tested against the tables, and no finding is drawn from them.

## Limitations & Scope of Verdict

This verdict covers the printed values in the source XML and the cached trial record only. Figures were not examined beyond their captions, and the supplementary tables (including the Supplementary Table S1 to S7 p values the text cites) were not retrieved, so the supplementary statistics are not covered. The Table 2 and text p values were not recomputed because the paper does not print the statistics they depend on. The verdict is that the checked counts, percentages and subgroup means reproduce from their printed values. It does not test whether the study design supports the conclusions drawn from the biological measures, and it makes no statement about the data beyond the printed numbers.
