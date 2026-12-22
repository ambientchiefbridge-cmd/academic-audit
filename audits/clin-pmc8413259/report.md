# Audit Report: Effect of omega-3 fatty acids on cardiovascular outcomes: A systematic review and meta-analysis.

- Work ID: `clin-pmc8413259`
- Track: `clinical-trials`
- DOI: `10.1016/j.eclinm.2021.100997`
- PMCID: `PMC8413259`
- Journal: EClinicalMedicine

## Target Work & Canonical Source Anchors

The target is a systematic review and random-effects meta-analysis of 38 randomized controlled trials of omega-3 fatty acids, stratified by EPA monotherapy and EPA+DHA therapy. The abstract prints 149,051 participants. The protocol is printed as registered in PROSPERO (CRD42021227580). The editorial metadata printed in the JATS record gives a received date of 2021-02-02, an accepted date of 2021-06-11, and a published date of 2021-07-08.

The canonical source is the PMC JATS XML record for PMC8413259, fetched through the NCBI efetch endpoint with SHA-256 `d2a5da5746835809a8356ffee42878d126c2e798d85914f96a71cd9b5b2b375f` as recorded in `source_snapshot.json`. The JATS record contains one table (Table 1, baseline characteristics of trials and participants) and four figures. The precheck found one supplement file. The supplement was not accessed, and the figure images were not read for this audit.

## Audited Claims & Verbatim Quotes

The audited claims are six of the pooled rate ratios printed in the Findings paragraph of the abstract. Each row below gives the printed ratio, the printed 95% confidence interval, and the printed p-value. The verbatim source locators are stored in `proof.json` and were produced with `desk.py quote`.

- Cardiovascular mortality: RR 0.93, interval 0.88 to 0.98, p = 0.01.
- Non-fatal myocardial infarction: RR 0.87, interval 0.81 to 0.93, p = 0.0001.
- Major adverse cardiovascular events (MACE): RR 0.95, interval 0.92 to 0.98, p = 0.002.
- Revascularization: RR 0.91, interval 0.87 to 0.95, p = 0.0001.
- Incident atrial fibrillation: RR 1.26, interval 1.08 to 1.48, p = 0.004.
- Non-fatal MI, EPA+DHA stratum: RR 0.92, interval 0.85 to 1.00, p = 0.05.

All six ratios and intervals are printed in the abstract. The p-values for incident atrial fibrillation (0.004) and for non-fatal MI in the EPA+DHA stratum (0.05) are printed only in the Results section; the other four p-values are printed in the abstract. The abstract also prints ratios for coronary heart disease events, for other EPA and EPA+DHA strata, and for bleeding; these were not run as checks. Nothing in this list was read off a figure image. The Results-section restatements of the same estimates were not counted as separate checks, because they re-express the same printed statistics.

## Deterministic Forensic Verification

Rows run: 6. Rows sealed: 6. Each row was run as one `table_ratio_and_subgroup` check in the `log_ratio_ci_midpoint` mode, with the printed p-value supplied so the kernel could test the interval-to-p-value decision. Each row has a width on the log scale above 0.05, so none is containment-only.

For each row the kernel computes the geometric midpoint of the printed interval, sqrt(lo x hi), and tests whether it reproduces the printed ratio within half a unit of the printed decimal. It also tests whether a Wald p-value derived from the interval contradicts the printed decision. Derived values in the table below are the geometric midpoints and the Wald p-values derived from the printed interval on the log scale. The printed values are the ratio, interval, and p.

| Row | Printed RR [CI] | Geometric midpoint (derived) | Wald p from CI (derived) | Kernel result |
|---|---|---|---|---|
| Cardiovascular mortality | 0.93 [0.88-0.98] | 0.9287 | 0.0082 | no anomaly |
| Non-fatal MI | 0.87 [0.81-0.93] | 0.8679 | 0.00008 | no anomaly |
| MACE | 0.95 [0.92-0.98] | 0.9495 | 0.0015 | no anomaly |
| Revascularization | 0.91 [0.87-0.95] | 0.9091 | 0.00003 | no anomaly |
| Incident AF | 1.26 [1.08-1.48] | 1.2643 | 0.0040 | no anomaly |
| Non-fatal MI, EPA+DHA | 0.92 [0.85-1.00] | 0.9220 | 0.0443 | no anomaly |

Rounding bounds were computed for the p-values by moving each printed ratio and interval bound across its half-unit rounding range and recomputing the Wald p over that grid. The CI-implied p ranges are: cardiovascular mortality 0.0016 to 0.026 against a printed 0.01 (printed rounding range 0.005 to 0.015); non-fatal MI 0.000007 to 0.00047 against a printed 0.0001; MACE 0.000025 to 0.014 against a printed 0.002; revascularization 0.0000004 to 0.00043 against a printed 0.0001; incident AF 0.0027 to 0.0059 against a printed 0.004; and non-fatal MI in the EPA+DHA stratum 0.022 to 0.078 against a printed 0.05 (printed rounding range 0.045 to 0.055). Each printed p falls inside the CI-implied range for its row, so no p-value mismatch was counted.

Rows near a threshold: the EPA+DHA non-fatal MI row has the upper interval bound at 1.00, so at the printed precision the interval reaches an effect of 1.0. Its printed p of 0.05 sits at the alpha boundary, and the CI-implied p range of 0.022 to 0.078 spans the boundary. The kernel did not flag it, and the decision is not contradicted under rounding. The cardiovascular mortality row (printed p 0.01) and the incident AF row (printed p 0.004) have wide rounding ranges that also span their printed p-values.

Table 1 (baseline characteristics) was reviewed but no Table 1 check was counted. Percent-of-N reproductions in Table 1 at one decimal place are GRIM-type checks on sample sizes of 10 or more and are not substantive under the bundle rules. Table 1 contains several cells that did not survive JATS export (the replacement character appears in place of values, for example in the GISSI-P and FAAT rows). The Women column for the Alpha Omega row reproduces as 20.8 percent only if the denominator is 2,428, which is the value printed in the adjacent column; the arm total of 4,837 would give 10.4 percent. The denominator for that column is therefore not determinable from the printed table, and no conservation check was run on it.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism tested is the symmetry of the printed interval on the log scale. A ratio estimate from a symmetric log-scale Wald interval sits at the midpoint of the log bounds. For each row the printed ratio is within half a unit of the geometric midpoint, so the printed ratio is the value that reproduces the printed interval. No alternative ratio value would reproduce the printed interval more closely at the printed precision.

For the p-values, the counterfactual is the p that the printed interval would imply. Under the rounding bounds described above, every printed p lies inside the range the interval can produce. The p-values would therefore not be a sensitivity-driven mismatch unless the paper used a method that is not a symmetric log-scale Wald interval. The kernel does not assert a p that differs from the printed p, so no counterfactual value is asserted.

The derived Wald p-values assume a normal approximation on the log scale with z = 1.96. A random-effects meta-analysis with 38 trials is usually well approximated by this form, but the paper's own p-values may come from a different variance estimate. That possibility is recorded as a limitation, not as a finding.

## Falsification Checks & Alternative Explanations

The main benign alternative is an asymmetric interval method, such as a profile-likelihood or Hartung-Knapp adjustment. Such a method would move the geometric midpoint away from the printed ratio. None of the six rows shows that pattern, and the kernel's asymmetry test did not fire on any row, so the symmetric log-scale method is consistent with the printed numbers.

A second alternative is a different z value or a different p-value rounding convention. Under either alternative, the printed p-values still fall inside the CI-implied rounding ranges, so the result does not depend on that choice.

Whole-row duplication was checked. The six abstract rows are distinct in ratio, interval, and p, so no cloned tuple was found. The methods sentence cited in the falsification field ("We pooled outcomes using a random-effects model.") is printed in the Statistical analysis section of the JATS record and supports the model type used for these checks.

No check was run on the forest plots, which are figures, and no value was read off any figure image.

## Limitations & Scope of Verdict

This verdict covers internal arithmetic consistency only: whether each printed ratio matches the midpoint of its printed interval, and whether each printed p-value is compatible with that interval under the rounding bounds. It does not validate the pooled estimates, the trial inclusion decisions, the risk-of-bias ratings, or the GRADE certainty ratings.

The audit used six abstract ratios as its counted checks, with two of their p-values taken from the Results section. The Results-section restatements, the forest plots, the supplement, and the Table 1 percentages were not counted. Table 1 contains export artifacts that prevent full reconstruction of its denominators. The Wald p-values are derived approximations and are not the paper's own calculations. The verdict is limited to the printed numbers in the JATS record fetched on 2026-12-22.
