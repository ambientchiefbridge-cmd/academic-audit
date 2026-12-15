# Audit Report: Efficacy and immunogenicity of a Vi-tetanus toxoid conjugate vaccine in the prevention of typhoid fever using a controlled human infection model of Salmonella Typhi: a randomised controlled, phase 2b trial

- Work ID: `clin-pmc5720597`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32149-9`
- PMCID: `PMC5720597`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is Jin et al. (2017), a single-centre, observer- and participant-masked, randomised controlled phase 2b trial in The Lancet (DOI 10.1016/s0140-6736(17)32149-9) evaluating Vi-tetanus toxoid conjugate vaccine (Vi-TT) and Vi-polysaccharide vaccine (Vi-PS) against a meningococcal control vaccine in a controlled human infection model of Salmonella Typhi. The canonical sources are the JATS XML full text (`pmc_pmc5720597`) and the ClinicalTrials.gov registry record NCT02324751 (`ctgov_nct02324751`), both anchored by SHA-256 checksums in `source_snapshot.json`.

A total of 112 healthy adult volunteers were enrolled and randomly assigned (34 control, 41 Vi-TT, 37 Vi-PS), and 103 completed the 14-day oral challenge and formed the per-protocol primary analysis population (31 control, 37 Vi-TT, 35 Vi-PS). The primary endpoint was the proportion of participants diagnosed with typhoid infection (persistent fever >=38.0 C for >=12 h or S Typhi bacteraemia). The JATS XML contains two tables (Table 1 and Table 2) and three figures. No figure images were digitized, and all verified statistics come from the XML text, tables, and NCT JSON.

## Audited Claims & Verbatim Quotes

Six deterministic checks were run on the primary and secondary outcome counts, percentages, p values, relative risks, and trial registration. The Abstract Findings state: "31 participants in the control group, 13 (35%) of 37 participants in the Vi-TT group, and 13 (35%) of 35 participants in the Vi-PS group to give vaccine efficacies of 54.6% (95% CI 26.8-71.8) for Vi-TT and 52.0%". Table 2 prints the primary outcome row as "24/31 (77%) 13/37 (35%) 13/35 (37%) Relative risk (95% CI) ·· 0·45 (0·28-0·73) 0·48 (0·30-0·77)". In the clinical outcomes section of Table 2, the Vi-PS column for "Fever >=38.5 C (any duration)" prints "14/31 (45%) 4/37 (11%) 9/35 (25%)". Registration is anchored in Methods via "This trial is registered with ClinicalTrials.gov , number NCT02324751 ."

## Deterministic Forensic Verification

1. `chk-abstract-vips-pct` (contingency): The Abstract Findings report 13 (35%) of 35 participants in the Vi-PS arm. Exact division gives 13 / 35 = 37.1429%, which rounds to 37% under both half-up and half-even integer rounding. Table 2 and the Results text both print 37% for 13/35, confirming that 35% in the Abstract is an arithmetic mismatch (2.14 percentage points below the exact proportion). Kernel verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-tbl2-fever385-vips-pct` (contingency): Table 2 reports 9/35 (25%) for fever >=38.5 C in the Vi-PS arm. Exact division gives 9 / 35 = 25.7143%, which rounds to 26% under standard integer rounding. Kernel verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-tbl2-primary-vitt` (contingency): Table 2 primary endpoint counts of 24/31 (77%) in control and 13/37 (35%) in Vi-TT reproduce both percentages exactly, and uncorrected Pearson chi-square gives p = 0.000489 (rounded 0.0005), matching the printed p = 0.0005. Kernel verdict: REPRODUCED_CLEAN.
4. `chk-tbl2-primary-vips` (contingency): Table 2 primary endpoint counts of 24/31 (77%) in control and 13/35 (37%) in Vi-PS reproduce both percentages cleanly, and uncorrected Pearson chi-square gives p = 0.001001 (rounded 0.0010), matching the printed p = 0.0010. Kernel verdict: REPRODUCED_CLEAN.
5. `chk-rr-vitt` (table_ratio_and_subgroup): The Table 2 relative risk for Vi-TT, 0.45 (95% CI 0.28-0.73), has a derived log-scale geometric midpoint of 0.452 and matches the raw count ratio (13/37)/(24/31) = 0.4538 and vaccine efficacy 54.6%. Kernel verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct02324751` (registry_diff): ClinicalTrials.gov record NCT02324751 lists primary outcome "Clinically or microbiologically proven typhoid infection" at up to 14 days (token overlap 0.625) and actual enrollment 112 against 103 per-protocol analyzed (ratio 0.9196). First submission was 2014-12-02, 273 days before the 2015-09 start date. Kernel verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Abstract Findings, 13/35 is printed as 35% directly alongside 13/37 (35%). Replacing 13/35 with any denominator yielding 35% would require 37 participants (13/37 = 35.14%), which matches the adjacent Vi-TT arm rather than the Vi-PS arm (N=35). For the Table 2 fever >=38.5 C cell (9/35 printed as 25%), integer truncation rather than rounding would yield 25%, or a denominator of 36 would yield 25.00%. However, all other rounded percentages in Table 2 follow nearest-integer rounding rather than truncation: 4/37 (10.81%) is printed as 11%, 16/31 (51.61%) as 52%, 8/31 (25.81%) as 26%, 22/31 (70.97%) as 71%, 19/24 (79.17%) as 79%, 10/13 (76.92%) as 77%, and 11/13 (84.62%) as 85%. The denominator of 35 is also printed directly in the cell (9/35).

## Falsification Checks & Alternative Explanations

We checked Table 2 footnotes and the Results text for any missingness or exclusion note on the fever >=38.5 C row or on the Vi-PS denominator. The Table 2 footnote reads: "Data are n, n/N (%), or median (IQR) unless otherwise stated. Vi-TT=Vi-tetanus toxoid conjugate vaccine. Vi-PS=Vi-polysaccharide vaccine." No missing observations are declared, and both numerators and denominators are printed explicitly in the cells. For the Abstract percentage (35% for 13/35), Table 2 and the Results text ("attack rate 37% [13 of 35]") confirm that the denominator is 35 and the true rounded percentage is 37%.

## Limitations & Scope of Verdict

The two confirmed percentage mismatches do not alter the trial's primary efficacy estimates, relative risks, confidence intervals, p values, or conclusions. All Table 1 baseline percentages, Table 2 primary endpoint counts and percentages (24/31 [77%], 13/37 [35%], 13/35 [37%]), relative risks (0.45 and 0.48), vaccine efficacies (54.6% and 52.0%), Pearson chi-square p values (0.0005 and 0.0010), and prospective ClinicalTrials.gov registration (NCT02324751) reproduce cleanly. Supplementary appendix tables and immunogenicity figure panels were not included in the source snapshot.
