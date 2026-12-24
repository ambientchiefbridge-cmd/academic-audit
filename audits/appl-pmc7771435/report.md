# Audit Report: COVID-19 Serology at Population Scale: SARS-CoV-2-Specific Antibody Responses in Saliva

- Work ID: `appl-pmc7771435`
- Track: `applied-econ`
- DOI: `10.1128/jcm.02204-20`
- PMCID: `PMC7771435`
- Journal: Journal of Clinical Microbiology

## Target Work & Canonical Source Anchors

- `pmc_pmc7771435` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7771435&retmode=xml` (SHA-256: `e737fc8634f909640fa801fd1844d55952deffac38aadea2b9e02f70c4dd6623`)

The target is a 2020 research article that develops a multiplex bead-based immunoassay for SARS-CoV-2-specific IgG, IgA and IgM in saliva and compares it with serum. The stated objectives are assay development, comparison of saliva and serum performance, and description of antibody kinetics by days since symptom onset. The methods state that samples came from patients in three settings at Emory University and from collaborators at Johns Hopkins University. The only table in the main text is Table 1, which gives participant and sample counts for saliva and serum, split into SARS-CoV-2 PCR-positive and PCR-negative groups, plus a matched-sample block. The audit used the cached JATS XML whose SHA-256 is given above. The `applied-econ` track label was assigned by the scaffold; the paper is a laboratory assay study, and the label does not describe its content. It was left unchanged.

## Audited Claims & Verbatim Quotes

The audited object is Table 1. The extracted table text (XPath `.//table-wrap[@id='T1']`) includes the verbatim fragment "All samples 138 (100) 167 (100) 171 (100) 322 (100)", followed by the PCR-positive and PCR-negative rows and the matched block. The methods sentence used as the falsification anchor is "Saliva and serum samples were provided by collaborators from Emory University from patients in three settings".

The main text also prints several performance percentages. The Results and Discussion quote the anti-N IgG operating point as "anti-N IgG [100% sensitivity and 99% specificity]" and the anti-RBD IgG point as "93% sensitivity and 100% specificity" at 10 days or more after symptom onset. The Results also state that "98% of convalescent-phase sera contained SARS-CoV-1 N-reactive IgG and IgA" and that "all (24/24; 100%) saliva samples" from cases at more than 14 days reacted with the SARS-CoV-1 N antigen. These statements were not tested, for the reasons given in the verification section.

## Deterministic Forensic Verification

Rows run: 5. Rows sealed: 5. Each check is a `contingency` run. The block's PCR-positive and PCR-negative counts form a one-column table, `reported_col_totals` is set to the printed block total, and `reported_percentages` lists each printed whole-number percentage at 0 decimals. The printed values are the counts, totals and percentages. The derived values are the column sums and the exact percentages.

| Check | Block (printed total) | Counts | Sum | Printed percentages | Result |
|---|---|---|---|---|---|
| chk-1 | Saliva participants (138) | 33 + 105 | 138 | 24, 76 | reproduces |
| chk-2 | Saliva samples (167) | 33 + 134 | 167 | 20, 80 | reproduces |
| chk-3 | Serum participants (171) | 59 + 112 | 171 | 35, 65 | reproduces |
| chk-4 | Serum samples (322) | 204 + 118 | 322 | 63, 37 | reproduces |
| chk-5 | Matched samples (28) | 22 + 6 | 28 | 79, 21 | reproduces |

Sibling variables were all run. Every Table 1 block (saliva and serum, participants and samples, and the matched block) was checked, and none failed. The matched participant column and the matched sample column print identical counts (28, 22 and 6), so they were treated as one check, not two.

Rounding bounds (derived by hand and confirmed by the kernel). For a printed integer percentage p and count c, the denominator d must satisfy 100c/d in the interval [p - 0.5, p + 0.5). The table lists each exact value, the implied range of d, and the distance of the exact value from the nearest rounding edge.

| Row | Count | Printed total | Exact % (derived) | Printed % | Implied denominator range | Distance to edges (pp) |
|---|---|---|---|---|---|---|
| Saliva participants, PCR-positive | 33 | 138 | 23.913 | 24 | 135 to 140 | 0.413 / 0.587 |
| Saliva participants, PCR-negative | 105 | 138 | 76.087 | 76 | 138 to 139 | 0.587 / 0.413 |
| Saliva samples, PCR-positive | 33 | 167 | 19.760 | 20 | 161 to 169 | 0.260 / 0.740 |
| Saliva samples, PCR-negative | 134 | 167 | 80.240 | 80 | 167 to 168 | 0.740 / 0.260 |
| Serum participants, PCR-positive | 59 | 171 | 34.503 | 35 | 167 to 171 | 0.003 / 0.997 |
| Serum participants, PCR-negative | 112 | 171 | 65.497 | 65 | 171 to 173 | 0.997 / 0.003 |
| Serum samples, PCR-positive | 204 | 322 | 63.354 | 63 | 322 to 326 | 0.854 / 0.146 |
| Serum samples, PCR-negative | 118 | 322 | 36.646 | 37 | 315 to 323 | 0.146 / 0.854 |
| Matched, PCR-positive | 22 | 28 | 78.571 | 79 | 28 | 0.071 / 0.929 |
| Matched, PCR-negative | 6 | 28 | 21.429 | 21 | 28 to 29 | 0.929 / 0.071 |

Rows near a threshold: the two serum participant percentages sit about 0.003 percentage points from a rounding edge. 59/171 is 34.503%, printed as 35, and 112/171 is 65.497%, printed as 65. Both reproduce at the printed total of 171, which is the edge of each implied denominator range. No other row is within 0.07 points of an edge.

Discrepancies seen but not sealed: none in Table 1. No count sum and no printed percentage failed.

Not tested, with reasons. The 100% and 99% anti-N figures, the 93% and 100% anti-RBD figures, and the 98% figure for convalescent sera are not tested because the main text does not print their denominators. The denominators are presumably in the sensitivity and specificity heatmap (Figure 3) and the reactivity figures (Figure 4), which were not read at the cell level. The "24/24; 100%" statement reproduces arithmetically (24 divided by 24 is 100%), but a single proportion is not a conservation check and is not counted. The Wilcoxon, LOESS and kinetics results have no printed test statistics in the main text, and the supplementary Tables S1 to S3 were not used.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism that the check tests is the denominator. Each printed percentage is consistent with the block's own total and not with the other block's total. For example, 33 divided by 138 gives 23.9%, which prints as 24, but 33 divided by 167 gives 19.8%, which prints as 20. The saliva-sample column therefore uses 167 and the saliva-participant column uses 138, and each printed percentage pins its own denominator. A different denominator would change the printed value, so the test is not trivially satisfied.

The percentage check alone does not pin the total exactly. For the saliva-participant PCR-negative row, a total of 139 would also print 76%, so the printed total of 138 is confirmed by the count sum (33 plus 105 equals 138) and not by the percentage. For the serum-participant rows, a total of 171 is at the edge of the implied range for both printed percentages (167 to 171 and 171 to 173), so a total of 171 is the only value that is consistent with both rows as printed. This is a rounding observation and not a discrepancy.

## Falsification Checks & Alternative Explanations

Alternative denominator. Using the participant total (138) for the sample-column percentages, or the sample total (167) for the participant-column percentages, does not reproduce the printed values (33/167 is 19.8%, not 24%). The printed percentages therefore use the column-specific totals.

Alternative rounding. No printed percentage lies exactly on a half-unit boundary. The two serum-participant rows lie within 0.003 points of an edge, and both still reproduce under standard rounding. No alternative rounding convention is needed.

Methods dependence. The counts and totals are described in the methods as the sample composition of the study, and the methods quote used in each check is the sentence about the collaborator-provided samples. The checks depend on the printed table alone and do not rely on any undisclosed exclusion rule.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the arithmetic of Table 1 only. It rests on five substantive checks: four column-block count reconciliations and one matched-block reconciliation, each with printed percentages that reproduce. It makes no statement about assay validity, about the sensitivity and specificity claims, or about the kinetic results, all of which are outside the scope of the deterministic checks in this bundle. The denominators for the performance percentages are not printed in the main text, and the figures were not read at the cell level, so those claims are not verified here. The supplementary tables were not used. The `applied-econ` track is the scaffold's assignment and is not a description of this laboratory assay paper.
