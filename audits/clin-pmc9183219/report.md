# Audit Report: Safety and immunogenicity of the ChAdOx1 nCoV-19 (AZD1222) vaccine in children aged 6–17 years (COV006)

- Work ID: `clin-pmc9183219`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00770-x`
- PMCID: `PMC9183219`
- Journal: The Lancet (2022)

## Target Work & Canonical Source Anchors

The target is the preliminary report of COV006, a phase 2, single-blind, randomised, controlled trial of ChAdOx1 nCoV-19 in children and adolescents aged 6–17 years at four UK sites, published in The Lancet (DOI `10.1016/s0140-6736(22)00770-x`, PMCID `PMC9183219`, OpenAlex cited-by count 45). Between Feb 16 and April 2, 2021, 262 participants (150 aged 12–17 years and 112 aged 6–11 years) were randomly assigned 4:1:4:1 across ChAdOx1 nCoV-19 or capsular group B meningococcal vaccine (MenB) at 28-day or 84-day planned intervals (shifted to 112 days for most participants following a UK policy pause). The canonical anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc9183219`), verified by SHA-256. The trial was registered with ISRCTN (`15638344`), so no ClinicalTrials.gov JSON record exists. The JATS source carries an erratum note stating that the corrected online version appeared on June 30, 2022. Two tables and four figures appear in the XML; no values were read from figure images.

## Audited Claims & Verbatim Quotes

Four table-based claims were verified against the JATS XML:

1. Table 1 first-dose receipt (`tbl1`): `"Received 1st dose 59 (100%) 16 (100%) 61 (100%) 14 (100%) 45 (98%) 10 (100%) 45 (100%) 11 (100%)"`.
2. Table 1 participant sex counts (`tbl1`): `"Sex Female 26 (44%) 10 (62%) 27 (44%) 11 (79%) 25 (54%) 5 (50%) 19 (42%) 6 (55%) Male 33 (56%) 6 (38%) 34"`.
3. Table 2 anti-spike IgG by PPD geometric mean ratio comparing 112-day vs 28-day intervals in 12–17-year-olds (`tbl2`): `"Anti-spike by PPD (AU/mL) 43 280 (35 852-52 246); 45 73 (33-160); 13 73 371 (58 685-91 733); 45 ... 1·70 (1·27-2·26) 1·48 (1·07-2·07)"`.
4. Table 2 pseudovirus neutralisation GMR comparing 112-day vs 28-day intervals in 12–17-year-olds (`tbl2`): `"299 (230-390); 44 ... 1·99 (1·39-2·86) 2·96 (1·89-4·62)"`.

## Deterministic Forensic Verification

All four deterministic kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-first-dose` (`contingency`): Across all eight arms, 261 participants received a first dose and one participant in the 6–11-year ChAdOx1 nCoV-19 28-day group (n=46) withdrew prior to dosing (45/46 = 97.83%, printed 98%), summing exactly to 262 randomised participants.
2. `chk-t1-sex` (`contingency`): Female and male counts across all eight columns sum to the column denominators (59, 16, 61, 14, 46, 10, 45, 11; total 262). Every printed percentage matches exact 0-decimal rounding variants, including 10/16 = 62.5% printed as 62% (round-half-to-even) and 6/16 = 37.5% printed as 38%.
3. `chk-t2-gmr-ppd-spike` (`table_ratio_and_subgroup`): For GMR 1.70 (95% CI 1.27–2.26), the log-scale midpoint of the printed bounds is 1.6942 (within bound-rounding overlap of [1.695, 1.705]), and the raw ratio of printed geometric means is 73 371 / 43 280 = 1.6953, which rounds to 1.70.
4. `chk-t2-gmr-pseudona` (`table_ratio_and_subgroup`): For GMR 1.99 (95% CI 1.39–2.86), the log-scale midpoint is 1.9938 (asymmetry z=0.010), matching both the printed GMR and the ratio of printed geometric means (299 / 150 = 1.9933).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All ten geometric mean ratios printed in Table 2 (across anti-spike PPD IgG, in-house anti-spike IgG, pseudovirus neutralisation, ELISpot cellular response, and anti-receptor-binding domain IgG) were additionally inspected in a batch sweep. Every ratio matched its geometric CI midpoint within 2-decimal bound-rounding tolerances and aligned with the ratio of printed group geometric means. Because the study reports geometric means with 95% confidence intervals rather than arithmetic means and standard deviations on a linear scale, GRIM, GRIMMER, and Carlisle-Stouffer continuous-variable checks were not applied.

## Falsification Checks & Alternative Explanations

Potential edge cases were evaluated before accepting the clean verdict. In Table 1, the 62% and 38% sex percentages for the n=16 MenB 28-day arm reflect half-integer values (10/16 = 62.5%, 6/16 = 37.5%), which can round either up or down depending on rounding convention; both lie within the kernel's exact rounding-variant set. In Table 2, the header lists `n=46` for the 12–17-year 112-day ChAdOx1 nCoV-19 group whereas individual assay cells print `; 45`, `; 44`, and `; 36`; the caption explicitly notes `GM (95% CI); n`, indicating assay-specific available sample counts rather than a discrepancy. Baseline seropositivity counts in Table 1 (`4/52`, `5/58`, `1/41`, `2/45`) also sum consistently to the prose totals (3/86 = 3.5% -> 4% in 6–11 years; 9/110 = 8.2% -> 8% in 12–17 years).

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the four verified Table 1 and Table 2 checks and the secondary sweep of all Table 2 GMRs. It does not assess raw assay titres, ELISpot counts, supplementary appendix tables (pp 1–19), or long-term 12-month follow-up results. Because registration is in ISRCTN (`15638344`) rather than ClinicalTrials.gov, no automated `registry_diff` check was run.
