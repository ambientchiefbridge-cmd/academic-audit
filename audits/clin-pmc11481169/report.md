# Audit Report: Inclisiran administration potently and durably lowers LDL-C over an extended-term follow-up: the ORION-8 trial.

- Work ID: `clin-pmc11481169`
- Track: `clinical-trials`
- DOI: `10.1093/cvr/cvae109`
- PMCID: `PMC11481169`
- Journal: Cardiovascular research

## Target Work & Canonical Source Anchors

The audited article reports ORION-8, an open-label extension of the ORION-3, ORION-9, ORION-10, and ORION-11 inclisiran trials. The canonical source is the PMC JATS XML for PMC11481169, cached as `pmc_pmc11481169` in `source_snapshot.json`. The registry anchor is ClinicalTrials.gov record NCT03814187 (`ctgov_nct03814187`). The paper also names NCT03705234, NCT05030428, and NCT05739383, whose records are cached but were not used for any check in this bundle.

The printed analyzed population is 3274 patients. The Results state that 3275 patients were enrolled, that 3274 were included, and that one patient from the pivotal inclisiran arms received no ORION-8 injection and was excluded. The registry records an actual enrollment of 3275. The printed end-of-study visit count is 2446 (74.7%) completers of the full period. The JATS metadata give a received date of 2024-03-26 and a publication date of 2024-05-16.

## Audited Claims & Verbatim Quotes

The four scored checks cover the following printed statements.

1. The hazard ratio for MACE-related safety events in patients initially randomized to placebo: "hazard ratio (95% CI): 0.85 (0.71-1.03); P = 0.091".
2. The baseline LDL-C means by population in Table 1: "Overall population 2.9 ± 1.2", with "ASCVD 2.7 ± 1.0" and "ASCVD risk equivalent 3.8 ± 1.4".
3. The LDL-goal attainment in the two populations: "A total of 79.4% (95% CI: 77.7-81.1) of 2205 patients and 74.3% (95% CI: 70.4-78.0) of 526 patients achieved their pre-specified LDL-C goals", and the overall "78.4% (95% CI: 76.8-80.0) of 2731 patients".
4. The primary endpoint and analysed enrollment, from the Methods and registry: "The primary efficacy endpoint evaluated the proportion of patients who attained pre-specified lipid goals for their level of ASCVD risk at end-of-study".

Other printed statements were tabulated for arithmetic consistency but were not scored as checks. These include the Table 1 counts (for example 2709 with 82.7 percent ASCVD and 565 with 17.3 percent risk equivalent), the Table 3 and Table 4 event counts, and the Table 5 percentages. Each printed percentage in those tables was recomputed against the denominator 3274 and matched its one-decimal rounding.

## Deterministic Forensic Verification

Four checks were run and each returned REPRODUCED_CLEAN in the kernel output.

Check one used the log-scale CI midpoint and p-value consistency mode on the hazard ratio 0.85 with CI 0.71 to 1.03 and printed P = 0.091. The inferred log-scale midpoint is 0.8552 (derived). The inferred Wald p-value is 0.0868 (derived), and the printed P = 0.091 is accepted by the kernel. The derived p-value range over a 3 by 3 by 3 grid of two-decimal rounding endpoints is 0.0668 to 0.1098 (derived).

Check two used the subgroup weighted-mean conservation mode on the two Table 1 LDL-C subgroups (n = 2709 with mean 2.7 and SD 1.0; n = 565 with mean 3.8 and SD 1.4) against the overall printed values (n = 3274, mean 2.9, SD 1.2). The subgroup n values sum to 3274, matching the printed total. The n-weighted mean is 2.8900 (derived), within the one-decimal rounding range 2.8398 to 2.9398 (derived). The pooled SD feasibility range returned by the kernel is 1.0953 to 1.2171, which contains 1.2.

Check three used the same mode to LDL-goal attainment, with the printed percentages entered as proportions (0.794 with n = 2205; 0.743 with n = 526; overall 0.784 with n = 2731). The n-weighted proportion is 0.7842 (derived), inside the rounding range 0.78368 to 0.78468 (derived). The printed percentages imply 1751 patients among 2205 and 391 among 526 (derived), a total of 2142, which is 78.43 percent of 2731 (derived).

Check four ran the registry alignment on NCT03814187 against the paper's primary outcomes and analysed enrollment of 3274. The outcome-token overlap is 1.0 (kernel output). The registry records the start date 2019-04-16 and primary completion date 2023-02-13, which match the study dates printed in the Results (16 April 2019 to 13 February 2023). The registry enrollment of 3275 differs from the analysed 3274 by 1 (derived), and the Results attribute that difference to the exclusion described above. The registry's last update posted 2024-03-06, which is 387 days after primary completion (derived). The kernel did not score this interval, and it is recorded here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the four checks and the populations they draw from. The verdict would change if any check had returned an arithmetic impossibility. For the hazard ratio check, the printed P = 0.091 would have failed only if it fell outside the derived rounding range of 0.0668 to 0.1098; that range is wide, so this check is coarse. For the subgroup checks, the verdict would have changed if the n-weighted mean fell outside the printed rounding interval, which would require the derived weighted-mean range to lie entirely outside the printed rounding interval, 2.85 to 2.95 for LDL-C and 0.7835 to 0.7845 for the proportion. Neither condition held.

The printed 78.4 percent CI of 76.8 to 80.0 was also compared with an exact Blaker-type interval computed in this audit on a 0.00005 grid. For 2141 successes of 2731 the derived interval is 76.82 to 79.93 percent. For 2142 successes it is 76.85 to 79.95 percent (both derived). The printed interval is therefore reproduced only at the rounding edge of the count 2142. This is a rounding-level difference and was not scored.

## Falsification Checks & Alternative Explanations

Several internal count inconsistencies were seen but not scored, because each could arise from a definitional choice that the printed text does not state.

- Table 2 gives n = 2732 at the end-of-study visit for the lipid changes, while the text reports 2446 patients (74.7%) who completed the full period. The goal analysis uses a denominator of 2731. The Table 2 count differs from 2446 by 286 (derived) and from 2731 by 1 (derived).
- The text reports 5.0 percent (n = 165) with fatal TEAEs. Table 4 lists death as a TESAE in 33 patients (1.0 percent), and Table 5 lists fatal TESAEs in 86 patients for the MACE-related topic. The 165 figure equals the count of patients who discontinued for death in the text, and this coincidence was not resolved.
- The printed discontinuation reasons sum to 815 patients (derived) against 828 discontinued patients (25.3 percent), so 13 patients are not assigned to a stated reason.
- The three smoking categories in Table 1 sum to 3265 (derived) against the total of 3274, so nine patients are unaccounted for and not labelled as missing.
- The ADA-positive and ADA-negative LDL-C subgroups sum to 2445 (derived) against 2446 end-of-study completers.
- The Methods state that the analysis "was non-comparative", yet a hazard ratio with a P value is reported for the placebo-randomization comparison. The model used to produce that hazard ratio is not named in the cached text.
- The Table 5 header reads "Overall population, N = 3274", while the four columns are topic-specific (injection site, hepatic, new-onset diabetes, MACE-related). The row "TEAEs leading to study treatment discontinuation" (7, 4, 0, 8) does not correspond to the 80 patients (2.4 percent) stated in the text.

Benign alternatives for these inconsistencies include different denominators for different analyses, the exclusion of patients by analysis set, and definitional differences between fatal events and death preferred terms. None of these alternatives can be confirmed from the cached text, and the supplementary tables that would settle them (Tables S1 to S7) were not in the cache.

## Limitations & Scope of Verdict

The verdict covers four arithmetic checks on printed values and one registry record. It does not assess the trial's conclusions, its open-label design, its selection of voluntary extension participants, or the cardiovascular outcome data, which the authors describe as limited. Figure values were not read from any image, so no figure-derived value appears in this report. The Table S4 and Table S7 values cited in the text were not available in the cache and were not checked. The rounding bounds are derived only from the printed decimals; they do not represent the authors' unrounded values. The Blaker-type interval was computed by this audit's own grid search and is an approximation at the grid resolution. The inconsistencies listed above were not scored, and each is stated with its derived value so that a reader can evaluate it directly.
