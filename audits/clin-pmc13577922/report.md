# Audit Report: An anti-PMEL antibody-drug conjugate with a Gq/11 inhibitor payload in GNAQ/GNA11-mutant melanomas: a phase 1 trial

- Work ID: `clin-pmc13577922`
- Track: `clinical`
- DOI: `10.1038/s41591-026-04518-z`
- PMCID: `PMC13577922`
- Journal: Nature Medicine
- Registry identifier printed in the paper: NCT05415072

## Target Work & Canonical Source Anchors

- `pmc_pmc13577922` (`jats_xml`): PMC full-text XML of the published article (cached as `PMC13577922_fullText.xml`).

The target is the completed dose-escalation part of a first-in-human, open-label, multicenter phase 1 study of DYP688, an antibody-drug conjugate that binds PMEL and releases the Gq/11 inhibitor SDZ475. The Results report 66 treated patients, divided into five every-two-weeks dose groups (4, 8, 12, 16 and 24 mg/kg) and two once-weekly groups (12 and 16 mg/kg). The printed tables are Table 1 (baseline characteristics, labelled Tab1 in the source) and Table 2 (overview of treatment-emergent adverse events, labelled Tab2). The study ran from July 2022, and the data cutoff printed in the text is 1 May 2025.

The cached package includes eleven supplementary items that the source references, among them Supplementary Tables 1 to 4, Supplementary Figures 1 and 2, and the Clinical Study Protocol. These were not available in the audit cache and were not audited. The Extended Data tables and figures were not audited either. The paper has no hazard ratios, so the progression-free survival estimates were not recomputed.

Numbers quoted from the Abstract and the text are printed values unless marked as derived. The group sizes used as column totals are printed in the header of Table 1 and Table 2 (N = 5, 12, 13, 14, 11, 5 and 6, summing to 66).

## Audited Claims & Verbatim Quotes

Claim 1 concerns the sex distribution in Table 1. Quoted from the source: "Sex, n (%) Male 2 (40.0) 5 (41.7) 7 (53.8) 8 (57.1) 5 (45.5) 1 (20.0) 4 (66.7) 32 (48.5) Female 3 (60.0) 7 (58.3) 6 (46.2) 6 (42.9) 6 (54.5) 4 (80.0) 2 (33.3) 34 (51.5)".

Claim 2 concerns the ECOG performance-status rows in Table 1. Quoted from the source: "ECOG PS, n (%) 0 2 (40.0) 9 (75.0) 11 (84.6) 11 (78.6) 8 (72.7) 4 (80.0) 5 (83.3) 50 (75.8) 1 3 (60.0) 3 (25.0) 2 (15.4) 3 (21.4)".

Claim 3 concerns the best response at last prior treatment in Table 1. Quoted from the source: "Progressive disease 3 (60.0) 4 (33.3) 9 (69.2) 6 (42.9) 5 (45.5) 0 3 (50.0) 30 (45.5) Unknown 2 (40.0) 5 (41.7) 1 (7.7) 3 (21.4) 2 (18.2) 0 1 (16.7) 14 (21.2)".

Claim 4 concerns the treatment-emergent adverse event counts in Table 2. Quoted from the source: "SAEs 0 0 5 (41.7) 5 (41.7) 4 (30.8) 2 (15.4) 7 (50.0) 6 (42.9) 6 (54.5) 4 (36.4) 2 (40.0) 2 (40.0) 2 (33.3) 2 (33.3) 26 (39.4) 21 (31.8)", with the TRAE row quoted as "TRAEs 4 (80.0) 0 10 (83.3) 0 11 (84.6) 0 14 (100) 0 11 (100) 2 (18.2) 5 (100) 1 (20.0) 5 (83.3) 2 (33.3) 60 (90.9) 5 (7.6)".

Claim 5 is a percentage in the Results text. Quoted from the source: "Most patients ( n = 30, 40.5%) had progressive disease as the best overall response (BOR) to their last prior therapy". The same paragraph states "Overall, four patients (6.1%) were reported to have responded to any prior therapy." Table 1 prints the progressive-disease count for all patients as 30 (45.5).

## Deterministic Forensic Verification

Four contingency checks were counted, and all four are clean. A fifth recomputation, of one percentage in the Results text, is reported below as an observation and is not counted.

Check chk-1 (sex, Table 1) takes two rows, male and female, across the seven dose-group columns. The row sums are 32 and 34, matching the printed totals. Each group column (male plus female) equals the printed group size, and the grand total is 66. The verdict is REPRODUCED_CLEAN.

Check chk-2 (ECOG performance status, Table 1) takes the ECOG 0 and ECOG 1 rows. The row sums are 50 and 16, matching the printed totals, and the columns reconcile to the group sizes with a grand total of 66. The verdict is REPRODUCED_CLEAN.

Check chk-3 (best response at last prior treatment, Table 1) takes the five printed categories (complete response, partial response, stable disease, progressive disease and unknown) across the seven groups. The category sums are 1, 3, 13, 30 and 14, which total 61. Each group column matches the printed count of patients with prior antineoplastic regimens for that group (5, 12, 12, 13, 11, 3 and 5), which total 61. The verdict is REPRODUCED_CLEAN.

Check chk-4 (treatment-emergent adverse events, Table 2) takes six printed rows (TEAEs and TRAEs, SAEs, each at all grades and at grade 3 or higher) across the seven groups. The sums across groups are 65, 26, 60, 5, 26 and 21, and each equals the printed All patients value for that row. The verdict is REPRODUCED_CLEAN.

Observation, not counted (percentage in the Results text). The progressive-disease count is 30 and the denominator is 66 treated patients. The printed text value is 40.5 percent. The audit computes 30 divided by 66, which is 45.45 percent. With the count allowed a half-unit rounding interval, the value lies between 44.7 and 46.2 percent. The printed text value of 40.5 percent falls outside this range, and the Table 1 value of 45.5 percent falls inside it. Because the text and table differ by a single digit, a typographical slip is a sufficient explanation, and the item is not counted as a defect.

The overall verdict is REPRODUCED_CLEAN, resting on the four counted contingency checks.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram sets the text percentage against the count and denominator. The printed count of 30 and the denominator of 66 treated patients give 45.45 percent, which is the Table 1 value. The text value of 40.5 percent would require a denominator of between 73.98 and 74.17, so the only whole-number denominator that reproduces it is 74. The study enrolled 66 patients, and no group of 74 appears in the paper. These are derived values from the printed count and the printed group total. The diagram does not establish which value the authors intended.

Rounding bounds were computed for the printed values. For the text percentage, a count of 30 with a half-unit interval gives 44.7 to 46.2 percent. For the Table 1 percentage of 45.5 percent, the same interval is consistent with the printed value. The bounds for the other checks are not needed because those checks reproduced exactly from integer counts.

Classification of values. Printed values are the counts, percentages and the group sizes as they appear in the source. Derived values are the row and column sums, the 45.45 percent figure, its rounding bounds, and the implied denominator interval. No value was read from a figure image; the audited tables are text tables, and the figures were not used.

## Falsification Checks & Alternative Explanations

The counted clean checks carry the methods statement that data are summarized as descriptive statistics and contingency tables. For the uncounted text percentage, Table 1 carries no footnote beyond its caption, and the printed Unknown row of the best-response category accounts for the 14 patients without a known response, so the text figure does not correspond to any category of that table.

Alternative explanations were considered. A text percentage could reflect a different subset, such as the 61 patients who had received prior therapy. Under that denominator 30 patients give 49.2 percent, which also does not match 40.5 percent. A text percentage could reflect the percentage of a different response category, but no category in the table gives 40.5 percent with a group total of 66 or 61. A typographical error in the text is the simplest explanation for a value that differs from the printed table, and the audit does not establish which explanation applies.

Other discrepancies were seen and are not counted as checks. The Methods describe the study as phase 1/2 ("This phase 1/2, open-label, multicenter, dose-escalating study"), while the title and the Abstract describe a phase 1 study and the Introduction describes the completed phase 1 dose-escalation part. The Discussion refers once to "DYP88", where the drug is named DYP688 elsewhere. The Results state that eight patients (12.1 percent) had TRAEs leading to interruption of study drug; 8 of 66 is 12.1 percent, but Table 2 prints 17 (25.8 percent) for adverse events leading to dose adjustment or interruption, with no row for an interruption count of eight. The Discussion median progression-free survival of 7.4 (3.7 to 20.6) months refers to the 16 mg/kg Q2W subgroup, while the Results report 7.2 (5.3 to 7.8) months for all patients; the populations differ, so these are not treated as conflicting. The Results state that 14 patients remained on treatment for at least 12 months, and that 14 patients were ongoing at the data cutoff; both values are printed and were not recomputed.

## Limitations & Scope of Verdict

The verdict covers the printed text and the two printed tables of the cached article. Four contingency checks were counted and all reproduced. One percentage in the Results text does not match the printed count and group total and is reported as an uncounted observation. The supplementary tables, the Extended Data items, the Kaplan-Meier curves and the pharmacokinetic and biomarker figures were not available or not audited, so their numbers were not recomputed. The efficacy estimates with confidence intervals, including the progression-free survival and the duration of response, cannot be recomputed from the printed text.

The clean verdict covers only the sex, ECOG, best-response and adverse-event count reconciliations, not the efficacy or pharmacokinetic results. It does not establish how the text percentage of 40.5 arose or whether a correction exists.
