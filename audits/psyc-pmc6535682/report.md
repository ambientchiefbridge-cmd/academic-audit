# Audit Report: Mind-body exercise improves cognitive function and modulates the function and structure of the hippocampus and anterior cingulate cortex in patients with mild cognitive impairment.

- Work ID: `psyc-pmc6535682`
- Track: `psych-behavior`
- DOI: `10.1016/j.nicl.2019.101834`
- PMCID: `PMC6535682`
- Journal: NeuroImage. Clinical

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text for PMC6535682, cached and hashed in `source_snapshot.json`. The study is a 24-week randomized comparison of Baduanjin, brisk walking, and a non-exercise education control in adults with mild cognitive impairment. The Results state that 69 patients completed the baseline behavioral test and fMRI scan, 23 per arm. Per-arm dropouts of 3, 6 and 3 subjects give 57 analysed participants (Baduanjin 20, brisk walking 17, control 20). The arithmetic reconciles: 23 minus 3 is 20, 23 minus 6 is 17, 23 minus 3 is 20, and 69 minus 12 is 57. These counts are printed values; the reconciliation is derived.

This report covers Table 1 (baseline characteristics and the MoCA change row), the participant-flow counts, the single regression coefficient in the Results text (r = 0.309, p = .025), and the cluster tables (Tables 2 and 3). Table 1 is the only table with printed test statistics that can be recomputed from printed values. Tables 2 and 3 report cluster-level statistics from an AFNI-based pipeline that the kernel does not model.

## Audited Claims & Verbatim Quotes

The Table 1 statistics are quoted below from the sealed source locators in `proof.json`.

- Gender: "Gender b (male/female) 5/15 7/10 6/14 1.148 0.563"
- Education: "Education b (1/2/3/4) 3/6/6/5 2/5/9/1 3/4/8/5 4.016 0.675"
- Age: "Age a (mean (SD)) 66.17(4.17) 64.32(2.60) 65.97(5.66) 0.945 0.395"
- GDS: "GDS a (mean (SD)) 6.05(2.84) 4.18(2.65) 5.50(2.76) 2.204 0.120"
- Footnotes: "a p values were calculated with one-way analysis of variance" and "c p values were calculated with ANCOVA."
- Methods: "One-way ANOVA and chi-square tests were applied to compare the baseline characteristics of subjects."

The attrition counts come from the Results sentence that begins "57 subjects finished the whole study". The regression statement is "r = 0.309, p = .025" in the Results paragraph on the anterior cingulate cortex.

## Deterministic Forensic Verification

Rows run: six Table 1 statistic rows, the participant-flow reconciliation, and the regression statement. Rows sealed as checks: two (chk-1 and chk-2), covering the gender and education chi-square statistics. The age and GDS F statistics were recomputed from the printed summaries and fall inside their rounding boxes, but they are not sealed: the kernel requires the printed degrees of freedom, and this paper prints none (df 2 and 54 are derived from n = 57 and three arms). The remaining rows are recorded in `examination_inventory` and below.

Computation method. The chi-square statistics were recomputed from the printed counts with uncorrected Pearson tests (SciPy). The Yates correction applies only to 2 by 2 tables and does not apply to these 3 by 2 and 3 by 4 tables. For the ANOVA rows, the F statistic was recomputed from the printed group means, SDs, and group sizes (20, 17, 20) with 2 and 54 degrees of freedom. Rounding bounds were obtained by enumerating all 64 corners of a plus or minus 0.005 box on the six printed means and SDs, and cross-checked with 400,000 uniform random draws in the same box. Values are printed where they appear in Table 1, derived where recomputed here, and no values were read off a figure image.

Chi-square rows. Gender: derived chi-square 1.148 with df 2, p = 0.5631, matching printed 1.148 and 0.563. Education: derived chi-square 4.016 with df 6, p = 0.674504, which rounds to the printed 0.675. The derived p sits about 0.000004 above the rounding edge at 0.6745, so this row is near its threshold.

ANOVA rows. Age: the printed F 0.945 and p 0.395 are reproduced by F to p at df (2, 54), giving p = 0.3950. The F recomputed from the printed means and SDs is 0.952 at the point values, with rounding box F in [0.939, 0.965] and p in [0.3874, 0.3971]. The printed values fall inside both boxes. GDS: the printed F 2.204 and p 0.120 are reproduced by F to p at df (2, 54), giving p = 0.1202. The point recomputation is F 2.196, with rounding box F in [2.163, 2.229] and p in [0.1174, 0.1248]. The printed values fall inside both boxes.

Pre-treatment MoCA row. The printed F 2.035 and p 0.141 are internally consistent: F 2.035 at df (2, 54) gives p = 0.1406. The F recomputed from the printed means (22.45, 21.47, 21.00) and SDs (2.16, 2.27, 2.36) is 2.126 at the point values, with rounding box F in [2.085, 2.167] and p in [0.1244, 0.1342]. The printed F lies outside the box, and so does the printed p. A Welch one-way variant gives a box of F in [2.091, 2.174], which also excludes 2.035. Using 23 per arm as the denominator gives F 2.454, which also does not match. The mismatch is therefore between the printed means and SDs and the printed F, and it does not change the decision at alpha 0.05 (p is above 0.12 under every version tested). The kernel has no mode that recomputes a one-way F from summary statistics, so this row is recorded here and in the inventory and is not one of the two sealed checks.

MoCA change row. Footnote c states that these p values come from ANCOVA. The Methods list age, gender, education and baseline MoCA as covariates. The printed F 4.311 and p 0.019 are consistent with each other at df (2, 54) (p = 0.0183), but the residual df of an adjusted model is not printed. A one-way recomputation from the printed means gives F 2.193 and p 0.121, which is not a valid comparison with an adjusted test. This row is untested.

Participant flow. Per-arm counts reconcile as shown above. No printed percentages are attached to these counts, so the reconciliation is recorded in the inventory and is not a sealed check.

Regression statement. The Results give r = 0.309 and p = .025 for the association between ALFF change in the bilateral ACC cluster and MoCA change, adjusted for age, gender, education, group and baseline MoCA. A bivariate test at n = 57 (df 55) gives p = 0.0193. The printed p = .025 corresponds to roughly 50 to 51 residual df (derived), which would fit a model with roughly four to five additional parameters. The number of covariate terms and the residual df are not stated, so the test cannot be pinned, and the row is recorded as inconclusive.

Cluster tables. Tables 2 and 3 report T, Z, cluster sizes and MNI peaks from AFNI cluster-level FDR thresholds. No statistical maps are included in the bundle, and no kernel mode applies, so these rows are untested.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the two recomputation routes used for Table 1: counts feed the chi-square route, and summary statistics feed the ANOVA route. For the education row, the printed p of 0.675 is reproduced only if the derived p of 0.674504 is at or above the 0.6745 edge, so a change of about 0.000004 in the derived value would move the printed rounding. This is a rounding-sensitivity statement, not a claim that the printed value is wrong.

For the pre-treatment MoCA row, the sensitivity question is which summary values would reproduce the printed F of 2.035. Reproducing F 2.035 would need printed means or SDs that differ from the printed values by more than the plus or minus 0.005 rounding half-unit, and the rounding box already excludes that. No single-cell or single-count change is involved, because the row uses only means, SDs and group sizes. For the age and GDS rows, the box is wide enough that the printed values sit inside it with margin on both sides.

## Falsification Checks & Alternative Explanations

For each sealed chi-square check, the continuity correction is defined only for 2 by 2 tables, so the uncorrected Pearson statistic is the only chi-square variant for these 3 by 2 and 3 by 4 tables, and the kernel reproduced it. For the age and GDS F statistics, the alternative tested was the Welch one-way ANOVA. Its box for age (F in [1.601, 1.647]) does not contain the printed 0.945, so the one-way test is the only variant among those tested that reproduces the printed values.

For the pre-treatment MoCA row, two alternatives were tested: a Welch one-way ANOVA and a 23-per-arm denominator matching the 69 randomized participants. Neither reproduces the printed F. The F-to-p consistency at df (2, 54) holds, so the mismatch lies between the printed summary values and the printed F.

For the MoCA change row, the alternative explanation is the adjusted ANCOVA named in footnote c. Its covariate-adjusted inputs are not printed, so this alternative cannot be confirmed or excluded from the bundle.

For the regression statement, alternative residual df values (50 to 51, consistent with several covariates) reproduce the printed p. The covariate count is not stated, so the df cannot be fixed and the alternatives cannot be separated.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the two sealed checks only, the gender and education chi-square statistics, which use printed counts and pass under the stated rounding. The age and GDS F statistics pass a recomputation from printed summaries but are not sealed, because the degrees of freedom are not printed. The verdict does not extend to the pre-treatment MoCA row, the adjusted MoCA change row, the regression coefficient, the cluster tables, or the trial's conclusions. The raw MoCA and fMRI data are not in the bundle, so no statistic that requires individual-level data was recomputed. The pre-treatment MoCA mismatch and the regression df issue are recorded here as open items for reviewer attention. They are reported as observed values with their derived bounds, and this report makes no claim about their cause.
