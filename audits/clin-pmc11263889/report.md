# Audit Report: A Novel mHealth App for Smokers Living With HIV Who Are Ambivalent About Quitting Smoking: Formative Research and Randomized Feasibility Study.

- Work ID: `clin-pmc11263889`
- Track: `clinical-trials`
- DOI: `10.2196/58063`
- PMCID: `PMC11263889`
- Journal: JMIR formative research

## Target Work & Canonical Source Anchors

This audit covers the phase 2 randomized pilot reported in PMC11263889 (JMIR Formative Research, published 2024-07-08). The study randomized people living with HIV who smoke to a standard-care control app or an experimental app, and it is registered as NCT05339659. The two anchored sources are the canonical JATS XML record (`pmc_pmc11263889`) and the ClinicalTrials.gov JSON record (`ctgov_nct05339659`). Their SHA-256 digests are recorded in `source_snapshot.json`.

The analyzed sample is 19 participants, with 7 in the control arm and 12 in the experimental arm. The text describes 23 people as consented and randomized, and it defines the analyzed set as a modified intent-to-treat group. The phase 1 interview study (n=8) was not audited as a set of checks, because its figures are descriptive percentages without a recomputable test. The supplementary file listed in the precheck was not parsed.

The study was not powered for statistical significance, and the authors describe all results as suggestive. The audit therefore evaluates arithmetic consistency of the printed numbers only.

## Audited Claims & Verbatim Quotes

The Table 1 header reads "Overall (N=19) Control (n=7) Experimental (n=12)". The age row reads "Age (y), mean (SD) 49.3 (11.6) 48.9 (10.7) 49.6 (12.5)". The cigarettes-per-day row reads "Cigarettes per day, mean (SD) 11.3 (4.6) 10.3 (3.5) 11.9 (5.2)". The text states that "Demographic characteristics of the final analytic sample (n=19) are presented in Table 1".

The methods sentence that defines the analyzed set reads "Additional phase 2 analyses used an a priori defined modified intent-to-treat approach and were limited to randomized participants who installed the app and who were not". This sentence is the methods quote used for each check.

Three claims were audited by recomputation: the arm-level denominators of Table 1, the Table 1 counts and percentages, and the raw age and cigarettes-per-day means with their SDs. Table 2 risk differences and Table 3 counts were also recomputed, and their outcomes are reported below as discrepancies, not as checks.

## Deterministic Forensic Verification

Three checks were run and each returned REPRODUCED_CLEAN.

- chk-1 (`supplement_conservation`, denominator_conservation): the main-text n of 19 was compared with arm counts 7 and 12, with 0 declared missing or excluded. The supplement sum is 19 and the discrepancy is 0.
- chk-2 (`table_ratio_and_subgroup`, subgroup_weighted_mean_conservation, age): the arm-weighted mean is 49.342 against a printed 49.3, a gap of 0.042 inside the 0.05 half-unit tolerance. The arm-based pooled SD range is 11.516 to 11.616, which contains the printed 11.6.
- chk-3 (`table_ratio_and_subgroup`, subgroup_weighted_mean_conservation, cigarettes per day): the arm-weighted mean is 11.311 against a printed 11.3, a gap of 0.011. The pooled SD range is 4.552 to 4.664, which contains the printed 4.6.

Values in these checks are printed in Table 1 (counts, means, SDs). The implied weighted means and SD ranges are derived by the kernel from those printed values. No value was read from a figure image.

Additional recomputation, not counted as checks: all 14 count rows of Table 1 sum to the overall column, and 41 of 42 printed percentage cells reproduce under their printed denominators. The remaining cell is discussed below. The Table 3 completion counts reproduce on n=12 in all 20 cells. The retention figures in the text reproduce: 14/19 = 74 percent, 6/7 = 86 percent, and 8/12 = 67 percent. The Table 2 risk differences reproduce to three decimals for the seven rows that use the experimental n=11 stated in footnote a.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram shows the three-step path from the canonical source, through the kernel checks, to the verdict. Both mean checks are sensitive only at the tolerance the kernel defines: a row is flagged when the derived and printed values differ by more than two half-units. For the age row the flag threshold is 0.1 and the observed gap is 0.042. For the cigarettes-per-day row the threshold is 0.1 and the observed gap is 0.011. Neither row would be flagged.

Two Table 2 cells would be flagged if the printed denominators were replaced by the footnote denominators. For the cigarette-tracker row, the printed risk difference of 0.130 equals 3/11 minus 1/7 (0.1299), while the printed 25 percent corresponds to 3/12. Using n=12 gives 0.107, which differs from the printed value by 0.023, far above the 0.001 tolerance. For the Call Now row, the printed 8 percent and risk difference of 0.083 correspond to 1/12. Using the footnote n=11 gives 9.1 percent and 0.091, a difference of 0.008, also above the tolerance. These two rows are recorded as discrepancies, because each mismatch disappears under the other plausible denominator.

No counterfactual value was needed to reproduce a printed figure, because every counted check reproduces.

## Falsification Checks & Alternative Explanations

The Table 2 row discrepancies are the main alternative explanation considered. The paper's footnote states n=11 for the experimental arm except for the cigarette-tracker item, which it gives as n=12. The printed percentages and risk differences follow different denominators in those two rows. Because the mismatch disappears under another denominator the paper itself states, it is not counted as a finding.

The text contains a recruitment count that does not sum to the stated total. The sentence reports 9 from KP, 9 from ResearchMatch, 1 from an advertisement, and 3 from flyers, which sums to 22, while the stated total is 23. The printed percentages (39, 39, 4, and 13) reproduce on 23. A single unlisted source is one possible reading. This is a one-person count difference, and no other cell contradicts it, so it is recorded and not counted.

Several text percentages use mixed rounding. The text prints 7/8 as 87 percent (exact 87.5), and 3/8 as 37 percent (exact 37.5), while it prints 5/8 as 63 percent (exact 62.5). This is a printed-truncation pattern and is not counted.

The Table 1 male overall cell prints 90 percent, while 17/19 is 89.47 percent. The printed value misses its rounding interval by 0.03 point, below the 0.2-point threshold, and is not counted.

The employed and household income rows state missing responses in footnote a, yet their overall percentages use N=19. The printed percentages reproduce on that convention. A denominator of 18 would give different values, so this is a stated convention rather than a conflict, and it is not counted.

The adjusted mean differences and their confidence intervals in the text were not recomputed, because the covariates are not reported. The method used for the exact confidence intervals on the Table 2 risk differences is not stated, so those intervals were not recomputed. No duplicated rows were found in Tables 1 through 3.

The precheck flagged a post-completion registry update, 317 days after the primary completion date. A registry comparison was not run as a check, and this flag is not treated as a finding.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the three recomputed checks: the Table 1 arm-level denominator reconciliation, and the weighted means and pooled SD ranges for age and cigarettes per day. It does not assess the efficacy or feasibility conclusions of the trial, and it makes no claim about the study's statistical power, which the authors state was not achieved.

Not audited: adjusted estimates and their confidence intervals, confidence intervals for risk differences (method unstated), the phase 1 interview percentages, and the supplementary file. The Table 2 and Table 3 recomputations are reported descriptively and are not part of the verdict. The discrepancies listed above did not meet the defect criteria and do not change the verdict. They are reported so that a reader can inspect them against the printed tables.
