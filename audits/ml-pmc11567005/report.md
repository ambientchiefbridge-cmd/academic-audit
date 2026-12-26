# Audit Report: Generative adversarial networks accurately reconstruct pan-cancer histology from pathologic, genomic, and radiographic latent features.

- Work ID: `ml-pmc11567005`
- Track: `ml-compbio`
- DOI: `10.1126/sciadv.adq0856`
- PMCID: `PMC11567005`
- Journal: Science advances

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML for PMC11567005, retrieved from the NCBI E-utilities efetch endpoint (SHA-256 `f801eb112ef0906ef9f463071347809aec6a920f54cd0eaf434d28561f4e32d8`, source id `pmc_pmc11567005`). The paper introduces HistoXGAN, a GAN that reconstructs histology tiles from self-supervised feature vectors. Its training set is 8,120 TCGA cases across 29 cancer types, and its validation sets are CPTAC and University of Chicago cohorts. The reconstruction-similarity claims rest on four tables: Table 1 (L1 reconstruction error by cancer type), Table 2 (grade), Table 3 (histologic subtype) and Table 4 (gene expression). Each of Tables 2 to 4 reports a Pearson r between predictions from real and from reconstructed tiles, averaged per patient, with a two-sided P value, and the Statistical analysis section states that all tests are two-sided at alpha 0.05.

The supplementary tables and figures were not retrieved, and no check used them. The figures were not read. Every number in this report is either printed in the JATS tables or text, or derived by the author from those printed values with the arithmetic shown in the relevant section. Derived P values use the two-sided t distribution with df = N - 2 for a Pearson r, computed in double precision. Where a value is derived from a rounding interval, the interval is the printed value plus or minus half a unit in its last printed place.

Precheck reported 4 tables, 6 figures, zero retracted references, zero figure clones and zero non-PSD correlation matrices. The leads output was empty.

## Audited Claims & Verbatim Quotes

Claim 1, Table 3, TCGA LUNG row: the printed subtype percentages are "Adeno (49.6) Squamous (51.4)" with n = 941. Table 1 lists the same TCGA cohorts with case counts TCGA LUAD 467 and TCGA LUSC 474.

Claim 2, Results text: the histologic-subtype models are described with "(743/92 breast with an additional 820 cases included from UCMC, 941/415 lung". Table 3 prints "TCGA BRCA 734" for the same breast model and "CPTAC BRCA 92", which agrees with the text.

Claim 3, Methods: "8 corresponding tumor types from CPTAC (n = 1327)". The Results text gives "n = 1328 cases from CPTAC". Table 1 prints eight CPTAC rows whose n values are 105, 104, 177, 108, 221, 202, 164 and 247.

Claim 4, Table 3, CPTAC LUNG row: "CPTAC LUNG 415 Adeno (49.3) Squamous (50.7)".

Claim 5, Table 4, CPTAC rows: for example "CPTAC MKI67 97 0.82 (0.75-0.88) 5.34 × 10 -25 0.04 (-0.16-0.24) 0.67 0.07 (-0.13-0.26) 0.51". Table 4 uses an en dash in its interval endpoints, which the quote tool prints as a hyphen.

Claim 6, Table 4, TCGA rows: P values such as "<1 × 10 -100" appear for real-versus-expression and generated-versus-expression correlations. Their r values are printed beside them (for example 0.45 and 0.38 for TCGA CD3G).

## Deterministic Forensic Verification

Rows run. Table 2 has 11 rows and Table 3 has 7 rows, each with one r and one P. Table 4 has 8 rows with 3 r and P pairs each. That is 42 correlation and P pairs checked by hand. Percentage feasibility was run on 16 rows: 9 high-grade rows in Table 2 and 7 histology rows in Table 3, at 1 decimal place. Count sums were run on Table 1 for the TCGA and CPTAC blocks and for the tile column.

Sealed checks: 8 in total. Three are FINDING_CONFIRMED and five are REPRODUCED_CLEAN.

- `chk-t3-tcga-lung-subtype-pct` (contingency, CONTINGENCY_MARGIN_IMPOSSIBILITY, tier 2). Table 1 counts 467 and 474 over n = 941 give 49.63% and 50.37%. The printed 51.4 does not reproduce; 50.4 does. The printed pair sums to 101.0.
- `chk-text-tcga-breast-subtype-n` (claim consistency, matched, CLAIM_CONSISTENCY_MISMATCH, tier 2). Text 743 against Table 3 734 for the same TCGA breast model. Table 3's 77.2 and 22.8 are reproduced by 567 and 167 of 734 cases.
- `chk-cptac-cohort-sum-vs-methods` (claim consistency, flow, CLAIM_CONSISTENCY_MISMATCH, tier 3). The eight Table 1 CPTAC counts sum to 1328; the Methods total is 1327.
- `chk-t4-cptac-mki67-real-expr`, `chk-t4-cptac-mki67-gen-expr`, `chk-t4-cptac-epcam-real-expr`, `chk-t4-cptac-epcam-gen-expr` and `chk-t4-cptac-cd3g-gen-expr` (nhst, REPRODUCED_CLEAN). These are the five Table 4 CPTAC correlations whose printed P values are plain decimals (0.67, 0.51, 0.33, 0.69 and 0.04). Each reproduces within the printed rounding of r at N = 97 (derived P values 0.697, 0.496, 0.330, 0.697 and 0.039).

Substantive checks counted: five REPRODUCED_CLEAN nhst checks. Overall verdict is FINDING_CONFIRMED.

Discrepancies that were not sealed. Each P value printed in exponent form, or as "<1 × 10 -n", cannot be bound by the kernel, because the source token cannot be matched to a numeric parameter and the kernel's absolute P tolerance is 1e-12, which makes exponent-form P values untestable. Each of the following was checked by hand and is listed with both printed and derived values:

1. Table 4, eleven P values printed "<1 × 10 -100". Derived two-tailed P values at the printed r: real-versus-expression, TCGA CD3G (r 0.45, N 941) 4.2e-48, TCGA COL1A1 (0.45) 4.2e-48, TCGA MKI67 (0.43) 1.2e-43, TCGA EPCAM (0.32) 7.6e-24, CPTAC CD3G (0.30, N 97) 2.8e-3, CPTAC COL1A1 (0.56) 2.5e-9. Generated-versus-expression, TCGA CD3G (0.38, N 941) 1.1e-33, TCGA COL1A1 (0.31) 2.1e-22, TCGA MKI67 (0.35) 1.7e-28, TCGA EPCAM (0.25) 7.1e-15, CPTAC COL1A1 (0.55, N 97) 5.4e-9. Rounding the printed r by its half-unit moves log10 P by at most about 1.2 for these rows, so none reaches below 1e-100. A P below 1e-100 at r = 0.45 would need N of about 2,009, and at r = 0.30 about 4,816 (derived).
2. Table 4, TCGA COL1A1 real-versus-generated, printed 6.88 × 10 -269. Derived P at r = 0.84, N = 941 is 1.4e-251; the rounding interval of r gives 1.7e-257 to 7.6e-246.
3. Table 3, TCGA LUNG, printed 9.57 × 10 -72 with r = 0.94, N = 941. Derived t is 84.4 and the P is below the double-precision floor. The printed P corresponds to r = 0.538 at N = 941 (derived), which lies outside the printed CI 0.92 to 0.96.
4. Table 3, TCGA ESCA, printed "<1 × 10 -99" with r = 0.95, N = 147. Derived P is 3.5e-75, with a rounding interval of 2.9e-72 to 2.0e-78; the printed bound of 1e-99 is not met.
5. Results text, CPTAC-PAAD, printed P = 1.01 × 10 -29 with r = 0.85, N = 139. The rounding interval gives 6.8e-41 to 4.6e-39. The Table 2 CPTAC-PAAD row prints 1.65 × 10 -39, which is inside that interval; 1.01 × 10 -29 is the CPTAC-HNSC printed P.

One further row was left unsealed for a different reason. Table 3, CPTAC LUNG, prints 49.3 and 50.7 with n = 415. No integer count gives either value at 415, but 204 and 210 cases give both at n = 414. Because one slightly smaller denominator fits the whole pair, the pair may rest on one case fewer than the printed n, which the paper does not state.

Other exponent-form P values were consistent by hand with the rounding intervals of their r values: the remaining Table 2 rows, the Table 3 CPTAC BRCA, CPTAC LUNG, UCMC and TCGA BRCA rows, and the four Table 4 CPTAC CD3G, COL1A1 and MKI67 real-versus-generated rows and the TCGA MKI67 and EPCAM real-versus-generated rows printed as "0.00 × 100".

Derived values for the percentage rows. TCGA-LUAD 467/941 = 49.63%; TCGA-LUSC 474/941 = 50.37%; 484/941 = 51.43%. CPTAC-LUNG n = 415: 204/415 = 49.16%, 205/415 = 49.40%, 210/415 = 50.60%, 211/415 = 50.84%. At n = 414, 204 and 210 give 49.28% and 50.72%. At n = 416, 205 and 211 give 49.28% and 50.72%. Table 1 CPTAC LUAD plus LUSC is 221 + 202 = 423, which gives 52.25% and 47.75%, so it does not reproduce the printed pair.

Count sums. The Table 1 TCGA n column sums to 8,120 and its tile column sums to 5,733,871; both agree with the Methods and Results text. These count-only sums are not substantive and were not sealed. The Table 1 CPTAC n column sums to 1,328; the Methods total of 1,327 is sealed as a discrepancy.

Weighted means. Table 1 HistoXGAN L1 values give 0.0342 unweighted, 0.0342 weighted by case count and 0.0343 weighted by tile count for TCGA, all consistent with the printed 0.034. For CPTAC the values are 0.0383, 0.0380 and 0.0377, all consistent with 0.038. The printed 95% CI of 0.034 to 0.034 is degenerate and cannot be tested.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

The sealed findings share a pattern: each involves a printed value that differs from its own table row or from the text by a small amount. The Table 3 squamous percentage would read 50.4 if the counts in Table 1 are used, which is a change of one digit. The breast n in the text would read 734 if the table is correct, a transposition of the last two digits. The CPTAC cohort total would read 1328 if the Table 1 counts are correct, a change of the last digit. The unsealed CPTAC lung percentage pair would reproduce at n = 414 or n = 416. Each counterfactual value is derived, and the diagram shows the relation between the checked rows.

The printed rounding of r moves the derived P values by a modest amount for the Table 4 rows discussed above. Moving r by half a unit (0.005) changes log10 P by about 1.2 at most for r = 0.45 at N = 941, by about 0.6 for r = 0.25 at N = 941, and by 0.1 to 0.2 for r = 0.30 and 0.56 at N = 97 (derived). For r = 0.84 at N = 941 the same move changes log10 P by about 6 (derived from -245.1 and -256.8 around -250.8). None of these moves brings a value near 1e-100, so the Table 4 failures do not depend on rounding. They also cannot be produced by a multiple-testing correction, because a correction can only raise a P value, while the printed values are below the raw values.

The sensitivity of the percentage rows to the rounding of the printed percentage is also small. A percentage printed to one decimal place has a rounding interval of 0.05 points. At n = 415, achievable percentages are spaced about 0.24 points apart (derived, 100/415), while the rounding interval of a value printed to one decimal place is 0.1 points wide. For 49.3 and 50.7 that interval contains no achievable value at 415. For the sealed TCGA LUNG row, the printed 51.4 is 1.03 points above the derived 50.37, far outside the interval.

## Falsification Checks & Alternative Explanations

Each finding was tested against the benign alternatives the paper leaves open.

For the TCGA LUNG percentage, the alternative denominator is the Table 1 total of 941, which matches Table 3's printed n, so the percentage must follow from the Table 1 counts; no other denominator is stated. Table 3 has no footnote, and the Methods state that all samples with extractable tiles were included, so no missing-data rule explains the gap.

For the text-versus-table breast n, the alternative is a different cohort of 743 cases. The text does not state such a cohort, and 743 does not reproduce Table 3's percentages at any integer count, so the table's own denominator of 734 is the one that fits.

For the CPTAC cohort total, the alternative is that one case was excluded from the Methods total. No exclusion is stated, and the Results text reports 1,328, which agrees with Table 1.

For the CPTAC lung percentages, the alternatives are other denominators. The Table 1 LUAD plus LUSC total (423) does not fit. Denominators of 414 and 416 fit. The printed n of 415 does not fit. A single denominator of 414 explains both values, so the pair is reported as unsealed.

For the Table 4 P values printed below 1 × 10 -100, three alternatives were considered. A correction for multiple comparisons can only raise P, so it cannot explain a printed P below the raw value. A one-tailed test halves P and cannot explain a gap of tens of orders of magnitude. A tile-level denominator would produce very small P values, but the Table 4 caption and the Statistical analysis section state that the correlations are averaged per patient, so the tile-level denominator is excluded by the paper's own description.

Benign differences that fall inside rounding and are therefore not findings: the printed Table 2 and Table 3 P values that fall inside the rounding interval of r, the Table 4 CI values (which are containment-only and whose method is not stated: a Fisher z interval for r = 0.45 at N = 941 gives 0.40 to 0.50, against printed 0.39 to 0.49), and the Table 4 rows printed as "0.00 × 100".

Text-only inconsistencies with no table to test against: the text gives "775" gene expression signatures in one passage and "777" features in another. These are not kernel checks and are reported here only. The Results counts of 2,303 TCGA, 527 CPTAC and 1,113 UCMC cases for the breast, lung and colorectal subtype analyses cannot be matched to Table 1 because the subsets are not stated, so they were classed as inconclusive.

## Limitations & Scope of Verdict

The verdict covers only the printed tables and text in the JATS XML of this paper. The supplementary tables and figures cited in the text (for example table S1 and fig. S11) were not retrieved, so claims that depend on it were not tested. Figures were not read, and no figure-derived value is used.

The kernel binds only plain decimal values. The Table 2 to Table 4 P values printed in exponent form, which are most of the correlation P values in the paper, cannot be bound, so the hand findings listed above are unsealed. Their discrepancies are reported with both printed and derived values.

The kernel's P tolerance for equality tests is an absolute 1e-12, so the test cannot distinguish P values smaller than that from one another. The five sealed correlation checks all have P values above that floor.

The verdict is limited to the numbers printed in this paper. It makes no statement about the biological conclusions, the validity of the reconstruction method, or the quality of the models, which the paper evaluates with other measures not recomputed here.
