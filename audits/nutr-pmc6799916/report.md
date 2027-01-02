# Audit Report: Birth outcomes in women who have taken adalimumab in pregnancy: A prospective cohort study.

- Work ID: `nutr-pmc6799916`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0223603`
- PMCID: `PMC6799916`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a prospective pregnancy registry cohort from the MotherToBaby/OTIS network in the United States and Canada, published in 2019. It compares 257 pregnancies with first-trimester or later adalimumab exposure against 120 disease-matched unexposed pregnancies (rheumatoid arthritis or Crohn's disease) and 225 healthy comparison pregnancies, enrolled from 2004 to 2016. The canonical source is the PMC JATS full text of the article, cached from the NCBI efetch endpoint (SHA-256 recorded in `source_snapshot.json`). Tables 1 to 6 and the Results and Discussion text were used in full. The supporting information (DOCX supplements S1 to S4) was not retrieved, so the missing-data counts that the methods refer to are not available to this audit.

The registry design matters for every check below. Pregnancies are the unit of analysis for major birth defects, and the live-birth denominator (221, 106 and 198) drives most percentages. The methods state that missing values were excluded from each analysis and that crude relative risks use exact methods, while adjusted estimates come from logistic regression or Cox regression on a propensity score. These statements set which checks could be run deterministically.

## Audited Claims & Verbatim Quotes

The primary claim is the adjusted odds ratio of 1.10 (95% CI 0.45 to 2.73) for major structural birth defects among live births, adalimumab against the disease-matched unexposed group. The printed interval is consistent with the log-scale geometric midpoint (1.11 computed, 1.10 printed, within rounding), but no sealed check covers it, so it is listed as untested in the inventory rather than as clean.

Seven discrepancies were sealed. Each quotation below was obtained with the verified extraction tool and is stored in the corresponding check in `proof.json`.

- Table 1, maternal age 25-29, adalimumab column: "25-29 81 (34.5)". The count 81 of 257 gives 31.5 percent.
- Table 1, weeks of adalimumab: "31 (12.7)", "9 (3.5)", "19 (7.4)" and "186 (75.9)". The first and last rows fit a base of 245, the middle two fit 257, and no single base fits all four.
- Table 1, timing of adalimumab: "55 (22.4)", "27 (10.5)", "3 (1.2)" and "160 (65.3)". Row 27 (10.5) fits 257 and row 160 (65.3) fits 245; no single base fits all four.
- Table 1, weeks of steroid use, diseased unexposed column: "10 (8.4)", "10 (8.5)" and "34 (28.8)". The same count of 10 has two percentages, and no single base fits the three rows.
- Table 2, male sex, adalimumab column: "Male Sex 112/207 (53.8)". The count 112 of 207 gives 54.1 percent.
- Table 2, delivery by caesarean section, adalimumab column: "Delivery by Caesarian Section 107/220 (48.4)". The count 107 of 220 gives 48.6 percent.
- Results text: "A total of 25/602 (4.1%) of pregnancies resulted in live born twins." The count 25 of 602 gives 4.15 percent, which rounds to 4.2.
- Table 1, previous elective termination, diseased unexposed p-value: "Previous Elective Termination (Any) 21 (8.2) 12 (10.0) 0.680". The printed p is 0.680.
- Table 1, previous elective termination, healthy unexposed p-value: "19 (8.4) 0.681", in the same row. The printed p is 0.681.
- Table 4, adjusted hazard ratio for preterm delivery, adalimumab against the diseased unexposed group: "The adjusted HR for preterm birth was 0.82 (95% CI 0.66 to 7.20)". The methods state Cox regression with 95% confidence intervals and no exact method. The abstract repeats the estimate: "but not compared to the diseased unexposed cohort (aHR 0.82, 95% CI 0.66 to 7.20)".

Some items are listed as inconclusive and were not sealed. The any-infection p-values (0.125 and 0.036) match a Yates-corrected chi-squared test only when the adalimumab denominator is 256, which no footnote states. The three adalimumab cells in the steroid-weeks rows of Table 1 depend on an unprinted base of 253 (see the deterministic section). Table 5 prints the lower limit of one adjusted odds ratio as "028", which cannot be bound to a numeric token.

## Deterministic Forensic Verification

Every n (%) cell in Table 1 was recomputed against its column N (257, 120 and 225). There are 168 such cells. Of these, 138 reproduce on the column N. The remaining 30 were tested for one smaller base that fits every row of their block. Region (229, 108 and 207), socioeconomic status (255 and 222), referral source (256), healthy-group body mass index (224) and the adalimumab steroid-weeks rows (253) each have one, which fits the stated exclusion of missing values. Four blocks have none, and all four are sealed: maternal age, weeks of adalimumab and timing of adalimumab in the exposed column, and steroid weeks in the diseased column.

Every n/N (%) cell in Tables 2, 3, 5 and 6 was recomputed against its own printed denominator. There are 62 such cells. Sixty reproduce. The two that do not are the male-sex and caesarean-section rows of Table 2, which are sealed.

Every printed p-value for a binary row in Table 1 was compared with four recomputations on the printed counts: uncorrected chi-squared, Yates-corrected chi-squared, Fisher exact, and the likelihood-ratio test. The reproducing rows match the Yates-corrected test, or Fisher where an expected count is below 5. The unexposed-group count is the column N minus the printed count, which is the usual convention for a yes/no row. There were 46 such comparisons. Forty-two reproduce within half a unit of the printed decimal. Four do not: two prior-elective-termination comparisons (sealed) and the two any-infection comparisons (unsealed, because they match only with an unstated adalimumab denominator of 256). Multi-category p-values (maternal age, race, region, referral source, year of enrollment) were not recomputed, because the paper does not state which categorical test was applied to each block.

The adjusted ratio estimates with printed limits were recomputed by the geometric midpoint of the limits, under the paper's stated logistic or Cox regression. There are 15 such estimates. Thirteen are consistent within rounding. The adjusted HR of 0.82 (0.66 to 7.20) is sealed, because its geometric midpoint is 2.18. The adjusted OR of 0.90 with limits printed as 028 and 2.85 is unsealed, because the lower limit cannot be bound; read as 0.28, it is consistent. Crude risk ratios were not tested against the midpoint rule, because the methods name exact methods for those estimates.

The text percentages were recomputed from their counts. Twenty-two of 221 gives 10.0 percent, 8 of 106 gives 7.5, 12 of 198 gives 6.1, 42 of 602 gives 7.0, 160 of 245 gives 65.3, 416 of 543 gives 76.6, and 20 of 543 gives 3.7. All reproduce except the twin percentage, which is sealed.

Count conservation was checked as well. Live births in Table 2 plus spontaneous abortions (25, 5 and 4 in Table 4) plus elective termination plus lost-to-follow-up reproduce each group's enrollment (257, 120 and 225). Lost-to-follow-up counts (10, 9 and 23) sum to 42, matching the text. Count sums alone do not make a verdict; they are reported for completeness.

Rows run and results, counted after the last change to the bundle: sealed checks, 10 (four single percentages, three percentage blocks, two p-values, one ratio). Unsealed items, 5 (the any-infection pair, the adalimumab steroid-weeks block, the Table 5 lower limit, the footnote odds ratios, and the 543 total). The verdict is FINDING_CONFIRMED because at least one kernel check fails on a deterministic discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For each percentage check the counterfactual is the denominator that would reproduce the printed value. For the adalimumab age cell the printed 34.5 would require a base near 235, but the other three age rows reproduce on 257 and the block sums to 257, so no smaller base is consistent with the table. For the weeks and timing of adalimumab, excluding 12 women with missing data gives a base of 245, which fits 31 (12.7), 186 (75.9), 55 (22.4) and 160 (65.3) but turns 9, 19 and 27 into 3.7, 7.8 and 11.0 rather than the printed 3.5, 7.4 and 10.5. For steroid weeks in the diseased column, 10 (8.4) needs 119, 10 (8.5) needs 117 or 118, and 34 (28.8) needs 118. For the male-sex row the printed 53.8 is reproduced by 112 of 208, where 208 is the singleton count in the same column, and by no base of 207 or less. For the caesarean row the printed 48.4 is reproduced by 107 of 221, the live-birth count in the same column, and by no base of 220 or less. For the twin sentence, the printed 4.1 would need a base between 602.4 and 617.3, which is larger than the enrolled total of 602.

For the two p-values, the recomputed values are 0.558 (Pearson), 0.697 (Yates), 0.562 (Fisher) and 0.563 (likelihood ratio) for the diseased comparison, and 0.914 (Pearson and likelihood ratio), 1.000 (Yates and Fisher) for the healthy comparison. Neither printed value rounds from any of these. Changing the adalimumab or comparator denominator by up to two in either direction does not reproduce 0.680 or 0.681.

For the adjusted hazard ratio, a log-symmetric interval centred on 0.82 with lower limit 0.66 would have upper limit 0.82 squared divided by 0.66, which is 1.02. The printed upper limit of 7.20 implies a point estimate of about 2.18, and the paper reports 2.18 nowhere. The unadjusted HR of 0.82 (0.43 to 1.59) in the same row is internally consistent, so the discrepancy is confined to the adjusted limits. These values are computed from the printed numbers only; the paper does not say which printed value was transcribed incorrectly.

None of the sealed items changes the primary estimate. The adjusted OR of 1.10 for major birth defects and the healthy-comparison preterm HR of 2.59 (1.22 to 5.50) are both consistent with their printed intervals; neither model could be refitted. The impact of the 0.82 estimate is recorded as unclear. The abstract uses it to say that preterm delivery was not more likely than in the diseased group. The interval includes 1.0 either way, but the paper does not show whether the estimate or the limits are wrong, and limits of 0.66 and 7.20 imply an estimate near 2.18.

## Falsification Checks & Alternative Explanations

Each sealed check was rerun under the benign alternatives the paper does not rule out. For the percentage rows, an alternative base was accepted only if the paper states an exclusion for that column; none does, so the alternative bases are reported as explanations that remain unsealed or as discrepancies that were sealed. For the two p-values, the paper names a chi-squared test and a Fisher test for small cells. The two-sided uncorrected, corrected and exact forms were all tried on 255 to 257 and 118 to 120 adalimumab and comparator denominators, and none produced the printed value at three decimals. For the adjusted HR, the paper states Cox regression with Wald-type intervals and does not state an exact, profile or bootstrap interval, so the log-midpoint rule applies.

Alternative explanations that were considered and not sealed: the 256 adalimumab denominator (any infection) reproduces the printed p-values under Yates correction, but the paper does not state a missing count for that row, so the result depends on an unstated exclusion. The steroid-weeks rows for the adalimumab column all reproduce on one unprinted base of 253, which the stated exclusion of missing values allows, so they are unsealed. That explanation does not extend to the three sealed blocks, where no single base fits every row.

The Table 2 and Table 6 counts do not fully reconcile. Table 2 implies 550 live-born infants including twins (221 + 106 + 198 pregnancies plus 25 live-born twin pregnancies), while the text and Table 6 use 543. The seven-infant difference is not explained in the paper, so it is listed as inconclusive.

The footnote odds ratios of Table 3 (1.31 and 1.14, labelled unadjusted logistic) do not match the crude odds ratios from the printed counts of the two Crohn's disease rows they are attached to (1.14 and 1.29). The printed 1.31 (0.38 to 4.52) equals the crude odds ratio of the rheumatoid arthritis live-birth row (6/69 against 5/74), and the printed 1.14 (0.31 to 4.16) equals that of the Crohn's live-birth row (16/152 against 3/32), so the two footnotes appear to be attached to the wrong rows. No kernel check recomputes an odds ratio from a 2 by 2 table, so this is listed without a check.

## Limitations & Scope of Verdict

This verdict covers the printed text and tables of the cached JATS full text. The supplementary files (S1 to S4) were not retrieved. Missing-data counts that the supplement would print are therefore unknown, and denominators that differ from the column N were tested only by searching for one base that fits the whole block. The abstract figures were compared with the Results and agree with them. Statistical tests were recomputed from printed counts only, so the exact confidence-interval methods for crude risk ratios could not be checked; those estimates are listed as untested.

The ten sealed checks concern printed percentages, p-values and one ratio interval. They do not test the correctness of the registry design, the adjustment set, or the propensity-score models, none of which is printed in enough detail to recompute. Nothing in this bundle addresses whether the estimates are causal or whether the registry is representative; the paper states its volunteer and socioeconomic limitations itself.
