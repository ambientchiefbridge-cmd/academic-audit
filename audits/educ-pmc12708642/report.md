# Audit Report: Target configuration determines how and what we learn during sensorimotor adaptation.

- Work ID: `educ-pmc12708642`
- Track: `education-policy`
- DOI: `10.1038/s41539-025-00379-2`
- PMCID: `PMC12708642`
- Journal: npj Science of Learning

## Target Work & Canonical Source Anchors

- `pmc_pmc12708642` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12708642&retmode=xml` (SHA-256: `cf655d2a8388e151a21815c45cb2c1c054f5e26b5649537d4abcc2e7c40d5794`)

Villavicencio, Tsay, and de la Malla (2025) investigated how the spatial configuration of training targets shapes implicit versus explicit sensorimotor adaptation and the resulting perturbation representation. In Experiment 1 (`N = 42` unique participants, mean age 21 years), participants adapted to a `1.3x` visuomotor gain perturbation under either an Extent configuration (targets at `7` and `11 cm` along one direction) or an Angular configuration (targets at `11 cm` across two angular directions). In Experiment 2 (`N = 47` recruited, `2` participants excluded for exceeding `20%` trial loss in at least one block, yielding `N = 45` analyzed: Extent `N = 23`, Angular `N = 22`; mean age 26 years), participants adapted to an inverted `0.7x` gain perturbation. Both experiments used a shared `11 cm` training target, `10` untrained no-feedback generalization targets (`9` and `11 cm` at `0°`, `45°`, `90°`, and `135°`), and an explicit-strategy disengagement aftereffect block across `432` trials. The JATS XML header records manuscript receipt on `2025-06-10`, acceptance on `2025-10-30` (`142`-day review turnaround), and publication on `2025-12-16`.

## Audited Claims & Verbatim Quotes

Nine deterministic checks were anchored verbatim to `pmc_pmc12708642` using `tools/desk.py quote`:

1. **Experiment 1 sample and Tukey post-hoc specification (Methods)**: `"42 unique participants took part in Experiment 1 (mean age = 21 years) and 47 in Experiment 2 (mean age = 26 years)."` and `"We tested for overall effects using the anova function in R and conducted post-hoc two-tailed t-tests using the emmeans function with Tukey corrections. Effect sizes are reported as η 2 for fixed factors, Cohen’s D z for within-subjects t-tests,"`
2. **Experiment 2 exclusion and subgroup counts (Methods)**: `"having more than 20% of trials removed in at least one block. This yielded a final sample of 45 participants (Extent group: N = 23; Angular group: N = 22), with a total of 1.47% of trials excluded from"`
3. **Experiment 1 shared-target model (Results)**: `"processes? The shared target model revealed a marked interaction between Group and Phase ( F (3,120) = 5.36, p = 0.0017, η 2 = 0.12)."` and `"the Extent group relied more on explicit strategies (Extent vs Angular, between-subjects: t (120) = 2.61, p = 0.0103, D = -0.74)."`
4. **Experiment 1 generalization and solution model (Results)**: `"stayed closer to the dashed line across all novel directions (Fig. 2c ; between-subjects: t (69.4) = 0.95 , p = 0.34, D = -0.27)."` and `"as indicated by a significant interaction between group and solution (solution-based model: F (3,131) = 9.55, p = 0.0000095, η 2 = 0.18)."`
5. **Experiment 2 aftereffects and solution model (Results)**: `"compared to the Extent group (Extent vs Angular between-subjects aftereffects: t (156) = -2.63, p = 0.0094, D = -1.18)."` and `"what they learned (solution-based model interaction between group and solution: F (3,140.7) = 4.95, p = 0.0027, η 2 = 0.10)."` and `"deviating significantly from gain-based ( t (129) = 4.81, p = 0.0001, D z = 1.45) and location-based solutions ( t (129) = -15.54, p < 0.0001, D z = -3.26)."`

## Deterministic Forensic Verification

All nine deterministic checks executed by the verification kernel returned `REPRODUCED_CLEAN`. All five reported omnibus F-tests match exact analytical p-values and partial eta-squared identities (`F * df1 / (F * df1 + df2)`): Experiment 1 shared phase `F(3, 120) = 134.89` (`p < 1e-12`, `eta2 = 0.7713` vs. `0.77`), Experiment 1 Group × Phase `F(3, 120) = 5.36` (`p = 0.001691` vs. `0.0017`, `eta2 = 0.1182` vs. `0.12`), Experiment 1 Group × Solution `F(3, 131) = 9.55` (`p = 0.00000951` vs. `0.0000095`, `eta2 = 0.1795` vs. `0.18`), Experiment 2 shared phase `F(3, 129) = 318.81` (`p < 1e-12`, `eta2 = 0.8812` vs. `0.88`), and Experiment 2 Group × Solution `F(3, 140.7) = 4.95` (`p = 0.002686` vs. `0.0027`, `eta2 = 0.0955` vs. `0.10`). Residual degrees of freedom in the linear mixed-effects models conserve participant and phase structure (`(42 - 2) * (4 - 1) = 120` in Experiment 1; `(45 - 2) * (4 - 1) = 129` in Experiment 2). Between-subjects explicit strategy (`t(120) = 2.61`, `p = 0.010207` vs. `0.0103`), Experiment 2 aftereffects (`t(156) = -2.63`, `p = 0.009394` vs. `0.0094`), and Experiment 1 novel-direction generalization (`t(69.4) = 0.95`, `p = 0.3454` vs. `0.34`) reproduce within declared precision. Across eight focal hypothesis tests, Simonsohn p-curve diagnostics show strong right-skew (`chi2 = 115.904`, `p_right < 1e-12`), zero tests in `[0.025, 0.05)`, `p_left_skew = 0.99999978`, and `p_inadequate_33 = 0.9994605`. The editorial timeline (`142` days) and full-text LLM prompt-residue scan (`0` hits) also passed cleanly.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We verified the deterministic counterfactual predictions of the three hypothesized sensorimotor representations at the untrained `9 cm` generalization target. In Experiment 1 (`1.3x` gain, `11 cm` training target requiring `11 / 1.3 = 8.4615 cm` reach, fixed offset `-2.5385 cm`), predicted `9 cm` reaches are `9 / 1.3 = 6.923 cm` (gain), `9 - 2.5385 = 6.462 cm` (translation), and `8.462 cm` (location), matching the reported `6.9`, `6.5`, and `8.5 cm` (`6.92` and `6.46 cm` in Experiment 2 motivation). In Experiment 2 (`0.7x` gain, `11 cm` training target requiring `11 / 0.7 = 15.7143 cm` reach, fixed offset `+4.7143 cm`), predicted `9 cm` reaches are `9 / 0.7 = 12.857 cm` (gain), `9 + 4.7143 = 13.714 cm` (translation), and `15.714 cm` (location), matching the reported `12.86`, `13.71`, and `15.71 cm` (`12.9`, `13.7`, and `15.7 cm` in text).

Three secondary, non-decision-flipping discrepancies were identified in the published text: (1) in Experiment 2 shared-target main effect, the XML prints `F(3129) = 318.81`, omitting the comma in `F(3, 129)` (confirmed by `eta2 = 0.8812` and adjacent `t(129)` contrasts); (2) in Experiment 2 Angular observed-versus-location comparison, the text reports `t(129) = -15.54, p < 0.0001, Dz = -3.26`, identical to the preceding Extent group `t(129) = -15.54` (`Dz = -4.58`), whereas Angular sample size `n = 22` (`t / Dz = sqrt(22 / 2) = 3.3166`, verified by Angular `4.81 / 1.45 = 3.317` and `3.68 / 1.11 = 3.315`) and the `2.00 cm` spacing between translation (`13.714 cm`) and location (`15.714 cm`) imply a true `t ≈ -10.81` (`p < 0.0001` unchanged); and (3) three between-group contrasts (`t(120) = 2.61, D = -0.74`; `t(69.4) = 0.95, D = -0.27`; `t(129) = -1.54, D = 0.38`) invert the sign of `D` relative to `t` due to reversed contrast orientation between `emmeans` and effect-size calls.

## Falsification Checks & Alternative Explanations

Automated screening flagged four `t`-tests under unadjusted two-tailed defaults (`t(120) = -3.00, p = 0.017`; `t(69.4) = 0.95, p = 0.34`; `t(120) = 1.11, p = 0.95`; `t(129) = 3.68, p = 0.008`). We tested benign explanations specified in Methods before classifying any lead:

- **Tukey HSD multiplicity adjustment**: Methods explicitly states post-hoc two-tailed tests used `emmeans` with Tukey corrections. Recomputing the exact studentized range distribution (`stats.studentized_range.sf(|t| * sqrt(2), k, df)`) reproduces `t(120) = -3.00` under `k = 4` phases (`p_tukey = 0.017081` vs. reported `0.017`), `t(120) = 1.11` under `k = 8` Group × Solution cells (`p_tukey = 0.953502` vs. reported `0.95`), and `t(129) = 3.68` under `k = 8` Group × Phase cells (`p_tukey = 0.007986` vs. reported `0.008`).
- **Two-decimal rounding boundary**: For `t(69.4) = 0.95, p = 0.34`, exact `t = 0.95` yields `p = 0.345409` (`delta = 0.005409`), which falls inside `p_decimals = 2` tolerance (`<= 0.01`) and is exactly reproduced by any unrounded `t` in `[0.950, 0.9549]` (e.g., `t = 0.954` gives `p = 0.3434`, rounding to `0.34`).

All four precheck flags are therefore benign artifacts of unadjusted two-tailed screening or two-decimal rounding.

## Limitations & Scope of Verdict

This audit verified the published JATS XML article (`PMC12708642`) across reported NHST statistics, degrees of freedom, partial eta-squared identities, sensorimotor model arithmetic, p-curve evidential adequacy, peer-review chronology, and LLM text-residue checks. External citation metadata lookup in precheck encountered an OpenAlex HTTP 429 rate limit, and the linked OSF repositories (`https://osf.io/3zuk9` and `https://osf.io/6dv3n`) returned HTTP 404 via the OSF v2 nodes API during inspection; consequently, raw participant-level stylus trajectories and R analysis scripts were not re-executed. Within the audited canonical source, all primary statistical claims reproduce cleanly, and the noted typographical items (`F(3129)`, copied `t = -15.54` for `Dz = -3.26`, and contrast-sign orientation on three `D` values) do not alter any significance decision or substantive conclusion.
