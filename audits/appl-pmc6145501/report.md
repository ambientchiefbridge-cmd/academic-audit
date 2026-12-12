# Audit Report: Community delivery of antiretroviral drugs: A non-inferiority cluster-randomized pragmatic trial in Dar es Salaam, Tanzania.

- Work ID: `appl-pmc6145501`
- Track: `applied-econ` (subfield: Economics; article type: cluster-randomized non-inferiority trial)
- DOI: `10.1371/journal.pmed.1002659`
- PMCID: `PMC6145501`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6145501` (`jats_xml`): cached PMC JATS XML of the article. Tables were parsed from the XML element tree (one row per table row, one cell per table cell), not from flattened text.
- Registry record: ClinicalTrials.gov NCT02711293, cached as a JSON record (last update 2018-03-02, overall status COMPLETED, enrollment count 2172).

The trial randomized 48 healthcare facilities 1:1 to community delivery of antiretroviral drugs (ARVs) by home-based carers or to standard facility-based care. The printed enrolment is 2,172 patients (1,163 intervention and 1,009 control). The printed loss to follow-up is 220 of 1,163 (18.9%) in the intervention arm and 137 of 1,009 (13.6%) in the control arm, leaving 943 and 872 analysed patients. The primary endpoint is virological failure, analysed as an intention-to-treat risk ratio (RR) with a prespecified non-inferiority margin of 1.45. The cached registry record lists two primary outcomes, and the second is the mean BMI of clusters assigned to standard versus enhanced nutrition counseling; this discrepancy is described below.

## Audited Claims & Verbatim Quotes

The abstract states that "10.9% (95/872) of patients in the control arm and 9.7% (91/943) in the intervention arm were failing virologically" and that the intention-to-treat RR "demonstrated non-inferiority" (RR 0.89, one-sided 95% CI 0.00 to 1.18). The results text reports "In all, 13.6% (137/1,009) were LTFU in the control arm, and 18.9% (220/1,163) in the intervention arm." The Methods state that intention-to-treat RRs were obtained "using a log-binomial model adjusting standard errors for clustering at the level of the healthcare facility." The Table 1 caption describes the baseline sample as "patients not lost to follow-up," and the Table 4 footnote says the last-column percentages "should, therefore, not be confused with uptake of the intervention among those who were eligible for the intervention."

## Deterministic Forensic Verification

Eight checks reproduced under the bundle's kernel, and their outputs are stored in `proof.json`:

1. Table 2, unadjusted RR 0.89 (0.63 to 1.25), p 0.489: the log-scale interval midpoint and p-value agree within rounding (`log_ratio_ci_midpoint`).
2. Table 2, adjusted for baseline VL/CD4, RR 0.96 (0.71 to 1.29), p 0.766: passes the same check.
3. Table 2, fully adjusted RR 1.00 (0.74 to 1.35), p 0.998: passes the same check.
4. Table 1, male percentages: 129 of 839 (15.4%) and 203 of 913 (22.2%), with denominators equal to printed N minus printed missing counts.
5. Table 1, control age-group percentages: counts sum to 832, equal to 872 minus 40 missing, and all six percentages reproduce.
6. Table 4, all 24 facility percentages (receiving counts over ART-patient counts) reproduce at one decimal.
7. Abstract, virological failure percentages: 91/943 gives 9.65005%, which rounds to 9.7%, and 95/872 gives 10.894%, which rounds to 10.9%.
8. Results text, loss to follow-up percentages: 137/1,009 gives 13.58% (printed 13.6%) and 220/1,163 gives 18.92% (printed 18.9%).

Four further recomputations were run and were not counted as checks. First, the analysed sizes 872 and 943 equal the printed enrolment minus loss to follow-up, and 1,815 equals 872 plus 943, which is the Table 2 N. Second, the printed intervention uptake of 516 of 1,163 (44.4%) and the 63 (12.2%) and 69 (13.4%) sub-proportions of those 516 reproduce. Third, the mean of 3,039 household visits over 516 patients is 5.89, which matches the printed mean of 5.9. Fourth, the crude RR from the printed arm counts is 0.886 (91/943 divided by 95/872), which is consistent with the printed 0.89.

Two discrepancies were seen and not counted. The 24 facility receiving counts in Table 4 sum to 523, while the text reports 516 patients who received ARVs at home in the intervention arm. The Table 4 footnote states that most facility ART patients were not enrolled, so the facility totals may include non-enrolled patients, and the difference cannot be resolved from the printed material. Second, the cached registry record lists two primary outcomes, and the second is the mean BMI of clusters assigned to standard versus enhanced nutrition counseling. The registry record also lists arms with enhanced nutrition counseling. The article text contains no BMI outcome and no enhanced nutrition counseling arm; the word "BMI" does not appear. A separate publication could report these, which the audit could not check. The registry_diff kernel compares published primary outcomes against registered outcomes and does not test for registered outcomes that are absent from the publication, so it returns a clean result here and is not used as a check.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism diagram traces the path from printed table cells to the recomputed quantities. For the risk ratios, the log-scale standard error is derived from the printed 95% interval as (ln 1.25 minus ln 0.63) divided by 3.92, which gives 0.175 for the unadjusted estimate. The Wald p-value from the printed RR and that standard error is 0.505 at the central values. Varying each printed RR and interval endpoint by its half-unit rounding (plus or minus 0.005) gives a range of 0.477 to 0.533, which contains the printed 0.489. For the adjusted estimates the same procedure gives p ranges of 0.758 to 0.818 (printed 0.766) and 0.974 to 1.000 (printed 0.998), so the printed p-values lie inside the rounding ranges.

The one-sided upper bounds in the printed table were checked the same way. Using the printed RR and a one-sided 95% multiplier of 1.645 on the derived standard error, the unadjusted upper bound ranges from 1.174 to 1.199 under rounding, which contains the printed 1.18. The adjusted bounds are 1.221 to 1.246 (printed 1.23) and 1.275 to 1.299 (printed 1.28). These derived values are consistency checks only. The clustered standard errors were not reproduced, so the derived standard errors are not the trial's standard errors.

The sensitivity of the non-inferiority conclusion is limited by the reported interval. The printed one-sided upper bound (1.18 unadjusted) is below the prespecified margin of 1.45 stated in the text, and this comparison uses only printed values. The crude Wald interval from the arm counts, which ignores facility clustering, is about 0.67 to 1.16 on the ratio scale. The printed interval (0.63 to 1.25) is wider, which is consistent with the clustering adjustment that the Methods describe. The Table 4 difference (523 versus 516) does not enter any percentage recomputed above, because each facility percentage uses its own printed count.

## Falsification Checks & Alternative Explanations

The main alternative explanation for the Table 4 difference is that the facility-level counts include patients who were not enrolled in the trial. The footnote to Table 4 says that most ART patients listed were not enrolled because they did not reside in the catchment area, so the 523 total can differ from the 516 enrolled patients without any error in the trial data. This explanation was not confirmed, because the facility-level enrolment counts are not printed.

The registry discrepancy has its own benign explanations. The nutrition counseling arms and the BMI outcome may have been analysed and published in a separate article from the same cluster trial, and the article text contains no statement that these outcomes were dropped. The cached registry record was last updated on 2018-03-02, before the article's electronic publication in September 2018, so the cached record does not show a post-publication change to the outcome list. The cached record cannot establish whether the BMI outcome was reported elsewhere or abandoned, so the discrepancy is recorded as unresolved and is not counted as a finding.

The rounding explanation was tested for every checked value. Each of the eight checks passes with the kernel's tolerances, and the derived one-sided bounds and p-value ranges reported above contain the printed values, so no printed value in the checked set is inconsistent with its own rounding.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on eight checks: three risk-ratio interval and p-value consistency checks and five percentage checks. The percentage checks test arithmetic from printed counts, and the risk-ratio checks test internal consistency of the printed intervals only. The verdict does not reproduce the clustered log-binomial model, the adjusted models, or the non-inferiority decision, because the facility-level data and the cluster variance are not in the cache.

The verdict is limited to the article tables and text. The S1 to S3 supplementary tables, including the cluster-level characteristics in S1 Table and the loss-to-follow-up comparison in S3 Table, were not retrieved. Figure 1 (the trial flowchart) was not read, and no value was taken from a figure image. Table 3 (instrumental-variable coefficients and intervals) was not counted, because the article does not print a standard error or t-statistic that the kernel's algebraic regression check requires.

The registry discrepancy and the Table 4 count discrepancy are not counted. They are open items for the reviewer, and the reviewer should decide whether either changes the verdict. No published statement in the article was found to contradict a checked number.
