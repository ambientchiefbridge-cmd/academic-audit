# Audit Report: Safety and immunogenicity of S-Trimer (SCB-2019), a protein subunit vaccine candidate for COVID-19 in healthy adults

- Work ID: `clin-pmc7906655`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)00241-5`
- PMCID: `PMC7906655`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports an interim analysis of a phase 1 randomised, double-blind, placebo-controlled dose-escalation trial of the SCB-2019 SARS-CoV-2 S-Trimer subunit vaccine (non-adjuvanted or adjuvanted with AS03 or CpG/Alum) in healthy younger adults (18-54 years) and older adults (55-75 years) in Perth, Australia. Canonical sources anchored in `source_snapshot.json` are the PubMed Central JATS XML (`pmc_pmc7906655`) and ClinicalTrials.gov record NCT04405908 (`ctgov_nct04405908`).

Between June 19 and Sept 23, 2020, 329 volunteers were screened and 151 were enrolled (91 younger adults and 60 older adults), of whom 148 completed at least 4 weeks of follow-up after dose two by database lock (Oct 23, 2020). Two tables appear in the JATS XML (Table 1 demographics and Table 2 seroconversion rates).

## Audited Claims & Verbatim Quotes

Six deterministic checks examine participant-count conservation in Table 2 older-adult seroconversion blocks, Table 1 younger-adult sex counts, Table 2 younger-adult IgG seroconversion percentages at day 36, and NCT04405908 registry alignment. Verbatim locators in `proof.json` anchor Table 2 older-adult anti-SCB-2019 IgG day 50 ("Day 50 Number of participants 29 0 8 8 0 8 7 0 8 8"), day 22 ("older adults (aged 55-75 years) Day 22 Number of participants 12 0 8 8 0 8 7 0 8 16"), wild-type neutralising antibodies day 22 ("older adults (aged 55-75 years) Day 22 Number of participants 30 0 8 8 0 8 7 0 8 8"), Table 1 younger-adult sex ("Male 7 (39%) 5 (63%)"), Table 2 younger-adult day 36 ("Day 36 Number of participants 18 8 8 8 8 8 8 7 8 7"), and registration ("NCT04405908").

## Deterministic Forensic Verification

1. `chk-t2-older-igg-d50` (contingency). In Table 2 under Anti-SCB-2019 IgG antibodies for older adults (aged 55-75 years) at Day 50, Placebo prints 29 participants alongside 8, 8, 8, 7, 8, and 8 in the six active older-adult arms, summing to 76 participants against 60 older adults enrolled in the trial. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t2-older-igg-d22` (contingency). In Table 2 under Anti-SCB-2019 IgG antibodies for older adults at Day 22, the 30 ug CpG/Alum arm prints 16 participants alongside 12, 8, 8, 8, 7, and 8, summing to 67 participants against 60 older adults enrolled. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-t2-older-wtmn-d22` (contingency). In Table 2 under Wild-type SARS-CoV-2 neutralising antibodies for older adults at Day 22, Placebo prints 30 participants alongside 8, 8, 8, 7, 8, and 8, summing to 77 participants against 60 older adults enrolled (and Day 36 and Day 50 Placebo likewise print 30 and 28). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
4. `chk-t1-younger-sex` (contingency). Table 1 younger-adult sex counts sum across all 10 arms to exactly 91 participants (36 male, 55 female), and all printed percentages reproduce cleanly. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-younger-igg-d36` (contingency). Table 2 younger-adult Anti-SCB-2019 IgG counts at Day 36 sum to 88 (<= 91 enrolled), and all seroconversion percentages reproduce at zero decimals. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct04405908` (registry_diff). NCT04405908 was first submitted on 2020-05-25, 25 days before the 2020-06-19 start date. Primary endpoints and analyzed N (148 vs 166 final enrollment after expansion, ratio 0.8916) align without undisclosed divergence. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Comparing Table 1 and Table 2 reveals the arithmetic origin of every inflated older-adult cell. Table 1 enrolls 18 younger and 12 older Placebo participants (combined total 30 at Days 22 and 36; 17 + 12 = 29 at Day 50 after one younger-adult withdrawal) and 8 younger plus 8 older participants in the 30 ug CpG/Alum arm (combined total 16 at Day 22). Thus, the combined younger-plus-older counts (29, 30, 16) were printed inside the rows labeled for older adults only, whereas the ACE2-receptor blocking IgG older-adult section in the same table prints the correct older-adult denominators (12 for Placebo and 8 for 30 ug CpG/Alum at all three timepoints). Because every affected cell (Placebo and Day 22 30 ug CpG/Alum) recorded zero seroconversions, no active-arm seroconversion rate is altered by the denominator error.

## Falsification Checks & Alternative Explanations

Before confirming the Table 2 margin impossibilities, enrollment expansion and crossover explanations were checked against Methods and Results. Older adults were never assigned to non-adjuvanted SCB-2019, and only 60 older adults were enrolled overall. In addition, an independent check of Clopper-Pearson 95% confidence intervals in Table 2 identified four left-digit truncations in the younger-adult Anti-SCB-2019 IgG Day 50 row: 9 ug CpG/Alum prints 7·3-99·7 (exact 47.3-99.7), 30 ug no-adjuvant prints 7-71·0 (exact 3.7-71.0), 30 ug AS03 prints 3·1-100 (exact 63.1-100), and 30 ug CpG/Alum prints 9·0-100 (exact 59.0-100). These four CI bounds are consistent with column-width digit truncation at typesetting and are recorded alongside the Table 2 participant-count findings.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict applies specifically to the three older-adult participant-count impossibilities in Table 2 where combined counts appear in older-adult-only cells. Table 1 baseline demographics, younger-adult Table 2 seroconversion counts and percentages, active-arm older-adult seroconversion numerators, and NCT04405908 registration reproduce cleanly. Geometric mean titres plotted in Figures 3-5 were not digitized.
