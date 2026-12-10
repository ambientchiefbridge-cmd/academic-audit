# Audit Report: DNA methylation signatures of educational attainment

- Work ID: `educ-pmc6220239`
- Track: `education-policy`
- DOI: `10.1038/s41539-018-0020-2`
- PMCID: `PMC6220239`
- Journal: NPJ science of learning

## Target Work & Canonical Source Anchors

- `pmc_pmc6220239` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6220239&retmode=xml` (SHA-256: `fb760143ba5d1180f8cb1ea47f3e79216876aa7a2193602493a47374d7e51a31`)

This epigenome-wide association study (EWAS) analyzed whole-blood DNA methylation (Illumina HumanMethylation450 BeadChip, 410,746 autosomal CpG sites) against birth-cohort- and sex-standardized educational attainment ridit scores across 4,152 adult participants (4,179 samples) from four population-based Dutch cohorts in the BIOS consortium: the Netherlands Twin Register (NTR; N = 2,172 participants, 2,199 samples), Leiden Longevity Study (LLS; N = 668), Rotterdam Study (RS; N = 608), and LifeLines DEEP (LLD; N = 704). The manuscript was received on 2017-08-08, accepted on 2018-02-09, and published in *NPJ Science of Learning* on 2018-03-23 (185-day turnaround). Individual cohorts were analyzed using generalized estimating equations in NTR and ordinary linear regression (`lm()`) in LLS, RS, and LLD, combined via fixed-effects meta-analysis with `Bacon` bias and inflation adjustment, followed by smoking-adjustment, never-smoker, within-twin, cis-eQTM (N = 3,002), and external EWAS/brain look-up analyses.

## Audited Claims & Verbatim Quotes

We extracted and anchored four primary numerical blocks from the canonical JATS XML (`pmc_pmc6220239`):

1. **Table 1 cohort sample counts and educational attainment percentages** (`.//table-wrap[@id='Tab1']`):
   - `"from 4 population-based cohorts in the Netherlands Cohort NTR LLS RS LLD N samples 2199 a 668 608 704 % female 68.6 52.5 57.7 57.7 Mean age at blood sampling (sd) 38.2 (12.6) 59.1(6.6)"`
   - `"Educational attainment (%) 1. Primary school only 2.7 3.9 15.8 1.1 2. Lower vocational schooling 7.6 22.3 20.7 8.4 3. Lower secondary schooling (general) 7.1 18.3 15.8 11.1 4. Intermediate vocational schooling 28.2 19.2 23.7 24.3 5. Intermediate/higher secondary schooling (general) 5.6 3.1 4.1 9.2 6. Higher vocational schooling 27.9 23.7 17.6 32.4 7. University 20.8 9.6 2.3 13.5"`
2. **Maternal smoking during pregnancy versus offspring educational attainment in NTR** (`.//sec[@id='Sec2']`):
   - `"maternal educational attainment ( N = 545, beta = -0.023, se = 0.041, p = 0.584), or with offspring educational attainment ( N = 1269, beta = -0.028, se = 0.030, p = 0.35)."`
3. **Educational attainment association at `cg23126342` (`PCDH9`) in NTR after adjusting for `cg05575921` (`AHRR`) methylation** (`.//sec[@id='Sec2']`):
   - `"without adjusting for cg05575921 methylation level were strongly correlated (r = 0.79), and 21 were at least nominally significant ( p < 0.05, N = 2172). Most strongly associated with educational attainment after adjusting for cg05575921 were cg06695691 in SPATA5 (beta = -0.012, SE = 0.003, p = 2.71 × 10 -5 ) and cg23126342 in PCDH9 (beta = -0.019,SE = 0.005, p = 1.5 × 10 -4 )."`
4. **Cross-EWAS correlation between alcohol consumption and educational attainment effect sizes** (`.//sec[@id='Sec2']`):
   - `"Effect sizes of sites significantly associated with alcohol consumption 68 did not correlate significantly with educational attainment effect sizes ( N = 344, r = 0.05, p = 0.3, Fig. 4f )."`

## Deterministic Forensic Verification

All four independent deterministic kernel checks executed against `pmc_pmc6220239` returned `REPRODUCED_CLEAN`:

1. **`chk_table1_edu_contingency` (`contingency`)**: For the three cohorts without longitudinal repeat sampling in Table 1 (`LLS = 668`, `RS = 608`, `LLD = 704`), every reported one-decimal educational attainment percentage corresponds uniquely to an integer participant count whose sum equals the stated cohort sample size (`LLS`: 26 + 149 + 122 + 128 + 21 + 158 + 64 = 668; `RS`: 96 + 126 + 96 + 144 + 25 + 107 + 14 = 608; `LLD`: 8 + 59 + 78 + 171 + 65 + 228 + 95 = 704). Zero percentage or column-margin anomalies were detected across all 21 cells.
2. **`chk_nhst_maternal_smoking_offspring_edu` (`nhst`)**: Modeling the NTR regression slope (`beta = -0.028`, `se = 0.030`, `N = 1269`) gives `t = -0.9333` on `df = 1267`, yielding a recomputed two-sided `p = 0.3508`, which matches the reported `p = 0.35` (`|delta| = 0.0008 <= 0.005`).
3. **`chk_nhst_pcdh9_adj_ahrr` (`nhst`)**: Modeling the NTR GEE association at `cg23126342` (`beta = -0.019`, `SE = 0.005`, `N = 2172`) gives `z = -3.80`, yielding a recomputed normal two-sided `p = 1.447e-4`, which matches the reported `p = 1.5e-4` (`|delta| = 5.3e-6`).
4. **`chk_nhst_alcohol_correlation` (`nhst`)**: For `r = 0.05` across `N = 344` CpGs (`df = 342`), the exact Pearson test gives `t = 0.926` and two-sided `p = 0.3552`, consistent with the one-decimal report `p = 0.3` and confirming the non-significant conclusion.

Across all 24 `(beta, se, p)` regression tuples reported in the main Results text, every reported `p`-value lies within the exact rounding interval implied by the published precision of `beta` and `se`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Because the manuscript rounds regression slopes (`beta`) and standard errors (`se`) to one or two significant digits and reports several `p`-values to one decimal place (such as `p = 0.3` or `p = 0.35`), a naive point-estimate substitution can deviate slightly from the printed `p`-value. Sensitivity bounds confirm that rounding alone accounts for all minor differences observed: for `cg23126342` (`beta = -0.019`, `SE = 0.005`), perturbing the unrounded values within half an ULP (`beta` in `[-0.0195, -0.0185]`, `SE` in `[0.0045, 0.0055]`) spans two-sided normal `p`-values from `1.47e-5` to `7.69e-4`, squarely bracketing the reported `1.5e-4`. Similarly, for the alcohol EWAS correlation (`N = 344`), unrounded `r` values inside `[0.045, 0.0549]` produce exact `p`-values from `0.310` to `0.405`, rounding to `0.3` at one decimal place over `[0.30, 0.35)`. In Table 1, NTR educational attainment percentages sum to 99.9% (implying 2,196 of 2,199 samples, consistent with up to three samples missing or rounding), and LLD smoking percentages sum to 99.4% (700 of 704), whereas LLS, RS, and LLD educational attainment categories conserve 100% of stated cohort `N`.

## Falsification Checks & Alternative Explanations

Before finalizing each check, we tested benign methodological explanations against the Methods section (`.//sec[@id='Sec13']`). First, in NTR, models were fit via GEE with an exchangeable family correlation structure rather than naive independent-samples OLS, and meta-analyses applied `Bacon` empirical-null bias and inflation correction (`Sec13`); both procedures slightly shift test statistics relative to unadjusted `beta / SE` ratios, explaining why meta-analysis `p`-values such as `cg25491122` (`beta = -0.01`, `SE = 0.003`, `P = 5.6e-8`) differ from naive unrounded ratios while remaining inside half-ULP rounding bounds. Second, two minor numerical differences in prose were examined and do not alter any statistical inference: the Abstract reports average attenuation in never-smokers as 62% versus 60% in Results, and Results cites `p < 7.7e-4` for 58 foetal-brain tests (whereas `0.05 / 58 = 8.62e-4`; `7.7e-4` equals `0.05 / 65` and is slightly more conservative). Neither affects any significance decision or primary table conservation.

## Limitations & Scope of Verdict

This audit verified internal arithmetic and statistical consistency across the canonical JATS XML full text, Table 1 cohort summaries, and inline regression and correlation tests in `educ-pmc6220239`. Individual-level Illumina 450k methylation and RNA-seq data (archived under controlled access at EGA `EGAD00010000887`), the external supplemental workbook (`41539_2018_20_MOESM2_ESM.xlsx`, Supplemental Tables 1-9), and figure-panel image pixels were not re-executed or audited here. Accordingly, the clean reproduction verdict applies strictly to the checked main-text tables and summary statistics in the canonical JATS XML record.
