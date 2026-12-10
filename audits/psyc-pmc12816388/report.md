# Audit Report: psyc-pmc12816388

## Target Work & Canonical Source Anchors

This audit evaluates "Naturalistic investigation of cannabis strains varying in THC and CBD ratios and verbal recognition memory" by Katie N Paulich, Christian Place, Gregory Giordano, William B Carpenter, and L Cinnamon Bidwell (University of Colorado Boulder), published in Frontiers in Psychology (2025 volume, published 2026-01-06; received 2025-08-14, accepted 2025-10-15, 62-day turnaround; DOI 10.3389/fpsyg.2025.1685412; PMCID PMC12816388). Sources are the PubMed Central JATS XML (SHA-256 prefix 39e4846b9e55) and 31 cached OpenAlex records.

In the registry graph, this work holds priority score 48.87 (impact 3.5, detection 15.75, association 29.62) with four factual cross-audit links: L Cinnamon Bidwell and University of Colorado Boulder to clin-pmc12066606, and Frontiers in Psychology to psyc-pmc10343435 and psyc-pmc9204207. These record provenance only.

## Audited Claims & Verbatim Quotes

Five claims were anchored to JATS XPaths. Results (sec[3]/sec[1]/p) reads: "t the time of the study, F (2, 113) = 0.61, p = 0.55; age at regular cannabis". Primary analyses (sec[3]/sec[3]/sec[1]/p) reads: "and cannabis condition [ F (2, 103) = 4.70, p = 0.01, partial η 2 = 0.08]. Sp". Response bias (sec[3]/sec[3]/sec[2]/p) reads: "and cannabis condition [ F (2, 103) = 3.82, p = 0.025, partial η 2 = 0.07]. In". Reference 3 cites Bidwell et al. (2020, DOI 10.1001/jamapsychiatry.2020.0927) and Reference 4 cites Bidwell et al. (2018, DOI 10.1089/can.2017.0038).

## Deterministic Forensic Verification

All five formal checks reproduced cleanly. Exact F-distribution recalculations yielded p = 0.5451 for F(2, 113) = 0.61 (delta 0.0049), p = 0.0111 for F(2, 103) = 4.70 (delta 0.0011; partial eta-squared 0.0836 vs 0.08), and p = 0.0251 for F(2, 103) = 3.82 (delta 0.0001; partial eta-squared 0.0691 vs 0.07). All six other reported F-tests (regular-use age, 30-day cannabis days, product mass, false alarm rate, reaction time, free recall) matched exact p-values within 0.0085 with zero decision flips at alpha = 0.05. Table 1 totals (38, 40, 38; N = 116) and race and ethnicity columns sum exactly, and Table 2 THC and CBD milligram estimates match product mass times concentration across all six cells. All 31 DOI references matched OpenAlex cleanly.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For F(2, 103) = 3.82, an F-value shift above 0.72 or misstated degrees of freedom would flip significance across alpha = 0.05. Swapping strain percentages in Table 2 would shift cannabinoid estimates by over 20 mg. No failure mode appeared.

## Falsification Checks & Alternative Explanations

Four Table 1 cells print 3/38 as 7.90% where exact rounding yields 7.8947% (difference 0.0053 points), inside rounding noise with exact counts. Age means (28.53, 27.10, 27.34; overall 27.65) satisfy integer sums (1,084 + 1,084 + 1,039 = 3,207; 3,207/116 = 27.6466). For free recall, F(2, 97) = 0.295 rounds to 0.30 and gives p = 0.7452, matching 0.75. Funding from NIDA R01DA052431 and no competing interests are declared.

## Limitations & Scope of Verdict

This audit inspected JATS XML statistics, tables, disclosures, and 31 DOI citations. Underlying participant-level EEG, blood cannabinoid, and behavioral files (available on request) and supplementary figures were not audited. The clean verdict covers only audited published claims.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
