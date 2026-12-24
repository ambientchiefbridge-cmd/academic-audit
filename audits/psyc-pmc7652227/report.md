# Audit Report: Gut Microbiota Changes and Their Relationship with Inflammation in Patients with Acute and Chronic Insomnia.

- Work ID: `psyc-pmc7652227`
- Track: `psych-behavior`
- DOI: `10.2147/nss.s271927`
- PMCID: `PMC7652227`
- Journal: Nature and science of sleep

## Target Work & Canonical Source Anchors

The target is PMC7652227, a research article in Nature and Science of Sleep published 2020-11-05 according to the JATS metadata. The canonical source is the PMC JATS XML, anchored as `pmc_pmc7652227` (jats_xml, SHA-256 recorded in the scaffold source snapshot). The study is a cross-sectional comparison of 96 adults: 20 with acute insomnia disorder (AID), 38 with chronic insomnia disorder (CID), and 38 healthy controls (HC). These group sizes are printed in the Results text and in the header of Table 1. The article has one table (Table 1: demographics, psychosocial scores, dietary scores, and blood cytokines) and four figures. Precheck recorded no retraction references, no trial registration numbers, and no supplements in the cached source. The supplementary figures S1 and S2 mentioned in the Results text are not in the cached source. No figure image was read for values in this audit, so no figure-derived value appears anywhere in this report.

## Audited Claims & Verbatim Quotes

Five categorical blocks of Table 1 were audited: gender (female count and percentage), education level, marital status, personal monthly income, and regular exercise. Each block was extracted from the table with `desk.py quote`. The marital status block reads, verbatim: "Marital Status, n (%) 10.92 Poor 9 (45%) 18 (47.4%) 6 (18.2%) Good 8 (40.0%) 17 (44.7%) 28 (73.7%) Single 3 (15.0%)". The methods sentence used as the methods quote for every sealed check reads: "Differences in demographics and inflammatory cytokines were analyzed using the analysis of variance (ANOVA) or multivariate analyses of covariance (MANCOVA)".

Two text statements were compared with Table 1 without being treated as kernel checks. The Participants section states that healthy subjects were "age-, sex-, and body mass index-matched with the patients". The Results section states that "ANOVA revealed that the AID and CID groups had significantly poorer self-reported sleep quality, more depressive and anxious symptoms, worse marital status, and more abdominal dysfunction symptoms compared to HCs." Both statements are addressed in the falsification section below.

## Deterministic Forensic Verification

Five Table 1 categorical blocks were run through the `contingency` kernel. Four were sealed. Three were sealed as REPRODUCED_CLEAN (education level, personal monthly income, regular exercise). One was sealed as CONTINGENCY_MARGIN_IMPOSSIBILITY (marital status). The gender block was run but not sealed, because its male counts are not printed: they were derived as group size minus the printed female count, so its row totals reconcile by construction. Its three printed female percentages (75.0%, 65.8%, 47.4%) do reproduce from the printed counts and group sizes. Released rows: none.

| Block | Printed group sizes (AID / CID / HC) | Kernel result | Printed percentages reproduced |
| --- | --- | --- | --- |
| Education level | 20 / 38 / 38 | REPRODUCED_CLEAN | 6 of 6 |
| Personal monthly income | 20 / 38 / 38 | REPRODUCED_CLEAN | 9 of 9 |
| Regular exercise | 20 / 38 / 38 | REPRODUCED_CLEAN | 6 of 6 |
| Marital status | 20 / 38 / 38 | CONTINGENCY_MARGIN_IMPOSSIBILITY | 8 of 9 |
| Gender (not sealed) | 20 / 38 / 38 | run, not sealed | 3 of 3 |

In the four sealed blocks every printed count row sums to the printed group size, so no count-sum mismatch was found. The one mismatch is a percentage. The healthy-control Poor cell is printed as 6 (18.2%). Six of 38 is 15.789%, which rounds to 15.8%. The printed value sits 2.41 points above the exact value and 2.36 points above the lower bound of the 18.2 rounding interval, [18.15, 18.25). The other eight printed percentages in the block reproduce.

The chi-square values printed in Table 1 were recomputed from the same counts as derived values. Uncorrected Pearson values are: gender 4.9426 (printed 4.94), education 13.6379 (printed 13.64), marital status 10.9196 (printed 10.92), personal monthly income 6.9202 (printed 6.92), and regular exercise 0.3887 (printed 0.39). Each reproduces to the printed precision. These are not sealed as checks, because the kernel's contingency path takes a printed p-value and the paper prints no p-value for these tests. The Methods do not name the chi-square test.

One-way ANOVA F values were recomputed from the printed means, standard deviations, and group sizes, with df 2 and 93. Derived F values are: age 6.339 (printed 6.35), BMI 1.648 (printed 1.65), PHQ 36.087 (printed 36.00), GAD 18.752 (printed 18.71), regular diet 1.974 (printed 1.95), healthy diet 0.974 (printed 0.97), and rich diversity 2.676 (printed 2.68). Each printed mean and standard deviation was allowed a rounding half-unit of 0.005 in each direction. Sampling 40,000 points in that rounding box gave ranges for F of 6.309 to 6.368 (age), 35.922 to 36.255 (PHQ), 18.653 to 18.855 (GAD), and 1.932 to 2.017 (regular diet). The corner values gave 6.306 to 6.373, 35.889 to 36.285, 18.637 to 18.867, and 1.925 to 2.024. Each printed F lies inside its range. These F values are not sealed, because the nhst path requires a printed p-value.

Not recomputable from Table 1 alone: PSQI and abdominal dysfunction (footnote a, ANCOVA controlling for PHQ and GAD; the derived one-way F for PSQI is 226.958 against the printed 105.06, a difference the stated adjustment would account for), and the three cytokines (footnote b, MANCOVA with covariates; the derived one-way F values 5.470, 2.147, and 3.235 against printed 5.25, 2.35, and 2.16 are not expected to match an adjusted model).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram traces the marital status block: the printed counts and group sizes, the recomputed 15.8%, and the printed 18.2%.

Printed values used: count 6, healthy-control group size 38, and printed percentage 18.2. Derived value: 6/38 = 15.789%. The kernel run with 15.8 in place of 18.2 reproduces all nine percentages with no anomaly, so this single cell is the only element of the block that fails.

Alternatives tested, all derived from printed values:

- Consistent denominator 33 for the whole healthy-control column: 6/33 = 18.18% (prints as 18.2), but 28/33 = 84.85% against the printed 73.7%, 4/33 = 12.12% against the printed 10.5%, and the printed row total 38 would have to be 33. The kernel reports three anomalies. This alternative is rejected.
- Denominator 33 for the Poor cell alone: the kernel accepts this single cell, but it is not a coherent scheme, because the Good and Single cells in the same column use 38 and reproduce only with 38.
- Count 7 with a healthy-control row total of 39: 7/39 = 17.95%, 28/39 = 71.79%, and 4/39 = 10.26%. The kernel reports three anomalies. The printed chi-square of 10.92 reproduces from the printed counts (10.9196), and with a count of 7 it would be 9.67 (derived), so the printed chi-square also supports the count of 6.
- Count 7 over 38: 7/38 = 18.42%, which prints as 18.4, not 18.2.
- Single-digit changes: no single-digit change to the count or the percentage closes the gap exactly. Changing the printed 18.2 to 15.8 requires two digit changes, and no transposition of the digits in 18.2 yields 15.8.

The printed percentage 18.2% with denominator 38 implies a count of 6.92, which is not an integer. The count 6 is the value supported by the healthy-control row total (6 + 28 + 4 = 38), by the Good and Single percentages in the same column (73.7% and 10.5% both reproduce from denominator 38), and by the printed chi-square. The percentage is therefore the value that does not reproduce.

Sensitivity: at one decimal place the kernel half-unit is 0.05 point, so a discrepancy flags when derived and printed values differ by more than 2 x 0.05 = 0.10 point. The gap here is 2.41 points. The largest deviation among the other eight printed percentages in the block is 0.037 point (44.7% against 17/38 = 44.74%), which does not flag.

## Falsification Checks & Alternative Explanations

Missing data. The Table 1 notes state the covariates for footnote a (PSQI and abdominal dysfunction) and footnote b (cytokines), and define the significance symbols. The notes contain no missing-data statement. The healthy-control counts in the marital block sum to the printed group size 38 with no separate missing category. The printed count of 6 is therefore not described as a partial count in the paper.

Model adjustment. Footnote a applies to PSQI and abdominal dysfunction, and footnote b applies to the cytokines. Neither footnote covers the marital status counts, which are raw counts. A covariate-adjusted model cannot alter a raw count divided by a printed group size.

Rounding. The printed 18.2% would require an exact value in [18.15, 18.25). The exact value from the printed count and group size is 15.789%, so rounding does not account for the gap.

Benign alternatives. Each alternative denominator and count listed above was run. The consistent alternatives (denominator 33 across the healthy-control column, and count 7 with total 39) both fail. The single-cell denominator change passes only for that cell and conflicts with its siblings, so it does not count as a passing version. No benign version of the check passes.

Headline impact. The finding concerns one descriptive percentage in the Table 1 marital status block. The Results comparison that the marital status difference is worse in the insomnia groups is unchanged by the corrected value: the Poor share is 45.0% in AID and 47.4% in CID, against 15.8% (or the printed 18.2%) in HC. The microbiome and cytokine results are not computed from this block, so the headline impact is assessed as does_not_affect_headline.

Participant matching statement. The Participants section states that healthy subjects were age-, sex-, and body mass index-matched. Table 1 prints mean ages of 37.80 (AID), 43.47 (CID, marked ** against HC), and 38.50 (HC), with a derived one-way F of 6.339. The printed female shares are 75.0% (AID), 65.8% (CID), and 47.4% (HC), with a derived chi-square of 4.9426 (df 2, derived p 0.084 from the printed counts). The printed CID and HC age difference is marked as significant in the table. The matching statement and the printed age difference are therefore not consistent with one another. This is a text-to-table comparison, not a kernel check, and it is not counted.

Results attribution. The Results text attributes the marital status difference to ANOVA. Marital status is a categorical variable, and the printed statistic for it is a chi-square value (10.92), which the Methods do not name. This attribution is recorded as a discrepancy and is not counted.

Discrepancies observed but not counted.

1. Figure 4 panel labels. The Figure 4 legend assigns panel A to AID versus HC and panel B to CID versus HC. The Results text cites Figure 4A for the CID correlations and Figure 4B for the AID correlations. This is a labeling discrepancy and is not counted.

2. Partial correlation sample sizes. The partial Spearman coefficients in the Results do not state the sample used. As an approximation only, using the Pearson t distribution with df = n - 2 - 5 covariates (the paper's df is not stated), the CID coefficient r = 0.49 (PSQI, printed P < 0.001) gives p = 0.0038 for n = 38 and p = 0.00001 for n = 76 (CID plus HC). The CID coefficient r = -0.27 (Faecalibacterium with IL-1 beta, printed P = 0.02) gives p = 0.129 for n = 38 and p = 0.023 for n = 76. The AID coefficient r = 0.48 (PSQI, printed P < 0.001) gives p = 0.070 for n = 20 and p = 0.00028 for n = 58 (AID plus HC). Under the n = 38 reading, the CID Faecalibacterium result would not be significant at the printed level. These rows were not sealed and carry no verdict.

3. Non-recomputable tests. The alpha-diversity Wilcoxon P values (Chao1 P = 0.017, ACE P = 0.056, Sobs P = 0.051), the PERMANOVA P values, the MANCOVA cytokine P values, and the random-forest AUC values cannot be recomputed without raw data, which are not in the cache.

4. Genus counts. The Results report five genera differing between CID and HC and two between AID and HC, and the summary states seven genera in total. The two lists do not overlap, so the total is consistent. This is a count-only consistency and is not counted.

5. AUC intervals. The AID interval (87.5%, 95% CI 78.7 to 96.3) is symmetric about the point estimate. No kernel check applies.

## Limitations & Scope of Verdict

Scope. This audit covers the arithmetic internal to Table 1: the group-size reconciliation and printed percentages of five categorical blocks (four sealed), the derived chi-square and ANOVA values, and the derived F values for the continuous rows. Rows run: five. Rows sealed: four (one finding, three REPRODUCED_CLEAN). Rows released: none. The findings are limited to the arithmetic of the printed numbers.

Not in scope. Microbiome sequencing and bioinformatic processing, alpha and beta diversity, random-forest classification, the partial correlations (not sealed), the cytokine MANCOVA results, figure values, supplementary figures S1 and S2 (not in the cache), and raw data (not available). No verdict is given on the study's causal or diagnostic claims. The authors' own limitations (single center, cross-sectional design, possible medication and lifestyle confounding) are reported as stated and were not audited.

Verdict. FINDING_CONFIRMED, with one confirmed table-arithmetic defect (CONTINGENCY_MARGIN_IMPOSSIBILITY in the marital status block, severity tier2_table_arithmetic) and headline impact assessed as does_not_affect_headline. The defect is a single printed percentage. The other printed counts, group reconciliations, and percentages in the five audited blocks reproduce.
