# Audit Report: Nivolumab plus cabozantinib versus sunitinib for first-line treatment of advanced renal cell carcinoma: extended follow-up from the phase III randomised CheckMate 9ER trial.

- Work ID: `clin-pmc11046044`
- Track: `clinical-trials`
- DOI: `10.1016/j.esmoop.2024.102994`
- PMCID: `PMC11046044`
- Journal: ESMO open

## Target Work & Canonical Source Anchors

- `pmc_pmc11046044` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11046044&retmode=xml` (SHA-256: `c28da2310f5047b2e17fc631cdbfbdbebb823737b3f5dbcef448c6434538fd9b`)
- `ctgov_nct03141177` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03141177` (SHA-256: `c64569305ddc292ede87c252b4e9953231a92406de0350930b8f8b7d5987e394`)

The target is an extended follow-up of the randomised phase III CheckMate 9ER trial, comparing nivolumab plus cabozantinib (NIVO + CABO, N = 323 in the intent-to-treat population) with sunitinib (SUN, N = 328) in first-line advanced renal cell carcinoma. The analysis covers progression-free survival, overall survival, confirmed objective response rate (ORR) with exact Clopper-Pearson intervals, response categories by International Metastatic Renal Cell Carcinoma Database Consortium (IMDC) risk group, subsequent anticancer therapy, and safety. The full-text JATS XML was the only source used for checks. The ClinicalTrials.gov record was not used for any check. Figure images were not retrieved.

## Audited Claims & Verbatim Quotes

The claims audited were the count-percentage pairs in the results and safety text, the two results tables (Table 1: response by arm and IMDC group; Table 2: subsequent therapy by arm and IMDC group), the ORR confidence intervals, the hazard ratios and their intervals, and the text statements that repeat a number from a table.

The sealed discrepancy is a corticosteroid sentence in the results (section 3), quoted verbatim from the XML: "Overall, 21.9% (70/320) of patients treated with NIVO + CABO required continuous corticosteroids (≥40 mg prednisone daily or equivalent) for any duration of time to manage immune-mediated AEs; 12.8% (41/320) and 5.3% (17/32) received corticosteroids (≥40 mg prednisone daily or equivalent) continuously for ≥14 days and ≥30 days, respectively." The safety paragraph states that exposure and safety were analysed in all treated patients, with N = 320 (for example, "97.2% (311/320)" and "66.9% (214/320)").

Two discussion statements were not sealed. The discussion gives "median OS ... (49.5 versus 29.2 months)" for the combined intermediate/poor group. The results print no median overall survival for that group, and the two figures are the ITT NIVO + CABO median and the lower 95% limit of the ITT SUN median (35.5, 29.2-42.3). The discussion also gives "PFS 15.6 months versus 7.1 months" for that group. The results text prints no median progression-free survival for the group, and 7.1 (6.1-9.2) is the SUN median time to treatment discontinuation for the same group.

## Deterministic Forensic Verification

Kernel contingency checks were run on the 37 count rows of Tables 1 and 2, covering 251 printed percentage cells, each reproduced on its printed column n. No cell produced an anomaly. The five response-category rows of Table 1 sum to the printed column n in all ten columns (323, 328, 74, 72, 188, 188, 61, 68, 249, 256). The count rows of Table 2 also satisfy the partition ITT = favourable + intermediate + poor and intermediate/poor = intermediate + poor in every row (hand sums, derived).

The exact Clopper-Pearson 95% intervals were recomputed from the printed responder counts for all ten ORR entries (for example 181/323 gives 50.4 to 61.5; 59/256 gives 18.0 to 28.7). All ten match the printed limits to one decimal place.

The safety and subgroup text contains 74 count-percentage pairs. Seventy-three reproduce at one decimal on the printed denominator. The exception is 5.3% (17/32), which was sealed as check chk-clin-corticosteroid-17-of-32 with verdict CONTINGENCY_MARGIN_IMPOSSIBILITY. The kernel reports a percentage mismatch: 17/32 = 53.125%, against the printed 5.3.

Ten hazard ratios with their intervals were checked by the geometric midpoint of the printed limits. All fall within rounding of the printed hazard ratio, including favourable-risk OS (1.07, 0.63-1.79; midpoint 1.062, with the printed limits allowing midpoints from about 1.056 to 1.068). These were hand checks and were not sealed, because Cox hazard ratios are not exact Wald midpoints and the limits are rounded to two decimals.

Sealed result: one check, chk-clin-corticosteroid-17-of-32, verdict CONTINGENCY_MARGIN_IMPOSSIBILITY, severity tier2_table_arithmetic, headline impact does_not_affect_headline. Table 1 and Table 2 rows all passed the kernel and are recorded in the inventory rather than as separate sealed checks. The sealed check has no verdict change from the ITT response rates or survival estimates.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed value 5.3% is reproduced by 17 of 320 (17/320 = 5.31%, derived). Across the rounding window of one decimal, 5.3% is reproduced by any denominator from 318 to 323 (derived). The sentence itself settles the choice. Its other two values, 21.9% (70/320) and 12.8% (41/320), reproduce only with N = 320 among denominators from 300 to 330 (derived), and the ITT N of 323 gives 21.7% and 12.7% for those counts (derived). The printed count implied by 5.3% of 320 is 16.8 to 17.1, so the count 17 is consistent. The printed 17/32 would be 53.1%. The discrepancy is consistent with a dropped zero in the denominator.

The value that would have reproduced the printed percentage is a denominator between 318 and 323 for the count 17, and 320 is the only one that also reproduces the other two values in the sentence. No headline value depends on this figure: the sentence reports corticosteroid exposure, and the headline response and survival results are not derived from it.

Printed values are the counts and percentages in the text and tables. Derived values are the recomputed percentages, intervals, sums and hazard-ratio midpoints given above. No value was read off a figure image.

## Falsification Checks & Alternative Explanations

The table footnote of Table 1 states that all values are presented as patient counts with percentages unless otherwise specified, and the check records that the table footnotes were read. The missing-data and population statement quoted for the check is: "Exposure, safety and tolerability were analysed in all treated patients (patients who received at least one dose of any study drug)." The paper does not state a separate missing-data count for the safety population.

Alternative explanations were tested. First, a different denominator: ITT N = 323 was tested and rejected because the two other percentages in the same sentence do not reproduce on it. Second, rounding: 5.3 cannot be reached from 17/32 under any rounding convention, since the exact value is 53.1. Third, a different count: the count implied by 5.3% of 320 is 17, so the count itself is not in question; the denominator is. Fourth, a different quantity: the subsequent-therapy row "Nivolumab 17 (5.3)" in Table 2 is a different endpoint. It prints the count 17 with 5.3% on the ITT N of 323 (17/323 = 5.26%, derived), which agrees with the count but not with the denominator of the corticosteroid sentence, so it does not settle the denominator.

The discussion statements were not sealed. For the 49.5 versus 29.2 month overall survival figures, no claim_consistency match is possible because the results print no median for the intermediate/poor group; the numbers match intent-to-treat values. For the 15.6 versus 7.1 month progression-free survival figures, the endpoint is not printed in the text, and the figure that would show it was not retrieved. These are reported here as unsealed discrepancies in the text, not as findings.

## Limitations & Scope of Verdict

The audit covers the full-text XML of the target article and the tables and text printed in it. Figure images were not retrieved, so Kaplan-Meier values, median progression-free survival and overall survival for the intermediate/poor group, and any value readable only from a figure were not checked. The ClinicalTrials.gov record was not used. No supplementary material was retrieved, so the supplementary figure on sequential treatment and any supplementary tables were not checked.

The verdict is limited to the sealed check. One percentage in the results text does not reproduce from its own count and denominator, and its most consistent reading is a denominator of 320. The verdict does not state what the underlying analysis found, and it does not assess the trial design, the statistical methods or the clinical conclusions.

The counts in Table 1 and Table 2 reproduce from the printed percentages, and the response categories sum to the printed totals. Those counts were not matched to the patient-level data, which were not available. The overall survival and progression-free survival medians and hazard ratios in the text were checked only for internal consistency with the printed intervals and with the tables where the same quantity is printed.
