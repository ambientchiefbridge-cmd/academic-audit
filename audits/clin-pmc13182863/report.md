# Audit Report: The randomized controlled trial Fast Track multilevel intervention for children with early-emerging conduct problems breaks intergenerational transmission of violence across three generations.

- Work ID: `clin-pmc13182863`
- Track: `clinical-trials`
- DOI: `10.1111/jcpp.70133`
- PMCID: `PMC13182863`
- Journal: Journal of Child Psychology and Psychiatry

## Target Work & Canonical Source Anchors

- `pmc_pmc13182863` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13182863&retmode=xml` (SHA-256: `29e2723f8f48286f996792680095459bffbecbec3e5c99bec17510abfc32653c`)
- `ctgov_nct01653535` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01653535` (SHA-256: `aad3d2a89494d071affe72865fc712e9f81a874c286109c982555614bb045a8a`)

The paper reports a three-generation follow-up of the Fast Track randomized trial. Path models link first-generation intimate partner violence (IPV) to second-generation parent-to-child violence (PCV) and then to third-generation child mental health, estimated separately for the intervention and control groups. The Results describe a sample of 891 children (445 intervention, 446 control). The intergenerational analyses include 403 second-generation individuals who had data on at least one construct. The paper states that 35% of these individuals (n = 141) had partially missing data. The printed percentage reproduces: 141 / 403 = 34.99% (derived).

The registry record for NCT01653535 was read only for the registered primary outcome, the registered enrollment, and the first-submission date (2012-07-16). The paper's own statement of its registration matches that date.

## Audited Claims & Verbatim Quotes

The audit covers the five printed indirect effects that carry both a standard error and a printed 95% interval, plus the 30 p-value cells of Table 1. The five indirect effects used as substantive checks are quoted below, extracted with the verified quote tool from the JATS XML.

- Control group, conduct problems: "SDQ Conduct Problems Indirect Effect = 0.27, SE = 0.13, 95% CI: 0.01-0.53, p = .03".
- Control group, peer problems (Results text): "Indirect Effect = 0.24, SE = 0.13, 95% CI: -0.02 to 0.50, p = .07".
- Intervention group, conduct problems: "SDQ Conduct Problems Indirect Effect = -0.11, SE = 0.09, 95% CI: -0.29 to 0.07, p = .23".
- Intervention group, hyperactivity: "SDQ Hyperactivity Indirect Effect = -0.09, SE = 0.08, 95% CI: -0.25 to 0.07".
- Intervention group, peer problems (Results text): "Indirect Effect = -0.10, SE = 0.08, 95% CI: -0.26 to 0.06, p = .21".
- Method for standard errors: "estimates standard errors using the delta method".

Table 1 labels its fourth and fifth outcome rows as "emotional problems". The Results text gives the peer-problems values for the fifth row, so the second label appears to be a typographical error. The label is recorded below and not counted.

Every value in this report is one of three kinds. Printed values come from the paper's text or Table 1. Derived values were computed from printed values by the audit scripts. No value was read from a figure image; Figures 2 to 6 were not used for any number.

## Deterministic Forensic Verification

Each printed 95% interval was recomputed as estimate plus or minus t times SE. The paper prints no degrees of freedom and does not name its interval method. The audit used t = 1.966 (the 0.975 quantile at 400 degrees of freedom, an assumed value for N = 403). Using the normal value 1.96 instead moves each derived endpoint by less than 0.001.

| Check | Printed estimate (SE) | Printed 95% CI | Derived 95% CI (t = 1.966) | Largest endpoint difference | Kernel result at 0.01 tolerance |
|---|---|---|---|---|---|
| Control, conduct problems | 0.27 (0.13) | 0.01 to 0.53 | 0.014 to 0.526 | 0.0044 | REPRODUCED_CLEAN |
| Control, peer problems | 0.24 (0.13) | -0.02 to 0.50 | -0.016 to 0.496 | 0.0044 | REPRODUCED_CLEAN |
| Intervention, conduct problems | -0.11 (0.09) | -0.29 to 0.07 | -0.287 to 0.067 | 0.0031 | REPRODUCED_CLEAN |
| Intervention, hyperactivity | -0.09 (0.08) | -0.25 to 0.07 | -0.247 to 0.067 | 0.0027 | REPRODUCED_CLEAN |
| Intervention, peer problems | -0.10 (0.08) | -0.26 to 0.06 | -0.257 to 0.057 | 0.0027 | REPRODUCED_CLEAN |

These five checks are the substantive checks. Each has a printed estimate, SE and interval, and each reproduces at the kernel tolerance of two half-units of the printed two-decimal endpoints (0.01). Each also reproduces when the estimate and SE are allowed to vary across their full rounding intervals, tested on a grid. The control-group checks for conduct and peer problems pass at degrees of freedom 30 and above and fail at 19 under the point test. The three intervention checks pass at 19 and above.

The p-values in Table 1 were checked by deriving z = estimate / SE and computing two-sided normal p-values, both at the point values and over the rounding box. Of the 30 Table 1 cells, 29 have a printed p-value inside the rounding-bounded interval. The exception is listed below.

Discrepancies seen but not counted:

1. Table 1, intervention group, conduct problems, indirect effect: the printed p is .33. The printed estimate and SE (-0.11, 0.09) give a derived z of -1.22, a point p of .22, and a rounding-bounded interval of .18 to .27. The Results text gives p = .23 for the same effect, which is consistent with the printed values. This is a single-cell p-value mismatch contradicted by the text, and it does not change the significance decision. Not counted.
2. Results, control group, emotional problems indirect effect: the text gives 0.11 (SE 0.07) with a 95% CI of "-0.25 to 0.03". The point estimate lies outside that interval. At t = 1.966 the derived interval is -0.028 to 0.248, so the printed endpoints match its mirror image in sign. The p = .11 and the non-significant decision are unchanged. This is a single-text-value sign mismatch contradicted by the printed estimate and SE. Not counted.
3. Table 1, fifth outcome row: the second occurrence of the label "emotional problems" matches the peer-problems results in the text. Label typographical error. Not counted.
4. Control group, total difficulties indirect effect (0.93, SE 0.45, 95% CI 0.03 to 1.83): at t = 1.966 the derived endpoints are 0.045 and 1.815. Each printed endpoint can be reached on its own within the rounding box of the estimate and SE (the derived upper endpoint spans 1.800 to 1.830), but not both at once. The printed width of 1.80 needs a half-width of at least 0.895 after rounding, while the largest SE in its rounding interval (0.455) gives 0.8945 at t = 1.966, a shortfall of about 0.0005. The printed interval reproduces only for t between 1.9675 and 2.0335 (degrees of freedom about 34 to 315). An SE of 0.46 would give derived endpoints of 0.026 and 1.834, which round to the printed values. Because the paper does not state its degrees of freedom or interval method, this mismatch depends on an unstated value. Not counted, and excluded from the substantive set.
5. Control group, hyperactivity indirect effect (0.24, SE 0.12, 95% CI 0.005 to 0.48): Table 1 marks p = .05 with a significance asterisk. The derived point p is .046, and the rounding-bounded p interval is .033 to .060, so the printed numbers do not settle significance at .05. The printed interval excludes zero. At the point values and a 0.001 tolerance the upper endpoint derives to 0.476 against the printed 0.48, but the rounding-bounded upper endpoint lies between 0.461 and 0.491. Not counted and excluded from the substantive set.
6. Intervention group, total difficulties indirect effect (-0.35, SE 0.30, 95% CI -0.95 to 0.25): at the point values the derived endpoints are -0.940 and 0.240, each 0.0102 from the printed endpoints. The rounding-bounded intervals contain the printed endpoints. Not counted and excluded from the substantive set.
7. Control and intervention direct effects are identical (estimate, SE and p) in three rows: conduct problems (-0.19, 0.22, .37), hyperactivity (-0.43, 0.39, .26), and the fourth row (0.06, 0.29, .83). These rows differ elsewhere, so this is not whole-row duplication. The Methods describe cross-group equality constraints on some paths, but the audit did not map those constraints to individual models. Not counted.
8. Trial registry: the ClinicalTrials.gov record (last verified 2025-02) lists "Anti-Social Behaviors" as its only primary outcome measure, with timeframes covering ages 19 to 41. It lists a measure of participants' offspring behaviour under secondary outcomes, at ages 25, 32, 34 and 41. The paper states its primary outcome as the third-generation SDQ mental-health measure, and the audit found no amendment disclosure in the paper's text. The registry enrollment is 891 (actual), while the analysed sample in this paper is 403. The paper also cites a 2024 American Journal of Psychiatry report as "a preregistered randomized clinical trial" for next-generation outcomes; that report's registration was not checked. The sample reduction from 891 to 403 would be shown in the CONSORT flow diagram (Figure 1), which was not read. Not counted as a finding. This item needs review against the 2024 registration and Figure 1.

No two Table 1 rows are identical across all cells, so no whole-row duplication was found.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The indirect effect of first-generation IPV on third-generation outcomes runs through second-generation PCV. The printed control-group effects on total difficulties, conduct problems and hyperactivity are positive, and the intervention-group effects on the same outcomes are negative. Each indirect effect is the product of the path coefficients along that route, with delta-method standard errors as stated in the Methods. The diagram shows the route and the five checked effects.

Sensitivity thresholds, derived from the kernel tolerance: a printed CI endpoint would be flagged only when the derived and printed values differ by more than 2 times the half-unit of that endpoint. For two-decimal endpoints this is 0.01, and for three-decimal endpoints it is 0.001. Under this rule the five counted checks are not flagged at df 400. The control total-difficulties interval (printed 0.03 to 1.83) cannot reproduce both endpoints at once at df 400, because its printed width exceeds the widest interval the rounding-bounded SE allows by about 0.001, so it is reported in the discrepancy list and not counted.

Counterfactual values, computed: with SE 0.45 the control total-difficulties interval derives to 0.045 to 1.815. With SE 0.46 it derives to 0.026 to 1.834, which rounds to the printed 0.03 to 1.83. The printed SE of 0.45 therefore does not by itself reproduce the printed interval at df 400, and the printed interval is consistent with an SE near 0.46 or with a t value near 2.00 (degrees of freedom about 60). The paper does not state which applies.

For the five counted checks, changing degrees of freedom from 400 to 30 changes the derived endpoints by at most 0.0099 (control conduct and peer) and by at most 0.0069 (intervention conduct, hyperactivity and peer). The control checks fail the point test at 19 degrees of freedom and pass at 30. These thresholds should be read as properties of the printed two-decimal values, not of the underlying model.

## Falsification Checks & Alternative Explanations

Alternative explanation one: the printed intervals are not symmetric normal intervals, for example bias-corrected or bootstrap intervals. The five counted intervals are symmetric within rounding, so the symmetric reading is not contradicted for them. The paper names the delta method for standard errors but not the interval method, so this remains an assumption.

Alternative explanation two: the control total-difficulties interval depends on a degrees-of-freedom value the paper does not print. This explains the printed endpoints only for t between 1.9675 and 2.0335. It is the reason item 4 of the discrepancy list is not counted.

Alternative explanation three: the rounding of the printed estimate or SE explains the small endpoint gaps. For the five counted checks, the rounding-box test found a consistent pair of unrounded estimate and SE for every interval, so rounding is sufficient for those five checks.

Alternative explanation four: the text CI sign mismatch for the control emotional-problems effect is a typographical reversal of the endpoints. The printed estimate, SE and p-value are internally consistent with each other, which supports the reversal explanation, but the audit did not check the source model output.

Alternative explanation five, for the Table 1 p-value of .33: the text reports .23, and the printed estimate and SE give a point p of .22. The table value is the outlier.

Whole-row duplication was checked before any cloned-tuple reading. No two of the five outcome rows are identical in every cell, so no whole-row copy was found. The identical direct-effect tuples within three rows are not whole-row duplication.

Registry alternative explanations: the paper may analyse a 2024 preregistered plan that is distinct from the NCT01653535 record, or the registry may list an outcome that the paper treats as a sub-analysis. The audit did not verify either explanation, so the registry item stays in the discrepancy list.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers only the arithmetic consistency of five printed indirect-effect intervals with their printed estimates and standard errors, and the rounding consistency of the Table 1 p-value cells. It does not test the path models, the covariate choices, the multi-group constraints, the causal interpretation, or the trial's conduct.

The supplementary Table S1 (baseline comparisons), Table S2 (descriptive statistics and correlations) and Appendix S1 were not in the cached files. The Figures 2 to 6 path diagrams were not used. No raw data were available, so every check is a deterministic test of printed values.

The degrees of freedom of the intervals are not printed. The audit assumed 400 and reported the sensitivity above. The registry comparison is not part of the verdict and is listed for review.

Two items depend on rounding or degrees of freedom: the control total-difficulties upper endpoint and the control hyperactivity significance at p = .05. These are reported above and were not counted. The remaining discrepancies are typographical or label-level and do not change any significance decision.
