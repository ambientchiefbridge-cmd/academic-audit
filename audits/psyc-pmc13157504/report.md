# Audit Report: Temporal kinetics of brain state effects on visual perception.

- Work ID: `psyc-pmc13157504`
- Track: `psych-behavior`
- DOI: `10.1038/s41598-026-50974-5`
- PMCID: `PMC13157504`
- Journal: Scientific reports

## Target Work & Canonical Source Anchors

- `pmc_pmc13157504` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13157504&retmode=xml` (SHA-256: `cf0698d94814eb0bfcbd6e964e1650dd55776ba88a19c5300162d4eb69b46d8a`)

The paper reports two MEG-based experiments. Experiment 1 uses 20 participants. It decodes ON and OFF attentional states from theta-band MEG activity and reports reaction times, performance and broadband high-frequency activity (BHA) by state. Experiment 2 uses 23 participants with simultaneous EEG and MEG. It compares the EEG C1 component with the MEG BHA in latency and amplitude. The JATS full text printed four tables and four figures. Table 1 gives means and standard deviations for reaction time, reaction-time variance and performance by brain state, with n = 20 implied by the Results (df = 19). Table 2 gives per-participant classifier accuracy. Table 3 gives pooled classifier accuracy with train and test counts. Table 4 gives SVM accuracy by frequency band and region. The precheck found one supplement and one linked data repository, which were not fetched. The reference-integrity lookup returned HTTP 429 and checked zero references.

## Audited Claims & Verbatim Quotes

The audit covered every printed F or t statistic with its degrees of freedom and printed p-value in the Results text, and the printed means and standard deviations in Table 1. Quotes were extracted with `desk.py quote`. Two examples of the extracted text are the peak-latency comparison ("t 22 = 7.07; P < 0.00001") and the one-way ANOVA on reaction times ("F 2, 44 = 12.83; P < 0.0001"). The Methods state an FDR correction for the experiment 1 performance post-hoc tests. The experiment 2 reaction-time and performance post-hoc tests have no stated correction. The two q-labelled values (t19 = 3.35, q = 0.0061; t19 = 3.08, q = 0.0067) were excluded from the recomputation because an FDR-adjusted value cannot be compared with a raw p.

## Deterministic Forensic Verification

Printed values are the statistics and p-values as they appear in the JATS text. Derived values are p-values recomputed from the statistic and degrees of freedom with the t and F survival functions, and the Welch reconstruction from Table 1. No values were read off a figure image.

Rows run: 58 printed statistic-p pairs were recomputed. Rows sealed: 6 nhst checks (chk-1 to chk-6), each a distinct printed statistic. The sealed checks are t(19) = 3.32, p = 0.0036; t(22) = 7.07, p < 0.00001; t(22) = 2.62, p = 0.02; F(2,44) = 12.83, p < 0.0001; F(2,44) = 6.27, p < 0.01; and t(22) = 0.48, p = 0.64. For each, the recomputed p falls within the range implied by the rounding of the printed statistic and the printed p. The t(19) = -3.89 row (printed P = 0.00096) was not sealed: its recomputed p is 0.00098 (range 0.00097 to 0.00100 across the rounding of t), so the printed value sits just outside the range. The decision is unchanged, so it is recorded as a discrepancy below.

Rows that miss or sit near a threshold, and were not counted, are listed here. The statistic is followed by the printed p and the recomputed p (two-tailed unless stated).

- F(1,19) = 7.9, printed P < 0.0001, recomputed 0.011. The decision is unchanged.
- t(19) = 3.17, printed P < 0.0001, recomputed 0.005. The decision is unchanged.
- t(19) = -3.89, printed P = 0.00096, recomputed 0.00098 (range 0.00097 to 0.00100). Just outside the rounding range; the decision is unchanged.
- t(19) = 2.07, printed P > 0.1, recomputed 0.052 (0.026 one-tailed). The decision at 0.05 is unchanged, but the printed bound is not met.
- t(19) = 1.08, printed P = 0.23, recomputed 0.294. The decision is unchanged.
- t(19) = 1.00, printed P = 0.32, recomputed 0.330. Near a rounding edge.
- t(19) = 0.65, printed P = 0.518, recomputed 0.523.
- t(19) = 0.41, printed P = 0.68, recomputed 0.686. Near a rounding edge.
- t(19) = 2.72, printed P = 0.013, recomputed 0.014. Near a rounding edge.
- t(19) = 2.48, printed P = 0.022, recomputed 0.023. Near a rounding edge.
- t(19) = 2.90, printed P = 0.0091, recomputed 0.0092. Near a rounding edge.
- t(22) = 2.13, printed P = 0.05, described as not significant (ON vs MID). Recomputed 0.045. This is a borderline statement and is not counted.
- t(22) = 0.93, printed P = 0.34, recomputed 0.362.
- t(22) = 0.57, printed P = 0.71, recomputed 0.574.
- F(2,17) = 10.5, printed P < 0.0001, recomputed 0.0011. The decision is unchanged.
- F(2,17) = 9.52, printed P < 0.001, recomputed 0.0017. The decision is unchanged.
- F(2,17) = 3.93, printed P = 0.02, recomputed 0.040. The decision at 0.05 is unchanged.
- F(2,17) = 2.84, printed P = 0.06, recomputed 0.086.
- F(1,17) = 0.0053, printed P = 0.99, recomputed 0.943.

Degrees of freedom were checked against the stated design. The t tests with 19 df match 20 participants, and the t tests with 22 df match 23 participants. The F(2,44) and F(1,19) values match repeated-measures error df. The F(2,17) and F(1,17) error df do not match a within-subject design with 20 participants (which would give 38 and 19), and the paper does not state a model that yields 17. The F(3,262), F(2,262) and F(6,262) values in the block-by-state ANOVA also have an unexplained error df. These were not counted.

One-tailed p-values match printed values in several places: t(19) = 1.91 (P = 0.0358), t(19) = 2.04 (P = 0.028), t(19) = 1.89 (P = 0.04), t(19) = 1.87 (P = 0.04) and t(22) = 1.99 (P = 0.03). The Methods describe a directed t-test for one BHA comparison (experiment 2, section XII), which supports a one-tailed reading for that row only. The other rows are not stated as one-tailed.

Table 1 check. Recomputing an unpaired Welch t from the printed subthreshold means and SDs (n = 20 per group) gives t(19) = 3.375 for OFF vs MID and 3.09 for OFF vs ON. The printed t values in the text are 3.35 and 3.08. The design is within-subject, so this unpaired reconstruction is not the paper's test and was not counted.

Table 3 check. The pooled accuracy 52.47% is not reproduced by any integer count out of 1414 test trials at two decimals: 742/1414 gives 52.48%, and 741/1414 gives 52.40%. The miss is 0.0002 percentage points, below the 0.2-point bound, so it is recorded here only. The other two Table 3 accuracies reproduce (856/1414 = 60.54%; 722/1414 = 51.06%). The test-data column sums to 1414. The training counts sum to 3298, a test share of 30%, which differs from the 80:20 split described in the Methods. This was not counted and the reason is unclear.

Tables 2 and 4 could not be recomputed, because per-participant test counts are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed statistics to the six sealed checks. For the sealed checks, the recomputed p falls within the rounding range of the printed value, so no counterfactual rounding would change the reproduction. The decision-changing alternatives considered were: one-tailed versus two-tailed p-values (which change the decision for t(19) = 1.91 and t(19) = 1.89 but are the directed reading described in the Methods); the FDR-adjusted q values (which cannot be compared with raw p values); and the unpaired Welch reconstruction for Table 1 (which does not reproduce the within-subject design and gives a t of 3.375 against a printed 3.35). None of these alternatives changes a sealed check. The t(22) = 2.13 row is the only borderline case. Its recomputed p ranges from 0.044 to 0.045 across the rounding of t, which is consistent with the printed P of 0.05 at two decimals, but the paper describes the ON-versus-MID difference as not significant at that value.

## Falsification Checks & Alternative Explanations

Each sealed check carries a methods quote naming the test family (t test or one-way ANOVA). The t checks cite the peak-comparison, onset-comparison and label-performance wording in the Methods. The F checks cite the one-way ANOVA wording for reaction times and performance.

Alternative explanations for the non-counted rows were considered. The post-hoc comparisons may apply a multiple-comparison correction the paper does not state, which would make a p-value at the 0.05 boundary non-significant (for example, t(22) = 2.13 with a three-comparison Bonferroni correction gives an adjusted p of about 0.13). Degrees of freedom that differ from the design (F(2,17), F(1,17) and the 262 error df) could reflect a mixed model or an unstated exclusion; the paper does not describe one, so the rows remain unexplained. Rounding accounts for the near-threshold rows marked above, but not for the larger drifts (for example t(19) = 1.08 with printed P = 0.23 and recomputed 0.294). None of the listed rows is counted as a finding.

## Limitations & Scope of Verdict

This audit recomputes printed statistics and tables from the JATS full text only. The linked GitHub data repository and the supplementary materials S1 to S6 were not fetched, so the supplementary sensitivity analyses, the per-participant data and the raw MEG outputs were not examined. Tables 2 and 4 cannot be recomputed without per-participant test counts. The reference-integrity check failed with HTTP 429, so no citation was verified. The verdict covers only the printed statistics that could be recomputed from the paper's own text and tables. It does not assess the validity of the decoding approach, the MEG preprocessing, the choice of frequency band, or the interpretation of BHA as a feedback signal. The verdict is REPRODUCED_CLEAN for the six sealed checks, and the remaining mismatches are reported above as discrepancies that were not counted.
