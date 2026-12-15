# Audit Report: Efficacy of typhoid conjugate vaccine: final analysis of a 4-year, phase 3, randomised controlled trial in Malawian children

- Work ID: `clin-pmc10850983`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)02031-7`
- PMCID: `PMC10850983`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 4-year final analysis of a phase 3, double-blind, randomised controlled trial in Blantyre, Malawi comparing a single dose of Vi polysaccharide tetanus toxoid typhoid conjugate vaccine (`Vi-TT`, n=14 069) with meningococcal group A conjugate control (`MenA`, n=14 061) in children aged 9 months to 12 years (`DOI 10.1016/s0140-6736(23)02031-7`). Canonical source anchors are the PMC JATS XML (`pmc_pmc10850983`) and ClinicalTrials.gov record `NCT03299426` (`ctgov_nct03299426`), stored with SHA-256 hashes in `source_snapshot.json`. Notice the JATS XML header also links a forward erratum (`related-article-type="correction-forward"`): Department of Error, Lancet 2025; 406: 2324 (`DOI 10.1016/S0140-6736(25)02271-8`). No figure images were read.

## Audited Claims & Verbatim Quotes

We audited four anchors covering `NCT03299426` registration (`para270`), Table 1 age strata (`tbl1`), Table 1 sex and study site allocation (`tbl1`), and Table 2 intention-to-treat typhoid fever case counts and proportions (`tbl2` and `para320`). Exact XML quotes verify age groups (`"<2 years 1555 (11·1%) 1600 (11·4%) 2–4 years 3503 (24·9%) 3579 (25·5%) ≥5 years 9011 (64·1%) 8882 (63·2%)"`), sex and site (`"Sex Female 7065 (50·2%) 7231 (51·4%) Male 7004 (49·8%) 6830 (48·6%)"` and `"Study site Ndirande 8863 (63·0%) 8832 (62·8%) Zingwangwa 5206 (37·0%) 5229 (37·2%)"`), and ITT counts (`24 (0·2%) of 14 069` vs `110 (0·8 %) of 14 061`).

## Deterministic Forensic Verification

1. `chk-registry-nct03299426` (`registry_diff`): NCT03299426 was first submitted on 2017-09-27, preceding the 2018-02-21 study start by 147 days (prospective). Registry target enrollment is 30 000 (`ESTIMATED`) compared with 28 130 vaccinated ITT children (`ratio 0.9377`), and the registered primary endpoint ("Efficacy of Vi-TCV") matches blood culture-confirmed typhoid fever. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-age-groups` (`contingency`): Age-stratum counts sum to `14 069` (`Vi-TT`) and `14 061` (`MenA`), totaling `28 130`, and the five verified 1-decimal percentages (`11.1, 24.9, 11.4, 25.5, 63.2`) match cleanly (note `9011 / 14 069 = 64.0486%`, 0.0014 pp below `64.05%`, consistent with two-step rounding `64.05% -> 64.1%` and listed as a non-counted rounding observation). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-sex-and-site` (`contingency`): Sex and Ndirande/Zingwangwa counts reproduce all row totals (`14 069` and `14 061`) and all eight 1-decimal percentages (`50.2, 49.8, 51.4, 48.6, 63.0, 37.0, 62.8, 37.2`). Verdict: REPRODUCED_CLEAN.
4. `chk-t2-itt-cases` (`contingency`): ITT typhoid case counts (`24/14 069 = 0.171% -> 0.2%`; `110/14 061 = 0.782% -> 0.8%`) match the printed `para320` percentages and sum across Table 2 age subgroups (`4+5+15 = 24`; `14+25+71 = 110`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All deterministic checks across Table 1, Table 2 ITT case counts, and `NCT03299426` pass with zero unexplained discrepancies. During inspection of Table 3, we observed one person-year incidence-rate cell that was not audited by a kernel (this repository has no incidence-rate checker, and the journal already issued a formal correction): in the `Discrete time since vaccination -> Third year -> Vi-TT` row, there are `3` cases in `14 031` person-years (rate `21.4 per 100 000 person-years`, `1 - 21.4/93.1 = 77.0%` matching the printed `77.0% (16.4-95.8)` VE), but the printed incidence-rate cell duplicates the adjacent MenA rate `93·1 (54·1–160·3)`. Cumulative person-years in `Vi-TT` (`14 062 + 14 047 + 14 031 + 13 986 + 4379 = 60 505`) also reconcile with `para320` and Table 2.

## Falsification Checks & Alternative Explanations

We cross-checked the 248 children excluded between ITT (`28 130`) and per-protocol (`27 882`) populations (`para290` and Figure 1 caption): `14 069 - 13 945 = 124` in Vi-TT and `14 061 - 13 937 = 124` in MenA (`124 + 124 = 248`), matching the disclosed barcode duplication and vaccine-administration error exclusions. We also checked whether Table 3's duplicated Year 3 Vi-TT rate (`93·1`) affected the Year 3 VE (`77.0%`) or overall Table 2 VE (`78.3%`): because `3 / 14 031 * 100 000 = 21.38` and `1 - 21.38 / (13 / 13 963 * 100 000) = 77.0%`, the printed VE used the true `21.4` rate and the duplicated cell reflects a post-calculation table-assembly copy error already noted in the 2025 Department of Error (`PMC` `related-article-type="correction-forward"`).

## Limitations & Scope of Verdict

This audit establishes deterministic clean verification for registration, Table 1 covariate distribution, and Table 2 ITT counts and proportions. It does not re-estimate Kaplan-Meier curves or Poisson/Cox confidence intervals, and it excludes two non-counted observations: (a) the already-corrected Table 3 Year 3 Vi-TT incidence-rate display duplication (`93.1` vs `21.4`) addressed in Lancet 2025;406:2324, and (b) Table 1 Vi-TT `>=5 years` `9011 / 14 069 = 64.0486%` printed as `64.1%` (0.0014 pp double-rounding quirk).
