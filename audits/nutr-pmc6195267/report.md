# Audit Report: Ensemble of machine learning algorithms using the stacked generalization approach to estimate the warfarin dose.

- Work ID: `nutr-pmc6195267`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0205872`
- PMCID: `PMC6195267`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC6195267 (`pmc_pmc6195267`, SHA-256 as recorded in `source_snapshot.json`). The study develops stacked machine-learning models to predict a warfarin maintenance dose in the IWPC pharmacogenetic cohort. The analysed sample is 5743 patients, split 80/20 into a training set of 4594 and a hold-out test set of 1149 (4594 + 1149 = 5743). The paper states that the expanded data set was taken from PharmGKB and "contains pooled data on 6256 chronic warfarin users", that 17 subjects with rare CYP2C9 alleles and one outlier subject were excluded, and that "a total of 5743 subjects were included in this study."

Precheck found 5 tables and 1 figure in the JATS text, no retracted references (`retracted_refs=0`), and printed no retraction, expression-of-concern or PubPeer notice. The supplementary S1 Table and the figure images were not downloaded, so Figure 1 and the S1 Table were not examined. The DOCX supplement listed in the article was not downloaded.

## Audited Claims & Verbatim Quotes

The audited claims are the cohort flow, the covariate prevalences in the Results text, the Table 1 counts and percentages, and the headline subgroup claims in the abstract and Results (mean percentage within 20% in Asians, 42.47% to 47.86%, and in the low-dose group, 22.08% to 25.05%).

Verbatim passages used in the checks:

- Cohort: "contains pooled data on 6256 chronic warfarin users" and "We excluded 17 subjects with CYP2C9 *5, *6, *11, *13 and *14" and "A total of 5743 subjects were included in this study."
- Statin prevalence, Results: "19.6% of patients taking statins".
- Table 1, Statin row: "Statin 972 (16.9)".
- Table 1, CYP2C9 block: "*1/*2 755 (13.2)" and "*3/*3 20 (0.4)".

Text-to-table comparisons that were made by hand and matched are listed under the falsification section. They were not sealed as checks, because matched text and table values show that two numbers agree, not that either is right.

## Deterministic Forensic Verification

Sealed checks: 8 in total, 5 reproduced and 3 failing. Table 1 percentages run: 25 (VKORC1 4, CYP2C9 7, age 3, race 4, single-count rows 7). Of these, 23 reproduce on N = 5743 at the printed precision and 2 do not. Count sums run: 4 blocks (VKORC1, CYP2C9, age, race), each summing to 5743 with the printed N, so the block counts are internally consistent. The single-count rows are not a partition and were not summed.

Failing checks, all sealed as `FINDING_CONFIRMED` under the uniform threshold:

1. CYP2C9 `*1/*2`: 755 of 5743 is 13.146%, which rounds to 13.1, not the printed 13.2. The miss is 0.054 points, beyond the 0.05 half-unit tolerance.
2. CYP2C9 `*3/*3`: 20 of 5743 is 0.348%, which rounds to 0.3, not the printed 0.4. The miss is 0.052 points, beyond the 0.05 half-unit tolerance. Rounding twice, first to two decimals and then to one, would give both printed CYP2C9 values (13.146 to 13.15 to 13.2, and 0.348 to 0.35 to 0.4), which is a likely source of both misses.
3. Text against Table 1, statin prevalence: the Results text gives 19.6%, Table 1 gives 972 (16.9%). Recomputed 972/5743 = 16.925%. The gap is 2.7 percentage points; the combined rounding tolerance of the two one-decimal values is 0.1. The two values hold the same digits in a different order, so a transposition in the text is likely.

The cohort flow was examined and is not sealed. The reason is given in the falsification section.

Passing checks: the VKORC1 block (four cells), the CYP2C9 block without the two failing cells (five cells), the age block (three cells), the race block (four cells), and the seven single-count rows of Table 1 (Enzyme inducer 1.1, Amiodarone 4.9, Statin 16.9, Smoker 8.4, DM 10.8, Heart failure 12.5, Valve replacement 17.0). Each was recomputed from its printed count and N = 5743.

CI midpoint check: for each estimate with a printed confidence interval in Tables 2 to 5 (58 pairs), the midpoint of the interval was compared with the printed estimate, allowing the rounding bounds of the two-decimal values (a midpoint gap up to 0.01). Fifty-five pairs agree. Three do not: Table 2 SV within 20% (46.51; 44.08 to 48.97; midpoint 46.525), Table 4 Black Stack 1 MAE (11.88; 10.13 to 17.64; midpoint 13.885) and Table 5 high-dose MLR within 20% (41.11; 36.80 to 45.24; midpoint 41.02). These midpoint comparisons were computed by hand and are not sealed checks, because no kernel mode tests an additive confidence interval for a mean or a percentage.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the CYP2C9 `*1/*2` cell, the printed percentage and N = 5743 imply a count of 756 to 760. The printed count 755 is one below that range. Alternative denominators were tested: excluding the 128 unknown CYP2C9 genotypes gives 755/5615 = 13.446%; excluding the 108 unknown VKORC1 genotypes gives 755/5635 = 13.398%. Neither reproduces 13.2%. The paper does not state that the CYP2C9 block excludes unknown genotypes, so the unknown-excluded denominators are not established by the paper.

For the CYP2C9 `*3/*3` cell, the printed percentage implies a count of 21 to 25 on N = 5743. Excluding unknown genotypes gives 20/5615 = 0.356% and 20/5635 = 0.355%, both of which round to 0.4. The block itself settles the denominator: its other printed percentages, including 2.2 for the 128 unknown genotypes and 73.7 for 4232, reproduce on 5743, while 4232/5615 would give 75.4. The check is therefore sealed on N = 5743.

For the statin prevalence, the text value 19.6% would require a count of 1123 to 1128 on N = 5743. The printed count is 972. No printed denominator reproduces 19.6%: 5743 gives 16.9%, and the printed training set of 4594 would give 21.2% if all 972 statin users were in it, which the paper does not state. A denominator between 4947 and 4971 would reproduce 19.6%, but the paper prints no such count.

For the cohort flow, the printed data set size minus the printed analysed count is 513. The stated exclusions (17 subjects plus one outlier) account for 18 of those, leaving 495 records with no stated reason.

## Falsification Checks & Alternative Explanations

Each sealed failure was tested against benign alternatives that the paper does not rule out.

- Denominator for the CYP2C9 cells: removing the unknown genotypes does not reproduce `*1/*2`, and it does reproduce 0.4 for `*3/*3`. That reading is ruled out for the block because the unknown row is itself given a percentage (2.2) and the remaining cells reproduce only on 5743.
- Statin prevalence: both values give the share of the analysed cohort taking statins, and the paper prints no other statin count or denominator. No printed denominator reproduces the text value, so the mismatch is not explained by a different denominator in the paper.
- Cohort flow, not sealed: the paper gives 6256 as the size of the downloaded data set, names 18 excluded subjects (17 with rare CYP2C9 alleles and one outlier) and analyses 5743, which leaves 495 records with no stated reason. It does not say that the 18 were the only exclusions, and it later refers to 'eligible patients', so the printed numbers are not a complete partition and no flow check applies. The gap is a reporting omission that a reader may want explained. It is not an arithmetic contradiction between printed numbers.

Text statements checked by hand and found consistent with the tables: the abstract's statement that the mean percentage within 20% for Stack 1 rose from 42.47% to 47.86% in Asians (Table 4 prints 42.47 and 47.86); the low-dose values 22.08% and 25.05% (Table 5); the intermediate-dose values 60.90%, 62.13% and 61.96% (Table 5); the high-dose values 41.11% and 42.35% (Table 5); the MAE of 8.53 and CI 8.08 to 8.99 for MLR (Table 2); the Stack 1 and 2 MAEs of 8.31 (Table 3); the training and test sizes 4594 and 1149 (sum 5743); and the 17.0%, 71.0% and 12.1% age shares (Table 1).

Text statements checked by hand and not consistent with a printed value or with a computed value:

- Relative improvement in the abstract and Results, "12.7% ... from 42.47% to 47.86% and 47.66%", is attributed to both Stack 1 and Stack 2. Relative to 42.47%, Stack 1 gives 12.69% and Stack 2 gives 12.22%. Not sealed: no kernel mode tests a derived relative change.
- Intermediate-dose improvement, "about 2.0% improvement (from 60.90% to 62.13% and 61.96%)". Relative to 60.90%, Stack 1 gives 2.02% and Stack 2 gives 1.74%. Not sealed for the same reason.
- Number of base models: the Stacking framework section says the frameworks "consisted of three level-0 models and one level-1 model", but the next sentence and the Discussion name four base learners (SV, RR, NN and GBT). Not sealed: this is a count of model components, not a printed statistic, and Figure 1, which shows the configuration, was not examined.

Unsealed table observations, with reasons:

- Table 4, Black, Stack 1 MAE: 11.88 (10.13 to 17.64); midpoint 13.885. The lower half-width is 1.75 and the upper is 5.76. The Stack 2 interval in the same cell is symmetric (11.92; 10.17 to 13.66). A one-digit change in the upper limit (13.64 for 17.64) would make the interval symmetric, but that is a guess and is not sealed. The Methods state 100 rounds of resampling without naming the interval method, and a percentile bootstrap interval can be asymmetric. No kernel mode tests an additive interval. Reason: method for confidence intervals not stated.
- Table 5, high dose, MLR mean percentage within 20%: 41.11 (36.80 to 45.24). The midpoint is 41.02, and the half-widths are 4.31 and 4.13. The rounding bounds do not allow a symmetric interval about 41.11. Reason: same as above; no kernel mode for an additive interval.
- Table 2 SV within 20%: the interval is 44.08 to 48.97 around 46.51, so the midpoint is 46.525 and the gap of 0.015 is beyond the rounding bounds. Reason: same as the Table 4 interval; the interval method is not stated.
- P values in Tables 2 to 5 (MAE and within 20% against MLR) come from the unpaired Student t-test named in the Methods. The test statistics, degrees of freedom and the per-round values from the 100 resampling rounds are not printed, so no p value can be recomputed and no nhst check was run.

## Limitations & Scope of Verdict

The verdict rests on the JATS text of the article. The supplementary S1 Table, the figure images and the DOCX supplement were not downloaded, so checks that depend on them (for example the Figure 1 configuration and any supplement counts for the VKORC1 genotypes) were not run. The kernel does not test additive confidence intervals or derived relative changes, so those comparisons are reported by hand.

The three sealed failures are small in size, except for the statin prevalence. The rounding-level percentage misses do not affect the comparison of algorithms, which is based on the MAE and the mean percentage within 20% in Tables 2 to 5. The statin value is a description of the cohort, and no reported model result is computed from the printed percentage. The sealed findings therefore do not affect the headline comparison. The 495 records with no stated reason remain an open question about how the sample was selected.

The verdict is neutral with respect to the accuracy of the algorithms. It does not test model fitting, the cross-validation scheme or the choice of level-0 learners, and it does not judge whether the unpaired t-tests were appropriate.

