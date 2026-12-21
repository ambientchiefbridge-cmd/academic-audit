# Audit Report: Alzheimer's Disease Polygenic Risk Score and Incident Dementia in UK Biobank

- Work ID: `nutr-pmc11978584`
- Track: `nutrition`
- PMCID: `PMC11978584`
- Source: JATS XML cached from PMC

## Target Work & Canonical Source Anchors

- `pmc_pmc11978584` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11978584&retmode=xml` (SHA-256: `f4f58ec1c8c9bf8399de06e0d2aa8ebc4207c8a7f6ec9c0c31f81d8be36288fa`)

The target paper analyses UK Biobank participants (overall N = 40,139; men 18,565; women 21,574; 2006 to 2021 follow-up) and relates an Alzheimer's disease polygenic risk score (AD PRS) to incident dementia, overall and by sex. The paper reports Cox proportional hazards models adjusted for baseline age, sex, age-squared and the first 20 genetic principal components, a Table 1 description of the sample by sex, and a Table 3 four-way decomposition of the association between the AD PRS z-score and all-cause dementia through eleven plasma proteins. The source is the JATS XML only. The supplementary material (12 files per precheck) is not in the cache and was not read.

## Audited Claims & Verbatim Quotes

The sealed checks use these printed values, quoted from the JATS XML with `desk.py quote`:

1. Table 1 header: "Overall ( N = 40,139) Men ( N = 18,565) Women ( N = 21,574)"; sex row "Sex, % female 53.7%".
2. Table 2, Overall row: "1.79 (1.70;1.87) < 0.001 Ref 1.53 (1.28; 1.85)*** 3.88 (3.29; 4.57)***", with the Men and Women rows printed beneath it.
3. Table 3, total-effect rows, for example "te 0.7928 0.0439 18.06 < 0.001 0.7068 0.8788 BRK1", repeated for the other ten proteins.
4. Methods: "No multiple imputation was carried out in this analysis." and "All Cox proportional hazards models were adjusted for baseline age, sex, age-squared and the first 20 genetic principal components".

## Deterministic Forensic Verification

Rows run: 21 kernel rows (chk-1 to chk-21). Rows sealed: 21, subject to the seal result recorded in the proof.

- chk-1, supplement_conservation (denominator_conservation). Printed subgroup counts 18,565 and 21,574 sum to the printed overall N of 40,139 with zero declared missing. The printed sex percentage reproduces: 21,574 / 40,139 = 53.75%, printed as 53.7%.
- chk-2 to chk-12, regression_consistency on the eleven Table 3 total-effect rows (printed beta, SE, z and 95% CI; normal reference, ci_level 0.95). Each row's z recomputed from the printed beta and SE agrees with the printed z within the rounding of the SE, including the closest case (GFAP: 15.49 recomputed, 15.51 printed, inside the rounding interval).
- chk-13 to chk-21, table_ratio_and_subgroup (log_ratio_ci_midpoint, decimals 2) on the nine Table 2 hazard ratios: overall, men and women for the AD PRS, and the tertile hazard ratios for T2 and T3. Computed log-scale gaps between the point estimate and the CI midpoint lie between 0.0001 and 0.0058, inside the combined rounding tolerance of each row (about 0.002 to 0.007).

Computed outside the kernel and not sealed: the four-way identity te = cde + intref + intmed + pie agrees within 0.0001 for all eleven proteins at four decimals, and each proportion column (p_cde, p_intref, p_intmed, p_pie) matches its numerator over te within printed rounding. The all-cause incidence of 2.91% for the overall sample agrees with the sex-weighted combination of 3.32% and 2.55% (implied 2.906%, inside rounding).

Discrepancies not counted (listed here only):

- Table 1, GPC9 row. Printed overall 0.098, men 0.087 (n 18,565), women 0.011 (n 21,574). The sex-weighted mean implies 0.046, a gap of about 0.052 that no rounding can close. The other two cells are internally consistent with the overall value, so the women cell is a single-cell typo candidate. If the overall and men cells are correct, the women cell would need to be about 0.107 to reconcile. Under the rules for single-cell discrepancies this is recorded here and was not counted.
- Table 1, AD PRS row. Printed overall 0.066, men 0.072, women 0.058. The sex-weighted mean implies 0.0645, and the weighted rounding interval (0.0640 to 0.0650) does not reach the overall rounding interval (0.0655 to 0.0665) by about 0.0005. An unweighted average of the two sex values gives 0.0650, which touches the overall interval at its boundary. Because an averaging scheme the paper does not rule out reconciles the row at the boundary, it was not counted.
- Table 1, race and AD PRS tertile percentages. Only percentages are printed, so a sex-split conservation check cannot be run without inferred counts, and none were used. The Black, South Asian and Other percentages for women sum to 5.2% against a printed minority total of 5.1%; this is within the rounding of the three component cells and was not counted.

Counts: rows run 21; rows sealed 21; mean-conservation rows computed and not sealed: 25 (age, age-squared, GPC1 to GPC8, GPC10 to GPC20, AD PRS, and the GPC9 row listed above); discrepancies listed but not counted: 2 (GPC9, AD PRS) plus the race cell note.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the printed decomposition for the total effect of the AD PRS on dementia, with the controlled direct effect, the reference interaction, the mediated interaction and the pure indirect effect shown as printed on the eleven Table 3 rows. No counterfactual value is asserted. The diagram adds no derived quantity beyond the printed values and the sum check described above.

Sensitivity to rounding. The Table 3 z-values were checked against SE bounds derived from the four-decimal printed beta and SE. Each recomputed z interval contains the printed z. For the Table 2 ratios, the log-scale midpoint tolerance was derived from the half-unit of the two-decimal ratio and of the two CI bounds. The sealed rows pass at the printed precision.

Sensitivity to the sex-weighted mean check. The two listed mean rows change category under an alternative averaging scheme. The GPC9 gap is far larger than rounding under any weighting, while the AD PRS gap is at the rounding boundary under an unweighted average. These sensitivity results are recorded to show why neither row is counted.

## Falsification Checks & Alternative Explanations

Each sealed check carries a methods quote. The denominator check carries the imputation statement, and the Table 2 checks carry the Cox model adjustment footnote. The Table 3 checks carry the table caption for the four-way decomposition.

Alternative explanations for the listed discrepancies. The GPC9 mismatch could be a transcription error in a single cell, a different denominator for that row, or a row computed on a different sample; the paper does not disclose a different denominator. The AD PRS mismatch could reflect a non-disclosed difference in PRS availability or an unweighted averaging scheme; the paper states no imputation, so PRS missingness is not described. Neither explanation can be confirmed from the printed text.

The sealed checks assess internal arithmetic and interval consistency of printed values. They do not test the model specification, the choice of covariates, the proportional hazards assumption or the mediation model assumptions.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the 21 sealed checks: one denominator conservation check, eleven Table 3 regression-consistency checks, and nine Table 2 log-ratio midpoint checks. It does not cover the mean-conservation rows listed as not counted, the four-way identity sums computed outside the kernel, the supplementary tables, or the proportional hazards and mediation model assumptions.

No individual-level data were available, so no statistic was recomputed from UK Biobank records. The sample sizes used are the printed Ns. The supplementary material was not present in the cache. Figure values were not read from any image. The precheck reported no retractions, no Crossref updates and no prior-scrutiny leads for this paper, and the funding and code-repository flags raised by precheck were not examined in this pass.

Counts for this report: rows run 21, rows sealed 21, discrepancies listed but not counted 2 mean-conservation rows and 1 race-percentage note, computed-only checks 3 (identity sums, incidence rows, and mean rows).
