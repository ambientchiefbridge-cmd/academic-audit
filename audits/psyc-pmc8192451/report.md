# Audit Report: Genome-wide association study of more than 40,000 bipolar disorder cases provides new insights into the underlying biology.

- Work ID: `psyc-pmc8192451`
- Track: `psych-behavior`
- DOI: `10.1038/s41588-021-00857-4`
- PMCID: `PMC8192451`
- Journal: Nature genetics

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS XML record for PMC8192451 (`pmc_pmc8192451`, SHA-256 `3350dcad7dcb4788174f158eb2df63aaf43a75935addc4135dc08c7be28355b4`). The article is a 2021 report of the third bipolar disorder genome-wide association meta-analysis from the Psychiatric Genomics Consortium. It combines 57 cohorts of European ancestry with 41,917 cases and 371,549 controls, reports 64 genome-wide significant loci, and adds subtype analyses (BD I and BD II), polygenic risk scoring, genetic correlations, Mendelian randomization, and transcriptome-wide and summary-based eQTL analyses.

The cached XML prints one table (Table 1, 64 loci with P value, odds ratio, standard error and allele frequency). The rest of the statistics are in the text and in supplementary tables. The three figures were not read. Supplementary Tables 1 to 23 and the Supplementary Note were not retrieved, so cohort-level counts, the per-cohort effective sample size, and per-cohort polygenic-score values were not verified. The deposited code repository was not examined.

## Audited Claims & Verbatim Quotes

Three odds ratios with printed 95% confidence intervals were extracted with the verified quote tool. Their verbatim sources are:

- Smoking initiation, GSMR: "corresponding to an OR of 1.49 (95% CI 1.38–1.61)".
- Top versus middle polygenic-score decile: "an odds ratio of 3.5 (95% CI 1.7–7.3)".
- Top versus lowest polygenic-score decile: "an odds ratio of 9.3 (95% CI 1.7–49.3)".

Other claims checked against the table or against each other, without verbatim quotes in the bundle: the 64 loci and 33 novel loci; 17 schizophrenia and 7 major depression overlaps in the Discussion; 10 schizophrenia, 4 major depression and 3 childhood-onset loci among novel loci; 31 plus 13 BD I loci summing to 44; the PRS variance of 4.57%, which appears in both Results and Discussion; the BD I and BD II genetic correlation of 0.85; and the heritability of 18.6% at 2% prevalence and 15.6% at 1% prevalence, with standard errors and P values.

## Deterministic Forensic Verification

The precheck counted one table and no nhst candidates. The printed Table 1 is a recomputable table of P values, odds ratios and standard errors, so the paper was not released. Three checks were run with the table_ratio_and_subgroup kernel in log_ratio_ci_midpoint mode. All three reproduce (REPRODUCED_CLEAN) and are sealed:

1. Smoking initiation OR 1.49 (1.38 to 1.61, two decimals). The geometric midpoint of the printed limits is 1.491. Consistent.
2. Top versus middle decile OR 3.5 (1.7 to 7.3, one decimal). The geometric midpoint is 3.523. Consistent.
3. Top versus lowest decile OR 9.3 (1.7 to 49.3, one decimal). The geometric midpoint is 9.155. The kernel accepts this check because the printed ratio is consistent with the printed limits only at the top of their rounding intervals: with the other values as printed, a lower limit of about 1.754 gives exactly 9.3. A ratio that rounds to 9.3 can be as low as 9.25, and that needs a lower limit of about 1.734 or higher, which lies inside the 1.65 to 1.75 rounding band of the printed 1.7. This row sits near the threshold.

Each check assumes a Wald-type interval symmetric on the log scale. The paper does not state the interval method for the GSMR estimate or for the polygenic-score estimates, so the midpoint test applies only under that assumption. The asymmetric-method flag was left at its default of false.

Table 1, 64 rows: each row was run through the regression_consistency kernel with beta set to ln(OR), the printed standard error, the printed P value, and a normal reference. All 64 rows reproduce. These rows are not counted toward the verdict, because the table prints no confidence interval or t value alongside beta and standard error. Row 25 (rs12672003, OR 1.096, standard error 0.016, P 2.7E-09) sits near the threshold: a hand calculation with three-decimal rounding of the odds ratio and standard error gives a P range of 2.8E-09 to 3.2E-08, so the printed value lies just below the lower bound. The kernel accepts it under its own tolerance.

Count tallies from Table 1 (computed from the 64 printed rows): 64 rows; 33 rows with a novel name; 31 rows with a previous report. Among the 33 novel rows, 10 are labelled schizophrenia and 4 major depression, which match the Results. Three novel rows carry an autism spectrum disorder, ADHD or problematic alcohol use label (rows 29, 30 and 31; the alcohol labels are on the same rows as the autism labels), which matches the 3 in the Results. Across all 64 rows, 17 are labelled schizophrenia and 7 major depression, which match the Discussion. Twenty-six rows carry a PGC2 label, while the Results state that 28 of 30 PGC2 loci replicated.

Counts reported: 3 kernel checks run and sealed (all REPRODUCED_CLEAN); 64 Table 1 rows run through the regression kernel and not counted; 1 Table 1 row near the rounding threshold.

Discrepancies and unresolved items not sealed:

- The Discussion gives the meta-analysis heritability as 18% on the liability scale. The Results give 18.6% at 2% prevalence and 15.6% at 1% prevalence. The Discussion states no prevalence and no decimal, so the quantity cannot be matched to either value. Not sealed.
- The per-cohort effective sample size of 101,962 is said to be a sum across cohorts. The cohort table that would verify the sum was not retrieved. Applying the single-cohort formula to the printed totals gives 150,670, which is not the same quantity. Not sealed.
- The Results state 28 of 30 PGC2 loci replicated. Table 1 labels 26 rows with PGC2. Loci that overlap PGC2 but carry another label may account for the difference. Not resolved from the table alone.
- The text states that 31 of the 44 BD I loci overlapped the main analysis, while 32 rows of Table 1 carry the asterisk that marks overlap with a BD I locus. One BD I locus can overlap two main loci, so the two counts need not be equal. Not sealed.
- The Bonferroni threshold for drug classes is printed as 7.93 × 10−4. The threshold 0.05/63 is 7.94 × 10−4. The other printed Bonferroni thresholds in the Methods reproduce at three significant figures under a family-wise alpha of 0.05, which the paper does not print. No kernel mode covers thresholds, so this is recorded here only.
- The BD I and BD II heritability difference (P = 2.4 × 10−25, block jackknife) depends on a jackknife procedure whose block definition is not stated. Not deterministic from the text. Not sealed.
- The 50 of 64 same-direction count (P < 1 × 10−5, binomial test) reproduces under either tail: one-sided P is 3.5 × 10−6 and two-sided P is 7.1 × 10−6. Consistent.
- The genetic correlation of BD I and BD II (0.85, s.e. 0.05, P = 2.88 × 10−54) and the heritability P values reproduce within printed rounding when the normal approximation is used. They carry no confidence interval or t value, so they are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the smoking and top-versus-middle estimates, the printed odds ratio lies at the geometric midpoint of the printed limits within rounding, so no alternative value is needed. For the top-versus-lowest estimate, the printed odds ratio of 9.3 would be reproduced exactly only with a lower limit of 1.754 rather than the printed 1.7 (computed as 9.3 squared divided by 49.3). The printed lower limit is therefore consistent with the odds ratio only at the outer edge of its rounding interval. The derived values are computed from printed numbers. No printed value was adjusted.

For the rounding-sensitive Table 1 row 25, a P value of about 2.8E-09 or higher would be needed to match the printed odds ratio and standard error under three-decimal rounding. The printed P is 2.7E-09.

## Falsification Checks & Alternative Explanations

Alternatives for the three sealed checks: the interval could come from a non-Wald method such as profile likelihood or a meta-analysis random-effects model, which would make the midpoint test inapplicable. The paper does not state the method, so the checks are conditional on the symmetric log-scale assumption. Rounding was tested at the printed precision of both the ratio and the limits; the top-versus-lowest-decile check passes only at the outer rounding bound, which is recorded above.

Alternatives for the unsealed items: the 18% Discussion figure may refer to a prevalence assumption or analysis not stated in the Discussion; the 28-versus-26 PGC2 difference may reflect loci whose other labels overlap PGC2; the 32 asterisked rows may include two loci that overlap the same BD I locus. The text does not decide among these readings.

For Table 1 row 25, the printed P could come from a different analysis, such as a rounding of the standard error beyond the printed decimals, or a test not described in the Methods. The row is recorded, not sealed.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the three sealed log-scale odds ratio checks. Most statistics in the article were not sealed. These include the per-locus association results beyond the recomputed Table 1 rows, the LD Score regression heritability and genetic correlation estimates, the polygenic-score R-squared values, the Mendelian randomization results, the transcriptome-wide and summary-based eQTL analyses, and the MiXeR overlap estimates. Several of these depend on software pipelines or supplementary tables that were not retrieved. The verdict does not evaluate genotyping quality control, population stratification corrections, the choice of cohorts, or the biological interpretation. It also does not evaluate the claims about therapeutic leads, which are outside any kernel check.
