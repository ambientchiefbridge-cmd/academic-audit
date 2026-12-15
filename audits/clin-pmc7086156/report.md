# Audit Report: clin-pmc7086156

## Plain-language summary

This audit reviewed quantitative consistency in the BEEP randomised controlled trial assessing daily emollient application during infancy for eczema prevention (DOI 10.1016/S0140-6736(19)32984-8, PMC7086156). Deterministic checks verified baseline infant sex margins and percentages in Table 1, adjusted relative risk confidence interval symmetry for the primary 2-year eczema outcome in Table 2, and adjusted relative risk confidence interval symmetry for confirmed food allergy in Table 3. All tested summary tables and regression interval bounds reproduced cleanly.

## Target Work & Canonical Source Anchors

The BEEP trial randomly assigned 1394 newborn infants across 12 UK hospitals and four general practices to daily emollient plus standard skin-care advice (n=693) or standard skin-care advice alone (n=701), with outcomes evaluated at age 2 years. The primary trial registration was ISRCTN21528841 (note that ClinicalTrials.gov record NCT03667651 cited in the Discussion refers to the separate PEBBLES study and was excluded from registry pairing). Analysis relied on Europe PMC JATS XML full text and tables.

## Audited Claims & Verbatim Quotes

Table 1 reports 374 (54%) male and 319 (46%) female infants in the emollient group (n=693), and 359 (51%) male and 342 (49%) female infants in the control group (n=701). Table 2 reports the primary outcome, eczema diagnosis at age 2 years by UK working party diagnostic criteria, in 139 of 598 (23%) emollient infants and 150 of 612 (25%) control infants, giving an adjusted relative risk of 0.95 (95% CI 0.78 to 1.16) via generalised estimating equations with binomial family and log link. Table 3 reports confirmed allergy to milk, egg, or peanut at age 2 years in 41 of 547 (7%) vs 29 of 568 (5%), with an adjusted relative risk of 1.47 (95% CI 0.93 to 2.33).

## Deterministic Forensic Verification

1. Contingency verification of Table 1 infant sex counts ([374, 359] male; [319, 342] female): column sums equal 693 and 701 (total 1394), and all printed integer percentages match exact division (54%, 51%, 46%, 49%).
2. Log-scale interval symmetry check for the primary 2-year eczema diagnosis (RR 0.95, 95% CI 0.78 to 1.16): the implied geometric midpoint is 0.951 with log-asymmetry z of 0.0126, confirming exact internal consistency under rounded log-binomial estimates.
3. Log-scale interval symmetry check for confirmed food allergy (RR 1.47, 95% CI 0.93 to 2.33): the implied geometric midpoint is 1.472 with log-asymmetry z of 0.0059, again matching theoretical log-link bounds.

## Counterfactual Mechanism & Sensitivity Analysis

No baseline count, ratio symmetry, or adjusted interval discrepancy was observed across checked outcomes. Unadjusted 2x2 incidence differences align closely with the adjusted generalised estimating equation estimates, and both 95% confidence intervals remain centered on their reported point estimates on the log scale (asymmetry z <= 0.013).

## Falsification Checks & Alternative Explanations

Only published summary tables were audited because cluster-level infant outcome microdata are not contained in the XML article. External ClinicalTrials.gov record NCT03667651 cited in the Discussion belongs to the separate PEBBLES study and was excluded so no cross-trial registry mismatch was falsely attributed.

## Limitations & Scope of Verdict

Generalised estimating equation regression models included centre clustering and stratification covariates, so adjusted estimates are expected to differ slightly from unadjusted 2x2 risk ratios. Because NCT03667651 pertains to a distinct external trial discussed for context, no ClinicalTrials.gov registry diff check was applied to BEEP (ISRCTN21528841). All summary counts and log-scale intervals inspected here are internally consistent.

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)
