# Audit Report: Predictors of mosaic chromosome Y loss and associations with mortality in the UK Biobank.

- Work ID: `psyc-pmc6098142`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-018-30759-1`
- PMCID: `PMC6098142`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

The target is a cohort study of 223,338 men from the UK Biobank, published in 2018. The analysed source is the PMC JATS full-text XML, retrieved from the NCBI efetch endpoint (SHA-256 `cc165a3f7305d9da02f5733eab56d1eabe49ce93489e561740bf4cbddd1d0319`). The study reports mosaic loss of the Y chromosome (mLOY) defined by median log2 intensity ratio cut-points of -0.15 and -0.40, with logistic models for predictors (Table 1) and Cox models for all-cause and cause-specific mortality (Tables 2 to 4). The paper's supplementary material (Supplementary Figures 1 and 2 and Supplementary Tables 1 to 3) was not retrieved, so nothing in this audit depends on it. Figure 1 and Figure 2 were not read as numbers.

## Audited Claims & Verbatim Quotes

The Results state that 3,789 men (1.7%) met the -0.15 cut-point and 596 (16%) met the -0.40 cut-point. These counts were checked against the Table 1 age rows and the Table 2 header, and they agree. The Results also state, for diabetes, "higher proportions of mLOY among men with a prior diagnosis of diabetes (2.6% vs. 1.6%, P-value = 0.003)". The sealed check tests this sentence against the Table 1 diabetes rows, which print 319 and 3,451 mLOY cases among 15,507 and 206,681 men. The quoted sentence and the table row are both cited in the proof file.

Other quoted text sentences were compared with the tables. The smoking figures (3.4%, 2.1%, 0.9%), the race figures (0.4% and 1.8%), the self-reported health figures (2.1% and 1.4%), the BMI figures (1.7%, 1.5% and 1.3%) and the cardiovascular history figures (3.4% and 1.6%) all reproduce from the printed counts at the printed decimals. The adjusted p values were not recomputed. The Results also quote 8,401 deaths, 77 and 12 cardiovascular deaths with mLOY, and HR values with CIs; these agree with Tables 2 and 3. The Methods cohort flow (223,507 less 167 and less 2 gives 223,338) adds up.

## Deterministic Forensic Verification

Table 1 percentages were recomputed from their own block sums, with the block defined as the rows of one variable in one column. Of 123 percentage rows (41 rows in each of the three columns, with the smoking, race, health, BMI, activity, alcohol, education, diabetes, cancer and heart attack blocks), 117 reproduce at the printed decimals. Six rows do not. Four rows are in the mLOY -0.15 physical activity block: the printed counts (430, 413, 569 and 2,002) sum to 3,414, while the printed percentages (12.7, 12.2, 16.8 and 59.1) reproduce only on a denominator of about 3,386, and they sum to 100.8%. One row is the mLOY -0.15 health category "Poor" (239 of 3,764 is 6.35%, printed 6.4%). One row is the mLOY -0.15 alcohol category "Current drinker (>=1 drink/week >7)" (686 of 3,780 is 18.15%, printed 18.2%). Each of these six rows belongs to a block with three or more categories, and the contingency kernel takes exactly two denominator operands, so these rows could not be bound to a denominator and are not sealed. They are listed here so that they can be reviewed by a person. A count of 688 would reproduce the 18.2% alcohol value, and a count of 240 would reproduce the 6.4% health value; the paper does not say which count is printed in error, and the physical activity block is not closed by any single-digit change.

The diabetes rows were sealed as one contingency check (check id `chk-results-diabetes-percentages`). The two printed rates are 2.6% and 1.6%. The counts give 319 / 15,507 = 2.06% and 3,451 / 206,681 = 1.67%, so both fail at the printed decimal. The two printed rates are reproduced exactly when the same mLRR -0.15 counts are divided by the cancer rows (319 / 12,130 = 2.63% and 3,451 / 211,208 = 1.63%). The paper gives no reason for that pairing. The check is classed as Tier 2 (table arithmetic) and does not affect the headline finding.

The Cox models in Tables 2 to 4 were checked by recomputing each p value from its hazard ratio and log-scale 95% CI. Each printed HR was compared with the square root of the product of its CI limits, and each p value was tested over the full range of rounding bounds of the HR and both CI limits. All 48 rows (9 in Table 2, 18 in Table 3 and 21 in Table 4) have a p value that is consistent with the printed rounding. Because the bounds are wide at two decimals, these rows show consistency only; they are not sealed as kernel checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The sealed diabetes check uses the printed denominators of the Table 1 diabetes rows (15,507 and 206,681). Two sensitivity tests were run on the denominators. For 2.6%, the denominator would have to lie between about 12,040 and 12,510, and for 1.6% between about 209,200 and 222,600 (rounding bounds of the printed percentages). No printed diabetes denominator falls in the first range. The block total of 222,188 falls in the second range (3,451 / 222,188 = 1.55%, which rounds to 1.6%), but the same denominator gives 319 / 222,188 = 0.14% for the yes group, so it cannot reproduce both rates. Using the whole cohort (223,338) gives 0.14% and 1.55%. The only denominators that reproduce both printed rates are the cancer-row denominators (12,130 and 211,208), which belong to a different variable. For the six unsealed Table 1 rows, the sensitivity value is the block count that would reproduce the printed percentage; these are given above. Values in this section are derived from printed counts. None was read from a figure image.

## Falsification Checks & Alternative Explanations

Benign explanations for the diabetes discrepancy were tested. The first is a different denominator, such as a smaller diabetes group after missing values. The Methods state that indicator variables were used for missing data in regression models, but no missing count is printed for the diabetes row, and the printed diabetes rows sum to 222,188 of 223,338 participants. A smaller denominator would need to lie in the ranges given above, and none is printed. The second is a different cut-point: the -0.40 diabetes counts (50 of 15,507 = 0.32%; 545 of 206,681 = 0.26%) do not reproduce 2.6% or 1.6% either. The third is a typographical mix-up of the cancer row. The paper does not state this, but the printed rates are reproduced only under that pairing, so the discrepancy is reported as found and not explained away.

The six unsealed Table 1 rows were also tested against missing answers. Unanswered items are already left out of each block sum, and a denominator smaller than the block sum is not possible when every listed category is included, so missing answers do not explain the misses. For the physical activity block the printed percentages need a denominator of about 3,386, below the 3,414 men the four counts add up to. The reason these rows are unsealed is the binding limit stated above, not an explanation found in the paper.

## Limitations & Scope of Verdict

The audit covers the printed text, Tables 1 to 4, and the Methods counts from the cached full-text XML. Individual-level data, the UK Biobank extraction, the covariate set and the Cox and logistic model fits are not available, so adjusted p values and hazard ratios were not recomputed. Supplementary tables and figures were not retrieved. The verdict is limited to the sealed diabetes percentage pair and to the consistency checks described above. It does not test the main mortality estimates, which are internally consistent at printed rounding.

The verdict is FINDING_CONFIRMED on one sealed contingency check. Six Table 1 percentages that miss their block sum are listed as unsealed, because the sum of three or more printed counts cannot be bound as a denominator. The BMI sentence also prints the phrase "1.7% vs. and 1.3%"; this is a wording slip with no number to test. No discrepancy was found in the Table 2 to 4 p values at printed rounding.
