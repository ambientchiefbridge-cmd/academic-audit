# Audit Report: Metagenomics of Parkinson's disease implicates the gut microbiome in multiple disease mechanisms.

- Work ID: `psyc-pmc9663292`
- Track: `psych-behavior`
- DOI: `10.1038/s41467-022-34667-x`
- PMCID: `PMC9663292`
- Journal: Nature communications

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC9663292 (`pmc_pmc9663292`), the cached copy from which every quote in this bundle was extracted with `desk.py quote`. The paper reports a case-control stool metagenomics study of 490 people with Parkinson's disease (PD) and 234 neurologically healthy controls (NHC). The XML carries three tables. This audit covers Table 1 (subject characteristics and metadata). Tables 2 and 3 are microbial association tables and were not recomputed.

Table 1 printed subject counts of 490 (PD) and 234 (NHC) are the QC-passed totals. The Methods state that 487 PD and 232 NHC used the OMNIgene GUT kit and 3 PD and 2 NHC used swabs. Those sums (487 + 3 = 490; 232 + 2 = 234) agree with Table 1. This is a printed-against-printed sum. It is noted here and not counted as a check.

## Audited Claims & Verbatim Quotes

The audited claim is that each yes/no comparison in Table 1 (PD versus NHC) is reported with counts, percentages of the stated N with data, and a two-sided p-value. The Methods sentence that names the test is quoted in every check's `falsification_checks.methods_quote` field: the Table 1 comparisons were tested with Fisher's exact test for categorical variables, and Wilcoxon rank-sum tests for quantitative variables. Each check's `source_locator` is a verbatim span of the Table 1 block returned by `desk.py quote`.

## Deterministic Forensic Verification

![Schematic of the Table 1 recomputation pipeline](diagrams/mechanism.svg)

Fifty binary rows were parsed from Table 1. Each row supplies printed counts and percentages for PD and NHC, a printed p-value, and a printed odds ratio with a 95% interval. Forty-five rows were sealed as `contingency` checks with `test_method` set to `fisher_exact_2sided`. Each check builds the 2x2 table from the printed count and the printed N with data, rebuilds the "no" cell as N minus the count (a derived value), recomputes every printed percentage against its denominator, and recomputes the two-sided Fisher exact p. All 45 checks passed. The sealed verdict is REPRODUCED_CLEAN.

Values are labelled as follows. Counts, N with data, percentages, and printed p-values are printed in the paper. The "no" cells, the exact Fisher p-values, and the odds-ratio intervals are derived by this audit with SciPy. No value was read off a figure image.

Rows not sealed as checks:

- Four rows with printed p below 1E-8 were recomputed by hand but not sealed. The kernel's absolute tolerance, plus its 1E-9 allowance, cannot discriminate at that scale. Sex (printed 3E-17; exact 2.94E-17) is consistent at one significant digit. Constipation on the stool-collection day (printed 7E-9; exact 7.34E-9) is consistent. Constipation in the past three months (printed 2E-19; exact 2.12E-19) is consistent. Laxatives (printed 7E-10; exact 6.49E-10) rounds to 6E-10 at one significant digit. The exact value sits about 0.007E-10 below the 6.5E-10 lower bound of the printed rounding interval. It is listed here, not counted, and it does not change the significance decision.
- Probiotics use (printed p 0.02) was not sealed. The Fisher exact p recomputed here is 0.0146, which rounds to 0.01. The chi-square test with Yates correction gives 0.0158, which would round to 0.02. The uncorrected chi-square gives 0.0115. The Methods name Fisher's exact test, so the Yates value is not the stated test. Both recomputed values fall below 0.05, so the significance decision does not change. Under the routine's rule for p mismatches that leave the decision unchanged, this is recorded as a discrepancy and not counted.
- Four rows have a zero cell (small intestine bacterial overgrowth, celiac disease, GI cancer in the past three months, radiation or chemotherapy). For these, the Methods say the odds ratio uses a different (Woolf-type) interval, so the printed intervals were not checked as counts. Their Fisher p values (1.00 and 0.56) were recomputed and agree with printed values.
- Age, BMI, and Bristol stool chart are quantitative rows tested with Wilcoxon rank-sum tests. Only means, SDs, and p-values are printed, so the test statistic cannot be recomputed. Not counted.

Odds ratios and intervals for the 45 sealed rows were also recomputed as conditional maximum-likelihood values. All printed odds ratios match at one decimal. All interval endpoints match at one decimal except Ulcers, where the recomputed upper bound is 170.68 and the printed bound is 170.6. That is a difference of 0.08 on a bound near 170, and it sits in an interval, not a percentage or p-value. It is listed here and not counted.

Rows that sit near a rounding or significance threshold, listed for transparency: Nuts, daily (printed p 0.05; recomputed 0.0536, not significant at 0.05 on the recomputed value); Diarrhea over three months (printed 0.05; recomputed 0.0471, significant on the recomputed value); Pain (printed 0.04; recomputed 0.036, which rounds to 0.04); Gained more than 10 pounds (printed 0.76; recomputed 0.755); Ulcers (printed 0.28; recomputed 0.285); and the Sex interval lower bound (recomputed 2.851, printed 2.9). All of these agree with the printed values at the printed precision, and the ones marked on the significance threshold do not change any decision.

## Counterfactual Mechanism & Sensitivity Analysis

No finding was confirmed, so no counterfactual summary is sealed. The percentage checks were run against the printed N with data for each row. Each printed percentage was reproduced under that denominator, so no alternative denominator was needed to reconcile a value. The Probiotics row is the only p-value discrepancy, and the alternative tests listed above were not used to reconcile it, because the stated test is Fisher's exact test.

## Falsification Checks & Alternative Explanations

Alternatives that could make a mismatch disappear were tested where the Methods left room for them. The chi-square variants were run for the Probiotics row. The Yates-corrected value matches its printed p, but the Methods name Fisher's exact test, so that alternative is treated as not the stated analysis. For the 45 sealed checks, the kernel was forced to the Fisher variant, so no alternative test was allowed to pass a check.

Possible explanations for the Ulcers interval endpoint, such as a different interval method, were not tested in the sealed check, since intervals are containment-level evidence and are not counted. The difference is small enough that a rounding or software-version difference is a plausible explanation.

The printed "N with data" denominators differ slightly from one row to the next. That is expected, because missing answers are excluded row by row. The checks used each row's own denominator, and none required an exclusion the paper does not disclose.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers numerical consistency of Table 1 only: 45 substantive Fisher contingency checks. It makes no claim about the other tables, the supplementary files, the deposited data (a Zenodo record is cited in the XML and was not accessed), the metagenomic methods, the sequencing pipeline, the statistical design, or the biological conclusions.

Tables 2 and 3 list microbial species and genera with prevalence counts, false-discovery-rate values, fold changes, and cluster or replication codes. The printed columns do not reduce to one deterministic statistic that this kernel can recompute from the printed values alone, so those tables were not sealed. Continuous Wilcoxon rows and zero-cell odds ratios were not counted. The verdict is about printed consistency only and says nothing about intent.
