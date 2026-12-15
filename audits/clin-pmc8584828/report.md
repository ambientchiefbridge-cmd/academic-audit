# Audit Report: Efficacy, safety, and lot-to-lot immunogenicity of an inactivated SARS-CoV-2 vaccine (BBV152): interim results of a randomised, double-blind, controlled, phase 3 trial

- Work ID: `clin-pmc8584828`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02000-6`
- PMCID: `PMC8584828`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the phase 3 interim report of BBV152 in The Lancet (DOI 10.1016/s0140-6736(21)02000-6), audited under the clinical-trials track. The canonical anchors are the JATS XML full text (`pmc_pmc8584828`) and the ClinicalTrials.gov record NCT04641481 (`ctgov_nct04641481`), both hashed in `source_snapshot.json`.

All numerical values below are printed unless labelled as derived. Between Nov 16, 2020, and Jan 7, 2021, 26 028 volunteers were screened, 25 798 were randomly assigned, 25 753 received at least one dose (12 879 BBV152, 12 874 placebo) in the safety population, and 16 973 seronegative participants who received two doses with at least 14 days follow-up after dose 2 formed the per-protocol efficacy set (8471 BBV152, 8502 placebo; 130 symptomatic cases). The JATS file contains four tables (Tables 1 to 4) and two figure captions; no figure image was read.

## Audited Claims & Verbatim Quotes

Six claims were checked: Table 3 placebo Day 56 neutralising antibody GMT (`13·7 (10·7-170·4)`), Table 1 baseline sex counts (`Sex Female 4214 (32·7%) 4254 (33·0%) Male 8665 (67·3%) 8620 (66·9%)`), Table 2 primary symptomatic COVID-19 counts (`24/8471 (0·3%) 106/8502 (1·2%) 77·8% (65·2-86·4)`), Table 3 lot 1 Day 56 GMT (`130·3 (105·8-160·4)`), lot 1 vs lot 2 GMT ratio (`1·08 (95% CI 0·80-1·45)`), and ClinicalTrials.gov registration (`NCT04641481`).

## Deterministic Forensic Verification

1. `chk-t3-placebo-gmt-ci` (`table_ratio_and_subgroup`): Table 3 prints the placebo Day 56 neutralising GMT as 13.7 (95% CI 10.7-170.4). Because Methods state that GMT 95% CIs derive from t-distribution intervals on log10(titre), the interval is symmetric on the log scale; the printed bounds yield an implied geometric midpoint of 42.700 (asymmetry z=1.6099), contradicting both 13.7 and the paper's own Results text, which prints `13·7 (10·7-17·4; table 3)` (geometric midpoint 13.645). Verdict: RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY.
2. `chk-t1-sex-by-arm` (`contingency`): In Table 1, placebo male participants number 8620 of 12 874 (exact 66.957%), which rounds to 67.0% at 1 decimal place rather than the printed 66.9% (causing placebo female and male percentages to sum to 99.9% despite 4254 + 8620 = 12 874). Every other percentage in Table 1 follows half-up rounding. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t2-primary-symptomatic` (`contingency`): Primary symptomatic COVID-19 counts are 24 of 8471 (0.3%) and 106 of 8502 (1.2%), matching exact values (0.283% and 1.247%). Verdict: REPRODUCED_CLEAN.
4. `chk-t3-lot1-d56-gmt` (`table_ratio_and_subgroup`): Lot 1 Day 56 GMT 130.3 (105.8-160.4) has geometric midpoint 130.270 (asymmetry z=0.0022). Lots 2, 3, and combined vaccine GMTs in Table 3 also satisfy log-scale symmetry. Verdict: REPRODUCED_CLEAN.
5. `chk-lot1-lot2-ratio` (`table_ratio_and_subgroup`): Lots 1 vs 2 GMT ratio 1.08 (0.80-1.45) has geometric midpoint 1.077 (asymmetry z=0.0181); lots 1 vs 3 (1.04 [0.77-1.40]) and 2 vs 3 (0.97 [0.71-1.31]) also match cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct04641481` (`registry_diff`): NCT04641481 was submitted on 2020-11-09 (7 days before study start on 2020-11-16), alongside CTRI/2020/11/028976, with actual enrollment 25 800 vs 25 798 randomized and exact primary endpoint match. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Under log-scale symmetry, an upper CI bound of 17.4 (as printed in the Results prose) pairs with 10.7 to give geometric midpoint 13.645 (rounding to 13.7), indicating that `170·4` in Table 3 is a tenfold digit-insertion error (`170.4` vs `17.4`). In Table 1, `8620 / 12 879 = 66.931%` rounds to 66.9%, suggesting the BBV152 denominator (`12 879`) or `100 - 33.1` may have been used in place of `12 874`.

In addition, an uncounted text-versus-table mismatch appears in Results for participants aged 60 years or older: Results text states `five (0·6%) of 893 participants and 16 (1·7%) of 965, respectively, giving an efficacy of 66·2% (33·8-84·0)`, whereas Table 2 reports `67·8% (8·0-90·0)` for participants aged 60 years or older and `66·2% (33·8-84·0)` for participants with a pre-existing chronic medical condition (12/2328 vs 37/2518).

## Falsification Checks & Alternative Explanations

We verified the Methods log10 t-distribution interval formula against all four active vaccine GMT rows in Table 3 (lots 1, 2, 3, and all lots combined) and all three pairwise lot ratios; all seven satisfy log-scale symmetry to within 0.06 GMT units, confirming that Table 3 `170·4` is an isolated typographical error rather than an asymmetric interval method. In Table 1, we checked all 22 percentage entries and verified that all 21 other entries obey standard half-up rounding to 1 decimal place.

## Limitations & Scope of Verdict

The confirmed findings are confined to the Table 3 placebo Day 56 GMT upper bound (`170.4` vs `17.4`), the Table 1 placebo male percentage (`66.9%` vs `67.0%`), and the Results-text subgroup efficacy transposition for adults aged 60 years or older. What still stands: the primary symptomatic COVID-19 efficacy result (77.8%, 95% CI 65.2-86.4), vaccine-lot Day 56 GMTs and lot-consistency ratios, safety outcomes, and prospective NCT04641481 registration are unaffected.
