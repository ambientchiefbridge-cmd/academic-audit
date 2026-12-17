# Audit Report: Efficacy and Safety of Tralokinumab Across Racial Subgroups in Adults with Moderate-to-Severe Atopic Dermatitis: Post Hoc Analysis of Phase III Trials.

- Work ID: `clin-pmc12860764`
- Track: `clinical-trials`
- DOI: `10.1007/s40257-025-00985-1`
- PMCID: `PMC12860764`
- Journal: American journal of clinical dermatology

## Target Work & Canonical Source Anchors

- `pmc_pmc12860764` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12860764&retmode=xml` (SHA-256: `9b8cc2c8f827dec95fe53619e3c7f0f4e9e8e1587e352f4782003762bf6c218b`)
- `ctgov_nct03131648` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03131648` (SHA-256: `3469b0d02012f07eb3089f159d4607efbe7e440ef93d7a19032f25bc29b03819`)
- `ctgov_nct03160885` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03160885` (SHA-256: `2749bfebe7f6d8924fcdee391d840a549746251c81343f3733bc482c89da8c70`)
- `ctgov_nct03363854` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03363854` (SHA-256: `d5232056eb7c3e660f023be3354e738fa2bfa9fed5d2e3221e4e9bfe91a63821`)
- `ctgov_nct03587805` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03587805` (SHA-256: `68c0fb819b288c69b09cf990f7c79a37ab8694df44903f03befbfa169f82c629`)

The target is a post hoc analysis of tralokinumab efficacy and safety by self-reported racial subgroup (Asian, Black and White) in adults with moderate-to-severe atopic dermatitis. It pools the placebo-controlled trials ECZTRA 1, 2 and 3 and reports an interim analysis of the open-label extension ECZTEND. The pooled parent-trial population is 1876 randomized patients (Asian 407, Black 134, White 1335). The extension population is 1392 patients (Asian 203, Black 108, White 1081). The publication was received 2025-03-07, accepted 2025-09-09 and published 2025-10-21, according to the JATS record.

The precheck counted 5 tables, 6 figures, 4 NCT identifiers and 1 supplement reference. It reported no NHST flags, no GRIM or GRIMMER flags, no correlation-matrix issues, no spinbot tells and no fabrication leads. Its reference-retraction count is 0, but the Crossref citation lookup returned HTTP 400 and zero references were checked, so citation integrity was not assessed. No retraction, Expression of Concern or public scrutiny was recorded, so no `prior_scrutiny` entry is written. The supplement (Tables S1 to S5 and Appendix S1) was not read, and no figure image was used as a source of counts.

## Audited Claims & Verbatim Quotes

The sealed checks rest on these printed passages. Each quote was returned by `desk.py quote` and is reproduced from the JATS XML.

- Methods, subgroup scope: "Patients reporting race other than Asian, Black, or White were not included."
- Methods, safety population: "Safety analyses included all randomized and exposed patients."
- Pooled parent-trial size: "Among 1876 pooled patients from ECZTRA 1/2/3, baseline characteristics were largely balanced between treatment groups."
- Extension size: "Among 1392 included patients in ECZTEND, baseline characteristics were largely balanced across subgroups (Table 2 )."
- Table 1 male row: "Male, n (%) 176 (60.5) 76 (65.5) 38 (40.0) 20 (51.3) 578 (58.3) 209 (60.9)"
- Table 2 sex and ethnicity rows: "Male, n (%) 125 (61.6) 45 (41.7) 637 (58.9) Ethnicity, n (%) Hispanic or Latino 2 (1.0) 5 (4.6) 79 (7.3)"
- Table 3 all-adverse-event row: "All AEs 197 (67.5) 570.5 79 (68.7) 633.9 52 (55.3) 542.3 25 (65.8) 512.1 713 (72.1) 753.2 243 (71.5) 772.5"
- Text, not counted: "approximately 90% of Black versus 30% of White and Asian patients were from the USA and Canada"
- Text, not counted: "Japan (Asian JP; N = 127) and US/EU (Asian US/EU; N = 33)"

## Deterministic Forensic Verification

Rows run. Every printed n (%) cell in Table 1 (76 cells), Table 2 (31 cells) and the Table 3 rows for all adverse events, serious adverse events, severity and withdrawal (36 cells) was recomputed as count divided by the printed denominator and rounded to one decimal. That is 143 cells. Table 4 (the extension adverse-event summary) and the Table 3 outcome rows were not included in this cell scan. Rates per 100 patient-years cannot be recomputed because event counts are not printed, and no p-values are printed, so no test statistic was recomputed.

Rows sealed. Six checks were sealed and all six were verified (chk-1 to chk-6). Their results:

- chk-1, contingency, extension ethnicity (Hispanic or Latino against not Hispanic or Latino, three subgroups). The printed columns sum to 203, 108 and 1081, and the six printed percentages reproduce. Result: pass. This is a genuine partition check.
- chk-2, contingency, extension sex. The three printed male counts are checked against their printed denominators (203, 108 and 1081), and the three printed percentages reproduce. Result: pass. This check tests printed percentages only; no complement row is used.
- chk-3, contingency, pooled sex by arm (six arms). The six printed male counts are checked against the printed arm sizes, and all six printed percentages reproduce. No complement row is used. Result: pass, percentage test only.
- chk-4, contingency, adverse events with any event (six arms). The printed counts, checked against the printed arm sizes of 292, 115, 94, 38, 989 and 340, reproduce all six percentages. No complement row is used. Result: pass, percentage test only.
- chk-5, flow, pooled subgroup sizes 407 + 134 + 1335 = 1876. Result: pass. This is a genuine partition check.
- chk-6, flow, extension subgroup sizes 203 + 108 + 1081 = 1392. Result: pass. This is a genuine partition check.

Because chk-2 to chk-4 each test percentages only, the substantive weight of this bundle rests on chk-1, chk-5 and chk-6 together with the full cell scan. Those three checks are sufficient to meet the two-check minimum for REPRODUCED_CLEAN.

Sibling variables. Conservation checks were run on every sibling partition in the same tables before any was counted:

- Table 1 IGA 3 plus IGA 4 per arm (baseline IGA is 3 or 4 by design): Asian tralokinumab 291 of 291 and Asian placebo 116 of 116 pass. Black tralokinumab 94 of 95, Black placebo 38 of 39, White tralokinumab 988 of 992 and White placebo 341 of 343 fail, each short by the amount listed. Not counted; see the discrepancy list.
- Table 2 parent-trial IGA 3 plus IGA 4 per subgroup: 203 of 203, 108 of 108 and 1081 of 1081 pass. These pass and are not separately counted.
- Table 2 extension IGA 3 plus IGA 4: 65, 29 and 371 of 203, 108 and 1081. Not a partition because IGA 0 to 2 are not printed. Not counted.
- Table 1 and Table 2 country rows: the printed rows do not sum to N (Asian tralokinumab 257 of 291 in Table 1; extension Asian 192 of 203, Black 104 of 108, White 748 of 1081). The countries are not stated to be exhaustive. Not counted.
- Table 3 severity rows: Mild plus Moderate plus Severe for Asian tralokinumab is 248, against 197 patients with any event. The rows are not stated to be mutually exclusive per patient, so they are not a partition. Not counted.

Denominator note. The Black placebo rows for systemic steroids (21, printed 55.3), other systemic treatment (10, 26.3), topical corticosteroids (37, 97.4), calcineurin inhibitors (10, 26.3) and phototherapy (14, 36.8) reproduce only with a denominator of 38. The Black placebo IGA rows (23, printed 59.0; 15, printed 38.5) reproduce only with a denominator of 39. The same arm therefore uses two denominators in one table. Not counted.

Rows near a rounding boundary. Each row below lies within 0.01 percentage point of a rounding boundary. Every one still reproduces at its printed value:

- Table 1, Asian placebo, Canada: 25 of 116 = 21.5517, printed 21.6, boundary 21.55 (margin 0.0017).
- Table 1, Asian placebo, Korea: 20 of 116 = 17.2414, printed 17.2, boundary 17.25 (margin 0.0086).
- Table 1, Asian tralokinumab, TCS: 290 of 291 = 99.6564, printed 99.7, boundary 99.65 (margin 0.0064).
- Table 1, Black tralokinumab, TCS: 92 of 95 = 96.8421, printed 96.8, boundary 96.85 (margin 0.0079).
- Table 1, Black tralokinumab, Hispanic or Latino: 3 of 95 = 3.1579, printed 3.2, boundary 3.15 (margin 0.0079).
- Table 1, Black tralokinumab, phototherapy: 22 of 95 = 23.1579, printed 23.2, boundary 23.15 (margin 0.0079).
- Table 1, Black placebo, USA: 35 of 39 = 89.7436, printed 89.7, boundary 89.75 (margin 0.0064).
- Table 1, White tralokinumab, Hispanic or Latino: 68 of 992 = 6.8548, printed 6.9, boundary 6.85 (margin 0.0048).
- Table 1, White tralokinumab, USA: 178 of 992 = 17.9435, printed 17.9, boundary 17.95 (margin 0.0065).
- Table 1, White placebo, systemic steroids: 231 of 343 = 67.3469, printed 67.3, boundary 67.35 (margin 0.0031).
- Table 2, extension White, Germany: 246 of 1081 = 22.7567, printed 22.8, boundary 22.75 (margin 0.0067).
- Table 3, Asian tralokinumab, serious adverse events: 6 of 292 = 2.0548, printed 2.1, boundary 2.05 (margin 0.0048).
- Table 3, Asian placebo, mild: 61 of 115 = 53.0435, printed 53.0, boundary 53.05 (margin 0.0065).
- Table 3, Asian placebo, severe: 5 of 115 = 4.3478, printed 4.3, boundary 4.35 (margin 0.0022).
- Table 3, White tralokinumab, mild: 590 of 989 = 59.6562, printed 59.7, boundary 59.65 (margin 0.0062).
- Table 3, White placebo, leading to withdrawal: 8 of 340 = 2.3529, printed 2.4, boundary 2.35 (margin 0.0029).

Discrepancies seen but not counted:

1. Missing-data denominators. The IGA shortfalls and the Black placebo rows above are consistent with patients who have no recorded baseline data. The Table 1 footnote defines N as the number with available data, but the missing counts are not printed.
2. Safety population against baseline. Table 3 uses 292, 115, 94, 38, 989 and 340 patients (total 1868). Table 1 uses 291, 116, 95, 39, 992 and 343 (total 1876). The Asian tralokinumab safety count (292) is one larger than its baseline count (291). The methods state that safety analyses include all randomized and exposed patients, which explains a smaller safety total. It does not by itself explain the one-patient excess in one arm.
3. Text against table, regional share. The text says approximately 30 percent of White and Asian patients came from the USA and Canada. The printed counts give 27.9 percent for White patients and 36.4 percent for Asian patients. The word approximately is used, so the value is not counted.
4. Biomarker subgroups. Japan N = 127 equals the pooled printed Japan count (96 + 31). The US/EU count of 33 cannot be reconciled with the pooled Asian count of 407 less 127, which is 280. The biomarker analysis population is described elsewhere as 223 plus 76 patients from ECZTRA 1 only. The population behind the 127 and 33 figures is not stated, so nothing is counted.
5. Figure-only values. Efficacy response percentages quoted in the text, such as EASI-75 of 36 percent against 20 percent, come from figures. They were not recomputed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is internal arithmetic. A sealed contingency check would report a mismatch only if a printed percentage lay outside the rounding interval of its printed count and denominator, or if the printed column totals failed to match the table. A sealed flow check would report a mismatch only if the printed subgroup sizes did not sum to the printed total. No sealed check failed, and no counterfactual value is asserted.

Rounding bounds. For each sealed percentage the printed value p with one decimal implies that the exact value lies in the interval from p minus 0.05 to p plus 0.05. For example, 79 of 1081 equals 7.308, which lies in [7.25, 7.35) and so reproduces the printed 7.3. The exact values are computed from the printed counts, so they are derived values. The printed values are the counts, denominators and percentages in the tables, and the derived values are the exact quotients computed for this report. Every value entered in a sealed check is a printed value, and no value was read from a figure image.

What would have been needed. For the sealed percentages to fail, the printed count would have to differ from the value implied by its printed denominator. For the partition checks to fail, a printed subgroup size would have to differ from the sum of the others and the total. Neither condition holds for the six sealed checks. The discrepancies listed above would only change the outcome if the missing counts were removed from the denominators, and the paper does not report those counts.

## Falsification Checks & Alternative Explanations

The methods quote for each check is the subgroup-scope sentence, except for chk-4, which uses the safety-population sentence. Each quote was verified against the JATS record.

Alternative explanations considered:

- Missing baseline data explain the IGA shortfalls and the Black placebo denominators. This is consistent with the printed footnote that N is the number with available data, although the missing counts are not reported.
- A safety population of randomized and exposed patients explains why the safety totals are smaller than the baseline totals, as the methods state. It does not explain the one-patient excess in the Asian tralokinumab arm, which is listed above.
- Pooled denominators. All printed N values are pooled across ECZTRA 1, 2 and 3, so the subgroup partitions are checked against pooled totals, not per-trial totals.
- Printed-only inputs. Every value in chk-1 to chk-6 is a printed count, denominator, percentage or total. No complement row is entered, so no check depends on an assumed sex or adverse-event complement.
- Sample-size reading. The text gives 1876 and 1392 for the pooled and extension populations. Both totals reproduce exactly from the printed subgroup counts.

No check depends on an adjusted, weighted or model-based estimate. The adjusted responder percentages in the text, and the multiple-imputation results, are not recomputed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the internal arithmetic of the sealed checks and the cell scan described above. It states that the printed counts, denominators and percentages in the scanned tables are consistent with one another to one decimal, and that the pooled and extension subgroup sizes sum to the printed totals. It does not evaluate the analysis methods, the covariate adjustments, the imputation models, the choice of subgroups, or the efficacy and safety conclusions.

Not examined: the supplement (Tables S1 to S5 and Appendix S1); the figures, including the EASI-75, IGA and pruritus response values and the biomarker plots; the extension adverse-event table (Table 4) and the outcome rows of Table 3; event counts behind the per-100-patient-year rates; and the citation references, because the Crossref lookup failed. No p-value is printed, so no test statistic was recomputed.

The verdict rests on six sealed checks and the cell scan. Three of the checks (chk-1, chk-5 and chk-6) are genuine partition tests, and the other three test printed percentages against their printed denominators. The discrepancy list is provided for the reader to weigh and is not a finding.
