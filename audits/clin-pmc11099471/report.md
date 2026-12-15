# Audit Report: A measles and rubella vaccine microneedle patch in The Gambia

- Work ID: `clin-pmc11099471`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)00532-4`
- PMCID: `PMC11099471`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is a single-centre, phase 1/2, double-blind, double-dummy, randomised, active-controlled, age de-escalation trial in The Gambia published in The Lancet (DOI 10.1016/s0140-6736(24)00532-4). Between May 18, 2021, and May 27, 2022, 45 adults, 120 toddlers, and 120 infants were randomised to receive measles and rubella vaccine via microneedle patch (MRV-MNP) plus placebo subcutaneous injection or placebo-MNP plus subcutaneous MRV (MRV-SC). The canonical local anchor is the PMC JATS XML (`pmc_pmc11099471`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was prospectively registered with the Pan African Clinical Trials Registry (PACTR202008836432905) on Aug 25, 2020, prior to May 2021 recruitment.

## Audited Claims & Verbatim Quotes

Four deterministic checks were anchored to Table 4 (serum neutralising antibodies in the toddler and infant primary immunogenicity populations):

1. Toddler rubella day-42 geometric mean fold rise (GMFR) in the MRV-SC and placebo-MNP arm: `1.9 (1.5 to 2.9)`.
2. Infant rubella day-42 baseline seronegative count in the MRV-MNP and placebo-SC arm: `Baseline seronegative, n 56`, paired with `Baseline seropositive, n 1`, `Seroconversion n (%; 95% CI) 58/58 (100%; 93.8 to 100.0)`, and `Immune response 58/59`.
3. Infant measles day-42 seroconversion: `52/56 (93%; 83.0 to 97.2)` vs `52/58 (90%; 79.2 to 95.2)`.
4. Infant measles day-42 geometric mean antibody concentration (GMC) in the MRV-MNP arm: `520.9 (420.8 to 644.9)`.

## Deterministic Forensic Verification

Two checks confirmed arithmetic anomalies in Table 4 and two checks returned `REPRODUCED_CLEAN`.

- `chk-t4-toddler-rubella-gmfr` (`RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY`): Under the Student's t-test on log2-transformed antibody concentrations stated in the Methods, confidence intervals for GMCs, GMFRs, and ratios are symmetric on the log scale (`point = sqrt(ci_low * ci_high)`). For `1.9 (1.5 to 2.9)`, the geometric midpoint is `2.086`, and across 1-decimal rounding bounds `[1.45, 1.55]` and `[2.85, 2.95]`, the feasible midpoint interval is `[2.033, 2.138]`, which does not overlap `[1.85, 1.95]` (`asymmetry_z = 0.5544`).
- `chk-t4-infant-rubella-seroneg` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`): In the infant rubella MRV-MNP column, baseline seroprotection is `1/59` and `Baseline seropositive, n` is `1`. Printing `Baseline seronegative, n = 56` sums to `56 + 1 = 57` rather than `N = 59`, and conflicts with `Seroconversion = 58/58` directly below.
- `chk-t4-infant-measles-seroconv-clean` (`REPRODUCED_CLEAN`): Infant measles seroconversion proportions `52/56` (`92.86%`) and `52/58` (`89.66%`) match `93%` and `90%` and sum with baseline seropositives (`3` and `1`) to `59` per arm.
- `chk-t4-infant-measles-gmc-clean` (`REPRODUCED_CLEAN`): The geometric midpoint of `420.8` and `644.9` is `520.936`, matching `520.9`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All 48 GMC, GMFR, and ratio estimates with 95% CIs in Table 4 were tested with `verify_log_ratio_ci_midpoint`. Forty-seven of the 48 entries reproduced cleanly within 1-decimal rounding bounds, isolating `1.9 (1.5 to 2.9)` as the sole outlier. Using the ratio of day-42 to baseline rubella GMCs in that arm (`234.3 / 126.4 = 1.854`), log-scale symmetry around `1.9` with lower bound `1.5` implies an upper bound near `2.4` (`sqrt(1.5 * 2.4) = 1.897`), indicating a likely typographical substitution of `2.9` for `2.4` or `2.3`. Similarly, `56` in the infant rubella `Baseline seronegative, n` cell matches the adjacent infant measles cell (`56`), whereas `59 - 1 = 58` matches `Seroconversion = 58/58`. Note also that Table 4 prints an undefined superscript `‡` on `-1.7‡ (-9.0 to 4.6)` in the infant rubella immune-response cell (only `*` and `†` are defined in the footnote).

## Falsification Checks & Alternative Explanations

We checked the Statistical analysis section and Table 4 footnotes for any disclosed asymmetric CI method (such as bootstrap or profile likelihood) or missingness in the infant rubella primary immunogenicity population. No asymmetric method is stated for GMCs or GMFRs, and the primary immunogenicity denominator is explicitly `N=59` (`1/59` baseline seroprotected, `58/58` seroconverted, `0/1` four-fold rise, `58/59` immune response). No published erratum was found in bibliographic or Crossref records.

## Limitations & Scope of Verdict

This finding is confined to two cells in Table 4 (`1.9 (1.5 to 2.9)` and `Baseline seronegative, n = 56` for infant rubella). All primary immunogenicity conclusions, all other 47 Table 4 GMC/GMFR/ratio entries, and all Table 1-3 demographic and safety counts reproduce cleanly.
