# Audit Report: Antitumour activity of neratinib in patients with HER2-mutant advanced biliary tract cancers.

- Work ID: `clin-pmc9902444`
- Track: `clinical-trials`
- DOI: `10.1038/s41467-023-36399-y`
- PMCID: `PMC9902444`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The target is the HER2-mutant biliary tract cancer cohort of the SUMMIT basket trial of neratinib, reported in Nature communications. The canonical anchors are the PMC JATS XML for PMC9902444 and the ClinicalTrials.gov record for NCT01953926. Both are recorded with SHA-256 hashes in `source_snapshot.json`. The cached full text contains three printed tables and five figure blobs. Figure images were not used for any value in this audit.

The paper describes a single-arm, open-label phase 2 cohort. The abstract states the cohort as 25 treatment-refractory patients, and Table 2 labels the activity analysis as n = 25. The data cut-off printed under Table 1 is January 22, 2021. The ClinicalTrials.gov record describes the whole basket study and lists an enrollment count of 582 (actual). That field covers all cohorts of the study, so it was not compared with the cohort count of 25. The registry's primary outcome text refers to other cohorts and was not compared with the paper's endpoints. The precheck recorded a post-completion registry update 435 days after the primary completion date. That is a timing fact in the registry record and is not counted as a finding here.

## Audited Claims & Verbatim Quotes

The following statements were extracted with the quote tool and are reproduced as verified source text.

1. Abstract: "Among 25 treatment-refractory patients (11 cholangiocarcinoma, 10 gallbladder, 4 ampullary cancers), the ORR is 16% (95% CI 4.5-36.1%)."
2. Results: "Among the remaining 19, four had a confirmed PR" followed by "for a confirmed objective response rate (ORR) of 16%".
3. Results: "These confirmed PRs were observed in three patients with gallbladder carcinoma (3/10; 30%) and one with cholangiocarcinoma (1/11; 9%)."
4. Results: "The best overall response (BOR) rate was 20% (95% CI 6.8-40.7%)" and "the disease control rate (DCR; not a prespecified analysis) was 24.0% (95% CI 9.3-45.1%)."
5. Results: "The duration of response (DoR) for the four patients with PR were 3.0, 3.7 (censored), 3.8, and 4.7 months."
6. Methods: "The Clopper-Pearson method was used to calculate ORR and CBR 95% CIs."
7. Methods: "summarised in the safety analysis set (all patients receiving at least one neratinib dose)."
8. Subgroup text: "Among 10 patients with tumours wild type for both TP53 and CDK2NA , two (20%) achieved a PR."
9. Genomics: "Based on retrospective central NGS (23 of 25 patients)".

Printed table values used as inputs, read from the JATS table markup: Table 1 tumour site counts (cholangiocarcinoma 11, gallbladder 10, ampulla of Vater 4); Table 2 response counts (CR 0, PR 4, SD at least 16 weeks 3, objective response at week 8 2/18 (11.1%)); Table 3 adverse-event rows with grade 1/2 and grade 3/4 splits.

## Deterministic Forensic Verification

Two `contingency` checks were counted. Each uses printed counts only.

Check 1 (`chk-subgroup-response-contingency`) tests the confirmed-response counts by tumour site. The rows are gallbladder 3 of 10, cholangiocarcinoma 1 of 11, and ampulla of Vater 0 of 4. The row totals 10, 11 and 4 sum to 25, which matches the printed cohort. The responder column sums to 4, which matches the printed confirmed PR count and ORR numerator. The printed percentages 30% (3/10) and 9% (1/11) reproduce at 0 decimal places. The Table 1 site percentages 40%, 44% and 16% over a denominator of 25 also reproduce at 0 decimal places.

Check 2 (`chk-tp53-cdkn2a-pr-contingency`) tests the PR counts by co-mutation group. The rows are wild type for both TP53 and CDKN2A, 2 of 10; TP53 mutant without CDKN2A, 2 of 8; and both mutated, 0 of 5. The row totals sum to 23, which matches the printed NGS-evaluable count (23 of 25). The printed 20% and 25% reproduce exactly. The text does not state whether the unconfirmed PR (V659E) is counted in these subgroup tallies. The subgroup PR total of 4 equals the confirmed PR count, but the definition is not stated and the audit does not assume one.

Confidence intervals were recomputed in Python from the printed counts with the exact binomial (Clopper-Pearson) method named in the Methods. These are derived values, not printed ones. ORR 4 of 25 gives 4.54 to 36.08 percent, which agrees with the printed 4.5 to 36.1. BOR 5 of 25 gives 6.83 to 40.70 percent, which agrees with the printed 6.8 to 40.7. CBR 7 of 25 gives 12.07 to 49.39 percent, which agrees with the printed 12.1 to 49.4. The week-8 response 2 of 18 gives 11.11 percent, which agrees with the printed 11.1. The DCR 6 of 25 gives a lower bound of 9.36 percent, which rounds to 9.4 rather than the printed 9.3. That 0.06 point difference is below the 0.2 point threshold and is recorded as a discrepancy, not a finding.

Table 3 was checked row by row. All 21 rows satisfy all-grade count equals grade 1/2 plus grade 3/4 count. All 21 all-grade percentages reproduce at 0 decimal places over a denominator of 25. Several count tuples repeat across rows, for example 10/10/0 for fatigue and nausea, and 4/4/0 for dizziness, dry mouth and pyrexia. These rows have different labels and no test statistics, so they are not whole-row duplications and are not counted.

Kaplan-Meier PFS and OS estimates and their confidence intervals were not recomputed. The printed inputs do not include the event-time data needed for that.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The main sensitivity in this paper is the denominator of the objective response rate. The text states that, among the remaining 19 evaluable patients, four had a confirmed PR, and then reports an ORR of 16 percent. Dividing four by 19 gives 21.05 percent, with exact bounds of 6.05 to 45.57 percent. That value is derived here and is not printed in the paper. The printed 16.0 percent is reproduced only by a denominator of 25. Among denominators from 10 to 39, only 25 gives a value that rounds to 16.0 at one decimal place. The abstract, the Table 2 header, and the Clopper-Pearson bounds all point to 25. The discrepancy is in the wording of the text and is recorded here, not counted as a finding.

A second sensitivity concerns the duration-of-response values. The text lists 3.0, 3.7 (censored), 3.8, and 4.7 months. Table 2 lists 3.0, 3.6 (censored), 3.7, and 4.7 months. The two versions differ in two of four values. No recomputation is possible from printed inputs, so the discrepancy is recorded and not counted.

The counterfactual for the verdict is that a different ORR denominator would change the headline response rate by about five percentage points and widen the interval, while the two counted subgroup checks would be unchanged because they depend only on the printed subgroup counts. The verdict therefore does not depend on which denominator the authors intended.

## Falsification Checks & Alternative Explanations

The methods quote for both contingency checks is that the activity and safety summaries use the safety analysis set of all patients receiving at least one dose, which matches the printed denominator of 25.

Alternative explanation one: the subgroup counts come from a different analysis set. This is not supported, because the row totals sum to the printed cohort total of 25 for the site table and to the printed NGS-evaluable total of 23 for the genomic table.

Alternative explanation two: the 16 percent ORR is computed on 19 evaluable patients and the printed denominator of 25 is not the basis. This is not supported by the arithmetic, because only 25 reproduces the printed 16.0 percent and the printed Clopper-Pearson bounds, while 19 gives 21.1 percent.

Alternative explanation three: the subgroup PR tally includes the unconfirmed PR. The sum of 4 equals the confirmed count, so the tally is consistent with confirmed responses only. The text does not define the tally, and this is recorded as an unresolved wording question.

The precheck registry fields show that the registration was first submitted on 2013-09-26, before the recorded start date of 2013-09-30, and that the record was updated 435 days after the primary completion date. The precheck did not flag retrospective registration beyond 90 days. These are registry facts and are not counted as findings.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN and applies only to the two counted contingency checks. Those checks confirm that printed subgroup counts and percentages are arithmetically consistent with printed totals. They do not assess the efficacy claims, the trial design, the choice of endpoints, or the clinical interpretation of a single-arm cohort of 25 patients.

The supplementary tables and the supplementary data files listed in the snapshot were not retrieved or used. Figure images were not read, and no value was taken from a figure. Kaplan-Meier PFS and OS estimates were not recomputed.

Discrepancies recorded but not counted: the "remaining 19" wording against the 25-patient ORR denominator; the duration-of-response values in the text against Table 2; the DCR lower bound of 9.36 that rounds to 9.4 against the printed 9.3; the undefined PR tally in the co-mutation analysis; and repeated count tuples in Table 3 that are not whole-row duplications. None of these changes the counted checks.

No intent is inferred from any of these discrepancies. The audit describes printed numbers and their arithmetic only.
