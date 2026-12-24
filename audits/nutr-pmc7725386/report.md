# Audit Report: COVID-19 mortality risk assessment: An international multi-center study.

- Work ID: `nutr-pmc7725386`
- Track: `nutrition-epi`
- DOI: `10.1371/journal.pone.0243262`
- PMCID: `PMC7725386`
- Journal: PloS one

## Target Work & Canonical Source Anchors

The target is a PLOS ONE article (received 2020-07-20, accepted 2020-11-19, published 2020-12-09, per the JATS editorial metadata). It describes the CMR mortality model, an XGBoost classifier trained on a derivation cohort of 3,062 hospitalized COVID-19 patients from three hospital groups in Italy, Spain and the United States. The model is evaluated in a validation cohort of 865 patients from Spain, Greece and the United States. The paper prints three tables and two figures. Its DOI index lists two supplementary files (S1 and S2), and the text cites S1 File, S3 Table and S4 Text.

The canonical source is the PMC JATS full-text XML, anchored by the source identifier `pmc_pmc7725386` and the SHA-256 recorded in `source_snapshot.json`. The audit used the JATS text and the three printed tables. The supplementary files were not retrieved. The CrossRef record links a bioRxiv preprint (10.1101/2020.07.07.20148304), which was not compared with the published text. The paper states no trial registration. The metadata lists no retraction, and the precheck found no retracted references among the records it could read. The reference-level citation lookup returned an HTTP 429 rate-limit response, so references were not checked individually.

## Audited Claims & Verbatim Quotes

The audit examined the claims that the printed numbers must satisfy. Each quote below was extracted with `desk.py quote` from the JATS text.

1. Results, derivation mortality: "The average observed mortality rate in this population is 26.84%." The Abstract gives the same figure for the same cohort.
2. Methods, split: "The derivation population is randomly divided into training (85%) and testing (15%) sets."
3. Results, cohort size: "a derivation population of 3,062 patients, of which 1,441 are from ASST Cremona, 1,390 from HM Hospitals, and 231 from Hartford Affiliates." The validation sentence gives 865 patients, of which 219, 323 and 323 come from Seville, the Hellenic CSG and Hartford Hospital.
4. Table 2 and Table 3 cells: the All column (N = 3,062), the Survivor and Non-Survivor headers (N = 2,302 and N = 760), the Training Set row (2755) and the Testing Set row (307).

Printed values are taken from the JATS table cells and labelled as printed. Derived values are computed from those cells in Python and labelled as derived. No values were read off a figure image. Figures 1 and 2 were not digitised.

## Deterministic Forensic Verification

Eleven kernel comparisons were run and sealed. Two were percentage-to-count checks (the `contingency` kernel, percentage-feasibility mode). Both returned CONTINGENCY_MARGIN_IMPOSSIBILITY:

- `chk_mortality_pct_contingency`: the printed 26.84% against the printed count 760 over the printed total 3,062. The exact value is 24.82%. The printed value is consistent with the count only if the exact value rounds to 26.84 at two decimals, which it does not. No integer count over 3,062 gives 26.84% at two decimals (derived; 822 gives 26.845%, which rounds to 26.85%). The kernel's any-integer-denominator option finds a single feasible denominator, 2,832 (derived).
- `chk_split_share_contingency`: the stated 85% training share against the printed training count 2,755 over the printed total 3,062. The exact value is 89.97%, which does not round to 85 at zero decimals. The printed testing count 307 gives 10.03% (derived). The kernel's any-integer-denominator option finds denominators from 3,223 to 3,260 (derived), none of which is the printed total.

Nine kernel `claim_consistency` flow comparisons were sealed as REPRODUCED_CLEAN. They are count reconciliations only, so they are recorded but not counted toward any verdict:

- Table 2 partition: survivors 2,302 plus non-survivors 760 equal the All column, 3,062.
- Table 2 binary rows, each a partition of the All column into survivor and non-survivor counts: Female 958 + 249 = 1,207; cardiac dysrhythmias 128 + 73 = 201; chronic kidney disease 40 + 32 = 72; heart disease 80 + 45 = 125; diabetes 263 + 121 = 384.
- Results site totals: derivation 1,441 + 1,390 + 231 = 3,062; validation 219 + 323 + 323 = 865.
- Table 3: training 2,755 + testing 307 = 3,062.

Rows run: 11 kernel comparisons. Rows sealed: 11, of which 2 are discrepancies and 9 are clean count reconciliations. Sibling rule: every binary row of Table 2 was run, and none failed. Table 2 percentages were also recomputed in Python (not kernel-sealed): all 15 printed percentages reproduce to two decimals (for example, 958 / 2,302 = 41.62%, 249 / 760 = 32.76%, 73 / 760 = 9.61%). Table 2 continuous rows are not recomputable from medians and IQRs, and the P-value test for binary rows is not stated.

Near-threshold rows, all inside rounding but listed for transparency:

- Table 3 training AUC: the interval midpoint is 94.705 against the printed 94.7, a difference of 0.005 at one-decimal precision.
- Table 3 Hartford specificity: the printed upper bound 63.5 rounds to 0.64 at two decimals, which matches the prose.
- Table 3 testing-set accuracy: the computed normal-approximation half-width at n = 307 is 3.992 against the printed 3.995, a difference of 0.003. This is an inference about method, not a sealed check.

Table 3 interval midpoints (AUC, accuracy, specificity, precision, negative predictive value, threshold) are symmetric about the printed point estimates to within one printed unit. They are containment-only, so they were not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Mortality mechanism. At the printed cohort total of 3,062, 26.84% corresponds to 821.8 deaths (derived). Rounding bounds on the printed value, 26.835% to 26.845%, give 821.7 to 822.0 deaths (derived). That range contains no whole number, and the central value of 821.84 rounds to 822, which is 62 more than the printed 760. Alternatively, 760 deaths reproduce 26.84% only over a denominator between 2,831.1 and 2,832.1 (derived), that is 2,832 patients, 230 fewer than the printed total.

Split mechanism. An 85% training share of 3,062 patients gives 2,602.7 training and 459.3 testing patients (derived). Allowing for the printed integer rounding of 85, that is 84.5% to 85.5%, the training count lies between 2,587.4 and 2,618.0 (derived). The printed training count of 2,755 lies outside this range by more than 137 patients. The printed testing count of 307 corresponds to 10.03% of 3,062 (derived), which is consistent with the 90/10 split implied by the printed counts. Under a normal-approximation interval (method not stated by the paper), the printed testing-set accuracy half-width of 3.995 matches n = 307 (computed 3.992) and not n = 459 (computed 3.265).

Tolerance used for the flags. A printed percentage is consistent with a count only if the exact value rounds to the printed value at the printed number of decimals. For the mortality row that is two decimals (26.84, band 26.835 to 26.845). For the split row it is zero decimals (85, band 84.5 to 85.5). Both exact values fall well outside their bands.

Sensitivity to headline results. The sealed discrepancies sit in a descriptive prevalence and a split statement. They are not inputs to the printed AUC or to the printed threshold table. Whether the split changes the reported testing-set metrics cannot be determined from the published tables, so the headline impact is recorded as unclear.

## Falsification Checks & Alternative Explanations

Mortality rate. The benign alternatives were tested as follows. (a) Printed denominator 3,062: 24.82%, mismatch. (b) Denominator 2,832: 26.84%, a match, but the paper does not state 2,832 or any exclusion of 230 patients, and no missing-outcome count appears in the text examined. (c) Deaths of 822 over 3,062: a value that rounds to 26.85%, not 26.84%, and 822 does not appear in the paper. Because none of these alternatives is documented in the paper, the discrepancy remains a finding.

Split. The benign alternatives were tested as follows. (a) An 85/15 split applied to a population other than the 3,062 derivation total (for example, before an exclusion): the paper states no such exclusion, and no alternative total is printed. (b) A stratified or outcome-balanced split: stratification keeps proportions approximately, not to within five points, and the paper reports no stratum counts. (c) A split unit other than patients, such as hospital admissions: the paper does not state this. The printed testing-set interval is consistent with 307 under a normal-approximation calculation, which supports the printed set size, but this is an inference about method and does not resolve the stated proportion. The discrepancy remains a finding.

Not listed as non-findings. No difference in this audit fell inside the kernel's rounding band except the near-threshold rows listed above, and those are recorded as rounding only. Wording: the Results sentence "more commonly men (67.2% vs. 58.4% of cohort)" uses the phrase "of cohort". The values equal within-group shares (511 of 760 non-survivors; 1,344 of 2,302 survivors). The whole-cohort male share is 60.58%. The phrase is read as within-group, so it was not sealed as a discrepancy.

Table 2 P-values were not tested. The footnote names a two-sided t-test for the survivor and non-survivor comparison, but the test used for binary rows is not stated. Medians and IQRs cannot be reproduced from the printed summaries.

## Limitations & Scope of Verdict

The verdict covers only the printed numbers in the JATS full text and Tables 1 to 3. The verdict says that two stated values do not agree with other printed values in the same paper. It does not establish which value is correct, why they differ, or whether the model or its evaluation is valid.

No patient-level data were available. The paper states that full data access through a public repository is not permitted by the institution that provided the data. The model was not refit, and no SHAP, calibration, or threshold analysis was rerun. The supplementary files S1 File and S3 Table were cited but not retrieved, so any value that the paper defers to them is unexamined. The Figure 1 and Figure 2 content was not digitised.

The reference-level citation check returned an HTTP 429 response, so no reference was checked for retraction or mismatch. The preprint version was not compared. The precheck surfaced no retraction notice, expression of concern or public scrutiny record for the target DOI.

The Table 3 interval method is not stated. A normal-approximation reading is consistent with the printed accuracy intervals at the printed test size, but that is an inference, and no sealed check depends on it.
