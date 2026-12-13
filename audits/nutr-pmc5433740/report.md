# Audit Report: Church attendance, allostatic load and mortality in middle aged adults.

- Work ID: `nutr-pmc5433740`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0177618`
- PMCID: `PMC5433740`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc5433740` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5433740&retmode=xml` (SHA-256: `e40e65ee2ba8e7071ed25e35214e3f1e930779df3d92fcb3fd9d24f567dd0dcb`)

The target work is a 2017 PLoS One article by Bruce, Martins, Duru, Beech and Norris. It uses the NHANES III baseline examination (1988 to 1994) linked to mortality follow-up to examine self-reported church attendance, an allostatic load score built from 10 clinical and biologic markers, and all-cause mortality among adults aged 40 to 65. The analytic cohort is 5,449 participants, of whom 3,782 reported at least annual attendance and 1,667 reported none. Mean follow-up is stated as 14.2 years in the text. All reported percentages are survey-weighted estimates.

Four printed tables were parsed from the JATS XML: Table 1 (baseline characteristics), Table 2 (allostatic load components), Table 3 (odds ratios for allostatic load), and Table 4 (hazard ratios for all-cause mortality under five adjustment models). The precheck found six supplementary files, which were not accessed. Figure images were not read, and no value in this report was taken from a figure.

## Audited Claims & Verbatim Quotes

Four printed ratio-and-interval statements were selected because each prints a point estimate and its confidence interval, which allows a deterministic test of log-scale symmetry under rounding.

The first two statements concern allostatic load. The text reads: "with odds ratio (OR) and 95% confidence interval (CI) of 1.24 (1.01–1.50) for 2–3 AL components vs. 0–1 and 1.38 (1.11–1.71) for ≥4 components vs. 0–1." The same passage describes the comparison as non-churchgoers against churchgoers.

The second two statements concern all-cause mortality. The text reads: "Adjustment for stress/cardiovascular indicators (AL) attenuated the HR to 0.60 (0.37–0.95)." It also reads: "the HR for churchgoers who attended church more than weekly was 0.45 (0.24–0.85)."

## Deterministic Forensic Verification

Four checks were run in `proof.json`, all with the verdict REPRODUCED_CLEAN. Each uses the log-scale midpoint of the printed interval, tested against the printed point estimate with each printed value allowed to vary by half of its last printed digit.

Check chk-1 (odds ratio 1.24, interval 1.01 to 1.50). The log-scale midpoint of the rounding-bounded interval ranges from 1.2258 to 1.2360. The rounding interval of the printed estimate is 1.235 to 1.245. The two ranges overlap, between 1.2350 and 1.2360, so the printed estimate is consistent with the printed interval.

Check chk-2 (odds ratio 1.38, interval 1.11 to 1.71). The midpoint range is 1.3726 to 1.3828 and the estimate range is 1.375 to 1.385. They overlap, so the check is clean.

Check chk-3 (hazard ratio 0.60, interval 0.37 to 0.95, Model 4). The midpoint range is 0.5873 to 0.5984 and the estimate range is 0.595 to 0.605, which overlap. The check is clean.

Check chk-4 (hazard ratio 0.45, interval 0.24 to 0.85, Model 5). The midpoint range is 0.4456 to 0.4577 and the estimate range is 0.445 to 0.455, which overlap. The check is clean.

Derived arithmetic, not counted as checks. The printed counts reconcile in several places. The sample-size chain of 6,471 participants aged 40 to 65, minus 1,008 excluded for missing two or more allostatic load components, minus 14 excluded for missing church attendance, gives 5,449, which matches the analytic cohort. The churchgoer and non-churchgoer counts sum to 5,449. The four attendance categories in Table 4 (1,667, 1,475, 1,720 and 587) sum to 5,449, and the three churchgoer categories sum to 3,782. In Table 1 the race, sex and alcohol counts sum to their totals for both subgroups. Each of the ten component counts in Table 2 equals the sum of its two subgroup counts. The three components with p below 0.05 in Table 2 (systolic blood pressure at 0.017, HDL at 0.022, and total cholesterol to HDL ratio at 0.030) match the text's statement of three significant markers.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the audit path from the printed estimate and interval, through the log-scale midpoint, to the rounding overlap test. The sensitivity of each check is set by how narrow the overlap is. For chk-1 the overlap is only 0.001 on the ratio scale, at the top of the midpoint range. A printed interval with a lower bound of 1.01 and an upper bound of 1.50 is therefore close to the boundary of what the printed estimate allows. For chk-3 and chk-4 the overlaps are wider. These widths are derived from the printed digits and were not read from any figure.

A separate derived quantity concerns the p value printed beside the first Table 3 estimate, which is given as 0.04. A Wald p value implied by the printed interval, with all three printed values varied within their rounding, ranges from 0.027 to 0.040. The printed 0.04 sits at the upper edge of that range. The Methods state that all estimates and tests were adjusted for the survey design, so the implied range is reported only as a bound on a Wald calculation and does not change any count.

## Falsification Checks & Alternative Explanations

Several printed values were not counted, for the reasons below.

The text states that Cox models were "four sequential" regressions, but Table 4 and its footnotes describe five models (Models 1 to 5). This is a wording inconsistency, not a statistic, and it is recorded here without a count.

Table 1 reports Churchgoers as 64.0% of the cohort in the text, while the printed unweighted counts give 3,782 of 5,449, or 69.4%. The text says estimates are weighted and survey weights are not printed, so this difference cannot be recomputed and is not counted.

The education categories in Table 1 sum to 5,161 in the total column, which is 288 short of 5,449. The shortfall is 183 among churchgoers and 105 among non-churchgoers. The text does not disclose education-specific missing data, so this is recorded as an undisclosed difference and not counted.

The non-churchgoer smoking percentages in Table 1 (35.3, 29.5 and 29.5) sum to 94.3, while the churchgoer percentages sum to 100.0. The table footnote states that weighted percentages may not add to 100, so this is not counted.

The sensitivity analysis in the text reports hazard ratios of 0.66 (0.49 to 0.87) and odds ratios of 1.14 and 1.35 from Supplementary Tables S1 to S4. Those tables were not accessed, so those values were not checked.

Alternative explanations for the associations are not tested by these checks. The paper itself acknowledges residual confounding, that an observational design cannot establish causality, and the limits of a crude allostatic load summary. The checks above test only the arithmetic consistency of printed estimates and intervals, not whether the associations are causal.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN applies only to the four interval-consistency checks above. It does not address the NHANES weighting, the survey design adjustment, the choice of covariates, or the causal interpretation in the Discussion. Those would require the public NHANES III files and the authors' analysis code, which were not analyzed.

The six supplementary files, including S1 to S4 Tables, were not accessed. Figure images were not read. The reference-level citation integrity check returned an HTTP 429 error and checked zero references, so no reference-level result is reported.

Each reported value in this report is labeled as printed, derived, or recomputed. Recomputed quantities were computed with SciPy from the printed estimates and intervals, and rounding bounds were computed from the printed precision. No intent or character is inferred from any statistic or table count.
