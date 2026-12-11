# Audit Report: The Impact of Anxiety-Inducing Distraction on Cognitive Performance: A Combined Brain Imaging and Personality Investigation

- Work ID: `psyc-pmc2994755`
- Track: `psych-behavior`
- DOI: `10.1371/journal.pone.0014150`
- PMCID: `PMC2994755`
- Journal: PLoS ONE

## Target Work & Canonical Source Anchors

- `pmc_pmc2994755` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=2994755&retmode=xml` (SHA-256: `4bb763a033671407d64f0cfd68f8b11cd3fbacfc3ceeb75f4cb58778aee7e9b8`)

This 2010 *PLoS ONE* fMRI and personality investigation by Denkova et al. examined how transient anxiety-inducing facial distracters affect working memory (WM) performance and ventral-dorsal brain activity in healthy female young adults. Eighteen right-handed women (aged 18 to 33 years; M = 22.5, SD = 4.25) were enrolled, and two were excluded for incomplete runs, leaving an analyzed sample of N = 16 (M = 22.7, SD = 4.47). Participants completed 90 delayed-response face WM trials across 6 runs (30 angry morphed, 30 neutral morphed, and 30 scrambled face distracters), each with 15 Old and 15 New probes followed by a 3-point level-of-confidence (LOC) rating. Personality and affective-state assessments included LSAS, STAI-Trait, STAI-State (pre/post), and PANAS-Trait/State (pre/post). JATS editorial metadata record submission on 2010-01-22, acceptance on 2010-07-21 (180-day turnaround), and publication on 2010-11-30, handled by Antoni Rodriguez-Fornells.

## Audited Claims & Verbatim Quotes

All audited claims and table figures were anchored directly to the canonical JATS XML (`pmc_pmc2994755`):

- **Analyzed sample (`N = 16`)**: `"missing runs); hence, analyses reported are based on behavioural and brain imaging data from sixteen participants (average age = 22.7; SD = 4.47)."` (`.//sec[@id='s2b']`)
- **Behavioral ANOVA interactions (`F(4, 60)`)**: `"LOC2, LOC3) x distracter type (emotional, neutral, scrambled) interaction (F [4] , [60] = 6.24; p<0.0003)."` (Hits) and `"LOC2, LOC3) x distracter type (emotional, neutral, scrambled) interaction (F [4] , [60] = 8.57; p<0.00002)"` (Corrected Recognition, `.//sec[@id='s3']`).
- **Paired manipulation-check t-tests (`df = 15`)**: `"pair-wise comparison of the emotional rating scores for the angry and neutral faces (T (15) = 24.42; p<0.0001)."` ; `"pre- vs. post-task differences in the STAI-S scores (T (15) = -2.98; p<0.01)."` ; `"pre- vs. post-task differences in the positive state scores of the PANAS-S scale (T (15) = 3.13; p<0.01)."` (`.//sec[@id='s3']`).
- **Behavioral and ROI correlations (`df = 14`)**: `"although these correlations were also significant for the neutral and scrambled distracters (r = 0.64, p = 0.004 for emotional; r = 0.44, p = 0.04 for neutral; and r = 0.45, p = 0.04 for scrambled distracters)."` ; `"(BAs 10/47) frontal cortex, whose activity was positively correlated with WM performance (r = 0.57; p = 0.011 and r = 0.63; p = 0.004, respectively)"` (`.//sec[@id='s3']`).
- **Table 1 descriptive scores (`N = 16`)**: `"LSAS 45.81 (20.06) STAI-Trait 40.75 (8.10) PANAS Trait (positive) 31.43 (7.31) PANAS Trait (negative) 14.25 (3.84) STAI-State pre 33.19 (7.53) STAI-State post 36.5 (6.09) ** PANAS State pre (positive) 28.69 (6.61)"` (`.//table-wrap[@id='pone-0014150-t001']`).
- **Table 4 correlation comparisons**: `"R Middle Occipital Gyrus BA 18 28 -93 5 -0.48 * 0.22 -0.08 z = -1.90 *"` (`.//table-wrap[@id='pone-0014150-t004']`).

## Deterministic Forensic Verification

Thirteen deterministic checks in `proof.json` verified clean reproduction across five independent forensic families:

1. **Primary ANOVA and Paired t-tests (`nhst`)**: All five primary behavioral statistics reproduce exact p-values and degrees of freedom: `F(4, 60) = 6.24` (`p = 0.00028836 < 0.0003`), `F(4, 60) = 8.57` (`p = 0.00001541 < 0.00002`), `T(15) = 24.42` (`p = 1.72e-13 < 0.0001`), `T(15) = -2.98` (`p = 0.00934555 < 0.01`), and `T(15) = 3.13` (`p = 0.00688213 < 0.01`). Degrees of freedom match `N = 16` (`df = N - 1 = 15` for paired t-tests and `df1 = (3 - 1)(3 - 1) = 4`, `df2 = 15 x 4 = 60` for the 3 x 3 repeated-measures interactions).
2. **Correlation and Comparison Tests (`nhst`, supplementary Fisher z / Williams t)**: Under one-tailed testing at `df = 14`, `r = 0.64` gives `p = 0.00378971` (rounds to `0.004`), `r = 0.57` gives `p = 0.01057676` (rounds to `0.011`), and `r = 0.63` gives `p = 0.00445201` (rounds to `0.004`). Recomputing Table 4's non-overlapping `r`-to-`z` comparisons via `(atanh(r_Emo) - atanh(r_Neu)) / sqrt(2 / (16 - 3))` matches all six reported `z` statistics within `0.004` (`-2.061` vs `-2.06`, `-1.904` vs `-1.90`, `1.129` vs `1.13`, `1.984` vs `1.98`, `1.746` vs `1.75`, and `1.992` vs `1.99`). All nine Table 3 Williams `t` values (`df = 13`) correspond to valid positive inter-condition correlations (`0.195` to `0.938`).
3. **Table 1 GRIM and GRIMMER (`grimmer`)**: Nine of ten Table 1 means sit on exact multiples of `1/16` (`LSAS` `733/16`, `STAI-Trait` `652/16`, `PANAS-T-` `228/16`, `STAI-S pre` `531/16`, `STAI-S post` `584/16`, `PANAS-S+ pre` `459/16`, `PANAS-S+ post` `409/16`, `PANAS-S- pre` `192/16`, `PANAS-S- post` `189/16`), and the kernel-checked `(mean, SD)` pairs (`LSAS` `45.81, 20.06`; `STAI-Trait` `40.75, 8.10`; `STAI-S pre` `33.19, 7.53`) admit valid integer witnesses.
4. **Evidential Fragility (`evidential_fragility`, `p_curve`)**: Across the five verbatim `F(4, 60)` and `T(15)` tests, Simonsohn's p-curve shows strong right-skew (`p_right_skew = 0.0`, `p_left_skew = 0.99996209`, `p_inadequate_33 = 0.99762797`) with zero tests in `[0.025, 0.05)`.
5. **Textual and Editorial Integrity (`llm_and_reference_forensics`, `editorial_and_cartel_forensics`)**: Full-text screening detected zero LLM prompt/refusal residue hits, zero review-timeline anomalies (`180` days), and zero references citing the handling editor among 74 bibliography entries.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Two boundary sensitivities were quantified rather than treated as confirmed defects. First, across all 45 correlation cells and 15 correlation-comparison tests in Tables 3 to 4, Figure 3, and Results, every exact p-value (`0.004`, `0.04`, `0.011`) and significance-star tier (`*`, `**`, `***`, `dagger`) matches **one-tailed** analytical p-values (`df = 14` or `13`). Had the study used two-tailed thresholds without changing the statistics, eight marginal tests would cross `alpha = 0.05`: behavioral corrected-recognition correlations with STAI-T for neutral (`r = 0.44`, `p_1 = 0.044` vs `p_2 = 0.088`) and scrambled distracters (`r = 0.45`, `p_1 = 0.040` vs `p_2 = 0.080`), Table 3B vmPFC (`r = 0.43`, `p_2 = 0.096`) and dmPFC (`r = -0.47`, `p_2 = 0.066`), Table 4 R MOG (`r = -0.48`, `p_2 = 0.060`; `z = -1.90`, `p_2 = 0.057`) and LPC (`z = 1.75`, `p_2 = 0.080`), and Figure 3 dlPFC (`t = -1.92`, `p_2 = 0.077`). Second, Table 1's `PANAS Trait (positive)` mean of `31.43` (`SD = 7.31`) does not equal an integer divided by 16 (`502/16 = 31.375` rounds to `31.38`; `503/16 = 31.4375` rounds to `31.44`), leaving a minimum rounding gap of `0.0075`.

## Falsification Checks & Alternative Explanations

Both boundary cases fail falsification as non-trivial errors. For correlation tailedness, the one-tailed formula reproduces 100% of Table 3 and Table 4 significance tiers and every 3-decimal p-value (`0.00379` -> `0.004`, `0.01058` -> `0.011`, `0.04405` -> `0.04`, `0.04015` -> `0.04`, `0.0385` -> `0.04`), including neutral and scrambled control correlations where significance ran counter to emotional-specificity expectations. Although the same paragraph cites `r = 0.38; p>0.1` and `r = 0.35; p>0.1` (two-tailed `p = 0.147` and `0.184`; one-tailed `p = 0.073` and `0.092`), both remain non-significant at `alpha = 0.05` under either tail convention. For `PANAS Trait (positive) = 31.43`, `503/16 = 31.4375` truncates directly to `31.43`, a single skipped item out of 10 prorated by `10/9` yields `502.8889/16 = 31.4306` (`31.43`), and the variable is an unanalyzed baseline descriptor rather than an inferential endpoint.

## Limitations & Scope of Verdict

This audit verified internal consistency of the published JATS XML text, Tables 1 to 4, figure-caption test statistics, p-curve adequacy, LLM residue absence, and editorial chronology. Because no raw fMRI time-series, voxel-level SPM2 maps, or participant-level behavioral spreadsheets were deposited, raw data re-execution, outlier sensitivity, and pixel-level correlation checks on Figures 2 to 5 could not be performed. Within the verified published record, the primary behavioral ANOVAs, paired t-tests, Table 4 Fisher `z` contrasts, and one-tailed brain-behavior correlations reproduce cleanly, subject to the methodological note that one-tailed testing was not explicitly declared in Methods.
