# Audit Report: The safety and immunogenicity of two novel live attenuated monovalent (serotype 2) oral poliovirus vaccines in healthy adults: a double-blind, single-centre phase 1 study.

- Work ID: `clin-pmc6626986`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)31279-6`
- PMCID: `PMC6626986`
- Journal: Lancet (London, England)
- Cited by: 119

## Target Work & Canonical Source Anchors

The target is the phase 1 double-blind contained clinical trial of two novel serotype-2 oral poliovirus vaccine (nOPV2) candidates conducted at the University of Antwerp Hospital, published in The Lancet in July 2019 (DOI 10.1016/s0140-6736(19)31279-6, PMCID PMC6626986, 119 citations in the catalog). Canonical source anchors are the JATS XML full text (`pmc_pmc6626986`) and the ClinicalTrials.gov APIv2 record NCT03430349 (`ctgov_nct03430349`), both hashed in `source_snapshot.json`.

The JATS XML contains five tables (Table 1 demographics, Table 2 adverse events, Table 3 stool shedding index, Table 4 solicited adverse events, and Table 5 neutralising antibody responses) and two figures. Precheck flagged a 250-day gap between the ClinicalTrials.gov start date (2017-05-16) and submission date (2018-01-21), prompting verification of EudraCT registration alongside all five tables.

## Audited Claims & Verbatim Quotes

In the abstract, the authors state: "This study is registered with EudraCT, number 2017-000908-21 and ClinicalTrials.gov , number NCT03430349 ." In Table 2 (`tbl2`), under severe adverse event causality (`n=15` per candidate, `n=30` total), the row for Unlikely reads: "Unlikely 0 1 0 2 0 (3%) 3". In Table 3 (`tbl3`), the Day 28 stool shedding section reads: "Day 28 Number of stool samples 11 8 Number of participants shedding (%) 5 (46%) 3 (38%)". Table 1 (`tbl1`) prints baseline demographics (`n=15` per group, `n=30` total) including "Age, years Mean (SD) 31·1 (7·7) 33·5 (10·9) 32·3 (9·4)". Table 4 (`tbl4`) prints "Total Solicited adverse events 13 (87%) 31 9 (60%) 18 22 (73%) 49", and Table 5 (`tbl5`) prints "Seroconversion, n (%), 95% CI Day 28 * 10 (83%), 51·6-97·9 11 (85%), 54·6-98·1".

## Deterministic Forensic Verification

Six deterministic checks were run: two confirmed contingency percentage impossibilities and four returned REPRODUCED_CLEAN.

1. `chk-t2-unlikely-severe-ae-pct` (`contingency`). In Table 2, the Unlikely severe adverse event row reports 0 participants (1 event) for Candidate 1, 0 participants (2 events) for Candidate 2, and `0 (3%)` participants (3 events) for Total (`n=30`). Because `0/30 = 0.00%` (and `0/N = 0%` for every positive integer denominator), printing `0 (3%)` is arithmetically impossible. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-day28-shedding-pct` (`contingency`). In Table 3 at Day 28, Candidate 1 reports 5 participants shedding out of 11 stool samples as `5 (46%)`. Exact `5/11` is `45.4545%`, which rounds to `45%` under both half-up and half-even rounding, whereas Candidate 2 `3/8 = 37.50%` rounds to `38%`. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
3. `chk-registry-nct03430349` (`registry_diff`). NCT03430349 primary outcomes match the paper's five safety and stool shedding primary endpoints (token overlap 0.2857), actual enrollment `n=30` matches exactly, and EudraCT `2017-000908-21` is recorded in both the paper and registry `secondaryIdInfos`. Verdict: REPRODUCED_CLEAN.
4. `chk-t1-carlisle-baseline` (`baseline_carlisle`). Across all four Table 1 continuous baseline variables (Age, Height, Weight, BMI; `n=15` per group), correlation-adjusted Carlisle-Stouffer two-sided p = 0.678 (Fisher combined p = 0.822). Verdict: REPRODUCED_CLEAN.
5. `chk-t4-solicited-ae` (`contingency`). Solicited adverse event counts (`13/15 = 87%`, `9/15 = 60%`, total `22/30 = 73%`) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
6. `chk-t5-seroconversion` (`contingency`). Day 28 seroconversion counts (`10/12 = 83%`, `11/13 = 85%`) reproduce cleanly after excluding the five participants near the upper limit of quantitation as stated in the Table 5 footnote. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2, the footnote explains: "Each participant was counted only once in each category, under the maximum causality or severity." Because every participant who experienced an Unlikely severe event also experienced a Possible severe event, zero participants had Unlikely as their maximum causality (0 in Candidate 1, 0 in Candidate 2, 0 in Total). Printing `0 (3%)` in the Total column likely reflects a leftover `3%` (`1/30 = 3.33%`) percentage string paired with the corrected `0` participant count. In Table 3, `5/11 = 45.45%` is 0.45 percentage points below `45.5%` and 0.55 percentage points below `46%`, so no rounding convention produces `46%` from `5/11`.

A secondary prose discrepancy was also observed: the Results text states "with a mean age of 32·8 years, ranging from 21 to 50 years (table 1 )", whereas Table 1 reports Candidate 1 mean 31.1 (SD 7.7), Candidate 2 mean 33.5 (SD 10.9), and Total mean `32·3 (9·4)` (`(31.1 + 33.5) / 2 = 32.30`).

## Falsification Checks & Alternative Explanations

We checked Table 2 and Table 3 footnotes for denominator exclusions or per-event percentages. Table 2 explicitly specifies percentage of `n=30` participants (`0/30 = 0%`), and 3 events out of 20 severe events would be `15%`, not `3%`, ruling out an event-based denominator. Table 3 explicitly lists 11 stool samples (`5/11 = 45.45%`); no integer numerator `k` out of 11 yields `46%` (`5/11 = 45.45%`, `6/11 = 54.55%`). Note also that Table 5 geometric mean titre confidence intervals are slightly asymmetric on the log scale because of upper-limit-of-quantitation handling and bootstrap/percentile procedures described in Statistical analysis, so those intervals were not flagged.

## Limitations & Scope of Verdict

The FINDING_CONFIRMED verdict is restricted to the two printed table percentage discrepancies (`0 (3%)` in Table 2 and `5 (46%)` for `5/11` in Table 3), plus the noted prose-versus-table mean age discrepancy (`32.8` vs `32.3`). Trial registration, baseline randomization balance, solicited adverse event totals, and neutralising antibody seroprotection and seroconversion results all reproduce cleanly.
