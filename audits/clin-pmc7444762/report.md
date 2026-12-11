# Audit: Phase I imalumab study (clin-pmc7444762)

## Target Work & Canonical Source Anchors

This audit covers the phase I first-in-human study of imalumab (BAX69), a fully human monoclonal antibody against oxidized macrophage migration inhibitory factor, reported in the British Journal of Clinical Pharmacology in 2020 (DOI 10.1111/bcp.14289, PMCID PMC7444762). The canonical source is the JATS XML full text of the article, retrieved from the NCBI E-utilities endpoint and recorded in the bundle's source snapshot. The study is registered as NCT01765790, and the cached ClinicalTrials.gov record is recorded in the same snapshot as a second source.

The article reports a two-schedule dose-escalation design. Schedule 1 gave imalumab every two weeks at 1, 3, 10, 25, 37.5 and 50 mg/kg. Schedule 2 gave it weekly at 10 and 25 mg/kg, with an expansion cohort. The paper states that 68 patients were enrolled and 50 received at least one dose. The printed tables examined here are Table 1 (baseline characteristics, eight group columns plus an All-patients column), Table 2 (treatment-emergent adverse events), Table 3 (pharmacokinetic summaries at 10 mg/kg weekly) and Table 4 (oxMIF and total MIF concentrations).

The source is a single-arm, open-label phase I report. It contains descriptive counts and percentages and pharmacokinetic summary statistics, and it reports no hypothesis tests with printed p-values.

![Dose-schedule groups and recomputed margins](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

The Results section states the enrollment and analysis sets. The verbatim source text reads: "From June 2012 to August 2016, 68 patients were enrolled; 50 patients received at least one dose of imalumab and were included in the safety, full and pharmacokinetics analysis sets". The Methods define the safety population as "all patients who received at least one dose of imalumab".

Table 1 prints the primary diagnosis by group, with CRC 25 (50%), NSCLC 7 (14%) and ovarian carcinoma 10 (20%) in the All-patients column. The text states "Primary diagnoses included CRC (50%, n = 25), ovarian carcinoma (20%, n = 10) and NSCLC (14%, n = 7)". Table 1 also prints ECOG status by group, with ECOG 0 at 24 (48%) and ECOG 1 at 26 (52%).

The registry record lists as its primary outcome the number of participants experiencing serious adverse events and adverse events regardless of causality, with an actual enrollment of 68. The paper's stated primary objective is "to determine the safety and tolerability of imalumab, including the MTD and immunogenicity". The text also reports three patients with rash and two with pruritus in the 10 mg/kg weekly group, while Table 2 prints 2 rash events and 1 pruritus event across all patients. That text-to-table difference is reported in the discrepancy list below and is not counted as a check.

## Deterministic Forensic Verification

Two checks were run and both returned REPRODUCED_CLEAN. Both are contingency-margin checks on Table 1. For primary diagnosis by group (a 4 by 8 table), the recomputed row totals are 25, 7, 10 and 8, summing to 50. The recomputed column totals are 3, 3, 3, 6, 3, 1, 28 and 3, also summing to 50. These match the printed All-patients column and the printed group sizes. The Schedule 1 group sizes sum to 19 and the Schedule 2 group sizes sum to 31, matching the Results text. For ECOG status by group (a 2 by 8 table), the recomputed row totals are 24 and 26, summing to 50, and the column totals match the same group sizes. No p-value is printed for either table, so none is recomputed.

A registry comparison (registry_diff) was also run and is not counted toward the verdict. It returned two divergence flags. The first is a primary-outcome flag: the lexical token overlap between the registered primary outcome and the paper's stated primary objective is 0.1875, below the kernel's 0.25 threshold. The paper's objective names MTD and immunogenicity in addition to safety and tolerability, and the registered measure is limited to serious and non-serious adverse events, so the wording differs. The second is an enrollment flag: 50 analyzed against 68 registered is a ratio of 0.7353, 0.2647 below one, beyond the 0.25 tolerance. The paper states both counts in its Results, so that flag is disclosed in the text. The kernel applies one disclosure setting to the whole record, and the outcome flag is not disclosed in the same sense, so the registry result is left unresolved for review rather than marked clean.

Several arithmetic checks were also made by hand and are reported as derived values rather than as kernel checks. The coefficients of variation in Table 3 were recomputed as SD divided by mean for all 13 printed entries that have both values, and all match the printed CV percentages after rounding to one decimal place. The printed geometric means are below the printed arithmetic means in all nine pairs compared. The one-compartment identity, t-half approximately equal to ln 2 times Vdss over CL, gives 82.6 hours for the cycle 1 population means, against a printed mean t-half of 87.00 hours and a geometric mean of 84.97 hours. The target occupancy statement of 10 of 15 patients corresponds to 66.7 percent, printed as 67 percent.

## Counterfactual Mechanism & Sensitivity Analysis

The diagram in the figure above shows how the two dose schedules map onto the printed group sizes and how the registered enrollment relates to the analyzed count. The two verified checks depend only on the printed table margins and the printed group sizes. Printed values are the 68 enrolled, the 50 treated, and the eight baseline group sizes in Table 1. Derived values are the recomputed margins and the 0.7353 enrollment ratio. No value was read from a figure image.

If the registry comparison were counted as a clean check, the verdict would depend on the disclosure setting, which is applied to the whole record and would conceal the outcome flag. Counting it as a divergence instead would change the verdict to a provisional finding. Neither change is made here. The two contingency checks do not depend on the registry comparison, so the REPRODUCED_CLEAN verdict in this bundle rests only on the table margins. Removing either contingency check would leave one verified check, below the two required for that verdict.

The rash and pruritus difference would change if the text counted all treatment-emergent events while Table 2 counts treatment-related events only. The paper's text refers to supplementary Tables S1 and S2 for broader event counts, so that explanation is plausible but was not tested, because those supplementary tables are not in the cached source.

## Falsification Checks & Alternative Explanations

The falsification field for both checks is the verbatim Methods statement on the analysis sets. The margin checks would have to fail on a printed row or column total to refute the verdict, and none did. The registry flags are the main open question. The primary-outcome flag could reflect a benign description of safety endpoints, since MTD and immunogenicity are commonly reported alongside adverse-event measures, or it could reflect a real difference between the registered and stated primary outcome. The record alone cannot decide between these, and the verdict does not depend on it.

Alternative explanations were considered for the other discrepancies. The text may describe treatment-emergent events of any causality, while Table 2 describes treatment-related events. The stable-disease tumour-type list may be partial, since the text says the types "included" the listed categories. The registry arm list names up to six expansion participants per arm, while the paper describes a combined expansion of up to 24 patients, so the two statements may describe different quantities.

Discrepancies seen but not counted as defects:

1. Rash: the text reports three patients (11 percent) with rash in the 10 mg/kg weekly group, while Table 2 prints 2 rash events across all patients and zero in that group.
2. Pruritus: the text reports two patients (7 percent) in the 10 mg/kg weekly group, while Table 2 prints one pruritus event across all patients.
3. Stable disease: the text says eight patients had stable disease for more than four months and lists tumour types summing to seven.
4. Registry arms: the registry lists Arm 2 as metastatic colorectal cancer only, while Schedule 2 enrolled NSCLC and ovarian patients. The registry lists up to six expansion participants per arm, while the paper states up to 24 planned expansion patients.
5. Timing: the paper gives enrollment through August 2016, while the registry records a primary completion date of 2016-07-28.
6. Cycle counts: Table 4 lists 6 patients at cycle 5 and 7 at cycle 6, so patient counts are not monotonic across cycles.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on two contingency-margin checks of Table 1. These confirm that the printed diagnosis and ECOG tables reconcile with the printed totals of 50 treated patients. They do not evaluate the safety conclusions, the dose-limiting toxicity assessment, the maximum tolerated dose determination, or the pharmacokinetic modeling beyond the arithmetic noted above.

The registry comparison is unresolved. Its primary-outcome flag and its enrollment flag are reported here, but the enrollment flag is disclosed in the text and the outcome flag requires a judgment about whether the stated primary objective and the registered measure are the same endpoint. That judgment is for a reviewer. The text-to-table differences in the adverse event reporting were not counted, because a benign explanation is plausible and the supplementary tables that would settle it are not in the cached source. The analysis uses only what is printed in the article and the registry record; the figure images and the supplementary tables were not used for any value in this report.
