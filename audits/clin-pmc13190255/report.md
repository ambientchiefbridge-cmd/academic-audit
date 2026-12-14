# Audit Report: Glucagon-like peptide-1 receptor agonists for major cardiovascular and kidney outcomes in type 1 diabetes.

- Work ID: `clin-pmc13190255`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-026-04274-0`
- PMCID: `PMC13190255`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc13190255` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13190255&retmode=xml` (SHA-256: `531b77dab04611fdd3936e5e8bfeac000ac888ed6ebb305d68f4972c31d5b3a2`)

The target is a Nature Medicine article that reports a sequential target trial emulation of glucagon-like peptide-1 receptor agonist (GLP-1RA) initiation versus non-initiation among persons with type 1 diabetes. The only canonical source is the PMC JATS XML listed above, pinned by the SHA-256 digest in `source_snapshot.json`. The Extended Data Table 1 note states that the study population was pooled from 135 trials and includes 174,678 patients with type 1 diabetes. The JATS editorial metadata record a received date of 2025-08-07, an accepted date of 2026-02-06, and a published date of 2026-03-19, along with 7 tables and 3 figures.

The Methods section describes propensity-score overlap weighting, weighted Kaplan-Meier cumulative incidence curves, a Cox proportional hazards model stratified by trial with robust standard errors for hazard ratios, and bootstrap intervals (500 samples) for absolute risk differences. Table 1 reports unweighted person-trial and event counts, weighted 5-year risks with 95% CIs, weighted risk differences, and weighted hazard ratios with 95% CIs for the primary outcomes (MACE, myocardial infarction, stroke, all-cause mortality), ESKD, heart failure, major adverse liver events, and weight-loss thresholds. The precheck step recorded one supplementary file for this article; it was not retrieved or reviewed for this audit.

## Audited Claims & Verbatim Quotes

The Abstract states that after propensity score weighting, GLP-1RA initiation was associated with a lower MACE risk, with the hazard ratio reported as "hazard ratio (HR): 0.85 (0.77–0.95)". The locator is the `.//abstract` element, and the quote was verified with `desk.py quote`.

The audit covers five hazard-ratio and confidence-interval triples printed in Table 1. Each triple was located with `desk.py quote` and is stored as a `source_locator` in `proof.json`:

- MACE: 0.85 (0.77, 0.95)
- Myocardial infarction: 0.79 (0.66, 0.95)
- ESKD: 0.81 (0.69, 0.95)
- All-cause mortality: 0.84 (0.71, 1.00)
- Major adverse liver events: 0.72 (0.60, 0.85)

The Methods phrase "robust estimation for the s.e.", located in the `.//sec[@id='Sec2']` element, describes the standard-error method for the Cox hazard ratios. It is recorded in each check as `methods_quote`.

## Deterministic Forensic Verification

All five checks use the kernel check type `table_ratio_and_subgroup` in mode `log_ratio_ci_midpoint`, with `decimals` set to 2 and `ratio_kind` set to HR. For a Wald-type interval estimated on the log scale, the geometric mean of the lower and upper limits equals the point estimate. The test asks whether that geometric mean can be reconciled with the printed ratio after each printed value is allowed its rounding interval of plus or minus 0.005.

Before running the kernel, I computed the geometric mean of the printed limits for each row, along with the geometric-mean range over the rounding box of both limits and whether that range overlaps the rounding interval of the printed ratio:

- MACE: printed HR 0.85; geometric mean of printed limits 0.8553; geometric-mean range 0.8502 to 0.8603; overlap with the HR rounding interval [0.845, 0.855] holds.
- Myocardial infarction: printed HR 0.79; geometric mean 0.7918; range 0.7867 to 0.7969; overlap with [0.785, 0.795] holds.
- ESKD: printed HR 0.81; geometric mean 0.8096; range 0.8046 to 0.8147; overlap with [0.805, 0.815] holds.
- All-cause mortality: printed HR 0.84; geometric mean 0.8426; range 0.8375 to 0.8477; overlap with [0.835, 0.845] holds.
- Major adverse liver events: printed HR 0.72; geometric mean 0.7141; range 0.7091 to 0.7192; overlap with [0.715, 0.725] holds.

The MACE and major adverse liver events rows sit closest to the boundary. For each, the central geometric mean of the printed limits lies just outside the rounding interval of the printed ratio: 0.8553 for MACE against an upper bound of 0.855, and 0.7141 for liver events against a lower bound of 0.715. Agreement therefore depends on the unrounded limits. For MACE, the lower limit must be at or below about 0.774 when the upper limit is near 0.945, or at or below about 0.765 when the upper limit is near 0.955. For liver events, the lower limit must be at or above about 0.598 when the upper limit is near 0.855. Each condition lies inside the printed rounding interval of the relevant limit, so both checks are consistent, but their margins are narrow.

The risk differences in Table 1 were derived by subtracting the printed weighted 5-year risks. They are derived values and were not run as kernel checks. Each derived difference falls inside the rounding bounds of the printed risk difference. For example, the MACE risks 4.3% and 5.0% give -0.7, which matches the printed -0.7 and has rounding bounds of -0.80 to -0.60. The stroke row gives 1.7 minus 1.7 equals 0.0 against a printed -0.1, which is within the rounding bounds of -0.10 to +0.10. The weight-loss 10% row gives 45.1 minus 40.2 equals 4.9 against a printed 5.0, which is within the bounds of 4.8 to 5.0. These are not counted as findings and are not listed among the checks.

Values printed in the article were used directly for all five checks. No value was read off a figure image. The weighted 5-year risks, the weighted hazard ratios, and the bootstrap risk-difference intervals were not recomputed, because the overlap weights, the propensity model, the trial-level records, and the bootstrap draws are not printed.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from the printed hazard ratio and its limits to the geometric-mean test. No check failed, so no counterfactual value is needed to reconcile a printed figure. The sensitivity question for each check is how far the printed values can move, within their rounding intervals, before the midpoint test would fail. On the ratio scale, the overlap between the geometric-mean range and the rounding interval of the printed ratio is 0.0083 for myocardial infarction, 0.0097 for ESKD, 0.0075 for all-cause mortality, 0.0048 for MACE, and 0.0042 for major adverse liver events. The MACE and liver checks therefore have the narrowest margins, as described above.

The reported confidence intervals for the hazard ratios are Wald-type intervals from a Cox model with robust standard errors. Under that construction the interval is symmetric on the log scale, so the test applies to the hazard ratios. The risk-difference intervals come from bootstrap resampling and are not expected to be symmetric on the log scale. They were not tested as ratios and are not part of any check.

## Falsification Checks & Alternative Explanations

The falsification field for each REPRODUCED_CLEAN check is the Methods phrase quoted above. One alternative explanation is that the printed intervals came from a method other than a log-scale Wald interval, such as profile likelihood or a bootstrap percentile interval. Under that alternative the midpoint test would not be informative. The Methods state that robust standard errors were used for the Cox hazard ratios, which supports the Wald-type assumption, but the article does not state the exact interval construction. The results of the checks depend on that assumption.

A second alternative is that some printed values were truncated rather than rounded. A truncated two-decimal value can differ from its rounded counterpart by nearly 0.01, which is larger than the rounding interval used in the test. No truncation pattern was identified that the rounding bounds do not already accommodate, and truncation was not counted as a finding.

The checks do not test whether the weighted hazard ratios are correct, whether the overlap weights balance covariates, or whether the target trial emulation is valid. Those questions depend on the weighting model, the trial pooling, and the trial-level data, none of which are printed in the bundle.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict is limited to five log-scale midpoint checks on printed hazard-ratio intervals in Table 1, together with the Methods phrase that supports them. It does not mean that the weighted 5-year risks, the weighted hazard ratios, or the bootstrap risk-difference intervals were reproduced. Those values depend on overlap weights, a propensity model, weighted Kaplan-Meier estimates, and bootstrap draws that are not printed in the article or in the bundle.

The remaining Table 1 rows, including stroke (0.93, 0.78 to 1.10) and heart failure (0.82, 0.71 to 0.94), were not run as kernel checks. Extended Data Tables 2 to 5 were not checked. The supplementary file recorded by precheck was not retrieved. No value was read from a figure image, and no figure was used as a source for any number in this report. The findings are reported on the printed scale and do not assess the clinical significance of the results.
