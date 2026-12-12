# Audit Report: Passive immunotherapy for adults hospitalized with COVID-19: An individual participant data meta-analysis of six randomized controlled trials.

- Work ID: `clin-pmc12282900`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1004616`
- PMCID: `PMC12282900`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

The audited article is an individual participant data meta-analysis of six randomized, placebo-controlled trials run under the TICO and ITAC master protocols. The canonical source is the PMC JATS XML, and the registry record is the linked ClinicalTrials.gov entry for NCT03383419. Both anchors were captured in the source snapshot. The article reports 3,079 enrolled patients across six trials, with enrollment periods running from August 2020 to November 2021.

Only the PMC JATS XML was used for the arithmetic checks. The typeset PDF was not examined, and no figure image was read for any value in this report. Every number below is either printed in the XML, derived by arithmetic from printed numbers, or a bound computed from a printed number.

## Audited Claims & Verbatim Quotes

The first audited claim is the sustained-recovery result in the Results section. The XML reads that sustained recovery was achieved by 1,494 of 1,710 patients (87%) on active treatment and by 1,170 of 1,369 patients (85%) on placebo. The printed counts sum to 3,079, which matches the enrollment total.

The second and third audited claims are hazard ratios from the abstract. The XML reads that the summary hazard ratio for mortality was 0.81 (95% CI [0.64,1.03]) overall and 0.69 (95% CI [0.50,0.95]) in seronegative patients.

Table 1 (table-wrap pmed.1004616.t001) was also recomputed by hand. The placebo-arm counts 149, 84, 85, 613, 174 and 264 sum to 1,369, which matches the placebo total in the Results text. The derived active-arm counts sum to 1,710, which also matches the text. Several Table 1 race and ethnicity cells do not match their printed counts and trial totals; these are described in the falsification section and are not counted as checks.

## Deterministic Forensic Verification

Three checks were run through the kernel, and all three returned REPRODUCED_CLEAN.

The first check (contingency) tested the sustained-recovery percentages. The table was built from the printed recovered counts and the derived non-recovered counts (216 and 199). The printed percentages 87 and 85 were compared at 0 decimals against 1,494 of 1,710 and 1,170 of 1,369.

The second and third checks (table_ratio_and_subgroup, log-ratio mode) tested the overall HR 0.81 (0.64, 1.03) and the seronegative HR 0.69 (0.50, 0.95). Both printed point estimates lie at the log-scale midpoint of their printed intervals within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows one of the uncounted Table 1 observations described below: the White cell in the bamlanivimab column, where 178 of 308 gives 57.79 percent against a printed 56.8.

For the clean HR checks, the geometric midpoint of the printed bounds is 0.8119 for the overall HR, with a rounding-bound range of 0.8068 to 0.8171. The printed point estimate 0.81 lies inside that range at 2 decimals. For the seronegative HR, the geometric midpoint is 0.6892, with a range of 0.6839 to 0.6945, and the printed 0.69 lies inside it.

For the sustained-recovery check, the printed percentages sit at 87.37 and 85.46 before rounding. Both round to the printed integers with no bound needed.

## Falsification Checks & Alternative Explanations

The three clean checks were tested against the methods quote for the Fine-Gray and Cox proportional hazards models. That quote does not identify the exact estimator used for each printed ratio, so the clean checks confirm internal arithmetic only and do not confirm the estimation method.

Several Table 1 cells disagree with their printed counts and trial totals (derived values): White 178 of 308 is 57.8 percent against a printed 56.8; White 741 of 1,302 is 56.9 percent against 56.0; White 225 of 414 is 54.3 percent against 59.3; Hispanic 240 of 1,302 is 18.4 percent against 10.4; and Hispanic 33 of 261 is 12.6 percent against 14.9. Most of these differ from the recomputed value in a single digit, which is consistent with typographical transcription in the table. The race and Hispanic rows also sum to more than each trial total (for bamlanivimab, 345 against 308), so Hispanic ethnicity appears to overlap the race categories, and the base used for each percentage is not stated. Because a benign typographical or denominator explanation cannot be excluded from the printed material, these cells were not counted as defects and do not enter the verdict.

## Limitations & Scope of Verdict

The scope of this verdict is the arithmetic consistency of three printed results in the PMC JATS XML: the sustained-recovery percentages and two mortality hazard ratios. The verdict does not assess the trials, the estimation method, or the clinical conclusions. The typeset PDF and the supplementary materials were not examined.

The Table 1 race and ethnicity mismatches listed above are reported for transparency and remain unresolved; a reader can compare them with the typeset table or a publisher correction. The Asian, Other, median, and IQR rows were not recomputed.

Derived values in this report include the non-recovered counts 216 and 199, the recomputed Table 1 percentages, the rounding intervals, and the geometric midpoints. Printed values are the counts, percentages and hazard ratios quoted from the XML. No value was read off a figure image.
