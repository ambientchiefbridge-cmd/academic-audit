# Audit Report: Effects of a high-dose 24-h infusion of tranexamic acid on death and thromboembolic events in patients with acute gastrointestinal bleeding (HALT-IT): an international randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc7306161`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)30848-5`
- PMCID: `PMC7306161`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the HALT-IT randomised placebo-controlled trial in The Lancet (DOI 10.1016/s0140-6736(20)30848-5), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc7306161`) and the ClinicalTrials.gov record NCT01658124 (`ctgov_nct01658124`), both hashed in `source_snapshot.json`.

All numerical values below are printed unless labelled as derived. Between July 4, 2013, and June 21, 2019, 12 009 patients were randomly allocated to tranexamic acid (5994) or placebo (6015). Excluding 52 patients who received neither dose and 3 lost to follow-up (with outcome data missing for 20 additional non-dosed/withdrawn exclusions), the modified intention-to-treat primary analysis included 5956 patients in the tranexamic acid group and 5981 in the placebo group (11 937 total). The JATS file contains five tables (Tables 1 to 5) and three figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Six claims were checked: Table 1 baseline sex counts (`Sex Female 2142 (36%) 2124 (35%) Male 3852 (64%) 3891 (65%)`), Table 2 primary 5-day bleeding death counts (`Death due to bleeding within 5 days 222 (3·7%) 226 (3·8%) 0·99 (0·82-1·18)`), ClinicalTrials.gov registration (`NCT01658124`), and three risk ratios with 95% confidence intervals (`0·99 (0·82-1·18)` for 5-day bleeding death, `1·85 (1·15 to 2·98)` for venous thromboembolic events, and `1·73 (1·03 to 2·93)` for seizures).

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (`contingency`): Tranexamic acid sex counts (2142 female, 3852 male) sum to 5994, and placebo counts (2124 female, 3891 male) sum to 6015 (total 12 009). All four integer percentages (36%, 64%, 35%, 65%) reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t2-bleeding-death-5d` (`contingency`): Primary outcome counts are 222 of 5956 (3.7%) and 226 of 5981 (3.8%), matching exact percentages (3.727% and 3.779%). Verdict: REPRODUCED_CLEAN.
3. `chk-registry-nct01658124` (`registry_diff`): NCT01658124 was first submitted on 2012-07-26, roughly 11 months before study start in July 2013, alongside ISRCTN11225767. Actual enrollment is 12 009, matching the randomized total (ratio 1.000). The Statistical analysis section discloses that the primary outcome was amended on Nov 21, 2018 (after 10 190 enrollments, blind to accumulating trial data) from all-cause mortality to death due to bleeding within 5 days. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-rr-5d-bleeding` (`table_ratio_and_subgroup`): For RR 0.99 (95% CI 0.82-1.18), the geometric midpoint is 0.984 (asymmetry z=0.0686), consistent with 0.99. Verdict: REPRODUCED_CLEAN.
5. `chk-t5-rr-vte` (`table_ratio_and_subgroup`): For venous thromboembolic events RR 1.85 (95% CI 1.15-2.98), the geometric midpoint is 1.851 (asymmetry z=0.0027). Crude 2x2 counts (48/5952 vs 26/5977) also give RR 1.854. Verdict: REPRODUCED_CLEAN.
6. `chk-t5-rr-seizure` (`table_ratio_and_subgroup`): For seizure RR 1.73 (95% CI 1.03-2.93), the geometric midpoint is 1.737 (asymmetry z=0.0156). Crude 2x2 counts (38/5952 vs 22/5977) give RR 1.735. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All primary and safety risk ratios in Tables 2, 3, 4, and 5 satisfy log-scale CI symmetry within rounding tolerance. For example, all-cause mortality RR 1.03 (0.92-1.16) has geometric midpoint 1.033, and 28-day bleeding death RR 0.97 (0.82-1.15) has geometric midpoint 0.971.

## Falsification Checks & Alternative Explanations

Discrepancies seen but not counted: (a) in Table 1, four integer-rounded baseline percentages depart by 0.51 to 0.55 percentage points from direct 0-decimal rounding: Haematemesis Yes in tranexamic acid (4285/5994 = 71.49%, printed 72%, giving 72%+29%=101%) and placebo (4240/6015 = 70.49%, printed 71%, giving 71%+30%=101%), and Emergency admission in placebo (Yes 5687/6015 = 94.55%, printed 94%; No 328/6015 = 5.45%, printed 6%). Both count pairs sum to the exact arm totals (5994 and 6015), consistent with two-step or half-to-even rounding quirks; (b) in Tables 4 and 5, five continuous mean-difference intervals print the upper bound before the lower bound (for example, -0.06 [0.05 to -0.18] for units of whole blood or red cells), although each point estimate lies inside its printed interval; (c) in Table 2, 28-day rebleeding prints 410 (6.8%) where 410/5956 is 6.88%, matching 410/5994 = 6.84%, while the footnote notes 13 patients missing rebleed data.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies to the checked primary outcome counts, risk ratios, 95% confidence intervals, and registry alignment. It does not assess subgroup heterogeneity models, supplementary appendix tables, or participant-level records.
