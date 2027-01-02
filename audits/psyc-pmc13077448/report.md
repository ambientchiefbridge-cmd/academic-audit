# Audit Report: Benchmarking speech biomarkers of Alzheimer's against cognitive and neural measures.

- Work ID: `psyc-pmc13077448`
- Track: `psych-behavior`
- DOI: `10.1002/alz.71365`
- PMCID: `PMC13077448`
- Journal: Alzheimer's & dementia : the journal of the Alzheimer's Association

## Target Work & Canonical Source Anchors

The article reports a machine-learning comparison of speech fluency, episodic memory, executive, structural MRI and functional MRI features in 33 people with Alzheimer's disease and 33 healthy controls. All participants were native Spanish speakers recruited from two centres. The canonical source is the PMC full-text JATS XML, source `pmc_pmc13077448` (`jats_xml`, SHA-256 `3ee929bcfc7ef28688cd3eb5b6ffb393dd7cb88372932af91f3eca8956a72e4c`). Table 1, Table 2, the abstract, the Methods and the Results text were read from that file.

The supporting information (imaging protocol, supplementary tables 1 to 7) and the public data repository listed in the data availability statement were not retrieved. Every statement below about those materials is therefore a statement about what is printed in the article body only.

## Audited Claims & Verbatim Quotes

The article makes four kinds of numerical claims that were tested here. First, Table 1 reports sex, handedness and acquisition-centre counts with chi-square p-values, and age and education t-tests with p-values. Second, the Results give AUCs with 95% intervals for five classifiers and pairwise differences between the fluency classifier and each other classifier. Third, the Results and Discussion state the number of participants, the overlap with a prior report (24 of 66) and the number of features per feature set. Fourth, Table 2 prints brain-cluster peaks that the text links to two fluency features.

The verbatim passages used as kernel locators are the Table 1 rows for sex, handedness, acquisition centre, age and education, the Table 1 sample-size header, the Methods sentence stating the final sample of 66, and the footnotes stating the test used for each p-value. These quotes come from the cached source and were extracted with the repository quote tool.

## Deterministic Forensic Verification

Seven kernel checks were sealed: five pass and two fail. Of the passing checks, three are contingency checks on the printed 2 x 2 counts: sex (p 0.455), handedness (p 0.237) and acquisition centre (p 0.455). Two are Student t-test checks with 64 degrees of freedom, derived from the printed group sizes of 33 and 33: age (t 0.953, p 0.344) and education (t -1.115, p 0.269). Each of these five checks reproduced the printed p-value at the printed precision. The printed chi-square values 0.558, 1.397 and 0.558 equal the Yates-corrected statistics computed from the same counts (derived values 0.5583, 1.3968 and 0.5583). The kernel checks only the p-values, so the statistics are reported here as recomputed values and not as sealed results.

Two checks fail:

- `chk-tmtb-time-mean-above-maximum`: Table 1 prints a mean TMT-B time of 409.12 seconds (SD 308.78) for the AD group. Section 2.4 says the completion time of each task "ranges from 1 to 300 (seconds)". A mean cannot exceed the largest possible value.
- `chk-auc-fluency-executive-sign`: Section 3.1 prints the AUC difference "fluency vs executive = -0.05 [-0.07, 0.18]". The printed AUCs are 0.84 and 0.79, so fluency minus executive is +0.05.

Rows that the kernel cannot test were recomputed by hand. The MMSE Welch t of -9.488 lies inside the range -9.530 to -9.470 obtained from the printed means and SDs at their rounding limits. The immediate-recall Student t of -10.987 lies inside the range -11.27 to -10.09 obtained the same way. Welch degrees of freedom are not printed for the MMSE row, so no kernel check was run on it. The numbers of rows run, passed and sealed are counted from the final proof: kernel checks run 7, passed 5, failed 2, sealed 7; rows recomputed by hand but not sealed 2 (MMSE and immediate recall); rank-sum rows listed as unsealed 7.

The pairwise AUC differences in Results section 3.1 were checked against the printed point estimates. The fluency-minus-episodic difference (-0.06), the fluency-minus-structural difference (-0.06) and the fluency-minus-functional difference (0.19) agree. The accuracy differences (-0.10, 0.02 and -0.06) agree. The functional accuracy difference printed as 0.17 lies inside the rounding range 0.17 to 0.19 derived from the printed accuracies 0.77 and 0.59. Each printed estimate lies inside its own interval.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the three steps used here: the printed source counts and statistics, the seven sealed kernel checks, and the resulting verdict with its unsealed items. The TMT-B mean is above the stated maximum for any sample size, so the result does not depend on missing scores. It would be possible only if the 300-second limit did not apply to TMT-B, and then the Methods sentence would be wrong. The AUC difference agrees with the printed AUCs and with the middle of its own interval (0.055) if the minus sign is removed.

The sensitivity of each passing result to rounding is small. For the two t-tests, the two-sided p-value for age spans 0.342 to 0.347 and for education 0.264 to 0.274 across the rounding range of the printed means and SDs (derived). The printed 0.344 and 0.269 lie inside these ranges. Using the printed t values alone gives 0.3439 to 0.3444 and 0.2688 to 0.2692 (derived). For the contingency tests, the exact p-values are 0.4550, 0.2373 and 0.4550 (derived), so the printed values are reproduced with no rounding slack.

For the rank-sum rows, the normal approximation without a tie correction was used. With 33 scores in each group, five of the seven printed p-values agree with it: digits forward (U = 379.0, 0.034 against printed 0.030), digits backward (U = 300.5, 0.0018 against 0.001), TMT-A time (0.0003 against below 0.001), TMT-B time (below 0.0001 against below 0.001) and delayed recall (U = 34.0, below 0.0001 against below 0.001). The tie correction lowers p slightly, which fits the small gaps.

The two TMT error rows do not agree at 33 per group but agree with fewer scores. U = 497.0 is almost the exact midpoint for groups of 31 and 32 (496), which gives p = 0.989 against the printed 0.991. U = 605.5 with groups of 27 and 33 gives p = 0.017 before the tie correction, against the printed 0.015. The printed error means point to the same sizes: 0.26 is 8 of 31, 0.28 is 9 of 32 and 1.89 is 51 of 27, and none of them is a whole number of errors divided by 33.

## Falsification Checks & Alternative Explanations

Alternative explanations were checked against the printed text. For the contingency rows, the uncorrected Pearson p-values (sex 0.319) do not match the printed values, and the Yates and Fisher forms do. The footnote states that p-values come from the chi-square test and does not name a correction, so the match to Yates-corrected p-values is reported, with the Fisher p-value also matching the sex and centre rows. For the handedness row, Fisher's exact p of 0.2385 rounds to 0.238, so only the Yates form reproduces the printed 0.237.

For the t-test rows, the footnote names the Student t-test, so the pooled-variance form was used. The Welch form gives the same p-value ranges for age and education over the rounding bounds (derived). The footnote for the MMSE row names the Welch test, which is why its degrees of freedom were not sealed.

Unsealed items, each with the reason it was not sealed:

1. Table 1 rank-sum rows (seven rows). No kernel check tests Mann-Whitney statistics. All seven p-values are reachable, two of them only with missing scores.
2. Table 1 TMT error means. They do not fit 33 scores per group. The Methods say missing data were imputed for the classifiers, so missing test scores explain the smaller groups. The table does not print the number of scores per row.
3. Section 2.2.2 states seven lexico-semantic properties but enumerates six (granularity, frequency, phonological neighbourhood, syllabic length, phonemic length and concreteness). Twelve word-property features per task equal six properties times mean and SD. This is a wording discrepancy with no kernel check.
4. Section 3.3 and the Discussion name the right inferior frontal gyrus as correlated with word frequency. Table 2 prints three peaks for that cluster, none in the inferior frontal gyrus. The table may not print every peak, so this is not a numerical discrepancy.
5. The overlap with the prior report is 11 and 13 participants of 66, which is 36.4% and agrees with the printed figure of roughly 36%.

No check of the bootstrap p-values in Section 3.1 was possible, because the resampled scores are not printed. Neither was any check of the supplementary tables, the neuroimaging protocol or the feature-selection outputs.

## Limitations & Scope of Verdict

The verdict covers the printed article body and the seven sealed checks. It does not cover the supporting information, the public data repository, the resampled machine-learning outputs, the bootstrap confidence intervals or the voxel-based morphometry results, none of which were retrieved. Two printed values conflict with other printed values. Neither changes the performance reported for the fluency classifier. The TMT-B time is one input to the executive classifier, and the raw scores would be needed to tell whether the mean or the stated limit is wrong. The unsealed items above are listed with their computed values and reasons.
