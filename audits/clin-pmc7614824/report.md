# Audit Report: Evaluation of two short standardised regimens for the treatment of rifampicin-resistant tuberculosis (STREAM stage 2)

- Work ID: `clin-pmc7614824`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)02078-5`
- PMCID: `PMC7614824`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper is the STREAM stage 2 randomised, phase 3, non-inferiority trial published in The Lancet (DOI 10.1016/s0140-6736(22)02078-5), comparing a 9-month oral bedaquiline-containing regimen and a 6-month bedaquiline-plus-injectable regimen against a 9-month injectable-containing control regimen for rifampicin-resistant tuberculosis. The canonical local anchor is the PMC JATS XML (`pmc_pmc7614824`), recorded with its SHA-256 digest in `source_snapshot.json`.

Between March 28, 2016, and Jan 28, 2020, 1436 participants were screened across 13 hospital clinics in seven countries and 588 were randomly assigned across four groups: long regimen (32), control regimen (202), oral regimen (211), and 6-month regimen (143). Because recruitment to the 6-month regimen was closed early outside India, all primary and safety comparisons are restricted to concurrently randomised participants: 187 control vs 196 oral in the modified intention-to-treat (mITT) primary comparison, and 127 control vs 134 6-month in the concurrent mITT comparison. The trial was prospectively registered with ISRCTN (ISRCTN18148631) on Feb 10, 2016, prior to the start of participant recruitment.

## Audited Claims & Verbatim Quotes

Four sets of published counts, percentages, and p-values were audited directly from Tables 1, 2, and 3 of the JATS full text:

1. Table 1 baseline gender counts across both concurrent mITT comparisons: control (115 men, 72 women; N=187) vs oral (124 men, 72 women; N=196) and concurrent control (77 men, 50 women; N=127) vs 6-month (81 men, 53 women; N=134).
2. Table 2 primary efficacy counts in the oral-versus-control comparison: 133 (71%) of 187 favourable and 54 (29%) unfavourable on control versus 162 (83%) of 196 favourable and 34 (17%) unfavourable on oral.
3. Table 2 primary efficacy counts in the 6-month-versus-control comparison: 87 (69%) of 127 favourable and 40 (31%) unfavourable on control versus 122 (91%) of 134 favourable and 12 (9%) unfavourable on the 6-month regimen.
4. Table 3 and Results safety counts for Brock grade 3 or 4 hearing loss in the oral-versus-control safety population: 18 (9%) of 202 on control versus 4 (2%) of 211 on oral (p=0.0015).

## Deterministic Forensic Verification

All four deterministic `contingency` kernel checks returned `REPRODUCED_CLEAN`.

- `chk-t1-gender-mitt`: Row sums equal 187, 196, 127, and 134, and all eight printed percentages (61%, 39%, 63%, 37%, 61%, 39%, 60%, 40%) reproduce exactly under standard zero-decimal rounding.
- `chk-t2-primary-oral-vs-control`: Favourable plus unfavourable counts sum to 187 and 196. Unrounded proportions are 71.12% (printed 71%), 28.88% (29%), 82.65% (83%), and 17.35% (17%). Additionally, the ten unfavourable-outcome sub-rows sum cleanly to 54 (6+11+1+2+1+3+20+4+3+3) and 34 (2+3+2+1+3+6+6+3+3+5).
- `chk-t2-primary-6mo-vs-control`: Favourable plus unfavourable counts sum to 127 and 134. Unrounded proportions are 68.50% (69%), 31.50% (31%), 91.04% (91%), and 8.96% (9%). The ten unfavourable-outcome sub-rows sum cleanly to 40 (5+8+1+2+0+2+14+3+2+3) and 12 (1+1+1+0+2+2+3+1+1+0).
- `chk-t3-hearing-loss-oral-vs-control`: Counts 18/202 (8.91%, printed 9%) and 4/211 (1.90%, printed 2%) yield an uncorrected Pearson chi-square p-value of 0.001506, matching the printed p=0.0015.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All verified percentages in Tables 1, 2, and 3 use standard half-up integer rounding (for example, 87/127 = 68.5039% rounding to 69%, and 40/127 = 31.4961% rounding to 31%). No alternative denominators are required to reproduce any printed Table 1, Table 2, or Table 3 cell. In the 6-month versus control hearing-loss comparison reported in the text (6/143 [4%] vs 11/140 [8%], p=0.20), the uncorrected chi-square p-value is 0.1950 (which rounds to 0.20 at two decimals within 0.00002 of 0.195, and Fisher exact two-sided p is 0.2195), consistent with stratification or rounding tolerance.

## Falsification Checks & Alternative Explanations

All Table 1 radiographic variables explicitly state non-missing denominators (`n=176`, `n=184`, `n=117`, `n=124`), and those denominators plus the printed unavailable/unassessable counts (11, 12, 10, 10) sum exactly to the mITT totals (187, 196, 127, 134). The adjusted risk differences (`11.0% [95% CI 2.9-19.0]` and `22.2% [95% CI 13.1-31.2]`) adjust for HIV status and randomisation protocol per the Methods and therefore were not tested against unadjusted binomial differences. Crossref metadata records a Department of Error notice (DOI `10.1016/s0140-6736(22)02307-8`) linked to this publication.

## Limitations & Scope of Verdict

This audit verified Table 1, Table 2, and Table 3 counts, unfavourable-outcome component conservation, and key safety p-values from the JATS full text. Stratified Kaplan-Meier curves, log-rank test figures, per-protocol estimates in the online appendix, and individual participant data were not included in the local source snapshot and were not recomputed. Within the scope of the audited tables and results text, all checks returned `REPRODUCED_CLEAN`.
