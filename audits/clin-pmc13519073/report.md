# Audit Report: A multicenter pilot study of nivolumab with drug-eluting bead transarterial chemoembolization in patients with liver-limited hepatocellular carcinoma.

- Work ID: `clin-pmc13519073`
- Track: `clinical-trials`
- DOI: `10.1016/j.esmogo.2026.100402`
- PMCID: `PMC13519073`
- Journal: ESMO gastrointestinal oncology

## Target Work & Canonical Source Anchors

The target is a phase I multicenter trial of nivolumab given with drug-eluting bead transarterial chemoembolization (deb-TACE) for unresectable, liver-limited hepatocellular carcinoma. The trial is registered as NCT03143270. Two canonical sources are anchored in the source snapshot: the PMC JATS XML record `pmc_pmc13519073` (`jats_xml`, SHA-256 `25624583bdba79a1d53ae70beea41fb79df537c596059d2490ae40de4ac49436`) and the ClinicalTrials.gov record `ctgov_nct03143270` (`clinicaltrials_json`, SHA-256 `fbcec42060e04be869443bcbf1b8201cb748c8fba3b3951c85e409c436166e04`). Every quote in the proof file was produced by `desk.py quote` against the cached copy of the XML.

The printed sample is 19 patients in three cohorts (3, 3 and 13), enrolled between 14 June 2017 and 9 July 2021 (Results text). The registry record lists an actual enrollment of 20, a start date of 28 April 2017, and a single primary outcome, the number of participants with treatment-related adverse events at 12 months. The precheck found three printed tables, two figures, one NCT identifier and two supplementary files. The figures were not read, and no value in this report comes from a figure image.

## Audited Claims & Verbatim Quotes

Five checks are recorded in `proof.json`. The principal check is on the discussion sentence that describes the patient population as enriched with high-risk disease, which gives a BCLC stage C proportion of 22 percent. Table 1 prints five stage C patients out of 19 (26.3 percent). The second check is the objective response rate, printed as 21 percent of 19 patients, which is 4 of 19. Two checks reconcile the sex-by-cohort counts in Table 1 and the grade-by-event totals in Table 3. The last check compares the registry primary outcome and enrollment with the paper.

The paper's numbers that are not recomputed here include the median progression-free survival of 5.9 months, the median overall survival of 23 months, and the survival rates at 12 and 24 months, all of which depend on patient-level follow-up data that are not published.

## Deterministic Forensic Verification

The kernel `grim` returned REPRODUCED_CLEAN for the printed objective response rate of 21 percent at n = 19, because 4 of 19 is 21.05 percent. A separate recomputation of the discussion value of 22 percent for BCLC stage C was run and is not counted: at n = 19 the nearest feasible proportions are 0.1579 (3 of 19), 0.2105 (4 of 19) and 0.2632 (5 of 19), and 22 percent falls in none of their rounding windows. Because the sentence does not state its denominator, this value is treated as an observation.

The kernel `contingency` returned REPRODUCED_CLEAN for the Table 1 sex-by-cohort counts. The derived totals are 4 female and 15 male, which sum to 19 and match the cohort sizes of 3, 3 and 13. The kernel's uncorrected chi-square p-value of 0.58 is derived from unweighted counts and was not compared with any printed value, because the paper reports no test for that table. The kernel also returned REPRODUCED_CLEAN for the Table 3 event-by-grade counts: grade columns sum to 5, 16, 11 and 1, and row totals sum to 33, matching the printed totals.

The kernel `registry_diff` returned REPRODUCED_CLEAN with an analyzed count of 19 against a registered actual enrollment of 20. The ratio of 0.95 is inside the kernel's 25 percent tolerance, and the registered primary outcome matches the paper's safety objective with token overlap of 1.0.

Several differences were derived or observed but are not counted as findings, because no kernel covers them or the method is not stated. The printed objective response rate of 21 percent has a 95 percent Clopper-Pearson interval of 6.05 to 45.57 percent for 4 of 19 (derived), while the paper prints 6 to 44 percent, and the method is not stated. The Results text calls the 19 patients assessable and also reports one patient as not assessable. The text states 49 treatment-related adverse events, while the Table 2 rows sum to 81 (derived). The text states four ALT and five AST events of grade 3 or higher, while Table 3 prints 5 ALT and 7 AST events at grade 3 or higher (derived). The Table 2 and Table 3 figures are event counts, so the patient-level percentages in the abstract (fatigue 53 percent, transaminase elevation 42 percent, fever 37 percent) were checked only for feasibility with 19 patients, where 10, 8 and 7 patients respectively reproduce them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The counterfactual is the count that would reproduce the printed 22 percent. With 19 patients, no integer count gives 22 percent under rounding to the nearest whole percent, since the rounding window of 21.5 to 22.5 percent excludes both 4 of 19 (21.05 percent) and 5 of 19 (26.32 percent). The value that matches Table 1 is 5 of 19, which rounds to 26 percent. The only denominator that makes five patients round to 22 percent is 23 (5 of 23 is 21.7 percent), and no such denominator appears in the study.

The sensitivity analysis is limited to this rounding window and to the denominator. If the denominator were 18, the printed 22 percent would correspond to 4 of 18 (22.2 percent), which would require one of the five stage C patients to be the patient who was not assessable. The paper does not state that case. Because the discussion sentence does not state its denominator, the 22 percent value cannot be tested deterministically and is not counted.

## Falsification Checks & Alternative Explanations

For the uncounted 22 percent value, the inputs were examined as follows. The instrument records that each patient contributes one binary indicator, so the items-per-score value is one. The Table 1 stage counts overall (0, 6, 8 and 5) sum to 19, consistent with one stage per patient. The unweighted-sample field records the Results sentence that 19 patients were enrolled, and the Table 1 percentages equal the printed counts divided by 19. The alternative denominator of 18 is not excluded by printed text alone.

Two alternative explanations are considered for the uncounted 22 percent value. The first is a typographical substitution of 22 for 26 in the discussion, which would agree with Table 1 at 26.3 percent. The second is a different denominator, such as 18 assessable patients with one of the stage C patients excluded, which would give 22.2 percent. Neither can be confirmed or excluded from the printed values, so the value is reported as an observation rather than a defect. The counted clean checks carry the methods statement that categorical values were summarized as frequency and percentage.

The ORR denominator is recorded separately. The printed 21 percent matches 4 of 19 only, so the calculation includes the one patient described as not assessable. This is a wording issue and was not counted.

## Limitations & Scope of Verdict

This verdict covers the printed Tables 1 to 3, the Results and discussion sentences that state counts or percentages, and the cached ClinicalTrials.gov record for NCT03143270. It does not cover the Kaplan-Meier figures, the supplementary material, the immune profiling data, or the survival estimates, which depend on patient-level data that are not published. Recomputation was limited to counts, proportions, and registry fields. The counted checks are the response-rate proportion, the two contingency tables and the registry comparison. The discussion value of 22 percent and the other discrepancies listed in the deterministic section were not counted. The verdict describes the internal arithmetic of the printed values and does not assess the trial's design, conduct, or clinical conclusions.
