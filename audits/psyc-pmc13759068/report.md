# Audit Report: Category learning drives cortical attentional gain to diagnostic dimensions of perceptual information.

- Work ID: `psyc-pmc13759068`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pbio.3004076`
- PMCID: `PMC13759068`
- Journal: PLoS biology

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC13759068, retrieved from the NCBI efetch endpoint and recorded in `source_snapshot.json` as `pmc_pmc13759068` (`jats_xml`, SHA-256 `c8415a66ecfed94582a74f07048c59244987cadb5284101711afff128dc1c7b7`). The article reports a neuroimaging and behavioral study of auditory category learning. Its Results section (`sec002`) states that a subset of expert Alien Identity+Size participants (N = 49) who reached at least 75% two-alternative forced-choice accuracy by Day 5 returned about nine days later for a single fMRI session. The same paragraph reports four one-sample t statistics with 48 degrees of freedom, which equals N minus one for a single-group test. This audit covers only those four printed t statistics. The fMRI concordance analyses, which use regression and FDR-corrected z maps, were not recomputed because their inputs (subject-wise beta coefficients and surface maps) are not printed in the article text.

The precheck run reported zero printed tables, eight figures, five supplement entries, zero retracted references, and zero NCT identifiers. Its NHST scanner reported zero statements scanned, so the four t statements were extracted by hand with `desk.py quote`.

## Audited Claims & Verbatim Quotes

The first audited passage is the Day 1 and Day 5 behavioral result. The verified quote, as returned by `python tools/desk.py quote psyc-pmc13759068`, reads: "Overall, these experts exhibited above-chance 2AFC alien identity training performance on Day 1, t(48)=15.7, p = 7.35 x 10 -21 , with improvements from Day 1 to Day 5, t(48) = 7.82, p = 2.03 x 10 -10 , to reach near-ceiling alien identity categorization (95.5%; SE = 0.7%, Fig 3A , left panel )." This passage supplies checks 1 and 2.

The second audited passage is the 4AFC generalization result. The verified quote reads: "Among these experts, 4AFC generalization to novel exemplars exceeded chance on Day 1, t(48)=5.64, p = 4.41 x 10 -7 ; M = 68.5%, SE = 3.3%) and improved significantly from Day 1 to Day 5 (M = 87.7%, SE = 1.9%, t(48) = 6.56, p = 1.73 x 10 -8 ; Fig 3A , middle panel )." This passage supplies checks 3 and 4.

The methods statement used as the justification field is also quoted verbatim: "Significance (alpha < 0.05) was assessed using one-tailed tests, as we had a priori hypothesized a positive relationship between betas across tasks." This sentence appears in the fMRI regression methods (`sec010`), not in a methods paragraph for the behavioral t tests. The article does not state whether the four behavioral t tests are one-tailed or two-tailed. That gap is discussed in the falsification section.

Every number in this section is printed in the article. Values were not rounded or altered when quoted.

## Deterministic Forensic Verification

Four `nhst` checks were run through the forensic kernel `verify_nhst` in `tools/forensics/stat_consistency.py`, each with `test_type` t, `tails` 1, `p_operator` "=", `df1` 48, and `stated_total_n` 49 with `num_groups_or_params` 1 for the degrees-of-freedom consistency test. The p_decimals parameter was set to the precision of each printed p value (three significant figures). The kernel returned REPRODUCED_CLEAN for all four checks. Its recomputed p values were 7.71e-21 for check 1, 2.06e-10 for check 2, 4.43e-7 for check 3, and 1.74e-8 for check 4, each a one-sided tail probability computed by me with SciPy `stats.t.sf` at the printed t and 48 degrees of freedom. The kernel's `recomputed_p` field, which is rounded to eight decimal places, shows 0.0 for checks 1 and 2 and 4.4e-7 and 2e-8 for checks 3 and 4, so the kernel output is not sufficient to show the full magnitude of tiny p values.

The degrees-of-freedom test passed in all four checks. A one-sample t test on 49 participants has 48 degrees of freedom, which matches the printed df. This comparison is derived from the printed N and the printed df.

Two-sided tail probabilities were also computed by me for comparison. They are 1.54e-20 (check 1), 4.12e-10 (check 2), 8.85e-7 (check 3), and 3.48e-8 (check 4). Each is about twice the corresponding one-sided value. The ratio of two-sided to reported p is about 2.0 to 2.1 across the four statistics. Printed values are the t statistics, df, N, and reported p values. The one-sided and two-sided tail probabilities are derived values computed from the printed t statistics and df.

Rounding bounds were computed for each printed t. For 15.7 (printed to one decimal place, half-width 0.05), the one-sided tail probability lies between 6.78e-21 and 8.77e-21. For 7.82, the range is 2.03e-10 to 2.10e-10 (one-sided). For 5.64, the range is 4.35e-7 to 4.50e-7. For 6.56, the range is 1.71e-8 to 1.77e-8. In all four cases the printed p value lies inside the one-sided range derived from rounding of the printed t. In no case does the two-sided range contain the printed p value. These bounds were computed by me with SciPy and are derived values.

The kernel did not flag any decision flips at alpha 0.05, because every printed p value is far below 0.05 under either tailedness assumption. The kernel verdict therefore does not separate the one-sided and two-sided readings. The one-sided reading is the only one that reproduces the printed values to rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the recomputation path used for each check: printed t statistic and df feed a Student t survival function, the result is compared with the printed p value after rounding, and the N minus one df consistency test is run in parallel. The counterfactual question is which tailedness assumption would have reproduced each printed p value. Under the one-tailed assumption, the printed values are reproduced to rounding for all four statistics. Under the two-tailed assumption, the printed p values would have to be about half of the values that the printed t and df imply, and none of the four statistics satisfies that. A two-tailed test would have produced p values about twice as large as the printed ones, and the printed values do not match that.

The sensitivity analysis varies the printed t across its rounding interval. Across that interval, the one-sided tail probability for t = 15.7 moves between about 12 percent below and 14 percent above its central value, and it moves about 2 percent in each direction for the other three statistics. Because the printed p values sit inside these intervals, the reproduction does not depend on a particular rounding choice. The sensitivity bounds are derived by me, not printed by the article.

The kernel's absolute tolerance floor of 1e-9 in `verify_nhst` means that for p values near 1e-20 the kernel compares recomputed and reported p values only to within 1e-9 absolute. A factor-of-two difference in tiny p values therefore cannot be detected by the kernel's p_consistent flag. The kernel verdict for the two-sided reading of check 3 was REPRODUCED_CLEAN despite a p_consistent value of False, because the MINOR_NHST_DRIFT threshold is an absolute 0.005 and never triggers for p values below that. This is a limitation of the kernel as run here and is reported as a discrepancy, not counted as a finding about the paper.

## Falsification Checks & Alternative Explanations

The first alternative is that the authors used two-tailed tests and reported half the two-sided p value. Under that reading the printed p values would not match the two-sided tail probabilities computed from the printed t values, and each would be about half of the computed two-sided value. The printed values match the one-sided tail probabilities instead, so this explanation does not reproduce the numbers. It is also not stated in the article.

The second alternative is that the t statistics were computed on a different sample than N = 49, for example on a subset, which would change df. The printed df of 48 matches N minus one for N = 49, so the df test passed for all four checks. A different sample with a different N would show a df mismatch, which was not observed.

The third alternative is that the one-tailed methods sentence applies to the behavioral t tests. The quoted sentence is part of the fMRI regression methods, and the article does not say that it applies to the behavioral tests. The one-tailed reading of the four t tests is therefore an inference from the numbers. It is consistent with a directional hypothesis (above chance), which is a plausible reason for a one-tailed test, but the article does not state that reasoning.

Model adjustment was not assessed. The printed df is consistent with a one-sample t test on N = 49, which is the reading used here, but the article does not name the test. The FDR correction described in the article is attached to the regression z maps, not to these four statistics, and no multiple-comparison correction was applied in this recomputation.

## Limitations & Scope of Verdict

This audit is limited to the four printed one-sample t statistics and their p values in the Results paragraph of `sec002`. It recomputes those values from the printed t, df, and N. It does not audit the fMRI concordance analyses, the regression and FDR-corrected z maps, the figure images, the supplementary material, or the summary data hosted by the authors, because those inputs were not in the cached canonical text.

The verdict is REPRODUCED_CLEAN for the audited statistics. It is not a statement about the full study, about the fMRI results, or about whether the paper's inferences are correct. The tailedness of the behavioral tests is not stated in the article. The one-tailed reading is the only one that reproduces the printed values to rounding, and it is reported here as a derived inference, not as a stated methodological choice.

The kernel's absolute 1e-9 tolerance and the absolute 0.005 drift threshold limit what this check can detect for very small p values. Those limitations were reported above. They are properties of the verification kernel as run and do not change the reproduction result, which was also confirmed by hand with SciPy.

No sample or data were analyzed beyond the printed values. Every number in this report is either printed in the article, derived by arithmetic from printed values, or computed by SciPy from printed inputs, and the distinction is stated in each section.
