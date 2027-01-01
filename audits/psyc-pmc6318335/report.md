# Audit Report: Ulcerative colitis mucosal transcriptomes reveal mitochondriopathy and personalized mechanisms underlying disease severity and treatment response

- Work ID: `psyc-pmc6318335`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-018-07841-3`
- PMCID: `PMC6318335`
- Journal: Nature Communications

## Target Work & Canonical Source Anchors

- `pmc_pmc6318335` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6318335&retmode=xml` (SHA-256: `00d5a7cda1756060ac1f3095609b4f2480682fe7beb5499c488f151ceb9d0730`)

The paper reports the PROTECT inception cohort of 428 pediatric ulcerative colitis (UC) patients, a rectal RNA sequencing subgroup of 206 patients (discovery group 152 moderate-severe and 54 mild; validation group 50 moderate-severe), and 20 controls. Its printed statistics are Table 1 (group characteristics, with counts, percentages and some n/N denominators), Table 2 (three multivariable logistic models of week 4 remission with odds ratios, 95% confidence intervals, p values and model fit statistics) and a small set of counts and percentages in the Results text. Figures are images in the cached source and were not used as numeric inputs. The Supporting Information files (supplementary tables and datasets) were not retrieved.

Every number named below is either printed in the JATS XML or derived by the author of this report from printed numbers, and each derived value is labelled as derived.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 1 group characteristics, the Table 2 odds ratios with their confidence intervals and p values, and the Results text that repeats Table 1 values. Table 1 prints "Ctl ( n = 20)", "UC ( n = 428) Full PROTECT Cohort", "UC ( n = 206) RNAseq", "UC mild ( n = 54) RNAseq", "UC mod-sev Discovery ( n = 152) RNAseq" and "UC mod-sev Validation ( n = 50) RNAseq", and its footnote reads "Data are mean ± SD, n (%), n / N (%) unless noted otherwise. n / N values show missing data".

The first discrepancy is in the full-cohort initial-treatment block. The second is the number of patients with both mRNAseq and 16S rRNA data: one Results paragraph prints "152 of the 206 UC patients in our cohort also had fecal 16S rRNA microbial profiles", the Methods print "156 PROTECT stools at baseline were available that also had mRNAseq data", and the first Results section says one hundred and fifty-six patients. Table 1 prints "IV steroids — 148 (34%)" in the full cohort column, against a full-cohort n of 428. The block sums are "Mesalamine 136 (32%)" plus "Oral or IV steroids 292 (68%)" for 428, and "Oral steroids 144 (34%)" plus "IV steroids 148 (34%)" for 292. Table 2 prints "0.68 (0.54-0.85)", "2.27 (1.11-4.63)" and "0.47 (0.23-0.96)" for model 1, with matching values for models 2 and 3. The Results text prints "Of the patients with mild disease, 53 (98%) of 54 received initial therapy with mesalamine" and "105 of 206 (51%)" for week 4 remission in the discovery cohort.

Each quote used for a check was returned by the quote step of the desk tool, and every printed value used as a binding was found inside the quoted passage. Counts and percentages were bound to their printed cells. Denominators were bound either to the column header n or to the printed n/N inside the cell.

## Deterministic Forensic Verification

Rows run: 23. Rows that passed: 21, of which 20 are sealed. Rows that failed: 2, both sealed as FINDING_CONFIRMED.

Table 1 was run as 11 contingency rows (ten passing checks and one failing check). The passing checks cover the sex and White rows in all six printed groups; the PUCAI categories, split into the full and RNAseq columns, the moderate and severe categories in the two moderate-severe groups, and the mild group; the Mayo endoscopy grades in all five printed groups; the disease location rows in all five groups; the mesalamine and oral or IV steroid rows in the first three groups; the oral steroid and oral or IV steroid rows in all five groups; the IV steroid row in the RNAseq and moderate-severe groups; and the week 4 remission and fecal calprotectin rows in all five groups. Each printed percentage was run at zero decimals (or at the printed decimals of the n/N cells), and each block sum was run against the printed group n.

The Table 2 odds ratios were run as 10 log-scale midpoint rows (table_ratio_and_subgroup, mode log_ratio_ci_midpoint, decimals 2). Ten were sealed as passing. The eleventh, model 3 signature (0.40, limits 0.2 and 0.79), was also run by hand: the geometric midpoint of 0.2 and 0.79 is 0.397 (derived), which rounds to 0.40, so it passes, but it is not sealed because the check type allows ten passing sealed rows per table.

The first sealed discrepancy is the following. Table 1 prints IV steroids as 148 (34%) in the full cohort of 428. The derived value is 148/428 = 34.58%, which rounds to 35% at zero decimals. The printed value differs by 0.58 points, outside the half-unit tolerance of 0.5. A printed 34% would need a denominator between 429.0 and 441.8 (derived), which is larger than the printed n of 428, so no denominator at or below 428 reproduces it.

The second sealed discrepancy is a `claim_consistency` check in matched mode. The count of RNAseq patients with 16S data is 152 in the Results and 156 in the Methods, a gap of 4 on whole-number counts.

Rows run but not sealed, with reasons: the Table 2 sample size of 147 patients in the model title, against 152 moderate-severe discovery patients in Table 1. The paper prints no footnote, Methods sentence or note that explains a five-patient difference, and it does not state whether the regression used complete cases. The row is listed as inconclusive and is not sealed, because the gap cannot be assigned to a stated cause. The Table 1 remission count of 75 (49%) in the 152-patient group reproduces on denominators 152 to 154 only (derived), which suggests that the week 4 outcome was available for 152 patients, but this does not establish the model's sample.

Table 2 p values were recomputed by hand from the printed odds ratios and limits on the log scale. All eleven printed p values lie inside the range produced by rounding the odds ratio and both limits. For example, total Mayo score in model 1 gives a Wald p of 0.00086 (derived), with a rounding range of 0.00044 to 0.00156, against the printed 0.0007. The model 2 signature row gives 0.00352 (range 0.00241 to 0.00500) against the printed 0.003. The likelihood-ratio statistic of 9.519 and its p value of 0.002 agree with the difference between the model chi-square values 35.27 and 25.75 (9.52, derived) and with the chi-square tail on 1 degree of freedom (0.0020, derived). These p values were not sealed as nhst rows because no standard error or degrees of freedom is printed.

Not sealed, with reasons. The chi-square p values in the Results (p < 0.001) and in the Figure 4 legend (p < 0.01) name no comparison or test variant, so no p value can be recomputed from the printed counts. The biopsy correlation of 0.94 with P = 0.005 for six pairs does not name Pearson or Spearman, so the test is not determined. The specificity interval in the validation paragraph prints its lower limit as "0.68.8", which reads as 68.8% (a typographical form); the midpoint of 68.8 and 84.4 is 76.6, which matches the printed specificity. The sensitivity interval midpoint is 62.65 (derived), which rounds to the printed 62.7. The AUC intervals are symmetric about the printed AUC values, and AUC is not a ratio, so no kernel mode applies to it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sensitivity question for the IV steroid percentage is whether a different denominator could reproduce the printed 34%. Within the initial-treatment block, the column n of 428 is the sum of mesalamine and oral or IV steroids (136 + 292 = 428, derived), and in the RNAseq column the sum is 206 (53 + 153, derived). The block therefore supports 428 as the denominator for this item, and no printed alternative denominator exists. Oral steroids at 144 (34%) rounds correctly on 428 (33.6, derived), and 144 + 148 = 292 agrees with the printed oral or IV total.

The count that the printed 34% implies on 428 is 145 (145/428 = 33.88, derived) or 146 (146/428 = 34.11, derived). The printed count of 148 is two to three above those values. If the printed count is correct, then the printed percentage would be 35% (34.58, derived). Either form is internally inconsistent, and the paper does not state which printed value is correct.

The rounding sensitivity was checked as well. The printed count of 148 and the printed n of 428 give 34.58 (derived), which is 0.08 points above the half-unit boundary at 34.5. No rounding rule that is standard in this setting (half-up or half-even) moves 34.58 to 34. The log-scale midpoint rows for the odds ratios were tested at two decimals, and their half-unit tolerances are wide enough that a rounding explanation for them is not needed.

The mechanism diagram shows the four printed values that enter the IV steroid discrepancy. It does not depict any model estimate.

## Falsification Checks & Alternative Explanations

The first alternative is that the full-cohort n for this item is smaller than 428 because of the missing-data convention in the Table 1 footnote (n / N values show missing data). The footnote applies to the printed n/N cells, and the IV steroid cell is printed as a plain count with no denominator. The block sums reproduce 428 exactly for the two rows of the initial-treatment block, so the footnote is not the source of the gap. A smaller denominator would also need to be at least 429, which is larger than 428, so the alternative cannot reproduce 34% in any case.

The second alternative is a transcription error in the count. If the printed count is correct, the percentage is the discrepancy (35% would be the reproduced value). If the percentage is correct, the count is the discrepancy (145 or 146 would reproduce 34%). Either way, the printed pair is not internally consistent, and this report does not choose between them.

The third alternative is that a different grouping reproduces 34%. The oral steroid row (144, 34%) reproduces at 34%, and the two rows sum to the printed oral or IV total. No grouping of printed rows gives 148 of 428 with a printed 34%.

For the 16S count, more than one baseline stool per patient would explain 156 stools, but the first Results section gives 156 as a number of patients. No exclusion of four patients is stated, so the paper does not explain the difference.

The fourth point concerns the Table 2 sample size. The model title reports 147 patients, while Table 1 reports 152 moderate-severe discovery patients, and the Methods say the model used the moderate-severe group receiving initial corticosteroid therapy. The difference of five is not explained in the paper. It is listed as inconclusive and not sealed, for the reason given above.

The fifth point is the odds ratio p values. If the paper had used a different test, for example a score test or a likelihood-ratio test per coefficient, the printed p values could differ from the Wald values recomputed here. No software or test variant is named, so this report does not decide the question. All eleven printed p values are inside the Wald rounding ranges, which is the standard reading.

## Limitations & Scope of Verdict

This verdict covers the arithmetic of the printed Table 1, the printed odds ratios and confidence intervals in Table 2, and the Results numbers that repeat them. Individual-level data and the Supporting Information files were not retrieved, so no model was refitted and no group counts were compared with underlying records. The Table 2 standard errors and degrees of freedom are not printed, so the p values were checked against intervals on the log scale and not through a regression kernel.

The sealed discrepancies are one percentage in the characteristics table (tier3_minor_rounding) and one cohort count (tier2_table_arithmetic). The odds ratio models do not use either number, so the headline impact is recorded as does_not_affect_headline. The inconclusive Table 2 sample-size difference (147 against 152) is not a sealed finding, and it is reported here only so that a reader can see the two printed values and the missing statement about the model sample.

The verdict is FINDING_CONFIRMED because two kernel checks fail on printed values. It does not assess the biological findings, the gene signatures, the microbiome analyses or the supplementary results, none of which were retrieved or recomputed.
