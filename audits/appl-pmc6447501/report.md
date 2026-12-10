# Forensic Audit Report: appl-pmc6447501

## Target Work & Canonical Source Anchors

This audit examines VanderWeele (2019), "Principles of confounder selection," in European Journal of Epidemiology (DOI 10.1007/s10654-019-00494-6, PMCID PMC6447501, OpenAlex W2921495327, 106-day turnaround). Verification used cached PMC JATS XML (`pmc_pmc6447501`, SHA-256 `80f4803afad6bc1385f9471ea901850a18e350f48bf76e81e8997eddcfe231c7`) and OpenAlex metadata. Audit registry records link Tyler J. VanderWeele to `appl-pmc8546498`, Harvard University to `appl-pmc8546498` and `clin-pmc5884496`, and European Journal of Epidemiology to `appl-pmc8159796`. Those metadata links do not affect this paper's clean verdict.

![Mechanism diagram](diagrams/mechanism.svg)

## Audited Claims & Verbatim Quotes

Because this methodological synthesis contains zero tables and no empirical parameter estimates, verification checked all 28 DOI-bearing references, including five bundled clean controls:

1. Reference 8 (`/pmc-articleset/article/back/ref-list/ref[8]`): "8. Cole SR Platt RW Schisterman EF Chu H Westreich D Richardson D Poole C Illustrating bias due to conditioning on a collider Int J Epidemiol 2010 39 417 420 19926667 10.1093/ije/dyp334 PMC2846442"
2. Reference 9 (`/pmc-articleset/article/back/ref-list/ref[9]`): "9. VanderWeele TJ Shpitser I A new criterion for confounder selection Biometrics 2011 67 1406 1413 21627630 10.1111/j.1541-0420.2011.01619.x PMC3166439"
3. Reference 12 (`/pmc-articleset/article/back/ref-list/ref[12]`): "12. Myers JA Rassen JA Gagne JJ Huybrechts KF Schneeweiss S Rothman KJ Joffee MM Glynn RJ Effects of adjusting for instrumental variables on bias and precision of effect estimates Am J Epidemiol 2011 174 1213 1222 22025356 10.1093/aje/kwr364 PMC3254160"
4. Reference 16 (`/pmc-articleset/article/back/ref-list/ref[16]`): "16. Ding P VanderWeele TJ Robins JM Instrumental variables as bias amplifiers with general outcome and confounding Biometrika 2017 104 291 302 29033459 10.1093/biomet/asx009 PMC5636691"
5. Reference 17 (`/pmc-articleset/article/back/ref-list/ref[17]`): "17. Ogburn EL VanderWeele TJ Bias attenuation results for nondifferentially mismeasured ordinal and coarsened confounders Biometrika 2013 100 241 248 24014285 10.1093/biomet/ass054 PMC3761876"

## Deterministic Forensic Verification

Automated screening returned zero anomalies for contingency tables, regression intervals, null-hypothesis statistics, and summary decimals. Twenty-seven of 28 DOI references matched OpenAlex automatically, including all five bundled controls (`ref[8]`, `ref[9]`, `ref[12]`, `ref[16]`, `ref[17]`), each with title Jaccard `1.0`. One mismatch lead (`ref[7]`, `10.1002/sim.3532`) was ruled out manually as a false positive.

## Counterfactual Mechanism & Sensitivity Analysis

The flag on Reference 7 ("7. Sjølander A Letter to the editor Stat Med 2009 28 1416 1420 19340845 10.1002/sim.3532") came from two string-matching artifacts. First, XML spells `Sjølander` with `ø`, which ASCII stripping collapsed to `sjlander` instead of `sjolander`, missing OpenAlex's `Arvid Sjölander`. Second, the bibliography uses the generic label "Letter to the editor," whereas OpenAlex indexes Wiley's heading "Propensity scores and M-structures." Cached OpenAlex JSON (`W2075529245`) confirms identical authorship (`Arvid Sjölander`), year (`2009`), and topic.

## Falsification Checks & Alternative Explanations

Full-text inspection confirmed only conceptual causal diagrams and methodological prose, with no tables. Both funding metadata and Acknowledgements disclose NCI grant `R01CA222147`. No defect survives scrutiny.

## Limitations & Scope of Verdict

This clean verdict covers the JATS XML text and all 28 DOI-bearing references. Non-DOI citations (such as books) and theoretical proofs of the disjunctive cause criterion were not audited beyond bibliographic provenance.

Licensed under CC0-1.0 (report prose) and Apache-2.0 (verification scripts); generated in workflow antigravity-batch50.
