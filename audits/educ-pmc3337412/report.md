# Audit Report: Semantic and plausibility effects on preview benefit during eye fixations in Chinese reading

- Work ID: `educ-pmc3337412`
- Track: `education-policy`
- DOI: `10.1007/s11145-010-9281-8`
- PMCID: `PMC3337412`
- Journal: Reading and writing

## Target Work & Canonical Source Anchors

This audit examines Yang, Wang, Tong, and Rayner (2012), "Semantic and plausibility effects on preview benefit during eye fixations in Chinese reading," published in *Reading and Writing* (epub 18 November 2010; print 2012, Vol. 25, Issue 5, pp. 1031–1052). All extracted claims, summary tables, and parameter estimates are anchored directly to the canonical PMC JATS XML record:

- `pmc_pmc3337412` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=3337412&retmode=xml` (SHA-256: `0243d61744cf4e87ddfc9ed91e86c7233fb4d76dc8c3976c4622261a41fab0e9`)

The paper reports two gaze-contingent boundary eye-tracking experiments with native Chinese undergraduate readers at South China Normal University. Experiment 1 tested 24 participants on 54 experimental sentences with single-character target words across three preview conditions (`identical`, `related`, and `unrelated`, with both non-identical previews implausible in context) and reported 10.4% data loss. Experiment 2 tested 48 distinct participants on 60 experimental sentences across four preview conditions (`identical`, `related & plausible`, `unrelated & plausible`, and `unrelated & implausible`) and reported 13% data loss. Stimulus matching and manipulation checks used separate rating samples for semantic relatedness (Exp 1: `N = 16`; Exp 2: `N = 18`), plausibility (Exp 1: `N = 18`; Exp 2: `N = 40`), and cloze predictability (`N = 10`). Eye-movement data were analyzed using crossed random-effects linear mixed models in `lme4` with `p`-values estimated via Markov Chain Monte Carlo (MCMC) posterior sampling (`Baayen, 2008; Baayen, Davidson, & Bates, 2008`).

## Audited Claims & Verbatim Quotes

Every audited statistic is anchored to a verbatim JATS XML passage extracted via `tools/desk.py quote`:

1. **Experiment 1 target-word gaze duration (`chk-1`, `.//sec[@id='Sec1']`)**:
   > `= 21, SE = 5.5, p < .001, with no significant difference between the later two conditions, b = 5, SE = 5.0, p > .6. Character n + 1. The influence of different preview characters was evident in single fixation`
   In Table 1 (`.//table-wrap[@id='Tab1']`), participant-averaged target-word (`n`) gaze durations are `248 (45)` ms (Identical), `279 (57)` ms (Related), and `278 (52)` ms (Unrelated).
2. **Experiment 1 target-word single fixation duration (`chk-2`, `chk-3`, `.//sec[@id='Sec1']`)**:
   > `preview condition was 26 ms shorter than the average of the related and unrelated conditions, b = 19, SE = 5.0, p < .001. However, there was no significant difference between the later two conditions, b = 5, SE = 8.9, p > .5.`
3. **Experiment 1 stimulus stroke count and norming tests (`chk-4`, `chk-5`, `chk-6`, `.//sec[@id='Sec1']`)**:
   - Stroke count: `strokes averaged 9.2 (SD = 3.1), 8.5 (SD = 3.7), and 8.9 (SD = 3.1) for these conditions, F (2,106) = 1.9, p > .10.`
   - Semantic relatedness: `between the unrelated preview words and the target words ( M = 1.87, SD = .62), t 1(15) = 11.5, p < .001, t 2(53) = 29.8, p < .001.`
   - Plausibility rating: `The results showed that there was a significant effect of plausibility, F 1(2, 34) = 53.90, p < .001, F 2(2,106) = 168.3, p < .001.`
4. **Experiment 2 stimulus stroke count, norming, and target-region LMM contrasts (`chk-7` to `chk-10`, `.//sec[@id='Sec7']`)**:
   - Stroke count: `conditions was 8.9 (SD = 3.0), 9.2 (SD = 3.3), 8.7 (SD = 3.3) and 8.6 (SD = 2.8), F (3, 177) = 1.3, p > .2`
   - Plausibility norming: `The main effect of plausibility was significant, F 1(3,117) = 134.0, p < .001; F 2(3,177) = 124.3, p < .001.`
   - Target-region semantic preview effect on single fixation duration: `was shorter in the related & plausible condition than the unrelated & plausible , b = 12, SE = 6.0, p < .05.`
   - Target-region plausibility effect on gaze duration: `also significant: single fixation duration, b = 9, SE = 3.6, p < .01, gaze duration, b = 14, SE = 5.6, p < .05.`
5. **Inference method (`chk-1` to `chk-11`, `.//sec[@id='Sec1']`)**:
   > `s), and p values estimated using posterior distributions for model parameters obtained by Markov Chain Monte Carlo sampling (Baayen, 2008 , Baayen, Davidson, & Bates, 2008 ).`

## Deterministic Forensic Verification

We ran the deterministic `nhst` and `llm_and_reference_forensics` kernel verifiers on the 11 anchored claims above and cross-checked all 25 `(b, SE, p)` tuples plus all 10 ANOVA/`t`-tests reported in the paper:

- **Confirmed minor NHST drift (`chk-1`, `MINOR_NHST_DRIFT`)**: For Experiment 1 target-word gaze duration (`related` vs. `unrelated` preview), the text reports `b = 5, SE = 5.0, p > .6`. Dividing `b` by `SE` gives `z = 1.00`, which yields a two-tailed `p = 0.31731` under the normal approximation (and `p = 0.3277` under a conservative `t(23)` subject-level distribution). This deviates from the reported `p > .6` bound by `0.28269`. Neither value falls below `alpha = 0.05`, so `decision_flip` is `false` and the null conclusion is unaffected.
- **Verified clean NHST and ANOVA checks (`chk-2` through `chk-10`, `REPRODUCED_CLEAN`)**: Every other tested LMM contrast (`chk-2`: `z = 0.5618, p = 0.5742 > .5`; `chk-3`: `z = 3.80, p = 0.000145 < .001`; `chk-9`: `z = 2.00, p = 0.04550 < .05`; `chk-10`: `z = 2.50, p = 0.01242 < .05`) and every material/norming `F` or `t` statistic (`chk-4`: `F(2, 106) = 1.9, p = 0.1546 > .10`; `chk-5`: `t(15) = 11.5, p = 7.72e-9 < .001`; `chk-6`: `F(2, 34) = 53.90, p = 2.86e-11 < .001`; `chk-7`: `F(3, 177) = 1.3, p = 0.2760 > .2`; `chk-8`: `F(3, 117) = 134.0, p < 1e-30 < .001`) reproduces cleanly with exact degrees of freedom matching the stated participant and item counts. Across all 25 `(b, SE, p)` tuples in Experiments 1 and 2, 24 of 25 fall inside their exact rounding-bounded `p` intervals; `chk-1` is the sole exception.
- **Text-integrity check (`chk-11`, `REPRODUCED_CLEAN`)**: Full-text screening of `PMC3337412` found zero conversational LLM residue artifacts.
- **Table internal consistency checks**: Across Tables 1–4, gaze duration is consistently greater than or equal to single fixation duration in every cell (`+1` to `+73` ms). In Experiment 2 Region T, the supplementary refixation decomposition (`p_refix = .25, .26, .27, .33`; first-of-multiple `254, 257, 263, 268` ms; remainder `252, 276, 259, 259` ms) reconstructs the Table 4 gaze durations (`322, 344, 347, 366` ms) within `0.5` to `4.9` ms (`325.25, 339.12, 347.53, 370.22` ms), and the average single-fixation rate `1 - (0.25 + 0.26 + 0.27 + 0.33)/4 = 72.25%` matches the stated `72%` figure in the Discussion.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We evaluated the sensitivity of `chk-1` (`b = 5, SE = 5.0, p > .6`) to rounding and distributional assumptions:

1. **Rounding interval**: Assuming `b = 5` is rounded to the nearest integer (`4.5 <= b_true < 5.5`) and `SE = 5.0` is rounded to one decimal place (`4.95 <= SE_true < 5.05`), the minimum feasible test statistic is `|z| = 4.5 / 5.05 = 0.89109`, giving `p_max = 0.37288` under a normal distribution (and `0.3821` under `t(23)`). Thus `p > .6` cannot be produced by rounding of `b = 5` and `SE = 5.0`.
2. **Counterfactual reproduction**: To yield `p > .60` (`|z| < 0.52440`) with `b = 5`, the standard error would need to be `SE >= 9.53`. Across all eight other `SFD`/`GD` pairs in Experiments 1 and 2, the gaze-duration `SE` is strictly larger than the single-fixation `SE` (for example, Exp 1 Identical contrast: SFD `SE = 5.0` vs. GD `SE = 5.5`; Exp 2 Region T Identical contrast: SFD `SE = 3.6` vs. GD `SE = 5.4`). Because the Experiment 1 `related` vs. `unrelated` single-fixation contrast had `SE = 8.9`, a proportional gaze-duration `SE` near `9.8–10.0` would yield `z = 5 / 10.0 = 0.50` and `p = 0.617 > .6`. Notably, the exact string `SE = 5.0` also appears two sentences earlier in the same paragraph (`b = 19, SE = 5.0, p < .001`), consistent with a transcription or copy error of `SE = 5.0` (or `b = 5` alongside Table 1's `1` ms raw difference `279` vs. `278` ms).

## Falsification Checks & Alternative Explanations

Before classifying `chk-1` as `MINOR_NHST_DRIFT`, we tested each benign alternative explanation required by `catalog/taxonomy.json`:

1. **Multiplicity adjustment (`model_adjustment_checked`)**: Dividing `p = 0.3173` by a Bonferroni factor of 2 would yield `0.6346 > .6`, so we checked whether multiplicity adjustments were applied elsewhere in the paper. Neither Methods nor Results mentions Bonferroni, Holm, or any other correction. Specifically, two headline significant LMM contrasts in the same paper report `b = 9, SE = 4.5, p < .05` (Exp 1 character `n + 1` SFD) and `b = 12, SE = 6.0, p < .05` (Exp 2 target-region SFD semantic benefit, `chk-9`). Both have exact `z = 2.00` and unadjusted `p = 0.04550`; under even a 2-contrast Bonferroni correction, both would become `p = 0.091 > .05`. Unadjusted MCMC `p`-values are therefore established across the paper.
2. **One-tailed vs. two-tailed testing (`tailedness_verified`)**: A one-tailed test of `z = 1.00` yields `p = 0.15866`, moving farther from `p > .6` rather than closer.
3. **Small-sample `t` degrees of freedom**: Even under the minimum unit-level `df = 23` (`N = 24` readers), `t(23) = 1.00` yields `p = 0.3277` (rounding maximum `0.3821`), well below `0.60`.
4. **MCMC posterior skewness**: `lme4` MCMC sampling on Gaussian reading-time models with ~`1,160` valid trials produces symmetric, approximately normal fixed-effect posteriors whose `pMCMC` tracks the Wald `t`/`z` ratio closely unless the printed `b` or `SE` itself differs from the underlying model summary.

## Limitations & Scope of Verdict

This audit is limited to deterministic checks of summary statistics, degrees of freedom, table decompositions, and text integrity recoverable from the canonical PMC JATS XML full text (`PMC3337412`). Trial-level eye-tracking logs, raw fixation files, stimulus item lists, and analysis R scripts were not deposited with the article or available in `source_snapshot.json`, so direct re-execution of the `lme4` models and item-level `GRIM` checks on individual trial counts were not possible. The reference-list DOI check in automated pre-screening encountered an HTTP 429 rate-limit response and was not completed against external Crossref records in this bundle. Within the verified scope, 10 of 11 deterministic checks reproduce cleanly, and the single confirmed `MINOR_NHST_DRIFT` discrepancy in Experiment 1 target-word gaze duration (`b = 5, SE = 5.0, p > .6` vs. recomputed `p = 0.3173`) does not alter any significance decision or substantive conclusion of the study.
