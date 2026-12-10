# Audit Report: Closing the achievement gap through modification of neurocognitive and neuroendocrine function: results from a cluster randomized controlled trial of an innovative approach to the education of children in kindergarten

- Work ID: `educ-pmc4229187`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0112393`
- PMCID: `PMC4229187`
- Journal: PloS one

## Target Work & Canonical Source Anchors

- `pmc_pmc4229187` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4229187&retmode=xml` (SHA-256: `780c6d51a46f5f6e6933046056212c0af9273e83bd65eea6672e524c04b7732e`)

Blair and Raver (2014) report a two-year cluster randomized controlled trial evaluating the Tools of the Mind kindergarten curriculum against business-as-usual control instruction across 12 school districts, 29 schools (16 treatment, 13 control; two single-facility districts randomized at classroom level and treated as two schools each), 79 classrooms (42 treatment, 37 control), and 759 consented children (396 in Year 1, 363 in Year 2; 723 assessed in fall, 725 in spring, with 34 replacements from waitlists and 2 spring additions). Outcomes span executive function accuracy and reaction time tasks, backward digit span, Raven Colored Progressive Matrices, Dot-Probe attention bias, simple reaction time, rapid color naming, three-sample salivary cortisol and alpha-amylase reactivity, and Woodcock-Johnson III mathematics, reading, and vocabulary measures followed into fall of first grade. Editorial metadata in the canonical JATS XML records Daniel Ansari as handling editor, received 2014-05-19, accepted 2014-09-21, and published 2014-11-12 (125-day turnaround).

## Audited Claims & Verbatim Quotes

All claims below are anchored to the canonical JATS XML (`pmc_pmc4229187`).

1. **Multilevel analytic specification (`sec[@id='s2']`)**:
> "using multilevel models with children nested within schools, the unit of random assignment. We bootstrapped clustered standard errors [B = 1000] to provide asymptotic refinement and more consistent estimates of standard errors"

2. **Executive function RT composite main effect (`sec[@id='s3']`)**:
> "trials, the Hearts & Flowers mixed trials, and the Flanker with Reverse Flanker total score, b = -20.62, se = 12.63, p<.05, ES = .12. This effect indicates that children receiving the Tools of the Mind program were"

3. **Rapid automatized naming main effect (`sec[@id='s3']`)**:
> "that children in Tools of the Mind classrooms were more efficient at processing information, b = 1.44, se = .97, p<.05, ES = .08. This effect of the treatment was larger, although not conventionally statistically"

4. **Raven colored matrices high-poverty interaction (`sec[@id='s3']`)**:
> "on a measure of general fluid intelligence or reasoning, the Raven colored matrices test, b = -0.75, se = .42, p<.05, ES = .46. Follow-up data in the first grade on children participating in the study [see Table"

5. **First-grade vocabulary main effect (`sec[@id='s3']`)**:
> "extended to all children receiving Tools of the Mind, not only children in high-poverty schools, b = 2.16, se = 1.14, p<.05, ES = .10. Some sustained effect of the program was also observed for mathematics to some"

6. **Figure 3 reading linear slope (`sec[@id='s3']`)**:
> "reading (linear slope) from the beginning of kindergarten through the fall of first grade, b = 2.24, se = .83, p = .001."

7. **Clean controls (`sec[@id='s3']`, `table-wrap[@id='pone-0112393-t001']`, `table-wrap[@id='pone-0112393-t002']`)**:
Mathematics kindergarten main effect reports `b = 2.10, se = .94, p<.05, ES = .13`; three-level salivary cortisol slope reports `b = -.19, se = .03, p<.001`; Table 1 reports Fall Raven Matrices for Tools of the Mind as `N = 418`, `Mean = 8.14`, `SD = 1.9` alongside 20 other baseline variables across Tables 1 and 2.

## Deterministic Forensic Verification

Recomputing exact normal Wald tests `z = b / se` from the reported regression coefficients and bootstrapped standard errors yields four `DECISION_P_MISMATCH` findings at `alpha = 0.05` and one `MINOR_NHST_DRIFT` finding:

- **`chk_nhst_ef_rt_main` (`DECISION_P_MISMATCH`)**: `b = -20.62`, `se = 12.63` gives `z = -1.632621`, two-tailed `p = 0.102549` (one-tailed `p = 0.051274`), crossing `alpha = 0.05` opposite to the reported `p < .05`.
- **`chk_nhst_ran_main` (`DECISION_P_MISMATCH`)**: `b = 1.44`, `se = 0.97` gives `z = 1.484536`, two-tailed `p = 0.137667` (one-tailed `p = 0.068833`), crossing `alpha = 0.05` opposite to the reported `p < .05`. Note also that Table 1 reports shorter completion times in Tools than Control (46.35 vs 48.39 s in spring), yet the reported `b = 1.44` is positive.
- **`chk_nhst_raven_highpov` (`DECISION_P_MISMATCH`)**: `b = -0.75`, `se = 0.42` gives `z = -1.785714`, two-tailed `p = 0.074146`, crossing `alpha = 0.05` opposite to `p < .05`. In addition, `b = -0.75` is negative on total number correct despite the text and Figure 2 reporting a positive effect size (`ES = .46` in text, `0.50` in Figure 2).
- **`chk_nhst_vocab_1st_main` (`DECISION_P_MISMATCH`)**: `b = 2.16`, `se = 1.14` gives `z = 1.894737`, two-tailed `p = 0.058127`, crossing `alpha = 0.05` opposite to `p < .05`.
- **`chk_nhst_fig3_reading_slope` (`MINOR_NHST_DRIFT`)**: `b = 2.24`, `se = 0.83` gives `z = 2.698795`, two-tailed `p = 0.006959` (rounds to `.007`), which matches `p < .01` in the Results text under a normal approximation but diverges from `p = .001` in the Figure 3 caption.

Four additional controls reproduced cleanly (`REPRODUCED_CLEAN`):
- **`chk_nhst_math_main_clean`**: `b = 2.10`, `se = 0.94` (`z = 2.234043`, two-tailed `p = 0.025480 < 0.05`).
- **`chk_nhst_cortisol_slope_clean`**: `b = -0.19`, `se = 0.03` (`z = -6.333333`, two-tailed `p = 2.40e-10 < 0.001`).
- **`chk_grim_raven_fall_tools_clean`**: Table 1 Fall Raven Matrices `Mean = 8.14` for `N = 418` (`0` to `12` integer scale) is feasible (integer sum `3403` yields `8.1411`).
- **`chk_baseline_carlisle_clean`**: Correlation-adjusted Carlisle-Stouffer test across all 21 Fall baseline measures in Tables 1 and 2 gives `stouffer_z_corr_adjusted = 0.0289`, `p = 0.976963` (`fisher_combined_p = 0.557892`), consistent with random assignment.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under a normal Wald test `|b / se| >= 1.959964` required for two-tailed `p < .05`, the reported standard errors would have needed to be at least 16.7% smaller for executive function reaction time (`se <= 10.52` vs `12.63`), 24.3% smaller for rapid naming (`se <= 0.735` vs `0.97`), 8.9% smaller for high-poverty Raven matrices (`se <= 0.383` vs `0.42`), and 3.3% smaller for first-grade vocabulary (`se <= 1.102` vs `1.14`). Alternatively, at the reported standard errors, point estimates would have needed to reach `|b| >= 24.75`, `1.901`, `0.823`, and `2.234`, respectively. Under maximum favorable rounding at two decimal places, `20.625 / 12.625 = 1.6337` (`p2 = 0.1023`, `p1 = 0.0512`), `1.445 / 0.965 = 1.4974` (`p2 = 0.1343`, `p1 = 0.0671`), and `2.165 / 1.135 = 1.9075` (`p2 = 0.0565 > 0.055`) still fail two-tailed `p < .05`. For Figure 3, `p = .001` two-tailed requires `|z| >= 3.2905` (`se <= 0.681` or `b >= 2.731`). Note also an internal figure-labeling inconsistency: Results text refers to Figure 1 and Figure 2 error bars as "95% confidence interval", whereas both figure captions and the plotted half-widths (`0.07` around `ES = 0.14` for working memory) show `± 1 SE`, which keeps non-significant bars visually separated from zero.

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before confirming `DECISION_P_MISMATCH`:
1. **One-tailed hypothesis tests**: Searching the full XML yields 0 occurrences of `"tail"` or `"sided"`. Across eight other borderline results in the paper (`|b / se|` between `1.08` and `1.94`, including high-poverty vocabulary `8.34 / 4.30 = 1.94`, reading `2.00 / 1.42 = 1.41`, and math `1.36 / 1.01 = 1.35`), one-tailed normal p-values match the reported inequalities (`<.05`, `<.10`, `<.20`) while two-tailed p-values do not. Even if undisclosed one-tailed tests had been intended, `b = -20.62, se = 12.63` (`p1 = 0.0513`) and `b = 1.44, se = 0.97` (`p1 = 0.0688`) still exceed `0.05`.
2. **Finite cluster degrees of freedom**: Because randomization occurred across `N = 29` schools, substituting a `t(df = 27)` distribution increases every p-value (`0.1142` for EF RT, `0.1492` for rapid naming, `0.0854` for Raven, `0.0689` for first-grade vocabulary, `0.0119` for the Figure 3 slope), making the normal `z` benchmark the most conservative check.
3. **Bootstrap distribution asymmetry vs. un-bootstrapped p-values**: An empirical percentile bootstrap with `B = 1000` can differ from `b / se` only if the bootstrap sampling distribution is strongly skewed, which is unlikely across multiple large-sample (`N > 600`) linear regression coefficients. A plausible non-mutually-exclusive explanation is that p-values were read from an un-bootstrapped multilevel model (or halved to one-tailed values) while `se` columns reported the cluster-bootstrapped SEs, leaving the published `b` and `se` mathematically inconsistent with `p < .05`.
4. **Multiple-comparison adjustment**: The Discussion explicitly notes that multiple statistical tests were conducted without correction, so multiplicity adjustment would only raise p-values further.

## Limitations & Scope of Verdict

This audit examined the canonical PMC JATS full-text XML (`pmc_pmc4229187`), Tables 1 and 2, and all inline regression and figure-caption claims. Individual-level raw data, analysis scripts, and supplementary data files were not deposited with the article and could not be re-executed; no ClinicalTrials.gov NCT identifier is listed in the paper. Minor table typography artifacts in Table 1 (`−.014 [77]` missing decimal point; `−.03 [.86` missing bracket) and the `"Figure 1b"` label reference in Results were noted as non-decision formatting issues. The verdict applies strictly to the mathematical inconsistency between the reported regression estimates, cluster-bootstrapped standard errors, and stated p-value thresholds in the published text, without inferring authorial intent.
