# Audit Report: Analgesic efficacy and safety of morphine in the Procedural Pain in Premature Infants (Poppi) study: randomised placebo-controlled trial

- Work ID: `clin-pmc6294828`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(18)31813-0`
- PMCID: `PMC6294828`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports the Poppi single-centre, masked, randomised placebo-controlled trial testing 100 ug/kg oral morphine sulphate before retinopathy of prematurity screening and heel lancing in non-ventilated premature infants, published in The Lancet (DOI `10.1016/s0140-6736(18)31813-0`). The canonical anchor is the PubMed Central JATS XML (`pmc_pmc6294828`), hashed in `source_snapshot.json`.

All numerical values below come from the printed tables and text unless labelled as derived. Between Oct 30, 2016, and Nov 17, 2017, 31 infants aged 34-39 weeks' gestation were randomly assigned (15 morphine, 16 placebo). One infant assigned to placebo was withdrawn before monitoring began, leaving 15 infants per arm in the per-protocol analysis after the Data Monitoring Committee crossed the predefined safety stopping boundary. The trial is registered with the European Clinical Trials Database (2014-003237-25). No figure image was digitized.

## Audited Claims & Verbatim Quotes

Four deterministic checks cover Table 1 sex counts, Table 1 level-of-care counts, and the Results risk ratios for new-onset or increased apnoea at 24 h and 6 h. Exact locators sit inside each check in `proof.json`. In Table 1, the sex rows read "Male sex 12 (80%) 8 (53%) Female sex 3 (20%) 7 (47%)" and the care-level rows read "Intensive care unit 1 (7%) 1 (7%) High-dependency unit 5 (33%) 9 (60%) Low-dependency unit 9 (60%) 5 (33%)". In Results (`cesec90`), the 24-h apnoea comparison states "(RR 2·7, 95% CI 0·9-8·2; p=0·085)" and the 6-h comparison states "(RR 2·3, 95% CI 0·7-7·4; p=0·15)".

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (contingency). Morphine (12 male, 3 female) and placebo (8 male, 7 female) counts sum to 15 per arm (30 total), and all four percentages (80%, 20%, 53%, 47%) match at 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-level-of-care` (contingency). Level-of-care counts sum to 15 in morphine (1 + 5 + 9) and 15 in placebo (1 + 9 + 5), and all six printed percentages (7%, 33%, 60%) match at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-res-apnoea-24h-rr` (table_ratio_and_subgroup). The 24-h apnoea risk ratio 2.7 (95% CI 0.9-8.2; p=0.085) matches the raw ratio (8/15)/(3/15) = 2.67 and has geometric midpoint 2.717 (asymmetry z = 0.0108). Verdict: REPRODUCED_CLEAN.
4. `chk-res-apnoea-6h-rr` (table_ratio_and_subgroup). The 6-h apnoea risk ratio 2.3 (95% CI 0.7-7.4; p=0.15) matches the raw ratio (7/15)/(3/15) = 2.33 and has geometric midpoint 2.276 (asymmetry z = 0.0174). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the four counted checks, every remaining count-percentage pair in Table 1 (denominators of 15 per arm) and Table 3 (11/30 = 37% with adverse events; 8/15 = 53% with respiratory adverse events in morphine) reproduces at 0 decimals. Co-primary PIPP-R mean differences (0.5, 95% CI -2.0 to 3.0; p=0.66) are symmetric on the linear scale. Table 2 median differences (such as 0.66 [95% CI 0.36 to 1.00] for 6-h oxygen desaturation) are Hodges-Lehmann rank-test estimators, as disclosed in the Statistical analysis section, so linear or log-scale asymmetry is expected and was not flagged.

## Falsification Checks & Alternative Explanations

Because Table 1 denominators are uniformly 15 per arm except where explicitly footnoted (Apgar score n=13 in placebo; time on ventilation n=6 and n=12; prior morphine n=4 and n=7), alternative denominators are excluded for the checked demographic rows. Both risk ratios derive directly from the printed integer counts (8/15 vs 3/15; 7/15 vs 3/15).

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies to the four verified checks and the printed integer tables in the JATS XML. It does not re-analyze raw EEG, EMG, or 48-h cardiorespiratory physiological traces, inspect the online appendix, or query the EudraCT registry record (2014-003237-25).
