# Audit Report: Proteomic aging clock predicts mortality and risk of common age-related diseases in diverse populations.

- Work ID: `ml-pmc11405266`
- Track: `ml-compbio`
- DOI: `10.1038/s41591-024-03164-7`
- PMCID: `PMC11405266`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc11405266` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11405266&retmode=xml` (SHA-256: `5634fd22ed903178254fcf826b2d42e51ec8c9b355b621ad3c5089b438253ef7`)

The target is a 2024 Nature Medicine report of a proteomic aging clock. A LightGBM model was trained on 2,897 plasma proteins to predict chronological age in a 70% training split of 45,441 UK Biobank (UKB) participants, and the resulting proteomic age gap (ProtAgeGap) was then tested for association with frailty, biological markers, and incident disease. Validation used 3,977 China Kadoorie Biobank (CKB) participants in an IHD case-cohort study and 1,990 FinnGen participants. The source is the PMC JATS full text, whose SHA-256 is recorded in the bundle's source snapshot. The file was read from the cached copy under the work's cache folder. The precheck reported two tables, fourteen figures, and thirteen supplement files; the supplements were not retrieved for this audit.

Only the printed text, Table 1, and figure legends were used. Figure legends are printed text in the JATS file, and no value in this report was read off a figure image. The ROC, density, and forest-plot panels were not used.

## Audited Claims & Verbatim Quotes

The recomputed claims are sex and region distributions. Each is quoted from the JATS source through `desk.py quote`.

1. UKB sex. The Table 1 row reads "Sex Female 24,579 (54.1%)" and the Figure 2g legend reads "Sex distributions of ProtAgeGap in the UKB (female n = 24,579; male n = 20,862)". The methods read "We used plasma proteomic expression data from the subset of 45,441 randomly selected UKB participants (54% female, age range 39-71 years)".
2. CKB sex. The Figure 2g legend reads "CKB (female n = 2,137; male n = 1,840)" and the methods read "3,977 CKB participants in an IHD case-cohort study (54% female, age range 30-78 years)".
3. FinnGen sex. The Figure 2g legend reads "FinnGen (female n = 1,032; male n = 958)" and the methods read "1,990 Finnish (FinnGen) participants (52% female, age range 19-78 years)".
4. CKB region. Table 1 reads "Geographic region Gansu (rural) - 397 (10.0%) - Haikou (urban) - 298 (7.5%) - Harbin (urban) - 598 (15.0%) - Henan (rural) - 493 (12.4%)", with the remaining regions in the same table and the Figure 2i legend.

## Deterministic Forensic Verification

Four checks were run through the contingency kernel on printed counts and printed denominators. Each returned REPRODUCED_CLEAN with no anomalies.

- chk-1 (UKB, n = 45,441): female 24,579 plus male 20,862 sums to 45,441. Computed female share is 54.09%, which rounds to the printed 54.1.
- chk-2 (CKB, n = 3,977): female 2,137 plus male 1,840 sums to 3,977. Computed female share is 53.73%, which rounds to the printed 53.7.
- chk-3 (FinnGen, n = 1,990): female 1,032 plus male 958 sums to 1,990. Computed female share is 51.86%, which rounds to the printed 51.9.
- chk-4 (CKB regions, n = 3,977): the ten regional counts sum to 3,977. Computed shares are 9.98, 7.49, 15.04, 12.40, 11.62, 9.53, 10.43, 8.57, 6.34, and 8.60, which round to the printed 10.0, 7.5, 15.0, 12.4, 11.6, 9.5, 10.4, 8.6, 6.3, and 8.6.

The male counts are printed only in the figure legend, and the female counts are printed in both the legend and Table 1. Printed values are the counts, the denominators, and the printed percentages. Derived values are the male counts where not printed in the table, the sums, and the computed shares.

Discrepancies seen but not counted, per the brief:

- UKB ethnicity row. The printed counts (White 42,320; Asian 1,016; Black 1,114; Mixed 293; Other 554) sum to 45,297, which is 144 short of the stated n of 45,441 (a gap of 0.32 percent). The printed percentages 93.1, 2.2, 2.5, 0.6, and 1.2 reproduce with denominator 45,441 (computed 93.13, 2.24, 2.45, 0.64, 1.22) and do not reproduce with 45,297 (computed 93.43, 2.24, 2.46, 0.65, 1.22). The table has no missing-data row. The methods state that missing nonproteomic UKB values were imputed, which would not leave a gap, but the text I read does not say how missing ethnicity was handled. Not counted because the gap is under one percent and may be explained in material I did not read.
- Death count. Table 1 reports UKB all-cause mortality as "Dead 4,828 (10.6%)", and the Figure 2b legend reports "UKB (4,784 deaths; 10.6%)". The table count reproduces the printed percentage (computed 10.62), while 4,784 gives 10.53. The text and the table conflict on a single number, so this is not counted.
- CKB HR interval midpoint. The printed CKD hazard ratio is 1.10 (1.08 to 1.11). The geometric midpoint of the interval is 1.0949, which rounds to 1.09 and misses the printed value by less than 0.2 point. Not counted.
- Explained-variance pairs. The paper reports r = 0.94 and R2 = 0.88 for the UKB test set, r = 0.92 and R2 = 0.82 for CKB, and r = 0.89 and R2 = 0.78 for the 20-protein model. R2 for out-of-sample predictions need not equal the squared correlation (computed 0.8836, 0.8464, and 0.7921). No discrepancy is claimed.
- Top and bottom 5 percent. The printed means of 6.3 and minus 6 years give a difference of 12.3 years, which matches the printed text.

The incident-disease percentages were also recomputed and reproduce, but they are single count-and-percentage pairs and were not entered as kernel checks. UKB incident percentages (6.1, 10.0, 3.0, 2.6, 4.5, 2.2, 5.8, 10.6) reproduce from the printed counts with denominator 45,441. CKB incident percentages (4.0, 53.3, 14.2, 13.1, 4.5, 1.0, 1.3, 35.9) reproduce with denominator 3,977.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the checks and the two items left uncounted. The counterfactual question for the ethnicity row is which denominator reproduces the printed percentages. Denominator 45,441 reproduces all five printed percentages at one decimal, and denominator 45,297 fails the White row (computed 93.43 against printed 93.1). If the 144 unaccounted participants were all White, the White share would be 42,464 of 45,441, or 93.45 percent, which would not match the printed 93.1. The printed percentages therefore imply that the 144 participants are not in the White category. This is a computed sensitivity and is not a finding.

For the mortality count, the printed 10.6 percent matches 4,828 of 45,441 (10.62) and does not match 4,784 (10.53). Under the table count, the legend count would have to be 4,828 for the two numbers to agree.

For the sex checks, the male counts are not in Table 1. If the printed male counts were instead computed from the total minus the female count, they would match the legend counts exactly (20,862, 1,840, and 958), so the legend and Table 1 agree.

## Falsification Checks & Alternative Explanations

The principal alternative for chk-1 through chk-3 is that the female share was computed on a different denominator. Each printed share matched its stated cohort n at one decimal, and the integer shares in the methods (54, 54, and 52 percent) also match. No alternative denominator was needed.

For chk-4, the alternative explanation is that the region percentages were computed on a denominator other than 3,977. With the ten counts summing exactly to 3,977, no other denominator was needed, and the printed shares reproduce.

For the ethnicity row, the alternatives are a missing-data category that is not printed, imputation that is not reflected in the table, and a denominator other than 45,441. The printed percentages reproduce only with 45,441, so a denominator change does not explain the gap. The remaining explanations depend on text the table does not contain, so the row was reported without a verdict.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers four printed distributions: three sex rows and one regional row. It does not cover the hazard ratios, the odds ratios, the regression coefficients, or the explained-variance values beyond the interval and correlation notes above. Those rely on standard errors, model outputs, or supplement tables that were not retrieved. The precheck reported thirteen supplement files, and the supplementary tables and figures were not read for this audit.

The ethnicity gap and the mortality legend conflict are recorded above as discrepancies that were not counted. Neither is counted as a finding: the ethnicity gap is consistent with participants of unrecorded ethnicity, and the mortality conflict is a single number that the table percentage contradicts. The verdict does not state that the paper's conclusions are correct or incorrect and does not assess the predictive performance of the model.
