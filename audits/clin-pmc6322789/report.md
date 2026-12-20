# Audit report: clin-pmc6322789

Overall verdict: FINDING_CONFIRMED (REGRESSION_CI_STAT_IMPOSSIBILITY).

Audit executed on December 20, 2026 (10:25 AM CST, America/Chicago; 2026-12-20T16:25:03Z UTC).

## Target Work & Canonical Source Anchors

Target article: Elizabeth C. Schroeder, Warren D. Franke, Rick L. Sharp, and Duck-chul Lee, "Comparative effectiveness of aerobic, resistance, and combined training on cardiovascular disease risk factors: A randomized controlled trial," PLoS ONE (2019), DOI `10.1371/journal.pone.0210292`, PMCID `PMC6322789`, PMID `30615666`. The trial randomized 69 middle-aged adults at Iowa State University to 8 weeks of aerobic training (n = 17), resistance training (n = 17), combined aerobic and resistance training (n = 18), or non-exercise control (n = 17). Manuscript dates recorded in JATS XML are received 2018-11-15, accepted 2018-12-18, and published 2019-01-07 (33-day received-to-accepted turnaround).

Editorial metadata verification confirmed that `contrib-group[2]/contrib` carries `contrib-type="editor"` with role `Editor` for Stephen L. Atkin (Weill Cornell Medical College Qatar, QATAR). No author entry in `contrib-group[1]` holds an editorial role; Duck-chul Lee (ORCID `0000-0001-6423-5341`) is corresponding author and PI, and Rick L. Sharp carries ORCID `0000-0002-4637-6156`. External funding listed in the JATS `funding-group` element is an Iowa State University College of Human Sciences seed grant and National Institutes of Health (NHLBI) grant HL133069 supporting Duck-chul Lee.

Canonical sources pinned by SHA-256 in `source_snapshot.json`:

- Europe PMC / NCBI E-utilities JATS XML for `PMC6322789` (`116,250` bytes, SHA-256 `c03584f5086cdeba12f03f3b9611696547c05e6259ed16a8e363e641d396003c`).
- ClinicalTrials.gov API v2 JSON for `NCT03734146` (`8,803` bytes, SHA-256 `2b4a80a990def0fca104c7f0c55e310d964f7299255a422c92b524c1319ffbc1`).

Cross-audit context from the weighted priority profile (`confirmed_links`) links `clin-pmc6322789` to two prior confirmed findings sharing funder NHLBI NIH HHS (`prec-pmc10954546`, `UNDECLARED_SUBSET_DEPENDENCE`; `prec-pmc8387338`, `MISIDENTIFIED_CELL_LINE_OR_ACCESSION` and `PLOT_GEOMETRY_STAT_MISMATCH`) and eight prior confirmed findings sharing journal `PloS one`. Two of those `PloS one` audits recorded the same discrepancy class found here, `REGRESSION_CI_STAT_IMPOSSIBILITY`: `nutr-pmc6730869` (2019, printed AOR 0.54 with 95% CI 0.54-1.45) and `psyc-pmc13422854` (2026). The remaining `PloS one` links (`clin-pmc5884496`, `clin-pmc7808620`, `appl-pmc9140236`, `nutr-pmc6157824`, `psyc-pmc7292385`, `psyc-pmc7790395`) involved contingency, endpoint, subset, ratio-CI, or bounded-distribution checks.

## Audited Claims & Verbatim Quotes

All quotes below are copied verbatim from `PMC6322789_fullText.xml` (whitespace-normalized).

1. Table 3, Blood Glucose and Lipids, Glucose (`table-wrap[@id='pone.0210292.t003']`, `tbody/tr[13]`):
   `Glucose, mg/dL 0 (3, 3) -1 (-4, 2) -2 (-4, 1) 2 (-1, 5)`
2. Table 2, Resting Heart Rate, Combination vs. Control (`table-wrap[@id='pone.0210292.t002']`, `tbody/tr[24]`):
   `Combination 18 66 (2) 64 (2) -2 (-5, 1) -5 (-9, 1) 0.02`
3. Table 2, Resting Heart Rate, Aerobic vs. Control (`table-wrap[@id='pone.0210292.t002']`):
   `Aerobic 17 67 (2) 65 (2) -2 (-5, 1) -5 (-9, -1) 0.01`
4. Methods, Data analysis:
   `Data are presented as least-squares adjusted means with standard error (SE) or mean change with 95% confidence intervals (CI). Statistical analyses were performed using the SAS software (SAS Institute, Cary, NC). All p-values are 2-sided, with significance set a priori at p <0.05.`
5. Methods, Trial registration:
   `The protocol was registered with ClinicalTrials.gov (ID: NCT03734146 ; https://clinicaltrials.gov/ct2/show/NCT03734146?id=NCT03734146&rank=1 ) following completion of the study, as it was considered an internally funded pilot study.`
6. Table 1, sex and menopausal status (`table-wrap[@id='pone.0210292.t001']`):
   `Women, n (%) 42 (61%) 10 (59%) 10 (59%) 11 (61%) 11 (65%)`
   `Post-Menopausal, n (%) 35 (83%) 9 (90%) 7 (70%) 9 (82%) 10 (91%)`

Raw JATS XML inspection confirmed that both `0 (3, 3)` (`<td>0 (3, 3)</td>`) and `<bold>-5 (-9, 1)</bold>` with `<bold>0.02</bold>` appear literally in the canonical source XML, ruling out extraction or parsing defects.

## Deterministic Forensic Verification

Four kernel checks with literal source bindings were executed against the pinned canonical sources and recorded in `proof.json`.

![Printed 95% CIs vs. point-estimate and p-value bounds](diagrams/mechanism.svg)

Check 1 (`chk-t3-glucose-aerobic-ci-impossibility`, `regression_consistency`): `REGRESSION_CI_STAT_IMPOSSIBILITY`. For Aerobic fasting glucose change, the printed estimate `0` mg/dL lies outside the printed 95% confidence interval `[3, 3]` (`point_estimate_outside_ci`), and the interval width equals zero. Because a 95% CI from a linear mixed-effects model with positive variance must enclose the point estimate and have positive width, this tuple is mathematically impossible as printed.

Check 2 (`chk-nct03734146-registry-diff-clean`, `registry_diff`): `REPRODUCED_CLEAN`. `NCT03734146` lists primary outcome "Change in resting blood pressure" immediately before and after the 8-week intervention with actual enrollment `n = 69`, matching the published primary outcome domain (token Jaccard `0.2857`), 8-week timeframe, and ITT sample size (`n = 69`, ratio `1.0`). Retrospective registration was explicitly disclosed in Methods, so the kernel check returns clean.

Check 3 (`chk-t1-baseline-carlisle-clean`, `baseline_carlisle`): `REPRODUCED_CLEAN`. Across 15 non-redundant continuous Table 1 variables comparing Combination (`n = 18`) against Control (`n = 17`), the correlation-aware Carlisle-Stouffer test yields independent `Z = -1.9334` (`p = 0.0532`), correlation-adjusted `Z = -0.6836` (`p = 0.4942` at `rho = 0.50`), and Fisher combined `p = 0.8542`, consistent with stratified randomization.

Check 4 (`chk-t1-demographics-contingency-clean`, `contingency`): `REPRODUCED_CLEAN`. Table 1 counts for women (`10, 10, 11, 11`; total `42`), total sample `N = 69`, and rounded percentages (`42/69 = 61%`, `35/42 = 83%`, `64/69 = 93%`, `5/69 = 7%`) all conserve without discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

Both observed CI anomalies are parsimoniously explained by a single dropped minus sign during table typesetting or transcription, rather than an altered underlying regression estimate. In Table 3, neighboring fasting glucose arms report `5` to `6` mg/dL CI widths centered on their point estimates (`-1 (-4, 2)`, `-2 (-4, 1)`, `2 (-1, 5)`). Restoring a minus sign on the lower bound of Aerobic glucose yields `0 (-3, 3)`, which is symmetric around `0` with implied `SE = 1.50` mg/dL matching the other three arms.

As a secondary sensitivity calculation outside the literal-token kernel checks (because residual `df = 62` and implied `SE` are derived rather than printed verbatim in the XML), Table 2 Combination vs. Control resting heart rate prints `-5 (-9, 1)` bpm and `p = 0.02`. Under two-sided t inference with `df = 62` (69 participants, 4 arms, age, sex, and baseline outcome covariate), `beta = -5.0` and `p = 0.02` imply `t = 2.3880` and `SE = 2.0938` bpm, yielding an expected 95% CI of `[-9.19, -0.81]` bpm that excludes zero. By contrast, the adjacent Aerobic vs. Control row prints `-5 (-9, -1)` bpm and `p = 0.01`, where `df = 62` implies `SE = 1.8815` bpm and expected 95% CI `[-8.76, -1.24]` bpm, matching the printed integer bounds within `0.5` bpm rounding tolerance. An exhaustive rounding grid sweep over `beta in [-5.5, -4.5]` (0.1 step) and `p in [0.015, 0.025]` (0.001 step) across `df in {30, 33, 45, 62, 65, 100, 200, 10000}` yields zero combinations that produce integer-rounded bounds `(-9, 1)` under either unadjusted 95% CIs or Bonferroni-3 adjusted p-values (`p_unadj = p/3`). Under the counterfactual upper bound `-1`, the same sweep produces 59 to 60 rounding-consistent combinations across every tested `df`, matching Aerobic `-5 (-9, -1)`, `p = 0.01`.

The Results text also states that both aerobic and combination resting heart rate reductions "were significantly different from the control group (p<0.02)", whereas Table 2 prints `p = 0.02` for Combination (exact inequality `p <= 0.02`). Separately, the manuscript reports secondary protocol differences relative to `NCT03734146` that fall outside the primary-outcome kernel rule: `NCT03734146` was submitted `2018-10-31` (`1,412` days after actual completion `2014-12-19`, and `15` days before manuscript receipt `2018-11-15`), lists zero secondary outcomes despite Abstract and Discussion emphasis on the composite CVD risk score (`p = 0.04`), specifies SBP inclusion `120-159` mmHg versus `120-149` mmHg in Methods, describes aerobic `50-80%` HRR and 9 combination resistance exercises versus `40%` start and 8 exercises in Methods, and lists "Premenopausal women or postmenopausal women taking hormonal replacement therapy" as an exclusion criterion even though Table 1 reports `35/42` (`83%`) postmenopausal women (implying 7 premenopausal women across all four arms).

## Falsification Checks & Alternative Explanations

Rounding-induced boundary appearance was tested directly on the other Table 2 rows where a reported 95% CI touched `0` alongside `p <= 0.05`. For Peripheral DBP (Combination vs. Control: `-4 (-7, 0)`, `p = 0.04`), the same `df = 62` rounding grid yields 43 consistent combinations (for example `beta = -3.8`, `p = 0.035`, `CI = [-7.32, -0.28]`). For Central DBP (Combination vs. Control: `-3 (-7, 0)`, `p = 0.05`), the grid yields 33 consistent combinations (for example `beta = -3.5`, `p = 0.045`, `CI = [-6.92, -0.08]`). Both rows are therefore consistent with ordinary integer rounding and are not flagged.

Table 1 baseline weighted means and pooled SDs were verified across all 25 reported variables with zero conservation failures, and Table 2 within-group CIs all satisfy symmetry around their point estimates. A public search of the `PLoS ONE` publication record and Europe PMC returned no published correction, erratum, or retraction notice for DOI `10.1371/journal.pone.0210292`.

Table 3 uses non-reciprocal group-comparison superscripts (for example, Aerobic carries `e` vs. Combination for BMI and Weight while Combination lacks `c` vs. Aerobic; Resistance carries `c` and `e` for Waist Circumference while Aerobic and Combination lack `d`). Because the table legend defines `c` as different from aerobic, `d` from resistance, and `e` from combination, this reflects asymmetric annotation rather than a mathematical impossibility and is recorded only as contextual observation.

## Limitations & Scope of Verdict

No participant-level dataset or SAS analysis script accompanies `PMC6322789` (Supporting Information holds only the CONSORT checklist and IRB protocol). Exact unrounded least-squares means, covariance-structure residual degrees of freedom, and exact Bonferroni pairwise p-values cannot be recomputed from summary tables alone. This audit evaluates internal algebraic consistency of the published numerical record and registry metadata. It does not infer author intent, does not evaluate clinical efficacy of combined exercise training, and does not alter the conclusion that combination training reduced diastolic blood pressure and improved fitness and strength relative to control. Note that `0 (3, 3)` and `-5 (-9, 1)` are consistent with isolated typographical sign omissions, yet both stand uncorrected in the published record without an erratum.

## License & AI-Assistance Disclosure

This audit report and associated structured files (`proof.json`, `source_snapshot.json`, `manifest.json`, and `diagrams/mechanism.svg`) are released under `CC0-1.0` (data and factual report text) and `Apache-2.0` (verification tooling and SVG code). Automated drafting, JATS XML parsing, statistical verification scripting, and formatting assistance were provided by `antigravity-hourly` (AI assistant) operating inside the repository's deterministic forensic verification pipeline. Every quoted string, SHA-256 digest, kernel verdict, and sensitivity calculation was executed against local cached canonical sources and verified by CI checks before merge.
