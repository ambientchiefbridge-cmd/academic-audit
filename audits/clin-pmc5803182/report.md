# Audit Report: Respiratory and cardiovascular responses to walking down a traffic-polluted road compared with walking in a traffic-free area in participants aged 60 years and older with chronic lung or heart disease and age-matched healthy controls: a randomised, crossover study

- Work ID: `clin-pmc5803182`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32643-0`
- PMCID: `PMC5803182`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is a randomised crossover walking study published in The Lancet in 2018 (DOI `10.1016/s0140-6736(17)32643-0`), classed under the clinical-trials track. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc5803182`), recorded with its SHA-256 hash in `source_snapshot.json`.

The study recruited three non-randomised clinical cohorts aged 60 years and older: 40 healthy volunteers, 40 participants with stage 2 COPD, and 39 participants with ischaemic heart disease (IHD). Each participant was randomly assigned to walk first along Oxford Street or in Hyde Park, crossing over to the other site after 3 to 8 weeks. Because the three baseline columns in Table 1 represent distinct clinical cohorts rather than randomised treatment arms, a baseline Carlisle-Stouffer randomization test across columns is inapplicable and was not run.

## Audited Claims & Verbatim Quotes

Six deterministic checks were run on Table 1 baseline counts and percentages and on the primary symptom odds ratios in Results (`sec[@id='cesec80']`). In Table 1, the ischaemic heart disease column (`IHD (n=39)`) prints: "Aspirin 2 (5%) 3 (8%) 32 (87%)" and "Statin 5 (13%) 8 (20%) 31 (80%)". The sex rows read: "Healthy (n=40) COPD (n=40) IHD (n=39) Sex Male 19 (48%) 19 (48%) 35 (90%) Female 21 (53%) 21 (53%) 4 (10%)".

In Results prose, symptom comparisons between Oxford Street and Hyde Park report COPD sputum OR `3.15 (95% CI 1.39-7.13; p<0.05)`, COPD wheeze OR `4.00 (95% CI 1.52-10.50; p<0.05)`, and IHD cough OR `4.13 (95% CI 1.05-16.33; p<0.05)`.

## Deterministic Forensic Verification

1. `chk-t1-ihd-aspirin` (contingency). In the IHD cohort (`n=39`), aspirin use is printed as `32 (87%)`, whereas `32/39 = 82.05%` (`82%`). No integer denominator reproduces `87%` for numerator `32`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-ihd-statin` (contingency). In the IHD cohort (`n=39`), statin use is printed as `31 (80%)`, whereas `31/39 = 79.49%` (`79%`). No integer denominator reproduces `80%` for numerator `31`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t1-sex-by-cohort` (contingency). Sex counts sum to `40`, `40`, and `39`, and all six percentages (`48`, `53`, `48`, `53`, `90`, `10`) reproduce at 0 decimals under half-up rounding (`21/40 = 52.5%`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-or-copd-sputum` (table ratio midpoint). For COPD sputum (`OR 3.15, 95% CI 1.39-7.13; p<0.05`), the geometric midpoint is `3.148` (asymmetry z = 0.0014). Verdict: `REPRODUCED_CLEAN`.
5. `chk-or-copd-wheeze` (table ratio midpoint). For COPD wheeze (`OR 4.00, 95% CI 1.52-10.50; p<0.05`), the geometric midpoint is `3.995` (asymmetry z = 0.0026). Verdict: `REPRODUCED_CLEAN`.
6. `chk-or-ihd-cough` (table ratio midpoint). For IHD cough (`OR 4.13, 95% CI 1.05-16.33; p<0.05`), the geometric midpoint is `4.141` (asymmetry z = 0.0038). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Testing all integer denominators from `32` to `5000` shows that `32/37 = 86.49%` (`86%`) and `32/36 = 88.89%` (`89%`), so no integer denominator yields `87%` for count `32`. For `n=39`, `34/39 = 87.18%` (`87%`), indicating either a numerator/percentage mismatch (`32` vs `34`) or a typographical error (`87%` vs `82%`). Similarly, for numerator `31`, `31/39 = 79.49%` (`79%`) and `31/38 = 81.58%` (`82%`), so no integer denominator produces `80%`; `31/39` rounds to `79%` at 0 decimals (`79.5%` if intermediate 1-decimal rounding were applied).

## Falsification Checks & Alternative Explanations

The Table 1 footnote states only `"Data are n (%), mean (SD) or n."` without noting missing medication denominators in the IHD cohort. Even if two participants had missing aspirin data (`denominator = 37`), `32/37` is `86.49%` (`86%`), still inconsistent with `87%`. In addition, the Table 1 footnote labels continuous dispersion values as `mean (SD)`, although values such as age (`61.8 [1.2]`), FEV1 percent predicted (`96.1 [2.1]`), pulse wave velocity (`8.39 [0.27]`), and augmentation index (`26.24 [1.03]`) reflect standard errors while FEV1 in litres (`2.78 [0.59]`) and FVC in litres (`3.88 [0.95]`) reflect standard deviations.

## Limitations & Scope of Verdict

This audit evaluates the JATS XML full text (`pmc_pmc5803182`); figure plots (Figures 2-8) and supplementary appendix tables were not read. The verdict `FINDING_CONFIRMED` is strictly limited to the two impossible IHD medication percentages in Table 1 (`32 [87%]` and `31 [80%]` out of `39`). The crossover design comparisons and reported symptom odds ratios stand cleanly.
