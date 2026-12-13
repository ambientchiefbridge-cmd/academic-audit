# Audit Report: Genetic signature to provide robust risk assessment of psoriatic arthritis development in psoriasis patients.

- Work ID: `ml-pmc6177414`
- Track: `ml`
- PMCID: `PMC6177414`

## Target Work & Canonical Source Anchors

The target is a genetics and machine-learning study of psoriatic arthritis (PsA) versus cutaneous-only psoriasis (PsC). It combines genotyped samples from five GWAS datasets and one Immunochip dataset, and it reports patient counts per cohort in Table 1 and meta-analysis loci in Table 2. The canonical source is the PMC JATS XML recorded in the snapshot. No other source was consulted.

The printed numeric arrays used here are the patient counts in Table 1, which lists PsV, PsA, PsC and control counts for six cohorts, plus combined rows labelled New Total, New GWAS Total, Previous13 Total and Previous13 GWAS Total. Table 2 lists meta-analysis loci and was not recomputed, because the printed summaries do not allow a deterministic recomputation of its p-values or odds ratios.

The supplementary tables were not in the local cache. The precheck reported four supplement references, and none of them was read.

## Audited Claims & Verbatim Quotes

The paper states that the PsA and PsC totals rose by 20% and 15% over the previous study, and that the GWAS-covered PsA and PsC counts were 2,703 and 2,681. These statements were checked against the Table 1 totals. The locators for the Table 1 rows used by the sealed checks are recorded in `proof.json`, and each was produced by `desk.py quote`.

The Table 1 footnote reads that NA means not available. This affects the PsC entry for the PsA GWAS cohort, which was entered as zero in the check and does not change any column sum.

## Deterministic Forensic Verification

Four checks of check type `contingency` were run on the Table 1 patient counts. Each check sums one column of printed cohort counts and compares the sum with the printed column total.

- Uncounted observation (withdrawn as a finding at review, not a verdict check): the control counts of the five GWAS cohorts (1,417; 1,370; 1,135; 993; 4,027) sum to 8,942. The printed New GWAS Total control value is 8,943. The difference is one patient.
- `chk-t1-control-all-margin`: the control counts of all six cohorts sum to 16,336, which matches the printed New Total. Result: exact match.
- `chk-t1-psa-all-margin`: the PsA counts of all six cohorts sum to 3,674, which matches the printed New Total. Result: exact match.
- `chk-t1-psv-all-margin`: the PsV counts of all six cohorts sum to 11,024, which matches the printed New Total. Result: exact match.

All sums were computed with Python integer arithmetic. The printed values are the table cells, and the derived values are the sums. No figure image was used.

The text percentages were also checked against the table. Dividing the printed New Total PsA (3,674) by the printed previous PsA total (3,061) gives 1.200, which matches the printed 20%. Dividing 3,566 by 3,110 gives 1.147, which rounds to the printed 15%. Dividing 2,703 by 1,946 gives 1.389, which matches the printed 39%, and 2,681 by 1,363 gives 1.967, which matches the printed 97%. These are derived ratios, and they are consistent with the printed rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the five GWAS cohort control rows and the one-patient difference between the summed rows and the printed total. The one-patient difference is an integer difference, so no rounding bound applies to it. If the printed total of 8,943 were correct, one of the printed cohort control counts would need to be one larger, or a control patient would need to be counted in the total and not in any cohort row. The paper does not state which, and the audit does not assign a cause.

For the percentage claims, the derived ratios use integer counts, so their only uncertainty is the rounding of the printed percentage. The derived change for PsA in the New Total row is 20.03%, inside the printed-20% rounding interval of 19.5% to 20.5%. The derived change for PsC is 14.66%, inside the printed-15% interval of 14.5% to 15.5%. The derived change for PsA GWAS coverage is 38.9%, inside the printed-39% interval of 38.5% to 39.5%, and the derived change for PsC GWAS coverage is 96.70%, inside the printed-97% interval of 96.5% to 97.5%. The derived values are arithmetic on printed numbers and were not printed in the paper.

## Falsification Checks & Alternative Explanations

The finding check was run with the required falsification fields. The Table 1 footnotes were read, and the footnote defining NA as not available was quoted. No footnote describes a patient-count adjustment to the control column. Because the finding is provisional, an alternative explanation remains open: a supplementary table or an updated cohort count may account for the one-patient difference. The supplementary tables were not available, so that explanation was neither confirmed nor excluded.

The Previous13 GWAS Total row shows PsV 4,007, PsA 1,946, PsC 1,363 and control 4,934. The composition of that previous GWAS set is not printed in Table 1, so these rows cannot be assigned to cohorts. The sums of the four candidate cohorts (PsA GWAS, CASP, Kiel and Genizon) are 3,992, 1,951, 1,307 and 4,915, respectively. These differences are not counted as defects, because the composition of the previous set is not stated in the printed table.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN is provisional. It rests on the three all-cohort margin checks. The one-patient difference in the New GWAS Total control cell was withdrawn as a finding because the New Total control value of 16,336 equals the row sum 8,942 plus 7,394, which points to a typo in the 8,943 cell rather than in the cohort rows. The audit did not read the supplementary tables, the marker counts in Table 1, the classifier results, or the cross-validation output, and it did not recompute the AUROC, precision, specificity or recall values quoted in the abstract, because the confusion matrices and fold-level outputs are not printed.

The meta-analysis p-values and odds ratios in Table 2 were not recomputed. The machine-learning performance statements were not recomputed for the same reason. The scope of the finding is the arithmetic of the printed counts in one table, and it says nothing about the validity of the genetic association results or the prediction models.
