# Audit Report: Evaluation of chest X-ray with automated interpretation algorithms for mass tuberculosis screening in prisons: a cross-sectional study.

- Work ID: `appl-pmc9904090`
- Track: `applied-econ`
- DOI: `10.1016/j.lana.2022.100388`
- PMCID: `PMC9904090`
- Journal: Lancet regional health. Americas

## Target Work & Canonical Source Anchors

- `pmc_pmc9904090` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=9904090&retmode=xml` (SHA-256: `48ac7e78b09cbda4f71185e22c411e574c234d01ae6393c17dd4ea1956dd641e`)

The study is a cross-sectional evaluation of three chest X-ray interpretation algorithms (CAD4TBv6, LunitTB and qXR) in three male prisons in Brazil, October 2017 to December 2019. Of 7081 enrolled participants, 66 under TB treatment were excluded, leaving 7015. Of these, 2075 produced valid sputum and form the primary analysis, with 259 microbiologically confirmed TB cases and 1816 controls. The audit uses the JATS full text cached from PMC. The supplementary files (Tables S1 and S2 and Figures S1 to S5) were not retrieved, so every comparison that depends on them is marked as untested or unavailable in the examination inventory.

## Audited Claims & Verbatim Quotes

Seven checks were sealed. Each uses an exact verbatim quotation from the JATS table or the Results or Methods text. The claims tested were:

1. Table 1 categorical rows: the printed percentages for twelve rows (EPJFC, White, Black, Indigenous, and eight binary characteristics). This check reproduced cleanly.
2. Table 1 Prison Unit row PED: printed No TB percentage 45.0.
3. Table 1 Prison Unit row IPCG: printed Total percentage 16.9.
4. Table 1 Race/ethnicity row Mixed: printed No TB percentage 61.4.
5. Table 1 TB contact row: printed p = 0.16.
6. Table 1 schooling row: printed p = 0.23.
7. Table 2 and Results text: sensitivities of 80.7%, 79.9% and 74.5% from 209, 207 and 193 of 259 TB cases. This check reproduced cleanly.

## Deterministic Forensic Verification

Printed counts were checked for column totals first. Every Table 1 categorical block sums exactly to the printed totals (2075, 259 and 1816), so the column totals are not the defect.

Percentages: 50 printed percentage cells in Table 1 and 3 in Table 2 were recomputed as count over column N, rounded half-up. Three cells do not reproduce: IPCG Total (346/2075 = 16.675%, printed 16.9), PED No TB (824/1816 = 45.374%, printed 45.0) and Mixed No TB (1121/1816 = 61.729%, printed 61.4). The other cells reproduce, and the 36 cells sealed in the pass check all match at printed precision. Two cells are not sealed: the Asian TB cell is a dash, and the schooling TB and No TB percentages (the TB cell is printed as 76,4 with a comma).

Results text: 2075 participants are given as 29.3% "among the remainder" after 66 of 7081 enrolled people were excluded. The remainder is 7015, which the paper also prints as the total N, and 2075/7015 is 29.58%, which rounds to 29.6. The printed 29.3 reproduces only on all 7081 enrolled (29.30%). This is sealed as chk-text-sputum-share.

P-values: 11 printed p-values in Table 1 were recomputed with uncorrected Pearson chi-square on the printed 2x2 counts (Yates and Fisher variants were also computed). Eight reproduce at printed precision: the prison unit (chi-square on 3x2 gives 2.4e-9, consistent with <0.001), smoker (0.0061), illicit drug use (0.0025), previously incarcerated (0.0026), BCG (0.0394), previous TB (0.0004), symptoms (0.2773) and cough (0.0370). Two do not: TB contact (printed 0.16; computed 0.0157, Yates 0.0194, Fisher 0.0166) and schooling (printed 0.23; computed 0.443, Yates 0.490, Fisher 0.493). The race/ethnicity p-value (printed 0.2) gives 0.278 on the full 5 x 2 table and 0.187 only if the Asian row is removed. The paper does not state that removal, so that p-value is not sealed.

Table 2: the Clopper-Pearson limits for the three sensitivities at 259 cases reproduce at printed decimals (CAD4v6 75.35 to 85.32; LunitTB 74.52 to 84.63; qXR 68.75 to 79.71). PPV and NPV at 4% prevalence reproduce from 90% sensitivity and the 90%-sensitivity specificities: PPV 9.05, 18.70 and 12.69%; NPV 99.34, 99.51 and 99.44%. Specificity limits cannot be recomputed because control counts are not printed.

Final tally from the verification output: eight checks sealed (two REPRODUCED_CLEAN, six defect checks).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each defect check was rerun under the benign alternatives the paper does not rule out. For the three percentage cells, the denominator is the printed column total and the row's own block sums to the same total, so no alternative denominator was available. The printed values would require counts of 351 (IPCG Total, 16.9%), 817 (PED No TB, 45.0%) and 1115 (Mixed No TB, 61.4%). Each of those counts would break its column sum (2080, 1809 and 1810 against 2075, 1816 and 1816). For the two p-values, the uncorrected test is the test the Methods state. Yates and Fisher versions were also run and do not reproduce the printed values, so the defect stands under each version.

Derived values in this report are: the exact percentages and p-values above, the PPV and NPV values in Table 2, and the Clopper-Pearson limits. Printed values are the counts, percentages, p-values and CI limits in the source. No value was read from a figure image.

## Falsification Checks & Alternative Explanations

Rows run: 17 categorical rows in Table 1 (3 prison-unit rows, 5 race/ethnicity rows, 9 binary characteristics) and 3 sensitivity rows in Table 2. Rows sealed: 16 of 17 Table 1 rows have at least one sealed check; the Asian row is not sealed. Checks sealed: 8 of 8 run. Printed percentage cells sealed: 48 of 53 in the tables, plus one percentage in the Results text.

Rows that miss or sit near a threshold:
- Prison Unit PED, No TB 45.0 (computed 45.37): miss.
- Prison Unit IPCG, Total 16.9 (computed 16.68): miss.
- Race/ethnicity Mixed, No TB 61.4 (computed 61.73): miss.
- TB contact, p 0.16 (computed 0.016): miss, and the decision changes from non-significant to significant.
- Schooling, p 0.23 (computed 0.44): miss; no decision change.
- Results text, 2075 (29.3%) of the remainder (computed 29.58 on 7015): miss.
- Race/ethnicity p 0.2: reproduces only if the Asian row is removed, which the paper does not state.
- Smoker, p 0.006 (computed 0.0061) and illicit drug use, p 0.003 (computed 0.0025): at the rounding boundary but within rounding.

Alternative explanations considered: for the Results share, the printed value fits all 7081 enrolled people, but the sentence names the remainder after exclusions as its base. For Table 1, the paper may have used a different denominator for these rows, but the block totals and the other cells of each row reproduce on the printed N, so no alternative denominator is supported. Missing data for schooling would change the table, but the printed TB and No TB counts sum exactly to the printed totals, and the paper prints no missing-data note for that row. The discussion statements are reported without a kernel result, as follows. The Discussion says sensitivity for medium or high bacillary load "exceeded 96%" for all three systems; the Results give 64 of 67 (95.5%) for LunitTB and qXR. The statement that 54% of confirmed cases had low, very low or negative Xpert results cannot be reproduced from printed numbers, because 54 Xpert-positive cases have no printed grade. The stated 80% reduction in confirmatory testing is below the computed 80.7 to 80.8%. None of these three statements was sealed.

The verdict describes only the printed numbers and their recomputation.

## Limitations & Scope of Verdict

This verdict covers the JATS full text cached from PMC and the printed tables in it. Supplementary Tables S1 and S2 and Figures S1 to S5 were not retrieved, so the supplementary comparisons (including the secondary AUCs of 0.93, 0.92 and 0.90) are untested. AUC standard errors and DeLong tests cannot be recomputed from the printed values. Specificity confidence limits cannot be recomputed because control counts per algorithm are not printed. The schooling-row percentage cells are not sealed because the TB cell is printed with a comma. The Asian row is not sealed because its TB cell is a dash.

Of the six defects sealed as findings, five are Table 1 entries and one is a share in the Results text. Their headline impact is classified as not affecting the headline: the abstract's counts, the AUC range and the specificity values at 90% sensitivity are not in the defective cells. The severity tier is table arithmetic (tier 2). The verdict does not assess the clinical or policy conclusions of the paper.
