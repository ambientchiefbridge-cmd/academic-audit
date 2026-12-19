# Audit Report: Alzheimer's disease drug development pipeline: 2024

- Work ID: `alzh-pmc11040692`
- Track: `alzheimers-neuro`
- DOI: `10.1002/trc2.12465`
- PMCID: `PMC11040692`
- Journal: Alzheimer's & Dementia: Translational Research & Clinical Interventions (2024)

## Target Work & Canonical Source Anchors

The target is a descriptive pipeline review. It counts clinical trials and agents for Alzheimer's disease that were registered on ClinicalTrials.gov with an Index Date of January 1, 2024. The canonical source is the PMC JATS XML for PMC11040692 (source id `pmc_pmc11040692`, the SHA-256 is recorded in `source_snapshot.json`). The paper's numbers are compared against themselves, that is, against the printed totals and breakdowns in its Results text and in Tables 1 to 4.

The paper reports 164 trials assessing 127 drugs, split into 48 Phase 3 trials, 90 Phase 2 trials and 26 Phase 1 trials. Tables 1 to 3 list the agents in each phase with their NCT numbers. Table 4 gives minimal, mean and maximal study durations. The paper has no inferential statistics, so the verifiable content is the set of counts, sums and percentages in the text and the tables.

The local cache holds 164 ClinicalTrials.gov JSON records. Their status-verification dates fall in 2026, which is after the Index Date. They were therefore not used to test any index-date number. Every registry-based statement in this bundle rests on the paper's own printed values.

## Audited Claims & Verbatim Quotes

Nine sum claims were sealed, and one further sum claim was examined but could not be sealed. Each asserts that a set of printed parts adds to a printed total. The quotes below are the anchored passages used by the kernel.

1. Trials by phase (C01): "There were 48 trials in Phase 3 testing 32 drugs, 90 trials in Phase 2 assessing 81 drugs, and 26 trials in Phase 1 testing 25 agents." The total is "There are 164 trials assessing 127 drugs".
2. Trials by treatment type (C02): "Of the 164 trials, 34% (N = 56) assess disease-modifying biological agents, 41% (N = 68) test disease-modifying small molecule drugs, 10% (N = 17) evaluate cognitive enhancing agents, and 14% (N = 23) test drugs for the treatment of neuropsychiatric symptoms."
3. Drugs by treatment type (C03): "Of the 96 disease-modifying agents, 53 (55%) are small molecules and 43 (45%) are biologics", with 15 cognitive enhancing agents and 16 neuropsychiatric agents, against 127 drugs.
4. Participants by phase and category (C04 to C06): Phase 3 "36,998 participants", Phase 2 "13,138 participants", Phase 1 "1,262 participants".
5. Participants across phases (C07): "Considered together all current trials require 51,398 participants."
6. New trials by phase (C08): "35 (21%) are new since the last Index Date (January 1, 2023) including 9 trials in Phase 3, 17 trials in Phase 2, and 9 trials in Phase 1."
7. Industry-funded trials (not sealed): "The pharmaceutical industry accounts for funding of 60% (98 of 164) of trials", with 38 Phase 3, 46 Phase 2 and 14 Phase 1 trials. The Phase 3 and Phase 2 counts are printed only as words, so no digit token could be bound.
8. Repurposed agents (C09): "The 39 repurposed agents comprise 31% of drugs", with 6 DMT biologics, 21 DMT small molecules, 6 cognitive enhancers and 6 neuropsychiatric agents.

The methods statements that justify treating each set of parts as a partition are quoted in the check records. They are: "When a trial spans two phases, we use the higher number for our calculations" (C01); "we classify agents as DMTs or as symptomatic therapies" (C02 and C03); "Numbers, percentages, and other numerical data provided in this report are true regarding clinical trials on the Index Date" (C04 to C08); and "To determine if a drug in the AD pipeline is repurposed, we compare the agents in the pipeline to the currently available version of DrugBank" (C09). The lead-sponsor statement for the industry tally is quoted in the examination inventory but no check was sealed on it.

## Deterministic Forensic Verification

Rows run: 10. Rows sealed: 9. Each sealed row is a `claim_consistency` check in `flow` mode with `partition` set to true. The kernel tests whether the printed parts sum exactly to the printed total. Because the kernel's unit list has no trial or drug unit, trials, drugs and repurposed agents were entered with the unit `observations`, and participants with the unit `people`. This mapping is a label only; the arithmetic is unchanged.

Results, computed by the kernel:

- C01, trials by phase: 48 + 90 + 26 = 164. Match.
- C02, trials by treatment type: 56 + 68 + 17 + 23 = 164. Match.
- C03, drugs by treatment type: 43 + 53 + 15 + 16 = 127. Match.
- C04, Phase 3 participants: 18,232 + 10,439 + 1,383 + 6,944 = 36,998. Match.
- C05, Phase 2 participants: 5,286 + 5,751 + 1,185 + 916 = 13,138. Match.
- C06, Phase 1 participants: 705 + 349 + 176 + 32 = 1,262. Match.
- C07, participants by phase: 36,998 + 13,138 + 1,262 = 51,398. Match.
- C08, new trials by phase: 9 + 17 + 9 = 35. Match.
- C09, repurposed agents by category: 6 + 21 + 6 + 6 = 39. Match.
- Industry-funded trials, not sealed: 38 + 46 + 14 = 98 is arithmetically consistent, and the printed percentages (79%, 51%, 54%) and 98 of 164 (59.8%, printed as 60%) reproduce by hand. The Phase 3 and Phase 2 counts appear only as words ('Thirty-eight', 'Forty-six'), so no digit token could be bound to the check.

Sibling rows from the same paragraphs were recomputed by hand, not sealed, and none failed: the Phase 3 agent categories (21 + 4 + 7 = 32), the Phase 2 categories (63 + 10 + 8 = 81), the Phase 1 categories (21 + 2 + 2 = 25), and the Phase 2 and Phase 1 biological-target category totals, which sum to 81 and 25 as printed.

Values I computed from the printed tables, not sealed. I counted the unique NCT identifiers in Tables 1 to 3: 48, 90 and 26, with 164 in total, and no trial appears in two phases. Counting by the printed therapeutic-purpose column gives 56 biological, 68 small-molecule, 17 cognitive and 23 neuropsychiatric trials, which reproduces C02. Counting unique drug names by category gives 43, 53, 15 and 16, which reproduces C03. The tables list 32, 81 and 25 agent rows, and 127 unique drug names across 138 phase-rows, so 11 drugs appear in two phases.

Derived counts, also not sealed. Dividing the printed Phase 3 participant totals by the printed per-trial means gives about 15.0, 15.0, 5.0 and 13.0 trials, which sum to 48. Phase 2 gives 28.0, 44.0, 10.0 and 8.0, which sum to 90. Phase 1 gives 13.1, 8.9, 2.0 and 2.0, which round to 13, 9, 2 and 2 and sum to 26. These derived counts also match the printed trial-type counts 56, 68, 17 and 23. The printed "79%" DMT share of participants reproduces as 40,762 / 51,398 = 79.3%.

Table 4 durations: I recomputed the phase sums for each category. For example, DMT biologic mean durations sum to 663.1 weeks (141.9 + 218.9 + 302.3), which is 12.7 years at 52.18 weeks per year, as printed. The kernel has no mode for durations, so these rows are not sealed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed totals are partitions by phase and by category. A drug that appears in two phase tables is counted once in the 127 total but twice in any sum of phase-table rows. The diagram shows the four partition sums that were sealed and the cross-phase overlap that explains the gap between 138 phase-rows and 127 unique drugs.

Counterfactual for the target-category tally. The Results paragraph reports overall counts by biological target as 23 amyloid, 25 inflammation, 15 synaptic plasticity, 11 tau, 5 ApoE, and 3 neurogenesis agents, with percentages against 127 drugs. Those six numbers equal the sums of the phase tables' rows. Eleven drugs appear in two phases, so the row sums count them twice. Counting unique drugs from the same tables gives 20 amyloid, 24 inflammation, 13 synaptic, 10 tau, 4 ApoE and 2 neurogenesis agents. Against 127, these are 15.7%, 18.9%, 10.2%, 7.9%, 3.1% and 1.6%, which would print as 16%, 19%, 10%, 8%, 3% and 2%. The paragraph's neurotransmitter count of 28 is the unique-drug figure, so the paragraph does not use one counting method throughout.

Percentage rounding. I recomputed each printed percentage from its printed count and denominator. All match their printed integer except 4 of 32 Phase 3 agents for cognitive enhancement, which is exactly 12.5% and printed as 12%. A tie at the half-point is not a finding and is not counted.

## Falsification Checks & Alternative Explanations

Alternative explanations for the target-category discrepancy: the paper may have intended phase-level tallies. The sentence, however, reports percentages of all 127 drugs, and the paper does not state that the category counts are per-phase. The paper also says agents "may have multiple therapeutic mechanisms" and that the CADRO categories were assigned from mechanism information. The overall category counts sum to 136, which exceeds 127. That sum is not a partition, because agents can carry several targets, so it is not treated as a mismatch.

Multi-phase drugs. Eleven drugs appear in two phases: donepezil, cannabidiol, E2814, lecanemab, levetiracetam, remternetug, simufilam, valiltramiprosate, allopregnanolone, Bacillus Calmette-Guerin and LX1001. Multi-phase drugs explain why phase-level sums (138 for drugs, 44 for repurposed agents) exceed the unique totals (127 and 39). They do not explain the target-category sums on their own, because those sums use phase-level rows.

Biomarker wording. Methods describe the biomarker variable as "collected at entry or as an outcome", while the Results say trials "do not collect biomarkers at baseline". The biomarker-free counts (17, 20 and 11) were not sealed for this reason, and no check uses them.

Participant definition. The methods do not define the participant figures, which are described as "required" or "to populate" trials. The sums reproduce arithmetically, but whether the figures are registered enrollment, projected enrollment or another quantity is not stated. The checks test arithmetic only.

Repurposed agents were classified by DrugBank comparison, and the funding split by the registry's lead-sponsor field. Neither classification can be recomputed from the printed tables, so C09 tests only the arithmetic of the printed categories, and the industry tally is not sealed.

## Limitations & Scope of Verdict

The verdict covers nine sealed sum identities among printed counts and participant totals. It is REPRODUCED_CLEAN for those nine rows. It does not validate the registry content at the Index Date, since the cached records carry a later status snapshot. It does not validate the drug-level classifications, the CADRO target assignments, the repurposed-agent flags or the biomarker statuses, because the tables do not give enough information to recompute them and the kernel has no mode for unique-drug counts.

The target-category counting discrepancy described above is recorded in this report as a discrepancy seen but not counted. A kernel mode for unique-drug counts would be needed to seal it, and no such mode exists in the current catalogue. Human review of that item is recommended.

Trials, drugs and repurposed agents use the `observations` unit because the kernel has no trial or drug unit. The sums are exact integers, so no rounding tolerance applies. The sealed checks do not depend on any figure read from an image.
