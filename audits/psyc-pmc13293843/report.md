# Audit Report: Mood changes of children and adolescents in dance classes: a prospective repeated-measures study.

- Work ID: `psyc-pmc13293843`
- Track: `psych-behavior`
- DOI: `10.3389/fpsyg.2026.1719704`
- PMCID: `PMC13293843`
- Journal: Frontiers in psychology

## Target Work & Canonical Source Anchors

The audit uses one canonical source, `pmc_pmc13293843` (JATS XML, `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13293843&retmode=xml`, SHA-256 `00e3c2a85e00c224856b2ee6001a52291dfb3dd664aafd6e07b4909df8df38f8`). The paper reports a prospective repeated-measures study of 256 children and adolescents aged 5 to 17 at four dance studio locations, with 4,224 paired pre-class and post-class mood ratings. The editorial metadata in the source gives received 2025-10-06, accepted 2026-05-11, and published 2026-06-11. Enrollment is printed in the text: 753 students enrolled, 534 eligible, 261 consented, five later withdrew, leaving 256 analysed. The source contains one table (Table 1, a multilevel model comparison) and eleven figures. No figure image was used to derive any number in this report. The source lists a data deposit (a GitHub repository, `phenlab/dance-mood-replication`); it was not retrieved, and no check depends on it.

## Audited Claims & Verbatim Quotes

Each quote below was copied from `python tools/desk.py quote` output for this work.

1. Session-level paired test: "The session-level paired t -test was significant, t (4223) = 17.53, p < 0.001, Cohen’s d = 0.27, 95% CI [0.299, 0.374]."
2. Per-student paired test: "The paired t -test was significant, t (255) = 6.91, p < 0.001, Cohen’s d _z = 0.43."
3. Overall convergent correlation: "Convergent validity between the emoji scale and PANAS-C Positive Affect was significant ( r = 0.19, p = 0.011, n = 175)"
4. Frequency-stratified correlations: "1-3/week ( n = 132, r = 0.17, p = 0.048), 4-6/week ( n = 25, r = 0.51, p = 0.010), and 7+/week ( n = 18, r = 0.29, p = 0.237)."
5. Subgroup sizes in the Discussion: "the small subgroup sizes (particularly n = 23 and n = 26 for the higher-frequency cohorts) limit the precision of these stratified estimates."
6. Time-of-day counts: the figure caption gives "morning (before 12:00 p.m., n = 201)"; the Results text gives "morning moderate (0.31, n = 202)".
7. Estimation method: "estimated via restricted maximum likelihood using lme4"
8. Table 1, model M2: "M2 + Frequency cohort 1,338 1,375 0.088 0.390 p = 1.0 vs. M1"
9. Enrollment and consent: "Of these, 534 students were between the ages of 5 and 17 and met the eligibility criteria for research participation." and "261 provided both parental consent and child assent, which means 48.9 percent of the eligible population took part in the study."

## Deterministic Forensic Verification

Four `nhst` checks were run. Each recomputes an exact two-sided p-value from a printed t or r statistic and its degrees of freedom (for r, the kernel uses df = n - 2). The printed p-values are compared with the recomputed values at the printed precision.

- chk-1-session-t: t = 17.53, df = 4223, printed p < 0.001. Recomputed p is about 1.8e-66 (printed-value computation). Expected kernel verdict: REPRODUCED_CLEAN.
- chk-2-student-t: t = 6.91, df = 255, printed p < 0.001. Recomputed p is about 3.9e-11. Expected kernel verdict: REPRODUCED_CLEAN.
- chk-3-overall-r: r = 0.19, n = 175 (df = 173), printed p = 0.011. Recomputed p at the printed r is 0.0118. Expected kernel verdict: REPRODUCED_CLEAN, because the difference is below the kernel's drift threshold and the significance decision is unchanged.
- chk-4-4to6-r: r = 0.51, n = 25 (df = 23), printed p = 0.010. Recomputed p at the printed r is 0.0092 (derived). A printed p of 0.010 is reproduced for r from about 0.5050 to 0.5082 (derived), which lies inside the rounding interval of the printed r, so the pair is consistent within rounding. Expected kernel verdict: REPRODUCED_CLEAN.

Arithmetic derived from printed values (computed in Python, not separately printed by the paper):

- Session-level standard error is 1.25 / sqrt(4224) = 0.01923. The printed CI centre, (0.299 + 0.374) / 2 = 0.3365, gives t = 17.50. Across the printed SD range 1.245 to 1.255 the t value runs from 17.43 to 17.57, which contains the printed 17.53. The printed d = 0.27 matches 0.3365 / 1.25 = 0.269 and 17.53 / sqrt(4224) = 0.270. The CI half-width at df 4223 is 0.0376, which matches the printed interval.
- Per-student d_z = 6.91 / sqrt(256) = 0.432, which rounds to the printed 0.43. The 95% CI from 0.28 plus or minus 1.969 times 0.0405 is 0.200 to 0.360, matching the printed [0.20, 0.36].
- Sessions per student: 4224 / 256 = 16.5, matching the printed M = 16.5. Frequency cohorts sum to 4,224 sessions (1,654 + 624 + 1,946) and 256 students (199 + 29 + 28).
- Consent: 261 / 534 = 48.88 percent, which rounds to the printed 48.9. Five withdrawals are 1.9 percent of 261 (below the stated 2 percent), and 261 - 5 = 256.
- Ceiling rate: 0.288 times 4,059 is about 1,169 post-class ratings. Integer counts from 1,167 to 1,171 round to 28.8 percent.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism concerns the nesting of 4,224 sessions within 256 students. The session-level t statistic uses df = 4223, while the Methods state that "observations were not independent". Using the printed null-model ICC of 0.432 as a proxy, the design effect is 1 + (16.5 - 1) x 0.432 = 7.70, the effective sample is about 549, and the t statistic becomes about 6.32 with a two-sided p of about 5.5e-10. These are derived sensitivity values. The ICC was estimated for post-class mood rather than for the change score, so the proxy is uncertain. The per-student test (t = 6.91, df = 255) already uses one observation per student, and it is significant.

Rounding bounds were computed for the correlations. For the 1-3/week cohort (n = 132), the printed p = 0.048 is reproduced only for r between 0.17208 and 0.17284, and the printed r = 0.17 at that n gives p = 0.0513. The significance boundary (p = 0.05) falls at r = 0.17096, which lies inside the printed rounding interval [0.165, 0.175). The printed values therefore cannot settle whether that cohort's correlation is significant. This case is reported and not counted.

## Falsification Checks & Alternative Explanations

Alternative explanations were tested against the printed values.

- Rounding of r for the 1-3/week cohort: the kernel run at the printed r = 0.17 reports a decision flip at alpha = 0.05 (recomputed p 0.0513 against printed 0.048). The printed p is consistent with an unrounded r of 0.1721 to 0.1728, which also rounds to 0.17. The flag is therefore not counted as a defect.
- Rounding of r for the 7+/week cohort (n = 18, df = 16): the printed r = 0.29 gives p = 0.2431 against printed 0.237, a difference of 0.006. Across the rounding interval [0.285, 0.295) the p range is 0.2347 to 0.2517, which contains 0.237. Not counted.
- Rounding of r for the overall negative-direction check (r = -0.06, n = 175, printed p = 0.422): the printed r gives 0.4303. Across the rounding interval [-0.065, -0.055] the p range is 0.3928 to 0.4697, which contains 0.422. Not counted. This value was not included as a kernel check because the kernel does not model rounding of r.
- Table 1, M1 to M2: AIC rises from 1,331 to 1,338 when the frequency cohort is added, and the printed LR p is 1.0. The Methods state restricted maximum likelihood. Under REML, AIC and likelihood-ratio comparisons across different fixed-effect structures are not valid, so this is not counted as a defect. The M3 row uses listwise deletion, so its AIC is not comparable with M2.
- Percentage improvement: the printed means give (5.73 - 5.39) / 5.39 = 6.31 percent, and the CI centre gives 6.24 percent. The rounding range from the printed means is 6.12 to 6.50 percent, which contains the printed 6.2. Consistent within rounding, not counted.
- Joy-maintenance and joy-loss percentages (58.9, 16.7, 61.9, 13.5, 76.8, 10.2 percent): the paper prints no per-category counts, so these cannot be recomputed. Each printed percentage corresponds to an integer count in the range shown for its cohort (for example, 974 or 975 of 1,654 sessions), but no count was verified. Not counted.

Discrepancies seen in the text and not counted:

- Subgroup sizes: the Discussion gives n = 23 and n = 26 for the higher-frequency cohorts, while the Results give n = 25 (4-6/week) and n = 18 (7+/week).
- Morning sessions: the figure caption gives n = 201 and the Results text gives n = 202. With 201, the three time-of-day groups sum to 4,223 rather than 4,224.
- Analytic sample: Methods and Table 1 give 4,059 sessions from 251 students after listwise deletion and exclusion of rare class types, while the paired tests and frequency cohorts use 4,224 sessions from 256 students. The exclusions are disclosed, so this is not counted as a defect.

## Limitations & Scope of Verdict

REPRODUCED_CLEAN here means only that four printed test statistics recompute to their printed p-values at printed precision. It does not validate the study design, the effect sizes as descriptions of a benefit, the measurement properties of the single-item emoji scale, or the multilevel model coefficients, which cannot be recomputed from printed values. The independence assumption of the session-level test is a design question described in the mechanism section and is not resolved by this check. The data deposit and any supplementary material were not retrieved; the precheck found no supplements in the source. Figure images were not used for any number. The verdict applies to the cached JATS XML at the SHA-256 recorded above. Four checks were run; the correlations whose rounding bounds are ambiguous were reported and not counted.
