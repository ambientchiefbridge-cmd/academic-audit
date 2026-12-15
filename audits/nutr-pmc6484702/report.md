# Audit Report: Scaling up prevention and treatment towards the elimination of hepatitis C: a global mathematical model

- Work ID: `nutr-pmc6484702`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)32277-3`
- PMCID: `PMC6484702`
- Journal: The Lancet (2019)

## Target Work & Canonical Source Anchors

The target paper presents a dynamic compartmental transmission model of the global hepatitis C virus (HCV) epidemic calibrated across 190 countries from 1950 to 2100. The model evaluates six scenarios: a no-DAA counterfactual, a status quo baseline, and four cumulatively added interventions (blood safety and infection control, harm reduction for people who inject drugs [PWID], direct-acting antivirals [DAAs] offered at diagnosis, and outreach screening to 90% diagnosis coverage by 2030). The canonical source anchor is the cached JATS full-text XML (`pmc_pmc6484702`, SHA-256 recorded in `source_snapshot.json`). As a mathematical modeling study, it has no clinical trial registration record. Table 1 defines the six scenarios qualitatively without outcome counts, and Figures 1-5 display calibration and scenario trajectories; no numeric values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Five headline Bayesian posterior projection claims and their 95% credible intervals (CrIs) were anchored verbatim from the Summary and Results of `pmc_pmc6484702`:

1. Prevention package (blood safety plus PWID harm reduction) infections averted by 2030: `"could avert 14·1 million (95% credible interval 13·0-15·2) new infections"`.
2. Comprehensive package infections averted by 2030: `"could avert 15·1 million (13·8-16·1) new infections"`.
3. Comprehensive package liver-related deaths averted by 2030: `"and 1·5 million (1·4-1·6) cirrhosis and liver cancer deaths"`.
4. Comprehensive package 2030 incidence reduction vs 2015 baseline: `"corresponding to an 81% (78-82) reduction in incidence"`.
5. Comprehensive package 2030 mortality reduction vs 2015 baseline: `"a 61% (95% CrI 60-62) reduction in mortality by 2030 compared with the baseline 2015 value"`.

## Deterministic Forensic Verification

All five deterministic checks ran under `regression_consistency` (point-estimate containment inside the printed 95% interval without imposing normal-approximation standard errors) and returned `REPRODUCED_CLEAN`:

1. `chk-cri-prevention-infections-averted`: Posterior median `14.1` million lies inside `[13.0, 15.2]` million.
2. `chk-cri-comprehensive-infections-averted`: Posterior median `15.1` million lies inside `[13.8, 16.1]` million.
3. `chk-cri-comprehensive-deaths-averted`: Posterior median `1.5` million lies inside `[1.4, 1.6]` million.
4. `chk-cri-incidence-reduction-2030`: Posterior median `81%` lies inside `[78%, 82%]`.
5. `chk-cri-mortality-reduction-2030`: Posterior median `61%` lies inside `[60%, 62%]`.

Additionally, an exhaustive automated scan of all 14 printed `estimate (low-high)` intervals across the Abstract and body text confirmed zero inverted intervals and zero point estimates outside their printed bounds.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also checked internal arithmetic consistency across the cumulative scenarios in the Results text. Moving from prevention alone (intervention 2, `14.1` million infections averted) to the comprehensive package adding DAA offer and outreach screening (intervention 4) is reported to avert an average of `950 000` additional infections by 2030, yielding `15.1` million infections averted in total. Summing `14.1` million and `0.95` million gives `15.05` million, which rounds to `15.1` million at one decimal place. In the comprehensive package sensitivity check, reducing global incidence by `69% (95% CrI 66-74)` when China, India, and Pakistan are excluded compares coherently with `81% (78-82)` when all countries are included. Similarly, the baseline 2015 calibration estimates (`69` million [67-71] active infections, `512 000` [497 000-533 000] deaths, and `277` [262-294] incident infections per million) all have medians cleanly bracketed by their credible intervals.

## Falsification Checks & Alternative Explanations

The Methods state that `1000` parameter sets were drawn via incremental mixture importance sampling (IMIS) and that medians and 95% credible intervals represent the 2.5th and 97.5th percentiles of those posterior draws. Because quantile-based Bayesian credible intervals are naturally asymmetric (for example, `81% [78-82]` or `69% [66-74]`), normal-theory Wald symmetry checks would be inappropriate and were not applied. Lancet middle-dot decimal points (`14·1`, `15·1`) and space-separated thousands (`640 000`, `950 000`) were parsed accurately. Precheck flagged zero LLM residue, zero retracted references, and zero RNG anomalies.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers internal arithmetic and credible-interval containment of the published summary estimates in `pmc_pmc6484702`. Because the dynamic compartmental ODE model code, country-level calibration inputs, and 1,000 posterior parameter draws are not included in the JATS XML or public bundle snapshot, the differential-equation projections themselves could not be re-executed from raw inputs.
