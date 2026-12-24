# Audit Report: Mesothelin-targeting T cell receptor fusion construct cell therapy in refractory solid tumors: phase 1/2 trial interim results.

- Work ID: `clin-pmc10427427`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-023-02452-y`
- PMCID: `PMC10427427`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc10427427` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=10427427&retmode=xml` (SHA-256: `9fb9a693e6940186fc982e52d58eb5733e688ae6ca658a2847896639dafbd956`)
- `ctgov_nct03907852` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT03907852` (SHA-256: `ee6172f0665705c12ac06ccbde0ec30d853310a03c1944a3333bfd4d910b6912`)

The target is an open-label, first-in-human, multicenter phase 1 report of gavocabtagene autoleucel (gavo-cel), a T cell receptor fusion construct directed at mesothelin, in patients with treatment-refractory mesothelin-expressing cancers (ClinicalTrials.gov NCT03907852). Thirty-two patients were infused across seven dose levels: 23 with mesothelioma, eight with ovarian cancer and one with cholangiocarcinoma. Thirteen patients were treated at the recommended phase 2 dose (RP2D), which the paper reports as 1 × 10^8 cells per m2 after lymphodepletion. The SHA-256 values above were taken from the snapshot file and were not recomputed. The ClinicalTrials.gov record was not compared field by field in this bundle, so no registry_diff check is sealed.

## Audited Claims & Verbatim Quotes

Three printed items were audited. Each has a verified source locator in `proof.json`.

1. Table 1, row "Prior anti-mesothelin therapy, n (%)": dose-level cells 1, 1, 1, 1, 2, 0 and 1, with an Overall cell of 6 (19%).
2. Table 1, row "Prior ICI, n (%)": the DL5 cell is 2 (66), and the DL5 column has n = 3 in the "Number of patients" row.
3. Results, safety paragraph: eight of 13 safety-evaluable RP2D patients had grade 3/4 gavo-cel-related AEs, printed as a rate of 61%.

Each quote is stored verbatim as extracted by `desk.py quote`. The figures are cited here by their printed values only.

## Deterministic Forensic Verification

Printed values are table cells and running text. Derived values are exact fractions and intervals computed from printed counts. No value was read off a figure image.

Kernel rows run: 5 (three `claim_consistency` flow checks and two `grim` checks). Kernel rows sealed: 5. Sealed as FINDING_CONFIRMED: 3. Sealed as REPRODUCED_CLEAN: 2.

- Table 1 "Number of patients" (1, 8, 1, 13, 5, 1, 3; printed total 32): the columns sum to 32. Clean.
- Table 1 "Prior ICI" (1, 6, 1, 6, 4, 1, 2; printed total 21): the columns sum to 21. Clean. Every printed percentage reproduces except the DL5 cell, which is the next item.
- Table 1 "Prior ICI" DL5 cell, 2 (66), with n = 3: exact 2/3 = 66.67%. The printed value lies outside the half-unit range. Sealed as FINDING_CONFIRMED, tier 3.
- Table 1 "Prior anti-mesothelin therapy" (1, 1, 1, 1, 2, 0, 1; printed total 6): the columns sum to 7. Sealed as FINDING_CONFIRMED, tier 2. Each printed cell percentage reproduces from its own count (1/1 = 100; 1/8 = 12.5 printed 13; 1/13 = 7.7 printed 8; 2/5 = 40; 1/3 = 33.3 printed 33), and the printed Overall 6/32 = 18.75 prints 19.
- Running text, RP2D: 8 of 13 = 61.54%, printed 61%. Sealed as FINDING_CONFIRMED, tier 3.

Sibling rule: every count row of Table 1 was run before the anti-mesothelin row was counted. The failure is confined to that row. The diagnosis rows (MPM 1, 7, 1, 6, 4, 1, 3 = 23; ovarian 0, 1, 0, 6, 1, 0, 0 = 8; cholangiocarcinoma 0, 0, 0, 1, 0, 0, 0 = 1) reconcile to 32 in every column and to the printed totals. They were added by hand and are not sealed.

Table 2 (grade 3 or higher, 11 count rows): added by hand. Ten rows reconcile to the Overall column. The Respiratory failure row has a blank Overall cell; its DL5 cell is 1 (33). Every printed Table 2 percentage reproduces at nearest rounding when recomputed by hand, for example 2 of 3 printed 67, 5 of 32 printed 16 and 1 of 13 printed 8. Table 2 rows are not sealed as kernel checks.

Running-text values reproduced by hand and not sealed: 17 + 6 + 2 = 25 patients with CRS, 78% of 32; grades 1 or 2, 3 and 4 printed as 53%, 19% and 6% of 32; 20 of 23 mesothelioma patients (87%) and nine (39%) with two or more ICI agents; 24 of 32 bridged (75%); ORR 6 of 30 (20%) and four confirmed (13%); ITT ORR 6 of 48 (12.5%); local-assessment ORR 7 of 30 (23%) and 7 of 48 ITT (15%); 12 males plus 20 females equals 32. Not testable: the DCR of 77% (no count of patients with disease control is printed), and the median time-to-event values.

Discrepancies seen and not sealed, with reasons:

- "reversible grade 3 or higher CRS in three (15%) patients" at the RP2D. Table 2 DL3 CRS is 2 (15), and the text says that only two patients developed severe CRS at the RP2D. 2/13 = 15.4% reproduces the printed 15%, while 3/13 = 23.1%. The contingency arithmetic for 3 of 13 against 15% does not reproduce. The count is printed as the word "three", and the source cell binding needs a numeric token, so the check could not be bound and sealed. This is a real mismatch in the printed text, and it is recorded in the examination inventory.
- Table 2 Respiratory failure, Overall cell blank. The DL5 cell is 1 (33). The running text describes a grade 5 respiratory failure in a DL3.5 patient, while the DL3.5 cell of that row is 0 and the footnote marker sits on the DL3.5 pneumonitis cell. No kernel mode checks a blank total.
- 95% CI 44 to 77% for 8 of 13. Derived Clopper-Pearson interval 31.6 to 86.1; derived Wilson interval 35.5 to 82.3. The printed interval matches neither, and the method is not stated. No kernel mode checks a single-rate CI.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Derived bounds, from printed values only:

- Anti-mesothelin row: the printed cells sum to 7 and the printed Overall is 6. A total of 7 of 32 is 21.9%, which would print 22, not 19. No single-cell change restores both the sum and every printed percentage, so this is not a one-digit transposition.
- DL5 Prior ICI cell: exact value 66.67%. Printed 66 implies an exact value in [65.5, 66.5). The exact value lies 0.17 points above that range. Under truncation the same count would print 66, which is the benign alternative tested below.
- RP2D rate: exact value 61.54%. Printed 61 implies [60.5, 61.5). The exact value lies 0.04 points above that range. Under truncation the same count would print 61.
- Nearest rounding is used elsewhere in the same tables: 1 of 8 prints 13 (12.5), 1 of 13 prints 8 (7.7) and 5 of 32 prints 16 (15.6). Truncation would print 12, 7 and 15 for these cells.

No count from n = 3 gives 66 at nearest rounding, and no count from n = 13 gives 61 at nearest rounding. Neither percentage can be reproduced by any count in its own denominator at the printed precision.

## Falsification Checks & Alternative Explanations

- Denominators: the DL5 n = 3 is printed in the "Number of patients" row, and the RP2D n = 13 is stated in the text. No alternative denominator is needed for either percentage.
- Rounding: the truncation rerun clears the DL5 and RP2D percentage checks. Truncation is not a listed genuine non-finding, and the same tables print nearest rounding elsewhere, so both checks remain sealed as findings with the truncation assumption recorded here.
- Population for the anti-mesothelin row: the "Number of patients", "Prior ICI" and diagnosis rows partition the same 32 patients across the same seven columns. None of those rows shows an extra patient in any column, so no alternative population accounts for the extra count of 1.
- Anti-mesothelin row, overlap: each column is a separate dose cohort, so a patient cannot be counted in two columns. The paper does not state a different definition for the Overall column.
- Text CRS count of three: the paper states both three and two for the same RP2D group. The printed 15%, Table 2 and the abstract's 15% all agree with two, not three. It is reported above as unsealed.
- Respiratory failure blank total: the blank may be a table omission or a coding choice for the DL3.5 event. The paper does not say which.

## Limitations & Scope of Verdict

The scope is the printed Table 1 and Table 2, the safety and efficacy paragraphs quoted above, and the three sealed items. Not audited: the Extended Data tables (the table extractor returned the Extended Data Table 1 caption without its cells), supplementary figures, figure images (no values read from them), individual-level data (none available), and the ClinicalTrials.gov record beyond its anchor hash. The response, survival and time-to-event values are not recomputed because the paper does not print the counts needed for a deterministic check.

The verdict FINDING_CONFIRMED is provisional. It rests on three arithmetic items, classified as not affecting the headline result because they concern baseline counts and one safety percentage, and no efficacy or primary safety conclusion is recomputed from them. The sealed counts are 5 kernel rows run and 5 sealed (three findings and two clean rows). The unsealed discrepancies listed above are reported with their reasons, and they do not contribute to the verdict because no kernel check could be bound to them.
