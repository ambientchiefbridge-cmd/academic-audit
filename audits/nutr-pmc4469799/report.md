# Forensic Audit Report: nutr-pmc4469799

## Target Work & Canonical Source Anchors

This audit examines Bowden, Davey Smith, and Burgess (2015), "Mendelian randomization with invalid instruments: effect estimation and bias detection through Egger regression," in the International Journal of Epidemiology (DOI 10.1093/ije/dyv080, PMCID PMC4469799, OpenAlex W2113699335, published 2015-06-06). Checks anchor to cached JATS XML source pmc_pmc4469799 (SHA-256 c45321ed50126dead4f2bb80e247dc2fcd407a571de3171f9f5d6055d788d98f).

Cross-audit linkage metadata records ten prior links: same-team and same-author links for Jack Bowden and George Davey Smith to appl-pmc6734942, same-author links for George Davey Smith to appl-pmc8159796 and appl-pmc8546498, same-institution links for the University of Bristol (appl-pmc6734942, appl-pmc8159796, appl-pmc8546498, nutr-pmc2020496) and the University of Cambridge (ml-pmc8053968), and a same-journal link to appl-pmc6734942. These links prioritize screening only and carry zero evidentiary weight here.

## Audited Claims & Verbatim Quotes

Three applied height-to-FVC confidence intervals (3,631 ALSPAC participants, 180 variants) and two DOIs were anchored verbatim:

1. Section 2.4 (`sec[2]/sec[4]/p[1]`): "IVW causal effect estimate using all the variants as IVs of 0.59 [95% confidence interval (CI): 0.50, 0.67]."
2. Section 2.4 (`sec[2]/sec[4]/p[1]`): "milar to the TSLS estimate of 0.60 (95% CI: 0.52, 0.68) reported by Davies et al. Th"
3. Section 2.4 (`sec[2]/sec[4]/p[2]`): "e from MR-Egger regression is 0.60 (95% CI: 0.46, 0.75), a slight increase in magnit"
4. Reference 1 (`ref[1]`): DOI `10.1093/ije/dyg070` (Davey Smith and Ebrahim, 2003).
5. Reference 2 (`ref[2]`): DOI `10.1136/bmj.e7325` (Burgess et al., 2012).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

All five checks passed cleanly. In `c1_ivw_height_fvc_ci`, IVW beta 0.59 differs from interval midpoint 0.585 by 0.005, matching two-decimal rounding. In `c2_tsls_height_fvc_ci`, TSLS beta 0.60 equals the exact midpoint of [0.52, 0.68]. In `c3_mregger_height_fvc_ci`, MR-Egger beta 0.60 differs from midpoint 0.605 by 0.005, matching two-decimal rounding. Four blood-pressure log-odds conversions in Section 2.5 (0.054 to 1.055, 0.015 to 1.015, 0.083 to 1.087, and -0.024 to 0.976) match `exp(beta)` to three decimals. All 34 DOI-bearing references resolved cleanly in OpenAlex (`c4_ref1_davey_smith_2003`, `c5_ref2_burgess_2012`, title Jaccard 1.0). Fabrication screening across two simulation tables (164 tokens) flagged zero anomalies.

## Counterfactual Mechanism & Sensitivity Analysis

Rounding each endpoint of a two-decimal Wald interval by up to 0.005 allows a midpoint offset up to 0.010 without mathematical contradiction. Both observed 0.005 offsets stay inside that bound; shifting any endpoint outside symmetry would trigger a regression failure.

## Falsification Checks & Alternative Explanations

Full inspection of Sections 2.4, 2.5, 3, and 7 plus Tables 1 and 2 confirmed that the tables report Monte Carlo means across 10,000 simulated datasets, where single-sample GRIM checks do not apply. Section 7 discloses MRC and Wellcome Trust grants, and acknowledgements declare no conflict of interest.

## Limitations & Scope of Verdict

This clean verdict covers only internally verifiable intervals, odds-ratio conversions, table screens, and DOI resolution in PMC4469799. External R/Stata scripts and ALSPAC or CARDIoGRAM datasets were not re-executed.

Audit bundle released under CC0-1.0 (report text) and Apache-2.0 (verification tooling) as part of antigravity-batch50.
