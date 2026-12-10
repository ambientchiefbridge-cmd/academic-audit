# Audit Report: clin-pmc13406359

## Target Work & Canonical Source Anchors

This audit examines Lisano et al. (2026), "Lower Pain Intensity Is Associated with the Use of Recreational Edible Cannabis Products Containing Delta-9-Tetrahydrocannabinol: A Secondary Analysis in Adults Self-Managing Their Chronic Low Back Pain," in Biomedicines (DOI 10.3390/biomedicines14071642, PMCID PMC13406359, NCT03522324). Verification used the cached PMC JATS XML (SHA-256 prefix 7720c29d720f), NCT03522324 JSON (prefix fd3d0d62ae39), and OpenAlex records for all 41 DOI-bearing references.

Cross-audit metadata links L Cinnamon Bidwell, Angela D Bryan, and the University of Colorado Boulder to clin-pmc12066606 (arithmetic and NHST findings). That link informed triage only; every verdict here derives solely from PMC13406359.

## Audited Claims & Verbatim Quotes

Results section 3.2.2 reports: "sensitivity analysis excluding the THC-dominant group demonstrated that the use status × group (F(1,2502) = 6.33, p = 0.01) and the group × time (F(2,2502) = 7.48, p = 0.006) interactions remained significant". Results section 3.1 writes: "Of the 243 participants, 97 self-selected into a CBD-Dominant product, 112 into a THC + CBD product, and 36 into a THC-Dominant product." Table 1 (THC-Dominant, n = 34) prints single-item Cannabis Pain Expectancy as "2.14 ± 0.56", and Table 1 (THC + CBD, n = 112) prints Asian and Black counts as "2 (1.7)".

Control anchors include section 3.2.2's "use status × group (F(2,2917) = 6.13, p = 0.002)" and Reference 1 (Lucas & Sohi 2024, DOI 10.15620/cdc/169630).

## Deterministic Forensic Verification

![Mechanism diagram](diagrams/mechanism.svg)

Four deterministic checks confirm defects. First, F(2, 2502) = 7.48 yields exact p = 0.000577 versus reported p = 0.006 (delta 0.00542). Second, prose arm counts 97 + 112 + 36 sum to 245 against declared N = 243. Third, GRIM confirms mean 2.14 is impossible for n = 34 unweighted integer scores on the 0 to 3 IMP item (nearest means: 72/34 = 2.12 and 73/34 = 2.15). Fourth, in THC + CBD (n = 112), 2/112 equals 1.786% (rounds to 1.8%, not 1.7%).

Separately, section 3.2.4 prints next-day CBD b = 0.003, SE = 0.003, 95% CI [-0.03, 0.01] (11 SE below b), and Table 1 lists Age SDs (14.5, 16.2, 13.6) identical to anxiety study PMC12941097. Control checks reproduced cleanly for F(2, 2917) = 6.13 (exact p = 0.00220) and all 41 DOI references.

## Counterfactual Mechanism & Sensitivity Analysis

Excluding THC-dominant participants leaves two groups (df1 = 1), where F(1, 2502) = 7.48 gives p = 0.00628 (rounds to 0.006), explaining the printed df1 = 2 typo. For Cannabis Pain Expectancy, 77/36 = 2.1389 rounds to 2.14, matching section 3.1's n = 36 rather than Table 1's n = 34 and indicating an unresolved 2-participant mismatch between text and Table 1.

## Falsification Checks & Alternative Explanations

Methods section 2.8 verifies Cannabis Pain Expectancy is a single unweighted 0 to 3 item, and Table 1 demographic counts sum exactly to 97, 112, and 34 with no missing-data footnote; mean 2.14 stays GRIM-infeasible down to n = 30. Title and Introduction disclose secondary analysis of NCT03522324, ruling out endpoint divergence.

## Limitations & Scope of Verdict

This audit establishes four reporting and arithmetic defects in published text and Table 1 without accessing participant-level files. Mixed-effects models were not re-estimated.

License and provenance: report text released under CC0-1.0, verification code under Apache-2.0, generated in antigravity-batch50.
