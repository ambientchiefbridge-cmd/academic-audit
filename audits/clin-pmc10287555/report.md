# Audit Report: Camonsertib in DNA damage response-deficient advanced solid tumors: phase 1 trial results.

- Work ID: `clin-pmc10287555`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02399-0`
- PMCID: `PMC10287555`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

The target is a phase 1 report published in Nature Medicine on 5 June 2023. It describes module 1 of the TRESR trial of camonsertib (RP-3500) monotherapy. The abstract and Results state the population as 120 patients with advanced solid tumors harboring loss-of-function alterations in DNA damage response genes. The canonical text and tables come from the JATS XML record anchored as `pmc_pmc10287555` in the proof (SHA-256 `da3044b28a5fad75b1f8148e0ba7fa67e4165a6c63ab5c00b2afce14cce2db0b`). Four ClinicalTrials.gov records (NCT04497116, NCT04855656, NCT04972110, NCT05405309) are cached as registry anchors. They were not used for any numeric check in this bundle.

The cached XML contains seven table-wrap elements. Table 1 (patient disposition), Table 2 (DLTs and TRAEs) and Table 3 (responses) carry cell bodies. The four Extended Data tables carry captions only in the cached record, so their cell contents were not available to the desk and no check uses them.

The printed sample sizes are: all patients n = 120 (Table 1 header), DLT-evaluable n = 92 (Table 2 header), and 12 patients in the M1c food-effect module, which the Table 2 footnote excludes from the DLT-evaluable population. The Results text states that 113 of 120 patients had at least one post-baseline tumor assessment.

## Audited Claims & Verbatim Quotes

The abstract states that the report covers "in 120 patients with advanced solid tumors harboring LOF alterations in DDR genes". The Results state that the authors "describe the results from 120 patients enrolled in module 1 of TRESR treated with camonsertib monotherapy", and that "113 of 120 patients had ≥1 post-baseline tumor assessment and were evaluable for response."

The Table 2 header reads "DLTs (all treated patients, DLT evaluable a ( n = 92))". Its footnote a reads "Patients enrolled in M1c (food effect study; n = 12) were not considered as part of the DLT-evaluable population." The Results state that "The dose-limiting toxicity (DLT) rate at the proposed preliminary RP2D was 8% (2/25)."

The Table 2 TRAE header reads "TRAEs b (all treated patients ( n = 120)) 5/2 schedule ( n = 25) 3/4 schedule ( n = 95)". Table 1 reads "All patients ( n = 120)". The Methods define the safety population as "all patients who received at least one dose of RP-3500."

Six claims in this bundle rest on these printed denominators: the sex, ECOG, prior-lines and tumor-type splits of the 120 patients, the 5/2 and 3/4 schedule split of the 120 treated patients, and the ten-column DLT cohort split of the 92 DLT-evaluable patients.

## Deterministic Forensic Verification

I ran 14 partition rows through the `supplement_conservation` kernel in `denominator_conservation` mode. The rows are: Table 1 sex, ECOG, prior lines, tumor type, enrollment gene, enrollment test type, origin, top-level allelic status (57 + 27 + 36), the non-biallelic sub-partition (20 + 3 + 3 + 1 = 27), the unknown sub-partition (26 + 9 + 1 = 36), central confirmation (83 + 26 = 109), the unconfirmed sub-partition (3 + 10 + 13 = 26), the Table 2 TRAE schedule split (25 + 95), and the Table 2 DLT cohort split (ten columns summing to 92). All 14 returned a raw discrepancy of 0 and the verdict REPRODUCED_CLEAN. No sibling split failed.

I sealed six of the 14 rows as substantive checks: sex, ECOG, prior lines and tumor type from Table 1, the TRAE schedule split from Table 2, and the DLT cohort split from Table 2. Each of these has printed percentages that reproduce from the counts. The other eight rows were not counted. Gene, test type and origin have no printed percentages. The two allelic sub-partitions and the two central-confirmation sub-partitions depend on a hierarchy I inferred from row order and indentation, which the table does not state explicitly.

I recalculated 60 printed percentages: 16 in Table 1, 22 in the TRAE table, 21 in the DLT table, and one in the Results text (8%, 2/25). All 60 reproduce at the printed precision. Three whole-number percentages in the Results text also reproduce: 13/113 rounds to 12%, 106/120 rounds to 88%, and 100/120 rounds to 83%. Several values sat about 0.02 from a rounding boundary, including 46.7% (exact 46.67), 53.3% (exact 53.33), 24.2% (exact 24.17) and 59.2% (exact 59.17). All of them reproduce.

Discrepancies I saw but did not count: (1) The 120 treated patients, the 92 DLT-evaluable patients and the 12 M1c patients leave 16 patients whose status the tables do not state. The DLT population is a documented subset, so no conservation rule fails, and I did not count this. (2) In the DLT cohort column with n = 5, the cells show three different DLT event types (anemia, platelet count decreased, febrile neutropenia) for a single patient with any DLT (1 of 5, 20.0%). The table does not show the event-to-patient mapping, so I did not treat this as a discrepancy. (3) Table 1 reports 10 reversion detections without a denominator, so no percentage check applies.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism in these rows is plain counting. Each split is a partition of its stated total, so the kernel tests whether the printed subgroup counts sum to that total. The printed totals are 120 for Table 1 and the TRAE table and 92 for the DLT table. Every split sums to its total exactly, so no counterfactual total is needed to reproduce a printed value.

Sensitivity follows the kernel tolerance. A subgroup count that is one lower or higher than printed would change the sum by one and would be flagged with a raw discrepancy of plus or minus one. A percentage would be flagged only when the derived value and the printed value differ by more than two half-units at the printed precision. At one decimal that is 0.1 percentage point, and at whole-number precision it is 1 point. Under that rule, none of the 60 recalculated percentages is flagged.

## Falsification Checks & Alternative Explanations

The methods quote required by the verdict is the Safety population definition quoted above. Under the alternative of a DLT-evaluable denominator of 104 (92 plus the 12 M1c patients), the DLT cohort split would still sum to 92, so the printed cohort counts do not depend on whether the M1c patients are added. A 120-patient denominator for the DLT percentages is ruled out by the printed percentages, which divide by the cohort n values (for example 2 of 4 gives 50.0%) and by 92 in the total column, not by 120.

The 16-patient gap between 120 and the sum of 92 and 12 is the main unexplained denominator in the tables. The text does not name the 16 patients or their status, and I did not treat it as a finding. The alternative that the 16 are treated patients outside the DLT-evaluable definition is consistent with the Table 2 footnote and the safety population definition. No check in this bundle fails under that alternative.

No benign alternative denominator was needed to reconcile any sealed split. The sealed checks reconcile under the printed totals as stated.

## Limitations & Scope of Verdict

This verdict covers only the printed counts and percentages in Tables 1 and 2, plus three whole-number percentages in the Results text. It does not recompute efficacy statistics, because the paper prints no confidence intervals or test statistics for the response rates in Table 3. Table 3 has no denominators that would support a conservation check. The Extended Data tables were not available in cell form, and the supplementary figures were not read. The four ClinicalTrials.gov records were not compared with the publication. The verdict makes no statement about the drug's clinical value, safety profile, or the authors' conclusions.
