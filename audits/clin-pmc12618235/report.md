# Audit Report: Neoadjuvant PD-1 and LAG-3-targeting bispecific antibody and other immune checkpoint inhibitor combinations in resectable melanoma: the randomized phase 1b/2 Morpheus-Melanoma trial.

- Work ID: `clin-pmc12618235`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-025-03967-2`
- PMCID: `PMC12618235`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is the phase 1b/2 Morpheus-Melanoma trial, a randomized, open-label, multicenter umbrella study in treatment-naive resectable stage III melanoma. The published report describes 102 cohort 1 patients randomized to four neoadjuvant arms: tobemstomig (40 patients), tobemstomig plus tiragolumab (20), atezolizumab plus tiragolumab (20) and nivolumab plus ipilimumab as control (22). The published pathological response rate by independent review is the stated primary endpoint. The report states that data from cohort 2 (stage IV, previously treated) are not reported.

Canonical sources retrieved for this audit:

- `pmc_pmc12618235` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12618235&retmode=xml` (SHA-256: `4e926429ff417805185513076285723840da29de61fb9b0c7469eb18cc940b3d`)
- `ctgov_nct05116202` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT05116202` (SHA-256: `e3f2e2b87ea7a0216f993d2240d099cd1090ef5368c63183aceb45f11d8bab47`)
- `ctgov_nct04140500`, `ctgov_nct04785820`, `ctgov_nct05775289` and `ctgov_nct05805501` (`clinicaltrials_json`): related Roche registrations cached for this work; they were not used as comparators in any sealed check.

The registry record for NCT05116202 shows 110 enrolled participants: 102 in cohort 1 across four arms and 8 in cohort 2. The cohort 1 participant counts in the registry flow (40, 20, 20 and 22) match the published arm sizes. The current registry record was the only version retrieved; no archived pre-completion snapshot was used.

## Audited Claims & Verbatim Quotes

Primary endpoint, published text: "The primary efficacy endpoint was pRR, defined as the percentage of pathological complete response (pCR), near pathological complete response (npCR) and pathological partial response (pPR), at the time of surgery, by independent pathological assessment."

Scope statement, published text: "We report data only from cohort 1" (Methods, data description).

Registered primary outcomes, NCT05116202: the first primary measure is pRR for cohort 1 by independent pathologic review, and the second is "Objective Response Rate (ORR) for Cohort 2 as Determined by the Investigator", with a timeframe of approximately 3.6 months.

Table 1 and Table 2 were checked row by row. Representative quoted rows: Table 1, "Sex Male 31 (77.5%) 14 (70.0%) 12 (60.0%) 11 (50.0%)"; Table 2, "Total number of patients with at least one AE 36 (90.0%) 18 (90.0%) 19 (95.0%) 19 (86.4%)".

Published statements checked against the tables: "Of the 102 enrolled patients, 94 (92.2%) completed the treatment period" (the arm completions 39, 19, 17 and 19 sum to 94); "Most patients were White (76.5%) and male (66.7%)" (78 of 102 and 68 of 102); "90 of 102 patients (88.2%)" had evaluable baseline biopsies. Each reproduced from the printed counts.

## Deterministic Forensic Verification

Twelve `contingency` checks were sealed. Together they cover 55 printed rows of Table 1 and Table 2 (21 rows of Table 1 and 34 rows of Table 2), with 167 printed percentages. Each count, each denominator and each percentage was bound to a printed token. Every sealed row passed: each count over its arm denominator reproduces the printed percentage at the printed decimals, and the partition blocks of Table 1 sum to the printed arm sizes (40, 20, 20 and 22; BRAF 22, 11, 12 and 16). The Table 1 blocks are sex, race, region, ECOG, primary diagnosis, AJCC stage and BRAF status. The Table 2 blocks are the safety summary, immune-mediated events, TLND status, TLND delay and TRAE-related TLND delays. The Table 1 LDH block was checked by hand, not sealed, because its row labels contain symbols the quote tool does not bind.

One `registry_diff` check was sealed and reproduces. The registry lists two primary outcomes, one for each cohort. The paper's primary endpoint matches the cohort 1 outcome (pRR by independent pathologic review). The second, ORR for cohort 2, has no counterpart in the paper, but the paper describes cohort 2 as the stage IV safety run-in and states "We report data only from cohort 1". That statement is entered in the check as the disclosure for this difference. The analysed 102 patients are also consistent with the registered enrollment of 110, because the registry lists 8 participants in cohort 2 (102 + 8 = 110, derived). The registry posts the cohort 2 result as 0 of 8.

Rows at a rounding boundary were checked explicitly: BRAF V600E in the tobemstomig plus tiragolumab arm (6 of 11 = 54.5%, printed 55%), other BRAF mutation in the tobemstomig arm (1 of 22 = 4.5%, printed 5%) and BRAF V600K in the nivolumab plus ipilimumab arm (1 of 16 = 6.25%, printed 6%). Each reproduces under half-up rounding, and each sits within 0.05 points of a rounding boundary.

Percentages in the text without printed counts were checked by hand. For each, a whole count within the arm denominator reproduces the printed value at the printed decimals. The checked values include ORR (37.5%, 60.0%, 35.0% and 59.1%), the TRAE percentages for fatigue, hyperthyroidism, rash, pruritus and asthenia, and the ctDNA percentages (68%, 25%, 50.0%, 77.3%, 89.7%). For the tobemstomig ORR, 37.5% is 15 of 40, which keeps the patient without a post-baseline assessment in the denominator; 15 of 39 would print as 38.5%.

Items not sealed, with the reason for each:

1. Arm 3 (atezolizumab plus tiragolumab) TLND count. The Table 1 TLND location rows for this arm are 9 (axillary), 6 (cervical/supraclavicular), 4 (inguinal) and 1 (iliac), a sum of 20 location incidences. The footnote states that one patient in this arm had surgery in two locations (inguinal and iliac), which gives 19 distinct patients. Table 2 reports 18 completed TLND (with 2 not performed: one progressive disease and one physician decision), and the text states that 18 patients underwent TLND. The other arms reconcile exactly under the same footnote rule: tobemstomig 39 incidences less one double count = 38 completed; tobemstomig plus tiragolumab 21 less two = 19 completed; nivolumab plus ipilimumab 22 = 22 completed. The arm 3 mismatch is one patient. No sealed kernel check applies: the location rows overlap by footnote, and supplement_conservation requires a verified partition. It is reported here as a discrepancy not tested by a kernel.
2. Pearson r = -0.45 with P = 0.0061 (non-viable tumor deposits at C2D1). The number of patients is not printed for this correlation, so no check binds a degrees-of-freedom value. Computed two-tailed P values are 0.0067 for N = 35 and 0.0059 for N = 36, and 0.0040 for N = 39; within the rounding bounds of r, only N = 35 or 36 reproduces the printed 0.0061. The other two correlations (r = -0.61, P < 0.0005; r = 0.64, P < 0.005) are consistent with each N from 35 to 39 and were not sealed for the same reason.
3. Pathological response categories by arm, from the Results text. Most counts are printed as number words (six, seven, eight, four, five, three, one); the binding gate cannot bind words. Percentages were checked by hand: 47.5%, 40.0%, 25.0% and 68.2% for pCR, 15.0% and 15.0% and 4.5% for npCR, and 17.5%, 20.0%, 5.0% and 4.5% for pPR each reproduce from whole counts over 40, 20, 20 and 22. The arm totals for pRR (32 of 40, 12 of 20, 17 of 22) and the MPR values (62.5%, 40.0%, 40.0%, 72.7%) also reproduce.
4. Registry deaths. The registry participant flow lists deaths in both cohorts: one each in the nivolumab plus ipilimumab, tobemstomig and tobemstomig plus tiragolumab arms, two in the atezolizumab plus tiragolumab arm, and five in cohort 2. The paper reports no fatal adverse events and does not report deaths by arm. The registry dropout categories are not adverse-event categories, so no comparison was sealed.
5. Immune-mediated rash compared with TRAE rash. Table 2 prints immune-mediated rash in 12, 6, 5 and 7 patients, while the text prints TRAE rash as 17.5%, 10.0%, 5.0% and 27.3%. The Table 2 caption states that its rows include all events with and without attribution to treatment, so the two rows are different populations and are not a finding.
6. Supplementary Tables 1 to 4 and the Extended Data figures were not used in any sealed check. Figure-based values (Figure 1c confidence intervals, Figure 2 biomarker distributions, Extended Data Figure 2 waterfall values) were not read.

The verdict is REPRODUCED_CLEAN on 13 sealed checks. Without the disclosure entry, the registry check flags the cohort 2 outcome as unmatched, so the pass rests on the paper's scope statement quoted above.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The registry result depends on the paper's scope. The second registered primary outcome concerns cohort 2, a separate population of 8 registered participants, so adding it would not change any cohort 1 ORR or pRR value printed in the paper. If the paper had claimed to report the whole trial, the missing cohort 2 outcome would be a divergence; it states the opposite.

For the unsealed arm 3 TLND item, no single printed count change closes the gap. Lowering any one printed location count by one changes that row's printed percentage: the iliac count would print 0.0% (not 5.0%), the inguinal count would print 15.0% (not 20.0%), the cervical count would print 25.0% (not 30.0%) and the axillary count would print 40.0% (not 45.0%). Removing the footnote double count would leave 20, not 18. The arithmetic therefore reflects two printed sources that disagree by one patient. The effect on any reported efficacy or safety percentage is zero, because the TLND location rows are not used in the pRR, ORR or adverse-event calculations.

Denominator sensitivity: TLND location percentages in Table 1 use the arm size (40, 20, 20 and 22) rather than the number of patients with TLND. For the tobemstomig arm, 13 of 38 would print as 34.2%, not 32.5%, so the printed percentages confirm the arm-size denominator. This does not change the sealed results.

Registry sensitivity: the published primary endpoint and the registered cohort 1 measure share the same definition (independent pathologic review; pCR plus npCR plus pPR; at surgery).

## Falsification Checks & Alternative Explanations

Alternative explanation 1: the paper left out a registered primary outcome without saying so. This was tested and does not hold. The Methods describe both cohorts, and the paper states that it reports data only from cohort 1, which covers the outcome registered for cohort 2. The paper does not mention that this outcome was registered as primary, and readers who want it must use the registry.

Alternative explanation 2: the registry entry was amended after the publication. Only the current record was retrieved. The amendment history was not checked against an archived snapshot, so an earlier registered list is not verified and is marked inconclusive in the examination inventory.

Alternative explanation 3 for the arm 3 TLND arithmetic: a different footnote rule, such as one of the Table 2 categories including a patient who was not operated on, would also need to be stated by the paper. The paper states only the double-location rule, so no alternative in the printed text closes the one-patient gap.

Alternative explanation 4 for the text percentages: values printed without counts could reflect a different denominator. Each value was tested against whole counts over the printed arm sizes, and each fits, so no alternative denominator is needed.

Alternative explanation 5 for the correlation: the N for the non-viable tumor deposit correlation is not stated. N = 35 (the patients with detectable baseline ctDNA) reproduces the printed P within rounding, which is consistent with the printed values. This is not a finding and is not sealed because N is not printed.

## Limitations & Scope of Verdict

The verdict is limited to the cached full text and to the current ClinicalTrials.gov record. Supplementary material, the reporting summary, the statistical analysis plan and the figure images were not retrieved; figure values (including the Clopper-Pearson intervals shown in figures) were not read off images and were not used. The registered primary list at the start of the study could not be verified because no archived snapshot was used.

Printed values, derived values and figure-read values are separate in this report. Printed values are the counts and percentages in the text, tables and registry fields. Derived values are the arm-level sums, the distinct-patient count of 19 for arm 3, and the computed correlation P values. No values were read off a figure image.

The rounding bounds used are the printed decimals: a one-decimal percentage carries a half-unit tolerance of 0.05 points, and a whole-number percentage carries 0.5 points. Under those bounds every sealed contingency cell reproduces exactly, and the percentages checked by hand reproduce with whole counts within the arm sizes.

The registry check compares outcome names, definitions and enrollment only. The arm 3 TLND difference of one patient remains open; no kernel check can test it because the location rows overlap.

The number of checks stated in this report is taken from the sealed record: 13 checks in total, of which 12 are contingency checks that passed and one is the registry check, which also passed.
