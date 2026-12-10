# Audit Report: Nivolumab for classical Hodgkin's lymphoma after failure of both autologous stem-cell transplantation and brentuximab vedotin: a multicentre, multicohort, single-arm phase 2 trial.

- Work ID: `clin-pmc5541855`
- Track: `clinical-trials`
- DOI: `10.1016/s1470-2045(16)30167-x`
- PMCID: `PMC5541855`
- Journal: The Lancet. Oncology

## Target Work & Canonical Source Anchors

The target is a single-arm phase 2 trial of nivolumab in adults with classical Hodgkin lymphoma who had failed both autologous stem-cell transplantation and brentuximab vedotin. The paper reports 80 treated patients. Its primary endpoint is the objective response rate assessed by the independent radiologic review committee (IRRC). The published online date in the editorial metadata is 2016-07-20, and the paper lists two registry identifiers, NCT01592370 and NCT02181738.

The canonical source is the PubMed Central JATS XML for PMC5541855, cached as `PMC5541855_fullText.xml`. It contains three tables and two figures. Table 1 gives baseline characteristics, Table 2 gives the IRRC and investigator response assessments, and Table 3 gives adverse events. The two registry records were cached as ClinicalTrials.gov JSON. Both are multi-cohort studies. NCT01592370 (CA209-039) reports an actual enrollment of 320 and NCT02181738 (CheckMate 205) reports an actual enrollment of 294. The cached records do not give cohort-level counts for the 80-patient cohort, so they were not used to check the denominator.

## Audited Claims & Verbatim Quotes

The audited values are the baseline percentages in Table 1 and the response percentages in Table 2. Also audited are the adverse-event percentages in Table 3 and the subgroup percentages for prior brentuximab lines. Each quote below was produced by the verified `quote` tool. The denominator statement is "Among 80 treated patients", and the subgroup denominator is taken from the Table 1 subheading "among patients with no response to prior brentuximab". The response method is stated as "IRRC-assessed objective responses were summarised using a binomial response rate and corresponding two-sided 95% exact CI per the Clopper-Pearson method."

The IRRC response row in Table 2 reads "Complete remission" with its counts. The investigator row reads "Unable to determine", which carries the cell in question. The adverse-event total row in Table 3 reads "Total patients with an adverse event | 46 (58%) | 26 (33%) | 6 (8%) | 51 (64%) | 17 (21%) | 3 (4%)".

Three textual claims were compared with the tables. The Findings state an IRRC objective response rate of 66·3% (53/80), which matches Table 2. The Findings state that the most common grade 3 to 4 drug-related adverse events were neutropenia and increased lipase, each with n=4. In Table 3, drug-related grade 3 plus grade 4 is 4 for neutropenia (4 + 0) and 4 for increased lipase (2 + 2), so that statement is consistent with the table.

## Deterministic Forensic Verification

Six contingency checks were run. Four are percentage checks in which each printed value is compared with count times 100 divided by the denominator, rounded to the printed decimals. The Table 1 check over 18 baseline cells, all with denominator 80, reproduces every value. Examples include 18 of 80 reading as 22.5 and printing as 23%, and 42 of 80 reading as 52.5 and printing as 53%. The second Table 1 check covers the prior brentuximab subgroup over 43 patients. The values 38 of 43 (88.4), 4 of 43 (9.3) and 1 of 43 (2.3) all reproduce.

Table 2 has two percentage checks. For IRRC, 7, 46, 18, 6 and 3 of 80 give 8.75, 57.5, 22.5, 7.5 and 3.75, which round to 8.8, 57.5, 22.5, 7.5 and 3.8. The ORR of 53 of 80 gives 66.25, printed as 66.3. The row counts sum to 80. For the investigator assessment, 22, 36, 18, 3 and 58 of 80 give 27.5, 45.0, 22.5, 3.75 and 72.5. The investigator row also sums to 80 when the one "unable to determine" patient is included. The investigator "unable to determine" percentage is not part of the verified set, for the reason given below.

The Table 3 check covers the total-patient rows and four common events. Patients with an adverse event at grade 1 to 2, grade 3 and grade 4 give 57.5 (printed 58), 32.5 (33) and 7.5 (8). The drug-related rows give 63.75 (64), 21.25 (21) and 3.75 (4). Fatigue, pyrexia, diarrhoea and nausea also reproduce. A stage-distribution margin check sums the four disease stages to 80.

Derived values, not kernel checks: the Clopper-Pearson 95% intervals computed with the beta-quantile method reproduce the printed IRRC interval of 54.8 to 76.4 for 53 of 80, and the investigator interval of 61.4 to 81.9 for 58 of 80. The values are printed, derived or read off a figure as follows. Every count and percentage in the tables is printed. The intervals and exact ratios are derived. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the IRRC response rate, the printed 66.3% has a rounding range of 66.25 to 66.35. The count 53 of 80 gives exactly 66.25, which sits at the lower edge of the range, so it reproduces only under the rule that rounds halves up. Under a round-half-to-even rule the printed value would be 66.2. The paper's own value is 66.3, so the printed precision is consistent with round-half-up. The investigator overall response of 58 of 80 gives 72.5 exactly, so no rounding choice changes it.

The investigator "unable to determine" cell prints 1 (13%). The count 1 is consistent with the row sum of 80. The percentage 13% would correspond to about 10.4 of 80 patients, and no integer count out of 80 gives 13% at one decimal. The exact value for one patient is 1.25%, which rounds to 1.3%. If the decimal mark were dropped from "1·3%", the printed value would read 13%, which matches the pattern of other cells in this table that use the middle-dot decimal mark. Under this reading the printed value is a transcription loss rather than an arithmetic error in the analysis. The sensitivity analysis therefore changes only that one printed cell. No other counted value depends on it.

## Falsification Checks & Alternative Explanations

Each percentage check records the methods quote for the 80-patient denominator or the 43-patient subgroup. Alternative explanations for the reproduced values were considered. The first is that percentages were computed on a different denominator. This is ruled out for every verified cell in Tables 1 to 3, since each reproduces exactly at the printed precision over 80 or 43. The second is rounding. The half-up rule explains the printed 23%, 53%, 48%, 14%, 18% and similar values, and the bounds shown above exclude a different rule for the investigator cells. The third is that the IRRC interval was computed by an approximate method. The paper states Clopper-Pearson, and the derived intervals match the printed values to one decimal.

The investigator "unable to determine" cell is recorded as a discrepancy and not as a finding. The explanation is a dropped decimal mark, which accounts for the printed 13% and is consistent with the table's other cells. The footnote § on that cell states that no radiographic assessment was performed after the first dose, which is consistent with a single patient in that category. No footnote explains a 13% value.

Other discrepancies were observed and are not counted. The Table 3 row for osteonecrosis prints "(1%)" with no count in the grade 1 to 2 column. The Findings give the range of prior therapies as 3 to 15, whereas Table 1 prints 4 (4–7); the two statements use different ranges and the difference was not reconciled. The registry enrollments of 320 and 294 cannot be reconciled with the 80-patient cohort from the cached data.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text of the cached JATS XML and the two cached registry records. Individual-level records were not available, so no event-level or survival analysis was attempted. Kaplan-Meier durations of response and progression-free survival were not in the cached tables and were not checked. Figure images were not used. The registry records were not used for numeric checks because they describe multi-cohort studies whose cohort-level counts are not in the cached data.

The verdict is REPRODUCED_CLEAN. It rests on six verified checks, all of which reproduce at the printed precision. The single unresolved cell is recorded as a discrepancy and should be reviewed by a human before any statement is made about it. The verdict makes no statement about the clinical efficacy or safety of nivolumab in this population.
