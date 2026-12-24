# Audit Report: Venous Thromboembolism among Hospitalized Patients with COVID-19 Undergoing Thromboprophylaxis: A Systematic Review and Meta-Analysis.

- Work ID: `clin-pmc7463975`
- Track: `clinical-trials`
- DOI: `10.3390/jcm9082489`
- PMCID: `PMC7463975`
- Journal: Journal of clinical medicine

## Target Work & Canonical Source Anchors

The target is a systematic review and meta-analysis of 11 studies reporting venous thromboembolism (VTE), pulmonary embolism (PE), deep vein thrombosis (DVT) and all-cause mortality in hospitalized adults with laboratory-confirmed COVID-19 who received at least standard-dose thromboprophylaxis. The protocol is registered in PROSPERO under CRD42020189192. The text states that most included studies were retrospective, with two exceptions, and reports 1,981 subjects in total.

The sealed canonical source is the PMC JATS XML record for PMC7463975, with SHA-256 `e50bbbe76eaa39b82c76643f2e86b195ba2c4c7fb7abc5bdae30ed0d780359c6`. Three ClinicalTrials.gov records (NCT04345848, NCT04367831, NCT04401293) are cached as anchors. The Discussion names them as ongoing trials, and no registry field was used as a check input. Publication dates from the JATS metadata are: received 2020-06-11, accepted 2020-07-27, published 2020-08-03. The supplementary tables and figures (Tables S1 to S4, Figures S1 to S8) are not in the cached source. The forest-plot figures (Figures 1 to 3 and S5) were not read as images.

## Audited Claims & Verbatim Quotes

Two kinds of claim were examined. The first is the Table 1 cell text for two rows, where patient counts and percentages are printed. A third sealed check compares the 11 study sizes in Table 1 with the total in Results, which reads "A total of 1981 subjects from 11 studies". The second is the set of pooled rates and D-dimer comparisons in Results. Those were checked by hand only.

The Table 1 Llitjos cell reads: "All patients were anticoagulated from admission: 31% (n = 8) with prophylactic anticoagulation and 69% (n = 18) with therapeutic anticoagulation." The Table 1 Lodigiani cell reads: "ICU cohort (n = 61)" and "General ward cohort (n = 327)", with the row total of 388 printed in the N column.

The three D-dimer sentences in Results 3.5 are: "did not develop VTE, a higher level of D-dimer was observed in patients who developed VTE (mean difference, 2.05 µg/mL; 95% CI, 0.30 to 3.80 µg/mL; P = 0.02)." Second: "developed VTE or died had higher D-dimer levels than those who did not develop VTE or survived (mean difference, 2.57; 95% CI, 1.01 to 4.14; P = 0.001)." Third: "The mean difference was not significant between non-survivors and survivors (mean difference, 3.70; 95% CI, -2.32 to 9.72; P = 0.23)."

The Methods sentence used as the falsification anchor is: "The proportion was deemed as the effect size, and calculated as the number of cases (VTE, PE, DVT, and mortality) divided by the size of the sample."

## Deterministic Forensic Verification

Rows sealed: 3. All are `claim_consistency` checks in mode `flow`, which tests that disjoint, exhaustive parts sum to a printed total. Each check has its parts and total bound to exact printed tokens. chk-1 is the Llitjos row: 8 + 18 = 26, where 26 is the printed N. chk-2 is the Lodigiani row: 61 + 327 = 388, where 388 is the printed N. chk-3 is the Table 1 N column: 184 + 150 + 26 + 109 + 107 + 71 + 156 + 388 + 198 + 449 + 143 = 1,981, the total stated in Results. The flow mode is exact, with no rounding tolerance.

Printed percentages reproduced by hand for these two rows. The percentages are derived as the count divided by the printed total. For the Llitjos row, 8 / 26 = 30.77% (printed 31%) and 18 / 26 = 69.23% (printed 69%). For the Lodigiani row, 61 / 388 = 15.72%, which rounds to the printed 16% in the ICU-admission column. The link between the ICU cohort and the ICU-admission column is an inference from the row label, and it is stated as such in the falsification section.

Three D-dimer comparisons were recomputed by hand and not sealed. Each printed row gives an estimate, a 95% confidence interval and a p-value, but no test statistic. The standard error is derived as (upper minus lower) divided by 2 x 1.959964, and the z statistic as estimate divided by that standard error. The two-sided p is then recomputed from z. The estimate and bounds are printed values. The standard error, z, recomputed p, and the p-value bounds are derived values. Bounds were obtained by moving each printed estimate and interval bound by plus or minus 0.005 in all 27 combinations.

| Row | Printed estimate (95% CI), p | Derived SE | Derived z | Recomputed two-sided p | Bounds on p | Printed p band | Hand result |
|---|---|---|---|---|---|---|---|
| VTE vs no VTE | 2.05 (0.30 to 3.80), 0.02 | 0.8929 | 2.2960 | 0.02168 | 0.02099 to 0.02238 | 0.015 to 0.025 | Reproduces |
| VTE or death vs neither | 2.57 (1.01 to 4.14), 0.001 | 0.7985 | 3.2186 | 0.001288 | 0.001216 to 0.001364 | 0.0005 to 0.0015 | Reproduces |
| Deaths vs survivors | 3.70 (-2.32 to 9.72), 0.23 | 3.0715 | 1.2046 | 0.22835 | 0.22733 to 0.22936 | 0.225 to 0.235 | Reproduces |

These three rows are not sealed. The kernel's nhst mode requires the statistic to be bound to a printed token, and the z statistic here is derived from the interval, so no exact binding exists. The rows are therefore reported as hand checks only and are not used as substantive checks. Each recomputed p range lies inside the printed rounding band for its p-value (for example, 0.0210 to 0.0224 inside 0.015 to 0.025 for the first row).

Near-threshold items. The deaths-vs-survivors recomputed p range starts about 0.0023 above the lower edge of its printed band. The overall D-dimer estimate of 2.57 sits at the upper edge of the rounding interval around the CI midpoint, because (1.01 + 4.14) / 2 = 2.575.

Other printed values checked by hand. These are not sealed and are not used as substantive checks.

- Helms row: 4 of 150 patients is 2.67%, printed as 2.7% in the text.
- Zhang row: 53 of 143 is 37.06%, printed as 37.1% in the cell.
- Tang row: 94 + 5 = 99 heparin patients, and 99 + 350 = 449, the printed N.
- Pooled CIs, symmetry on the logit scale: the printed midpoints back-transform to 23.87% (overall VTE, printed 23.9%), 30.4% (ICU VTE), 13.01% (ward VTE), 11.59% (PE, printed 11.6%), 11.89% (DVT, printed 11.9%) and 21.32% (mortality, printed 21.3%). All are within half-unit rounding. This is a containment-type symmetry check and is not a substantive check.

Not checkable from the cached text. The pooled VTE, PE, DVT and mortality rates, their I2 values, the Egger test values, the mortality range of 11.5% to 30.3%, and the per-study D-dimer means in Figure S7 all depend on per-study event counts or effects that appear only in figures or the supplement. The `clinical_psych_algebra` meta-analysis mode was not run, because it needs per-study effects and variances.

Observed but not sealed. The Lodigiani general-ward cohort (n = 327) is described as having 75% receive initial in-hospital thromboprophylaxis. Its dose categories are printed as 41% prophylactic, 21% intermediate and 23% therapeutic, which sum to 85%. The denominator of these percentages is not stated, and exclusivity of the categories is not stated. If all three are percentages of 327, they exceed the stated 75%. If they are percentages of the 75% subset, they sum to 85 of 100. No kernel mode tests a category split with an unstated denominator, so this row was not sealed.

Prose approximations, not sealed. The text says 1% to 7% of patients had a history of VTE, while Table 1 prints 0.7% (Zhang) as the lowest value. The text says up to 10% had cancer, while Table 1 prints 10.3% (Demelo-Rodriguez) as the highest value. These are rounding choices in prose, and no kernel check tests them.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For chk-1, the printed percentages fix the admissible counts. Against a total of 26, 31% (printed to the nearest whole percent, so 30.5% to 31.5%) admits only 8, and 69% admits only 18. The implied counts are [8] and [18]. If the prophylactic count were 9 instead of 8, the parts would sum to 27 against the printed 26, a difference of 1, and the percentage would be 34.6%, which does not print as 31%. Both the sum and the percentage would fail.

For chk-2, the printed 16% admits any count from 61 to 64 out of 388, so the printed percentage does not by itself fix the ICU cohort count at 61. The sum check, 61 + 327 = 388, does fix it given the printed general-ward count. A ward count of 326 would make the parts sum to 387 against the printed 388, a difference of 1, and this would be detected by the flow check.

For chk-3, a change of one in any study size would make the sum differ from 1,981 and the check would fail.

For the D-dimer rows, the printed p-value fixes a band of admissible z values. For VTE vs no VTE the band is 2.241 to 2.432. For VTE or death vs neither it is 3.175 to 3.481. For deaths vs survivors it is 1.188 to 1.213. The derived z values sit inside all three bands. In relative terms, the printed p-values still reproduce for standard errors between 0.8428 and 0.9146 (VTE), 0.7383 and 0.8095 (overall), and 3.0494 and 3.1156 (deaths). Against the derived standard errors of 0.8929, 0.7985 and 3.0715, the deaths comparison tolerates about 0.7% narrower and 1.4% wider intervals, so it is the most sensitive of the three to rounding.

## Falsification Checks & Alternative Explanations

Category exclusivity for chk-1. The Llitjos text reports all patients as falling into two groups, prophylactic and therapeutic, and the two printed counts sum to the printed total. An overlapping reading would require some patients to appear in both groups, which would make the sum exceed 26. The printed sum does not exceed 26, so the exclusive reading is the one that is consistent with the printed values.

Study overlap for chk-3. The check treats the 11 studies as separate groups of patients, as the review does. It tests the review's own total, not whether any patient appears in two source studies.

ICU-admission link for chk-2. The statement that the Lodigiani ICU cohort (n = 61) equals the ICU-admission figure of 16% is an inference from the row label. The sum check does not depend on this inference. The 16% reproduction does depend on it, and it is reported here as an inference, not as a sealed link.

Lodigiani category split. As described in the Deterministic section, the three dose categories in the ward cohort sum to 85 against a stated 75% or against a subset of 100, depending on the denominator. The denominator is not stated, so no kernel check was run on this row. The result of that reading is listed here so that a reader can see it.

Tail convention for the D-dimer rows, which are hand checks only. A one-sided test would halve each p-value. For VTE vs no VTE this gives 0.0108, which would print as 0.01 rather than 0.02. For deaths vs survivors it gives 0.114, which does not reproduce 0.23. The two-sided reading reproduces all three printed p-values, and the one-sided reading fails for two of them.

Test distribution for the D-dimer rows. The paper states that proportion CIs use a normal approximation, but it does not state the test distribution for the D-dimer comparisons. For deaths vs survivors, Limitations states that only two studies were available. A t distribution with one degree of freedom gives a two-sided p of about 0.44 for a z of 1.205, which does not reproduce 0.23. The normal reading is the one consistent with the printed values for that row. The VTE and overall rows do not state their study counts, so the same test cannot be run on them.

Scale of the D-dimer intervals. The paper does not state the scale of the D-dimer intervals. The comparisons are mean differences, so a log-scale interval would not apply, and this alternative was not pursued.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers only the three sealed count reconciliations, chk-1 to chk-3. Each checks that disjoint parts sum to a printed total, and the printed percentages in the chk-1 and chk-2 rows reproduce by hand. The verdict does not assess the pooled incidence estimates, heterogeneity, small-study tests, subgroup estimates, the D-dimer comparisons (which were checked by hand only), or the trial registrations. Those require per-study counts that appear only in figures or in the unavailable supplement.

Figure images were not read, so no value in this report was read off a figure. The supplement was not in the cached source. The derived standard errors and z statistics in the D-dimer section are not printed values, and the normal-approximation reading is an assumption that the printed values support but the paper does not state for those rows. This audit makes no statement about the correctness of the underlying trials or about whether the pooled conclusions are supported.
