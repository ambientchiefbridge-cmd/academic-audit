# Audit Report: A language network in the individualized functional connectomes of 1199 human brains doing arbitrary tasks.

- Work ID: `psyc-pmc13473096`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-026-75745-8`
- PMCID: `PMC13473096`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

- `pmc_pmc13473096` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13473096&retmode=xml` (SHA-256: `c801ac3cd14518bb538920f333be2d23ca7f8e730b8254a7a981be02d87deca0`)

The paper reports individualized functional connectomics (iFC) of 1,957 fMRI scanning sessions from 1,199 individuals, with two printed tables (Table 1, scanner acquisition parameters and run counts; Table 2, sample counts per contrast) and five figures. The audit used the cached JATS XML only. Figures were read as printed and were not digitized. The supplementary information, the source data file, and the code repositories linked in the article (a figshare deposit and two GitHub repositories) were not retrieved, so no value was checked against them. The audit covers the printed statistics and counts in the text and tables.

## Audited Claims & Verbatim Quotes

The Figure 5 reanalysis paragraph reports two unpaired two-tailed t-test comparisons. Both are quoted from the results section of the JATS XML:

- "unpaired 2-tail t -test: t 378 = 5.1, p < 0.001, mean = 0.60, 95% CI = 0.037–0.084" (comparison with the anatomical group-level parcels).
- "unpaired 2-tail t -test: t 378 = 2.4, p = 0.02, mean = 0.39, 95% CI = 0.007–0.70" (comparison with task-based localization).

The between-individual variation paragraph of the Methods reads "correlation with all the other 1998 participants". The Figure 4 caption describes the same comparison as "each participant with all the others ( n = 1957, between)".

The Methods section states the participant composition: "The gender distribution of our final sample was 1120 females, 836 males, and one not reported." The Methods also state: "Participant age and gender were provided by self-report." The Results state: "recorded from a total participant population of 1199 individuals". Table 2 is captioned "Number of samples collected for each of our key contrasts" and its first numeric column is headed "N participants".

## Deterministic Forensic Verification

Kernel rows run: 3 (both Figure 5 comparisons, `regression_consistency` with the printed t, mean and interval, and one participant count, `claim_consistency`). Kernel rows passing: 0. Kernel rows sealed as failing: 3.

Row 1 (t 378 = 5.1, mean 0.60, 95% CI 0.037 to 0.084). The printed point estimate lies outside its printed interval. The kernel returns `REGRESSION_CI_STAT_IMPOSSIBILITY` with two anomalies: `point_estimate_outside_ci`, and `ci_se_algebraic_mismatch` with an expected interval of 0.3687 to 0.8313 at the printed values. Over the half-unit rounding bounds of the mean (0.595 to 0.605) and t (5.05 to 5.15), the expected interval is about 0.363 to 0.374 for the lower limit and 0.822 to 0.841 for the upper limit. The printed interval (0.037 to 0.084) is not consistent with the printed mean and t.

Row 2 (t 378 = 2.4, mean 0.39, 95% CI 0.007 to 0.70, p = 0.02). The kernel returns `REGRESSION_CI_STAT_IMPOSSIBILITY` with one anomaly, `ci_se_algebraic_mismatch`: the expected interval is 0.0705 to 0.7095, and the printed lower limit is 0.007. Over the rounding bounds of the mean and t, the expected lower limit lies between 0.0629 and 0.0780. The upper limit 0.70 is consistent. The printed p = 0.02 is consistent with t = 2.4 at df 378 (two-sided p 0.0169; 0.0147 to 0.0193 over the rounding bounds of t).

Row 3 (participant count). The between-individual method averages sessions within a person and then compares each participant with "all the other 1998 participants". The paper states a population of 1199 individuals, which would leave 1198 others. The kernel returns `CLAIM_CONSISTENCY_MISMATCH`: the gap is 799 against a tolerance of 1, and that tolerance already covers the one-person offset in "others". The session count of 1,957 does not match 1998 either.

Recomputed p values that pass (not sealed, because they re-express the same printed statistics as rows 1 and 2): t 378 = 2.4 gives two-sided p 0.0169, which prints as 0.02; t 378 = 5.1 gives two-sided p about 5.4e-7, consistent with the printed p < 0.001.

Table 2 subset cells (printed subset counts against their stated totals): the "out of 53" column (8 numeric cells, maximum 53), the "out of 100 sessions" column (7 numeric cells, maximum 97), and the "out of 189 sessions" column (7 numeric cells, maximum 189) were checked. All 22 numeric cells are at or below their totals. These are inequality checks only and are not substantive.

Timing statements, recomputed at TR = 2 s: 1854 TRs gives 3,708 s, about 1.03 h, consistent with "about an hour". 9,311 TRs gives 18,622 s, about 5.2 h, consistent with "at least 5 h" for the 50-run subset.

Not sealed (listed with reasons): the gender counts sum to 1957 (1120 + 836 + 1), which equals the session count, while the paper describes the counts as participant self-report for a population of 1199 individuals. The sum would be 1199 if the counts were per participant, so the unit is not determinable from the paper; the gap is 758. Table 2's first numeric column (1899, 1750, 805, 481, 299, 508, 219, 35) is headed "N participants", but the caption says "samples", and the values exceed 1199 for the reading contrast; the paper does not resolve which unit is meant. Table 1 prints three run counts (42,277, 8,753 and 5,330; total 56,360) with no printed total, so no sum can be tested. The within-individual n of 305 participants and the per-session counts behind it are not printed, so that statement cannot be tested here. The LI values (0.61 and 0.60 with SEM 0.01) and the z(r) mean of 0.39 with SEM 0.01 are printed without per-session data and were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For row 1, the printed interval and t are consistent with a mean of 0.060 in place of 0.60. The midpoint of 0.037 and 0.084 is 0.0605. The implied standard error is 0.01195 from the printed interval, which gives a t of 5.02 for a mean of 0.060. Over the rounding bounds of the mean (0.0595 to 0.0605) and the interval limits (plus or minus 0.0005), the implied t ranges from 4.88 to 5.17, which contains the printed 5.1. The kernel returns `REPRODUCED_CLEAN` for a mean of 0.060. The paper does not say which value was intended, so the sealed row uses the printed value, 0.60. The one-place decimal shift is a reading of the printed values, not a conclusion about the authors.

For row 2, no degrees of freedom reproduces both the printed lower limit and the printed p under a symmetric interval. A df of about 7.1 gives a lower limit of 0.007 and a two-sided p of about 0.047. A df of 378 gives p = 0.0169 and a lower limit of 0.0705. The printed lower limit would be consistent with 0.07 in place of 0.007: the kernel returns `REPRODUCED_CLEAN` for that value.

Sensitivity of the verdict to these readings: both Figure 5 rows show a direction and significance that do not change. Row 1 remains significant at p < 0.001 and positive under either value. Row 2 remains positive and significant at p < 0.05 at df 378. The headline impact is recorded as `does_not_affect_headline` because the two Figure 5 rows are secondary reanalysis statistics that the earlier network results do not use, and the third row is a count in a method description. Row 3 would agree with the population if 1998 were 1198; the paper does not say which was intended.

## Falsification Checks & Alternative Explanations

Alternative 1, a decimal-place error in the printed mean of row 1: the printed interval and t support 0.060, and the kernel passes at that value. This reading is not ruled out by the paper, and it is recorded here. Both readings leave the interval containment failure as printed. The sealed row is the printed value.

Alternative 2, the reference distribution or degrees of freedom of row 1: a normal reference gives an expected interval of 0.3694 to 0.8306; df 5 gives 0.2976 to 0.9024; df 1000 gives 0.3691 to 0.8309. All three leave the containment failure in place, so no df choice reproduces the printed interval.

Alternative 3, the reference distribution or degrees of freedom of row 2: a normal reference gives an expected lower limit of 0.0715. Scanning df from 1 to 1,000,000, no df gives both the printed lower limit 0.007 and p near 0.02 within rounding: the df that matches the lower limit (about 7.1) gives p about 0.047, and df 378 gives a lower limit of 0.0705.

Alternative 4, a different interval method: the paper names an unpaired two-tailed t-test and no other interval or correction for these comparisons. A percentile bootstrap interval would be asymmetric and would explain a lower limit that differs from the symmetric one, but the paper does not state one, so it is not treated as a stated alternative.

Alternative 5, sessions in place of people for row 3: the method paragraph averages across sessions "when the same person participated in multiple sessions", so its unit is the person. Counting sessions would leave 1,956 others, not 1998.

Not sealed, with reasons: the gender row (unit not stated, see the deterministic section), the Table 2 participant column (caption says samples; header says participants), and the Table 1 run counts (no printed total). These are reported above and are not sealed because the paper does not state the unit or total that a kernel would test against.

## Limitations & Scope of Verdict

The verdict covers the printed statistics in the Figure 5 reanalysis paragraph, the participant count in the between-individual method, and the printed counts in Tables 1 and 2 and the participant paragraphs. It does not cover the neuroimaging pipeline, the parcellation results, or the figures, which were not digitized. No underlying per-session data, the source data file, or the code repositories were retrieved, so the sealed rows are checked only against the printed values. Whether the printed interval or the printed mean was intended cannot be determined from the article alone. The verdict is a statement about internal consistency of the printed numbers, not about the validity of the method or the conclusions of the paper.
