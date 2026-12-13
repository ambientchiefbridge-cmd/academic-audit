# Audit Report: Reactive recruitment of attentional control in math anxiety: an ERP study of numeric conflict monitoring and adaptation

- Work ID: `educ-pmc4053379`
- Track: `education-policy`
- DOI: `10.1371/journal.pone.0099579`
- PMCID: `PMC4053379`
- Journal: PloS one (2014)

## Target Work & Canonical Source Anchors

- `pmc_pmc4053379` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4053379&retmode=xml` (SHA-256: `d9f3c722fd8ceda3bc4a0b315b2bcda78e248bfa4e26cdc4f4e8f9e850cc5fa9`)

Suarez-Pellicioni, Nunez-Pena, and Colome (2014) investigated numeric conflict monitoring and sequential conflict adaptation in extreme math-anxiety groups using behavioral response times, hit rates, and event-related potentials (N450 and Conflict-SP). From 490 screened University of Barcelona students, the authors selected 34 healthy volunteers (`N = 34`): 17 low math-anxious (LMA, bottom quartile on sMARS, scores 35-52) and 17 high math-anxious (HMA, top quartile on sMARS, scores 76-102). Participants completed 160 single-trial numerical Stroop stimuli (80 congruent, 80 incongruent) after 24 practice trials, with error and post-error trials excluded from behavioral and ERP analyses. The manuscript was received 2013-12-25, accepted 2014-05-15 (141-day turnaround), and published 2014-06-11 under handling editor Philip Allen.

## Audited Claims & Verbatim Quotes

All quotes below were extracted and verified against the canonical JATS XML (`pmc_pmc4053379`):

1. **Sample size and baseline t-test on simple math ability (`sec[@id='s2']`)**:
   > "Thirty-four healthy volunteers were tested in this study, half of them with a high level of math anxiety (HMA) and the other half with a low level"
   > "but not in trait anxiety ( t (32) = .66, p = .51), state anxiety ( t (32) = 1.67, p = .11), simple math ability ( t (31) = .54, p = .59), age ( t (32) = .53, p = .59), years of formal education ( t (32) = 1.19, p = .24), handedness"

2. **Focal significant behavioral and ERP NHST claims (`sec[@id='s3']`)**:
   > "Regarding response times, significant differences were found between groups ( t (32) = 2.10, p = .04)"
   > "Regarding response times, the ANOVA showed a significant main effect of Previous congruence ( F (1,32) = 4.16, p = .04, eta 2 = .11)"
   > "The main effect of Group was also significant ( F (1,32) = 4.15, p = .05, eta 2 = .11)"
   > "for percentage of hits, the ANOVA showed a significant main effect of Previous congruence ( F (1,32) = 5.31, p = .02, eta 2 = .14)"
   > "The ANOVA showed a significant main effect of Previous congruence ( F (1,32) = 5.61, p = .02, eta 2 = .14)"
   > "The ANOVA showed a significant Previous congruence x Group interaction ( F (1,32) = 4.20, p = .04, eta 2 = .11)"

3. **Conflict monitoring Conflict-SP drift and N450 conflict-adaptation boundary claims (`sec[@id='s3']`)**:
   > "The overall ANOVA revealed a marginally significant main effect of Group ( F (1,32) = 2.79, p = .09, eta 2 = .08)"
   > "The Group x Frontality interaction was also significant ( F (1,32) = 3.89, p = .05, eta 2 = .10)."
   > "a significant Group x Previous congruence interaction ( F (1,32) = 3.95, p = .05, eta 2 = .11) was found at central sites."

4. **Table 6 correlation matrix (`table-wrap[@id='pone-0099579-t006']`, `n = 34`, `Note. * p<.05`)**:
   > "Accuracy Interference precededby congruence -.34 .35 -.32 -.10 .43* .003"

5. **Table 1 baseline demographics and covariates (`table-wrap[@id='pone-0099579-t001']`)**:
   > "LMA 21.18 (.50) 13 16 15.65 (.44) .98 (.004) 45.76 (1.22) 20.06 (2.56) 14.24 (8.21) HMA 20.82 (.41) 14 16 15.00 (.30) .98 (.006) 85.29 (1.61) 22.53 (2.68) 19.18 (8.97)"

## Deterministic Forensic Verification

Deterministic re-computation across the reported statistics identifies four confirmed forensic anomalies alongside six cleanly reproduced reference checks:

| Check ID | Scope / Statistic | Reported Claim | Recomputed Output | Verdict |
| --- | --- | --- | --- | --- |
| `chk_fragility_pcurve_focal` | 6 focal significant tests (`Data Analysis and Results`) | All `p <= .05` | `median p = 0.0462`, 5/6 in `[0.025, 0.05)`, `p_left_skew = 7.033e-05`, `p_inadequate_33 = 3.44e-06`, `p_right_skew = 0.9958` | `EVIDENTIAL_FRAGILITY_ANOMALY` |
| `chk_nhst_table6_r35_unstarred` | Table 6 (`n = 34`): Accuracy `cC-cI` vs. CM Conflict-SP | `r = .35` (unstarred; `p >= .05`) | `df = 32`, `t = 2.1136`, exact `p = 0.042439 < 0.05` | `DECISION_P_MISMATCH` |
| `chk_nhst_ability_df31` | Participants: Simple math ability | `t(31) = .54, p = .59` | Expected `df = 34 - 2 = 32`; 1 missing df (`implied_N = 33`), `p = 0.5931` | `DF_SAMPLE_SIZE_MISMATCH` |
| `chk_nhst_csp_cm_drift` | Conflict monitoring Conflict-SP Group main effect | `F(1,32) = 2.79, p = .09` | Exact `p = 0.104609` (`delta = 0.014609`), `eta_p^2 = 0.0802` | `MINOR_NHST_DRIFT` |
| `chk_nhst_n450_grp_front_boundary` | Conflict adaptation N450 `Group x Frontality` | `F(1,32) = 3.89, p = .05` ("significant") | Exact `p = 0.057269` (`delta = 0.007269 <= 0.01` at 2 decimals) | `REPRODUCED_CLEAN` (prose boundary tension) |
| `chk_nhst_n450_central_boundary` | Conflict adaptation N450 central `Group x PrevCong` | `F(1,32) = 3.95, p = .05` ("significant") | Exact `p = 0.055486` (`delta = 0.005486 <= 0.01` at 2 decimals) | `REPRODUCED_CLEAN` (prose boundary tension) |
| `chk_nhst_behav_cm_rt_clean` | Behavioral CM RT group difference | `t(32) = 2.10, p = .04` | Exact `p = 0.043701`; Table 2 summary `t = 2.1066` | `REPRODUCED_CLEAN` |
| `chk_nhst_csp_ca_interaction_clean` | ERP CA Conflict-SP `PrevCong x Group` | `F(1,32) = 4.20, p = .04` | Exact `p = 0.048696` | `REPRODUCED_CLEAN` |
| `chk_contingency_gender_clean` | Table 1 gender (`13/17` vs. `14/17`) | `chi2 = .18, p = .67` | Uncorrected `chi2(1) = 0.1799`, `p = 0.671464` | `REPRODUCED_CLEAN` |
| `chk_baseline_carlisle_clean` | Table 1 baseline covariates (`Age`, `Edu`, `STAI-T`, `STAI-S`) | Balanced groups (`p = .11` to `.59`) | Correlation-adjusted Carlisle `p = 0.577731` | `REPRODUCED_CLEAN` |
| `chk_grim_smars_hma_clean` | Table 1 HMA `sMARS` mean (`n = 17`) | `85.29` | Integer sum `1450 / 17 = 85.2941` | `REPRODUCED_CLEAN` |

Additionally, Table 1 exhibits a dispersion-labeling inconsistency: its caption labels all parenthetical dispersion values as standard errors of the mean (`SEM`), which matches the reported `t`-statistics for `Age` (`t_SE = 0.557` vs. `0.53`), `Education` (`1.221` vs. `1.19`), `sMARS` (`19.569` vs. `19.49`), and `STAI-T` (`0.666` vs. `0.66`), whereas `STAI-S` values (`8.21` and `8.97`) yield `t = 0.406` if treated as SEMs and `t = 1.675` (matching reported `t(32) = 1.67, p = .11`) when treated as standard deviations (`SD`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the paper's NHST reporting, several exact `p`-values appear to have been truncated rather than rounded to two decimal places: `F(1,32) = 4.16` (`p = 0.049717` printed as `.04`), `F(1,32) = 5.31` (`p = 0.027845` printed as `.02`), `F(1,32) = 4.20` (`p = 0.048696` printed as `.04`), `F(1,32) = 3.15` (`p = 0.085441` printed as `.08`), `F(1,32) = 3.89` (`p = 0.057269` printed as `.05`), and `F(1,32) = 3.95` (`p = 0.055486` printed as `.05`). For a two-group balanced ANOVA (`df1 = 1, df2 = 32`), the `alpha = 0.05` critical threshold is `F(1,32) = 4.149097`. Consequently, both N450 conflict-adaptation interactions (`F = 3.89` and `F = 3.95`) lie strictly above `0.05` (`0.0573` and `0.0555`) and would require `F >= 4.15` to reach `p < 0.05`. Because `verify_nhst` treats two-decimal `reported_p = 0.05` with `|delta| <= 0.01` as kernel-clean (`reported_p < 0.05` is false), those two checks record `REPRODUCED_CLEAN` in `proof.json`, yet the prose relies on them as "significant" gatekeepers for the central-site N450 conflict-adaptation claim (`p = .004` in LMA vs. `p = .80` in HMA).

For `F(1,32) = 2.79`, exact `p = 0.104609` spans `[0.10430, 0.10492]` across rounding bounds `[2.785, 2.795)`. Reproducing `p = .09` (`0.090` to `0.099`) requires `F(1,32)` in `[2.885, 3.055]` (for example, a digit transposition to `F = 2.97`, giving `p = 0.09447`). For Table 6's unstarred `r = .35` (`n = 34`, `df = 32`), the two-tailed critical value is `|r| = 0.338788`; even at the lowest pre-rounding value (`0.345`), exact `p = 0.04565 < 0.05`. Reaching `p >= 0.05` would require either `|r| <= 0.3387` or an undisclosed reduced sample `n <= 31`. For `p_curve`, four of the six significant focal tests fall between `p = 0.0437` and `p = 0.0500`, and none falls below `0.01`, leaving `p_inadequate_33 = 3.44e-06` and `p_left_skew = 7.033e-05`.

## Falsification Checks & Alternative Explanations

1. **Greenhouse-Geisser sphericity adjustment**: All flagged `F`-tests (`2.79`, `3.89`, `3.95`, `4.15`, `4.16`, `4.20`, `5.31`, `5.61`) have numerator `df1 = 1` (two-level factors or 2x2 interactions), where sphericity holds identically (`epsilon = 1.0`). Moreover, every reported partial `eta^2` matches `F / (F + 32)` truncated to two decimals (e.g., `2.79 / 34.79 = 0.0802 -> .08`; `3.89 / 35.89 = 0.1084 -> .10`; `3.95 / 35.95 = 0.1099 -> .11`), confirming `df1 = 1, df2 = 32` in the fitted models.
2. **Tailedness and multiple-comparison corrections**: Neither Methods nor Results declares one-tailed tests or Bonferroni adjustments for Tables 4-6 (`Table 4` marks `r = .34*` and `Table 6` marks `r = -.36*` as `p < .05`, whereas `r = .35` in `Table 6` is unstarred; note that adjacent `r = -.34` in `Table 6` could exceed `0.05` if unrounded `r = -0.336`, so `-0.34` was not flagged).
3. **Focal test selection sensitivity (`p_curve`)**: Excluding the `sMARS` extreme-group manipulation check (`t(32) = 19.49`) avoids selection-induced `p -> 0` distortion. Adversarially adding `F(1,32)` equivalents for the two post-hoc simple effects reported without test statistics (`p = .004` -> `F = 9.627`; `p = .01` -> `F = 7.503`) still yields `p_left_skew = 0.000621` and `p_inadequate_33 = 2.855e-05`. Restricting `p_curve` to the three between-group math-anxiety focal tests (`t = 2.10`, `F = 4.15`, `F = 4.20`) yields `p_left_skew = 0.000160` and `p_inadequate_33 = 2.595e-05`.
4. **Exclusions and baseline GRIMMER sensitivity**: Full-text search of `PMC4053379_fullText.xml` confirms no participant exclusion or missingness is disclosed to explain `t(31) = .54` on simple math ability. On Table 1 `Age` and `Education`, converting `SEM` back to `SD` across the full `+-0.005 * sqrt(17)` rounding interval admits valid integer distributions (e.g., `SD = 2.04` for LMA Age, `1.80` for LMA Education), ruling out any GRIMMER or SPRITE defect there.

## Limitations & Scope of Verdict

This audit is limited to deterministic re-verification of summary statistics, tables, degrees of freedom, and reported test values in the canonical PLOS ONE JATS XML (`PMC4053379`). Neither trial-level behavioral logs nor raw EEG/ERP waveforms were deposited (`data_deposit_urls` is empty), so trial exclusions, artifact rejection rates, and unprinted exact decimals for the two post-hoc simple effects (`p = .004`, `p = .01`) or `Table 1` `Ability` (`t(31) = .54`) could not be re-executed from subject-level microdata. In accordance with neutral evidentiary reporting standards, all findings reflect observable mathematical, statistical, and reporting discrepancies in the published text and tables without attributing cause or intent.
