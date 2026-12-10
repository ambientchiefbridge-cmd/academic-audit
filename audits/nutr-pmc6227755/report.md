# Audit Report: nutr-pmc6227755

## Target Work & Canonical Source Anchors

This audit evaluates "Global, regional, and national comparative risk assessment of 84 behavioural, environmental and occupational, and metabolic risks or clusters of risks for 195 countries and territories, 1990-2017: a systematic analysis for the Global Burden of Disease Study 2017" by Jeffrey D Stanaway, Ashkan Afshin, Emmanuela E. Gakidou, Stephen S Lim, and GBD 2017 Risk Factor Collaborators (Institute for Health Metrics and Evaluation and partners), published in The Lancet in 2018 (DOI 10.1016/s0140-6736(18)32225-6; PMCID PMC6227755; OpenAlex W2899773405). Canonical sources are the PubMed Central JATS XML snapshot (SHA-256 prefix b82dee58f670) and 27 cached OpenAlex records.

In the audit registry graph, this work carries a priority score of 48.75 (impact 24.24, detection 6.83, association 17.68) with ten institution-level cross-audit links reflecting the consortium: Harvard University (appl-pmc8546498, clin-pmc5884496), Shanghai Jiao Tong University (clin-pmc9491115), University of North Carolina at Charlotte (ml-pmc13012505, nutr-pmc10278648), University of Oxford (nutr-pmc2020496, nutr-pmc2707010, nutr-pmc2714672, nutr-pmc2844943), and Utrecht University (psyc-pmc7790395). These links record registry provenance only.

## Audited Claims & Verbatim Quotes

Five claims were anchored to exact JATS XPaths. In Table 3 (body/sec[3]/sec[2]/p[1]/table-wrap), 2007 deaths for environmental and occupational risks read: "Environmental and occupational risks: all causes 8150 (7590 to 8810) 8320 (7690 to 9020)". In Table 3, 2007 deaths for unsafe water, sanitation, and handwashing read: "Unsafe water, sanitation, and handwashing: all causes 1990 (1610 to 2570) 1610 (1230 to 2230)". Reference 6 (ref[6]) cites Stevens et al. (2016, DOI 10.1016/S0140-6736(16)30388-9), Reference 8 (ref[8]) cites Rajagopalan and Brook (2012, DOI 10.2337/db12-0190), and Reference 10 (ref[10]) cites Farvid et al. (2014, DOI 10.1161/CIRCULATIONAHA.114.010236).

## Deterministic Forensic Verification

All five formal checks reproduced cleanly. Both anchored Table 3 estimates (8,150 inside 7,590 to 8,810; 1,990 inside 1,610 to 2,570) satisfy interval containment without inversion. Because The Lancet encodes decimal points with middle dots, a middle-dot-aware parser audited all 833 intervals in Table 2 and all 4,376 intervals in Table 3, confirming zero bound inversions and zero out-of-range point estimates across 5,209 reported intervals. Citation forensics verified all 27 DOI references in OpenAlex with zero mismatches and exact title matches (Jaccard 1.0) on References 6, 8, and 10.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

In large multi-level burden tables, column shifts or swapped risk-outcome rows surface as lower bounds exceeding point estimates or mismatched DOIs. Moving either Table 3 point estimate outside its reported 95% bounds or substituting an adjacent DOI would trigger an immediate interval or bibliographic failure. None occurred across 5,209 intervals or 27 DOIs.

## Falsification Checks & Alternative Explanations

Moderate right-skewness in Table 3 uncertainty intervals (such as 1,990 with 95% UI 1,610 to 2,570) was ruled out as an anomaly because Methods specifies 1,000-draw Bayesian posterior simulation rather than symmetric Wald intervals. Funding from the Bill & Melinda Gates Foundation and public agencies, plus extensive individual declarations of interest, appears in full in the back matter.

## Limitations & Scope of Verdict

This audit verified JATS XML uncertainty intervals, disclosures, and 27 DOI citations. Underlying 1,000-draw posterior simulation files, DisMod-MR inputs, and external Lancet web appendices were not audited. The clean verdict applies strictly to the audited published claims.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
