# Audit Report: Efficacy and safety of avalglucosidase alfa in patients with late-onset Pompe disease after 145 weeks of treatment during the COMET trial.

- Work ID: `clin-pmc12357813`
- Track: `clinical-trials`
- DOI: `10.1007/s00415-025-13266-y`
- PMCID: `PMC12357813`
- Journal: Journal of neurology

## Target Work & Canonical Source Anchors

The target is a 2025 Journal of Neurology report on the 145-week extension of the COMET trial of avalglucosidase alfa in late-onset Pompe disease. The paper compares an arm that received avalglucosidase alfa throughout (N = 51) with a switch arm that moved from alglucosidase alfa to avalglucosidase alfa after week 49 (N = 44). The data cut-off is March 11, 2022.

The canonical source is the PMC JATS XML for PMC12357813, retrieved from the NCBI efetch endpoint with SHA-256 `db7355994a99ba40ce875cfb46ba5e818149f4fe4ca647c99d1a461e75511a28`, as recorded in the scaffolded source list. The trial registry record NCT02782741 was also cached (status COMPLETED, enrollment type ACTUAL, enrollment count 101). The only printed table in the paper is Table 1, a summary of adverse events by arm. The efficacy results (least squares mean changes and their standard errors, and mean percent changes in biomarkers) appear only in figure images, so they were not used in any check.

## Audited Claims & Verbatim Quotes

Table 1 is the audited table. The header reads "Avalglucosidase alfa arm a ( N = 51) Switch arm a ( N = 44)", and the rows include "Any adverse event 50 (98) 43 (98)", "Serious adverse events 18 (35) 12 (27)", "Severe adverse events 12 (24) 10 (23)", and "Adverse events leading to death 0 1 (2)". The table footnote defines the entries with the sentence "Numbers reported are the number (%) of participants with at least 1 TEAE in each category", which is the sentence used as the methods quote for both checks.

The Results text states "In the avalglucosidase alfa arm, 12/51 (23.5%) participants had titers" at or above 12,800. That sentence is not part of Table 1 and was verified by hand only: 12 divided by 51 is 23.53 percent, which rounds to 23.5 percent (derived). It is reported here and is not counted as a kernel check.

Each quotation above was located in the cached JATS XML with `desk.py quote`, and the source locator stored in each check of `proof.json` is the verified locator for that row.

## Deterministic Forensic Verification

Two contingency checks were run. Check chk-1 covers the arm-level rows for any adverse event, adverse events potentially related to treatment, serious adverse events, and serious adverse events potentially related to treatment. Its two-by-two table is [[50, 43], [1, 1]], where the second row gives the participants without any adverse event (51 less 50 and 44 less 43, both derived). The check tested eight printed percentages against the arm denominators 51 and 44 at zero decimal places, and it tested the grand total of 95 against the stated subject count. Check chk-2 covers the severe adverse events, adverse events leading to permanent discontinuation, adverse events leading to death, and protocol-defined infusion-associated reactions. Its table is [[12, 10], [39, 34]], with the non-severe counts derived as 51 less 12 and 44 less 10. It tested eight more printed percentages against the same denominators.

Both checks reproduced all sixteen printed percentages at zero decimal places. The derived row and column totals match the printed arm sizes, 51 and 44, and the grand total of 95 does not exceed a stated subject count of 95, which is the sum of the printed arm sizes (derived) rather than a separately printed total. The two checks cover disjoint rows of the same table, so they are counted as two checks but rest on one printed table.

Additional arithmetic was done by hand. The footnote to Table 1 says that five participants discontinued treatment during the extension period, and the table gives 2 (4 percent) in the avalglucosidase alfa arm and 3 (7 percent) in the switch arm, which sum to 5 (derived). The 0 and 1 (2 percent) entries for death reproduce as 0 of 51 and 1 of 44 (derived).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the audited arithmetic is organised. Each event row is a count of participants with at least one event, divided by the arm size printed in the table header. The percentage in each cell is therefore sensitive only to the denominator. If the denominator were 50 instead of 51, the count of 50 would give 100 percent rather than 98 percent, and if it were 45 instead of 44, the count of 43 would give 95.6 percent rather than 98 percent (derived). For the two 98 percent cells, the only integer denominators that round to 98 percent at zero decimals are 51 for the count of 50 and 44 for the count of 43 (derived).

The rounding bound for each printed percentage is the half-unit interval at zero decimal places. All sixteen printed values reproduce under that bound (derived). The two closest cells are 12 of 51, an exact 23.53 percent that lies 0.03 points above the 23.5 boundary, and 2 of 44, an exact 4.55 percent that lies 0.05 points above the 4.5 boundary (derived). Both remain in their printed bins, so the rounding bounds do not change any conclusion.

The efficacy results were not recomputed. They appear as least squares means and standard errors in figure images, and reading values from those images would produce figure-derived estimates that are not printed in the text. No sensitivity analysis was run on those estimates.

## Falsification Checks & Alternative Explanations

The first alternative explanation is that the registry enrollment count of 101 for NCT02782741 is the number of participants enrolled across the whole trial, and that 95 participants is the number who entered the extension period. The enrollment field of the cached registry record does not state the period that the count covers, so this explanation can neither be confirmed nor excluded from the cached material. The difference is reported here and is not counted as a finding.

The second alternative explanation is that the percentages in Table 1 use a denominator other than the arm sizes. The footnote states that the numbers are the number (%) of participants with at least one event in each category, which implies a denominator of the arm size. All sixteen printed percentages reproduce under that denominator, so no other denominator is needed.

The third explanation concerns the 12 of 51 (23.5 percent) titer sentence in the Results text. That value reproduces by hand under the arm size of 51. It is a titer category rather than an adverse-event category, so it was not placed in a kernel check.

No falsification check was run against the efficacy figures, because their values are not printed in the text and a figure read would not be a printed value.

## Limitations & Scope of Verdict

The verdict covers only the printed arithmetic in Table 1 and the sentences quoted above. It does not verify the efficacy results, the biomarker results, or the antibody titer figures, all of which appear only in figure images or supplementary material. The supplementary file (a DOCX) was not in the cached source, so it was not checked. The verdict also does not assess the trial design, the choice of endpoints, or the handling of missing data, which the paper does not describe in a form that the kernel can recompute.

Because only one printed table supports the checks, the two contingency checks rest on the same source table, with disjoint rows. The verdict is REPRODUCED_CLEAN, meaning that the two checks reproduced all sixteen printed percentages. The registry enrollment count of 101 differing from the 95 participants in the two arms is reported as a discrepancy and was not counted as a finding.
