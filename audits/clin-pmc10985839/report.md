# Audit Report: Safety of the novel oral poliovirus vaccine type 2 (nOPV2) in infants and young children aged 1 to <5 years and lot-to-lot consistency of the immune response to nOPV2 in infants in The Gambia: a phase 3, double-blind, randomised controlled trial

- Work ID: `clin-pmc10985839`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)02844-1`
- PMCID: `PMC10985839`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is a phase 3, double-blind, randomised controlled trial evaluating the safety and lot-to-lot immunogenicity equivalence of novel oral poliovirus vaccine type 2 (nOPV2) versus bivalent oral poliovirus vaccine (bOPV) in infants and young children in The Gambia, published in The Lancet (DOI 10.1016/s0140-6736(23)02844-1). The canonical source anchor is the PMC JATS XML full text (`pmc_pmc10985839`), whose SHA-256 digest is recorded in `source_snapshot.json`.

All values come from the JATS full text unless labelled as derived. Between February and October, 2021, 2345 infants and 600 young children were vaccinated. The primary immunogenicity population post-dose one included 2272 infants (1946 nOPV2 across three lots, 326 bOPV). Exact Clopper-Pearson 95% CIs and Miettinen-Nurminen difference CIs are disclosed in Table footnotes and were not flagged for log-scale asymmetry. No figure image was read, and precheck reference lookup returned HTTP 429.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on Results prose, Table 4 safety outcomes, Table 2 primary lot-to-lot seroconversion counts, and Table 4 Fisher exact p-values. Results prose states "The seroprotection rate at baseline in infants in the nOPV2 groups was 1447 (74·4%) of 1949 (95% CI 72·4-76·3) increasing to 1656 (85·1%; 83·4-86·7) post-dose one", whereas Table 3 column heading reads "nOPV2 (n=1946)". Table 4 prints serious adverse events in infants receiving bOPV as "5 5/338 § (2%) 1-3". Table 2 primary seroconversion counts read "n/N (%) 315/644 (48·9%) 318/649 (49·0%) 318/646 (49·2%)", and Table 4 unsolicited adverse events read "837/2007 § (42%) 40-44 197 161/338 § (48%) 42-53 p=0·043 ¶".

## Deterministic Forensic Verification

Five forensic kernel checks were executed against `pmc_pmc10985839`.

1. `chk-results-baseline-seroprotection-denom` (`contingency`). Results prose reports baseline nOPV2 infant seroprotection as 1447 (74.4%) of 1949. Exact arithmetic yields 1447 / 1949 = 74.243%, which rounds to 74.2% rather than 74.4%. Against Table 3's column denominator n=1946 (where 1946 + 326 = 2272 matches the stated post-dose one per-protocol population), 1447 / 1946 = 74.358% rounds to 74.4%, confirming that 1949 in Results prose is a denominator typo for 1946. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t4-bopv-sae-pct` (`contingency`). Table 4 (and Results prose) reports serious adverse events in infants receiving bOPV as 5/338 (2%). Exact arithmetic yields 5 / 338 = 1.479%, which rounds to 1% at 0 decimals rather than 2% (a 0.521 percentage-point gap). In the adjacent column of the same row, 4/300 (1.333%) is printed as 1%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t2-primary-lot-seroconversion` (`contingency`). Table 2 primary lot-to-lot seroconversion counts in the one-dose infant per-protocol population are 315/644 (48.9%; derived 48.913%), 318/649 (49.0%; derived 48.998%), and 318/646 (49.2%; derived 49.226%). All three percentages reproduce cleanly at 1 decimal place. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-unsolicited-ae-fisher` (`contingency`). Table 4 unsolicited adverse events to 28 days in infants are 837/2007 (42%; derived 41.70%) for nOPV2 and 161/338 (48%; derived 47.63%) for bOPV. Derived two-sided Fisher exact p is 0.0433, matching the printed p=0.043 cleanly. Verdict: REPRODUCED_CLEAN.
5. `chk-results-fever-fisher` (`contingency`). Results prose reports solicited fever (>=37.5°C) in infants as 105/682 (15.4%) for nOPV2 vs 26/102 (25.5%) for bOPV, with p=0.015. Both percentages (15.396% and 25.490%) and the derived two-sided Fisher exact p (0.0151) reproduce cleanly at printed precision. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For 1447 / D to round to 74.4% at 1 decimal place (range 74.35% to 74.45%), D must lie in [1944, 1946]; D=1949 yields 74.243%, and Table 3 explicitly lists n=1946 (1946 + 326 = 2272), demonstrating a single-digit typographical substitution of 1949 for 1946 in Results prose. For 5/338, 1.4793% sits 0.021 percentage points below 1.50%; two-step rounding (1.479% -> 1.5% -> 2%) explains why 2% appears in Table 4 and prose, whereas single-step rounding to integer percent yields 1%.

## Falsification Checks & Alternative Explanations

Table 3 and Table 4 footnotes were checked for alternative denominators. Table 3 confirms n=1946 for nOPV2 infants (giving 1447/1946 = 74.4% and 1656/1946 = 85.1%). Table 4 safety denominators (2007 nOPV2 and 338 bOPV) match the sum of one-dose and two-dose infant safety cohorts in Table 1 (1325 + 682 = 2007; 236 + 102 = 338). One additional typographical unit error was observed in Table 1: median age at screening in the infant two-dose bOPV column (n=102) is printed as "34 months (19 to 52)" rather than "34 weeks", despite infant eligibility being restricted to 18 to <52 weeks.

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict is restricted to the 1949 vs 1946 denominator error in Results baseline seroprotection prose and the 5/338 (2% vs 1%) rounding error in Table 4. All primary lot-to-lot equivalence outcomes in Table 2 (48.9%, 49.0%, 49.2%), all Table 3 immunogenicity estimates, and all Fisher exact safety comparisons (p=0.043, p=0.015) reproduce cleanly and remain unaffected. The PACTR202010705577776 registry record and supplementary appendix were not part of the snapshot.
