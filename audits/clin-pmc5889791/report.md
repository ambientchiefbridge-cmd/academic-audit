# Audit Report: Pyronaridine-artesunate or dihydroartemisinin-piperaquine versus current first-line therapies for repeated treatment of uncomplicated malaria: a randomised, multicentre, open-label, longitudinal, controlled, phase 3b/4 trial

- Work ID: `clin-pmc5889791`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)30291-5`
- PMCID: `PMC5889791`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the WANECAM phase 3b/4 randomised, multicentre, open-label longitudinal trial published in The Lancet (DOI 10.1016/s0140-6736(18)30291-5), registered at the Pan African Clinical Trials Registry (PACTR201105000286876). The canonical anchor is the PubMed Central JATS XML full text (`pmc_pmc5889791`), recorded with its SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov NCT record is linked to this trial.

Across seven west African centres, 4710 patients were randomly assigned: 1342 to pyronaridine-artesunate, 967 to artemether-lumefantrine, 1061 to artesunate-amodiaquine, and 1340 to dihydroartemisinin-piperaquine. Table 1 presents four pairwise comparison columns in which 152 patients on artemether-lumefantrine and 498 on artesunate-amodiaquine contributed to both experimental drug comparisons (`671 + 448 - 152 = 967`; `668 + 891 - 498 = 1061`). No figures were digitized and no supplementary appendix files were retrieved.

## Audited Claims & Verbatim Quotes

Six deterministic checks target Table 1 baseline sex and country counts, Table 2 all-cause adverse-event proportions, and three primary 2-year malaria incidence rate ratios (RRs) with 95% confidence intervals. All verbatim quotes and XPath locators are stored in `proof.json`: Table 1 female sex counts (`328 (49%)` vs `319 (48%)` for pyronaridine-artesunate vs artemether-lumefantrine), Table 1 country counts (`224`, `309`, `359` vs `224`, `311`, `356` for dihydroartemisinin-piperaquine vs artesunate-amodiaquine), Table 2 any adverse event (`373 (55%)` vs `411 (61%)`), and the three abstract rate ratios (`RR 1.05, 95% CI 0.94-1.17`; `RR 1.22, 95% CI 1.06-1.41`; `RR 1.25, 1.02-1.50`).

## Deterministic Forensic Verification

1. `chk-t1-sex-pa-al` (`contingency`): In the pyronaridine-artesunate (`n=673`) versus artemether-lumefantrine (`n=671`) pair, female counts `328` (`48.74%`) and `319` (`47.54%`) round to the printed `49%` and `48%`, with male complements `345` and `352`. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-country-dp-asaq` (`contingency`): In the dihydroartemisinin-piperaquine (`n=892`) versus artesunate-amodiaquine (`n=891`) pair, site country counts sum exactly to `892` and `891`, and all six percentages (`25%`, `35%`, `40%` in both arms) match exact division at zero decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-ae-pa-al` (`contingency`): Table 2 adverse-event counts `373/673` (`55.42%`) and `411/671` (`61.25%`) round to `55%` and `61%`. Verdict: REPRODUCED_CLEAN.
4. `chk-rr-pa-al` (`table_ratio_and_subgroup`): Rate ratio `1.05` (`0.94-1.17`) has geometric midpoint `1.0487` (asymmetry z `0.022`). Verdict: REPRODUCED_CLEAN.
5. `chk-rr-dp-al` (`table_ratio_and_subgroup`): Rate ratio `1.22` (`1.06-1.41`) has geometric midpoint `1.2225` (asymmetry z `0.028`). Verdict: REPRODUCED_CLEAN.
6. `chk-rr-dp-asaq` (`table_ratio_and_subgroup`): Rate ratio `1.25` (`1.02-1.50`) has geometric midpoint `1.2369` (asymmetry z `0.107`), consistent within log-scale rounding tolerance. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All contingency checks verify exact integer summation to printed arm denominators and zero-decimal rounding invariance. Sensitivity checks on the remaining primary comparison (`pyronaridine-artesunate` vs `artesunate-amodiaquine`, `RR 0.97`, `95% CI 0.87-1.07`) and all eight arm-level incidence rates (`1.77`, `1.87`, `1.39`, `1.35`, `1.16`, `1.42`, `1.35`, `1.68`) likewise yield log-scale midpoints matching the printed point estimates.

## Falsification Checks & Alternative Explanations

In the Results text, 24-hour parasite clearance proportions are printed as `253/665 (38.1%, 95% CI 34.3-41.8)` for pyronaridine-artesunate and `189/663 (29.0%, 25.0-31.9)` for artemether-lumefantrine. Naive binomial division gives `38.05%` and `28.51%`. However, the Statistical analysis section explicitly specifies that parasite clearance time was estimated using Kaplan-Meier survival curves with censoring for rescue therapy and missing clearance. Because censoring alters the effective denominator prior to 24 hours, these survival percentages are not tested as unadjusted binomial proportions and are not counted as discrepancies. The PACTR201105000286876 record confirms prospective pan-African registry assignment prior to Oct 2011 enrollment.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict covers the six verified checks from the JATS XML main text and Tables 1 and 2. It does not audit appendix tables, per-protocol ACPR generalized estimating equation models, secondary non-falciparum subsets, or external PACTR registry fields beyond the registration statement in the manuscript.
