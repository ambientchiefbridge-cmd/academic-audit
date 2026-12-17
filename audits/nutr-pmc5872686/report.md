# Audit Report: MS Sunshine Study: Sun Exposure But Not Vitamin D Is Associated with Multiple Sclerosis Risk in Blacks and Hispanics.

- Work ID: `nutr-pmc5872686`
- Track: `nutrition-epi`
- DOI: `10.3390/nu10030268`
- PMCID: `PMC5872686`
- Journal: Nutrients

## Target Work & Canonical Source Anchors

- `pmc_pmc5872686` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5872686&retmode=xml` (SHA-256: `47c28397d1a2b0f6f9c08195f2854b31f44f43159385190f824d19acb0b63011`)

The paper is a case-control study from Kaiser Permanente Southern California. It reports incident multiple sclerosis or clinically isolated syndrome cases and matched controls in three self-identified race/ethnicity groups: Blacks (116 cases, 131 controls), Hispanics (183 and 197) and Whites (247 and 267). The audit used the JATS full-text XML only. The four tables (Table 1, Table 2, Table 3 and appendix Table A1) and the Results text were read. Figure 1 was not read as an image; the mutually adjusted odds ratios quoted below come from the Results text and the abstract.

## Audited Claims & Verbatim Quotes

The sealed claims are the HLA-DRB1*15:01 genotype comparisons between cases and controls in Table 1 for Blacks and Hispanics. The verbatim row (extracted with `desk.py quote`) reads "(%) 0.20 0.0002 <0.0001 GG 95 (81.9) 115 (87.8) 134 (73.2) 174 (88.3) 136 (55.1) 214 (80.1) AG/AA 21 (18.1) 16 (12.2) 49 (26.8) 23 (11.7) 108 (44.9) 53 (19.9)". The group totals come from the Table 1 header: Blacks 116 cases and 131 controls, Hispanics 183 and 197, Whites 247 and 267.

Two further items were examined and are reported below as unresolved discrepancies: the Whites cases genotype cells in the same row, and the Table 3 threshold counts, whose caption reads "Matched pairs analysis" and whose footnote reads "The 25-hydroxyvitamin D values of cases are deseasonalized based on the matched control values."

## Deterministic Forensic Verification

Two checks are sealed with the `contingency` check type and an uncorrected chi-square test:

- Blacks: cases GG 95, AG/AA 21 (sum 116); controls GG 115, AG/AA 16 (sum 131). Recomputed p = 0.1955, printed 0.20. With the Yates correction p = 0.264, so the printed value matches the uncorrected test.
- Hispanics: cases GG 134, AG/AA 49 (sum 183); controls GG 174, AG/AA 23 (sum 197). Recomputed p = 0.000175, printed 0.0002. With the Yates correction p = 0.00029.

Both row sums equal the printed group totals, and the printed percentages reproduce (95/116 = 81.9, 21/116 = 18.1, 115/131 = 87.8, 16/131 = 12.2, 134/183 = 73.2, 49/183 = 26.8, 174/197 = 88.3, 23/197 = 11.7). The overall verdict is a clean reproduction on these two checks.

Sibling rows in the same Table 1 (sex, smoking, supplement use, season) were run in session with complement counts derived from the group totals; their printed p-values reproduce to the printed decimals, but the complements are not printed cells, so they were not sealed. The Whites HLA row is discussed next.

Discrepancies examined and left unsealed:

- Whites cases HLA row: GG 136 plus AG/AA 108 is 244, three short of 247. The printed percentages are 55.1 (136/247 = 55.06) and 44.9; 108/247 is 43.72, while 111/247 is 44.94. The printed percentage therefore points to 111, and with 111 the row sums to 247. The disagreement sits in one count cell that its own percentage and the group total contradict, which is the pattern of a transcription slip. Either way the printed p < 0.0001 holds (p = 3.0e-9 with 108, 1.1e-9 with 111).
- Table 3 threshold counts sum to 109 and 116 (Blacks cases and controls), 165 and 172 (Hispanics) and 237 and 241 (Whites), below the Table 1 totals by 7, 15, 18, 25, 10 and 26. The caption names a matched-pairs analysis, the methods describe 25OHD drawn from the EHR or at interview, and no matched or measured N is printed. An exclusion for unmatched pairs or missing 25OHD would produce exactly this kind of shortfall, so it is not a deterministic inconsistency.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All values here are derived. For the sealed Blacks row, moving one case from AG/AA to GG (96 and 20) changes p from 0.196 to 0.264, which would print as 0.26, so the check is sensitive at the level of a single patient. The Hispanics p of 0.000175 rounds to 0.0002 at four decimals; it would need to exceed 0.00025 to print differently. For the Whites cell, replacing 108 with 111 makes the count, percentage and total agree and leaves the significance decision unchanged. For Table 3, the gaps are what a matched or measured-subset analysis would produce; the odds ratios were not recomputed.

## Falsification Checks & Alternative Explanations

For the sealed checks, the alternative test schemes were tried: the Yates-corrected p (0.264 and 0.00029) does not match the printed 0.20, so the paper evidently used the uncorrected test, and the uncorrected values match both rows. An alternative genotype coding (allelic counts) cannot be built from the printed genotype groups, and the printed values already match the carrier comparison. For the Whites cell, a missing-genotype explanation would also leave three cases unaccounted for, but the printed 44.9 matches 111 exactly, which favours a single-cell slip. For Table 3, the matched-pairs caption is a disclosed design feature that can drop observations, and the paper does not print the number retained.

## Limitations & Scope of Verdict

The verdict covers two Table 1 genotype comparisons recomputed from printed counts. It does not cover the sun-exposure and vitamin D odds ratios in Table 2, the mutually adjusted estimates in the Results text, Figure 1, or the matched odds ratios in Table 3. Table 2 printed p-values were compared with the Wald p implied by their confidence intervals; they differ at the third decimal (for example 0.009 printed against about 0.011) without changing any significance decision. Appendix Table A1 prints a truncated cell "179 (65.)", which was not examined further. The Whites genotype cell and the Table 3 shortfalls are disclosed above so a reader can judge them; neither can be resolved from the paper alone.
