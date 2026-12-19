# Audit Report: Oral microbial community composition is associated with pancreatic cancer: A case-control study in Iran.

- Work ID: `nutr-pmc6970053`
- Track: `nutrition-epi`
- DOI: `10.1002/cam4.2660`
- PMCID: `PMC6970053`
- Journal: Cancer Medicine

## Target Work & Canonical Source Anchors

The target is Vogtmann et al., published in Cancer Medicine in 2020. The study reports 273 pancreatic adenocarcinoma cases and 285 controls recruited at hospitals and a specialty clinic in Tehran, Iran, with saliva samples sequenced at the 16S rRNA V4 region. The canonical source is the PMC JATS XML, source id `pmc_pmc6970053`, retrieved from https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6970053&retmode=xml with SHA-256 `b1a66d4c2612ba893f563d4095c49076778a90f2a243ba86cafcc2495cf02b6f`.

The printed statistics used in this audit are three tables: Table 1 (characteristics of cases and controls with counts, percentages and P values), Table 2 (logistic models for alpha and beta diversity as odds ratios with 95% confidence intervals and P values) and Table 3 (MiRKAT P values). The precheck flagged no retraction and no expression of concern. No figure image was used. All values were read from the JATS text as printed.

## Audited Claims & Verbatim Quotes

The Results state that the pancreatic cancer cases "were more likely to be male (60.44%), smoke cigarettes (34.80%), consume alcohol (12.45%), and use opium (16.85%) compared to controls." Each of these four percentages is printed in Table 1 and was recomputed from the printed counts and group totals. The Table 1 gender row is verified in the source as "Gender Male 165 60.44 131 45.96 .0008", located in the table wrap `cam42660-tbl-0001`. The Methods sentence "Descriptive characteristics of the pancreatic cancer cases and controls were presented" is the verbatim methods quote used for each falsification field. Every `source_locator` in `proof.json` was produced by `desk.py quote` against the cached JATS source.

## Deterministic Forensic Verification

Eight `contingency` checks were sealed, one for each Table 1 variable: age group, gender, education, residence, body mass index, any cigarette smoking, any alcohol consumption and any opium use. Each check takes the case and control counts as a two-row table, uses the printed group totals of 273 and 285 as row totals, and tests all printed percentages at two decimals (48 percentages in total). Every check returned REPRODUCED_CLEAN from the kernel with no anomalies. Each check's `test_method` field names the chi-square variant that reproduces its printed P value: `chi2_uncorrected` for age, education, body mass index and alcohol, and `chi2_yates` for gender, residence, smoking and opium. Category counts sum exactly to 273 for cases and 285 for controls in all eight variables, so no category is missing or excluded in the printed table.

The P values are printed without naming the test. The recomputed chi-square values are as follows. Age: printed .0979, recomputed .0979 (uncorrected). Education: printed .7216, recomputed .7216 (uncorrected). Gender: printed .0008, recomputed .00062 (uncorrected) and .00084 (Yates-corrected). Residence: printed .9954, recomputed .9241 (uncorrected) and .9954 (Yates-corrected). Smoking: printed .0294, recomputed .0232 (uncorrected) and .0294 (Yates-corrected). Opium: printed .0003, recomputed .00018 (uncorrected) and .00030 (Yates-corrected). Body mass index: printed below .0001, recomputed 1.4e-6. Alcohol: printed below .0001, recomputed 1.6e-5. All eight printed P values reproduce under at least one of these variants. The two rows marked below .0001 were checked as inequalities.

Sibling checks: the same contingency check was run on all eight Table 1 variables, so no conservation failure exists to list. The percentages in the Results text (60.44, 34.80, 12.45, 16.85) reproduce from Table 1.

Table 2 was run through the log-ratio midpoint kernel for all 108 printed cells (9 alpha category rows and 18 beta PCoA rows across three matrices, each with four models). The kernel returned no anomalies for any cell. No Table 2 cell was sealed as a check, because no cell failed a kernel check and none is a finding. Table 3 was not recomputed. MiRKAT is a kernel-based test that depends on the distance matrices, which are not printed.

Discrepancies not counted: (a) Observed SVs 55-86.9, Model 2 (OR 1.63, CI 1.02-2.64): the geometric midpoint of the printed bounds is 1.641. Across the rounding box of the printed values the lowest feasible midpoint is 1.6354, which misses the printed OR by 0.0004. (b) Faith PD at least 8.42, Model 3 (OR 1.59, CI 0.96-2.67): the midpoint is 1.601, and the lowest feasible value in the rounding box is 1.5953, a miss of 0.0003. (c) Bray-Curtis PCoA4, Model 4 (OR 1.41, CI 1.14-1.77): the midpoint is 1.4205, and the lowest feasible value is 1.4154, a miss of 0.0004. (d) Weighted UniFrac PCoA5, Model 1 (OR 1.04, CI 0.88-1.24, printed P .6040): the Wald P over the rounding box has a minimum of .6046, a gap of 0.0006. None of these changes a significance decision. Each is less than 0.2 point and is recorded here only.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For Table 1, a one-unit change in any case count shifts that count's printed percentage by about 0.37 points (100/273 = 0.3663), and a one-unit change in any control count shifts it by about 0.35 points (100/285 = 0.3509). Both shifts are far larger than the 0.005-point half-unit at two decimals, so the printed percentages constrain the printed counts. No count in Table 1 was found to differ from the value its percentage implies.

For the P values in Table 1, the decision at alpha 0.05 does not depend on which chi-square variant is used. Gender, residence, smoking and opium each reproduce under the Yates correction and not under the uncorrected test. The uncorrected values for those four variables are .00062, .9241, .0232 and .00018. Gender, smoking and opium remain below 0.05 under both variants, and residence remains above 0.05 under both.

For Table 2, the kernel tolerance for log-ratio checks is the larger of 2.5 half-units (0.0125 at two decimals) and 3 percent of the ratio, which is 0.049 for the ratio 1.63. The three cells listed in the Deterministic section differ from their geometric midpoints by 0.0105 to 0.0110, which is above two half-units (0.01) on the naive comparison. After the rounding box of the printed values is applied, they miss by 0.0003 to 0.0004, and the kernel does not flag them. Under the rounding-box comparison, no Table 2 cell misses by more than 0.2 point, so none is counted.

## Falsification Checks & Alternative Explanations

The test is not named in the paper. The assumption used here is the Pearson chi-square test, with the Yates continuity correction reported as a benign alternative for the 2x2 tables. Each printed P value reproduces under at least one of these variants, which the paper does not rule out, so none is counted as a P mismatch.

Missing data was checked. The statistical analysis states that 273 cases and 285 controls remained after excluding quality-control samples, and the Table 1 category counts sum exactly to those totals, so no undisclosed exclusion appears in the characteristics table.

Duplication was checked. In Table 2, the unweighted UniFrac PCoA3 cells for Models 1 and 2 are identical (0.71, 0.60-0.85, P .0001). Models 3 and 4 of the same row differ, so this is not a whole-row duplication and is not counted.

Covariate-adjusted models were not recomputed. The Results state that alpha diversity was significantly different by age, cigarette smoking and opium use, but the covariate coefficients are not printed in a table, so that statement cannot be checked. The Table 3 MiRKAT P values were not recomputed.

The Table 2 note sets a Bonferroni threshold of 0.0083 for beta comparisons. Under that threshold, the Model 3 weighted UniFrac (P .0267) and Model 3 unweighted UniFrac (P .0105) values in Table 3 do not pass, while the Results describe the adjusted beta associations as remaining statistically significant. The paper does not state a Bonferroni threshold for the MiRKAT tests, and the decision is consistent with an alpha of 0.05. This is recorded as a note and not counted.

## Limitations & Scope of Verdict

The verdict of REPRODUCED_CLEAN applies only to the eight sealed Table 1 checks. Those checks cover the printed counts, the 48 printed percentages and the eight printed P values in the characteristics table. Table 2 was checked only for the arithmetic and P-value consistency described above. Table 3 and the covariate effects named in the Results were not recomputed, because the required inputs are not printed. The random forest error rates (32.1% and a 49.1% baseline) are not recomputable from the printed text. No raw sequence data, distance matrices or model output were accessed, and precheck found no supplementary files for this paper. No figure image was used in the audit. The statements in this report describe what the printed numbers do and do not reproduce, and do not evaluate the study design or its conclusions.
