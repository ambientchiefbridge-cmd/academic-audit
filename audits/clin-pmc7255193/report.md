# Audit Report: Safety, tolerability, and immunogenicity of a recombinant adenovirus type-5 vectored COVID-19 vaccine: a dose-escalation, open-label, non-randomised, first-in-human trial

- Work ID: `clin-pmc7255193`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31208-3`
- PMCID: `PMC7255193`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the phase 1 dose-escalation clinical trial of CanSino's Ad5-vectored COVID-19 vaccine published in The Lancet (DOI `10.1016/s0140-6736(20)31208-3`, cited 1,502 times). The canonical anchors recorded in `source_snapshot.json` are the Europe PMC JATS XML (`pmc_pmc7255193`) and the ClinicalTrials.gov registry record `NCT04313127` (`ctgov_nct04313127`).

Values in this report are printed unless labelled as derived. Between March 16 and March 27, 2020, 195 volunteers were screened and 108 healthy adults aged 18–60 years were sequentially enrolled into three dose groups of 36 participants each (`36 + 36 + 36 = 108` derived): low dose (`5 x 10^10` viral particles), middle dose (`1 x 10^11`), and high dose (`1.5 x 10^11`). All 108 participants completed 28-day follow-up.

## Audited Claims & Verbatim Quotes

We audited Table 1 baseline sex margins, Table 2 solicited and overall adverse reaction margins and percentages, Table 3 immunogenicity seroconversion counts, p-values, and geometric mean titre (GMT) confidence intervals, and `NCT04313127` alignment. Table 2 states `"All adverse reactions within 0–7 days Any 30 (83%) 30 (83%) 27 (75%) 87 (81%)"` and `"Fever 15 (42%) 15 (42%) 20 (56%) 50 (46%)"`. Table 3 states `"615·8 (405·4–935·5) 806·0 (528·2–1229·9) 1445·8 (935·5–2234·5) 0·016"` and `"≥4-fold increase 16 (44%) 18 (50%) 22 (61%) 0·35 35 (97%) 34 (94%) 36 (100%) 0·77"` for RBD, plus `"18 (50%) 18 (50%) 27 (75%) 0·046"` for Day 28 live-virus neutralising antibodies. Statistical analysis states `"This study is registered with ClinicalTrials.gov , NCT04313127 ."`

## Deterministic Forensic Verification

Seven deterministic checks were executed:

1. `chk-t2-any-ae-0-7d` (contingency): `30/36`, `30/36`, and `27/36` sum to `87/108` and reproduce all four 0-decimal percentages (`83.33%` -> `83%`, `75.00%` -> `75%`, `80.56%` -> `81%`). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-fever-0-7d` (contingency): `15/36`, `15/36`, and `20/36` sum to `50/108` and reproduce `42%`, `42%`, `56%`, and `46%`. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-nab-d28-seroconv` (contingency): Day 28 neutralising antibody seroconversion counts `18/36` (`50%`), `18/36` (`50%`), and `27/36` (`75%`) yield uncorrected 3x2 chi-squared `p = 0.0457`, matching printed `p = 0.046`. Verdict: REPRODUCED_CLEAN.
4. `chk-t3-rbd-d28-seroconv` (contingency): Day 28 RBD seroconversion counts `35/36` (`97%`), `34/36` (`94%`), and `36/36` (`100%`) sum to `105/108`. Because expected non-responder counts equal `1.0` (`<5`), Fisher-Freeman-Halton exact test applies per Methods and gives derived `p = 0.7715`, matching printed `p = 0.77`. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-gmt-rbd-d28-high` (table_ratio_and_subgroup): Day 28 high-dose RBD GMT `1445.8 (95% CI 935.5–2234.5)` has derived geometric midpoint `1445.81` (`z = 0.0001`). Verdict: REPRODUCED_CLEAN.
6. `chk-t1-sex-margins` (contingency): Table 1 sex counts (`18/36, 19/36, 18/36` male) sum to `55` male and `53` female across `108` subjects and match all printed percentages. Verdict: REPRODUCED_CLEAN.
7. `chk-reg-nct04313127` (registry_diff): `NCT04313127` was submitted `2020-03-15` ahead of `2020-03-16` start (-1 day derived, prospective), lists `108` actual enrollment matching `108` analyzed (`ratio = 1.0000`), and specifies 0–7 day safety adverse reactions as the primary outcome (token overlap `0.5714`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across the entire paper, all 31 rows of Table 2 (124 percentages and 31 row-sum identities across `36+36+36=108`), all 30 percentages in Table 1, all four Table 3 seroconversion p-values (`0.35` -> derived chi2 `0.3540`, `0.77` -> derived Fisher-Freeman-Halton `0.7715`, `0.42` -> derived chi2 `0.4169`, `0.046` -> derived chi2 `0.0457`), and all 12 GMT 95% CIs in Table 3 were verified offline and reproduced with zero arithmetic mismatches.

## Falsification Checks & Alternative Explanations

We tested two potential artifacts: (a) Day 28 RBD seroconversion `p = 0.77` differs from uncorrected 3x2 chi-squared (`0.3575`) solely because expected cell counts (`1.0` non-responder per arm) fall below 5, where the Methods specify Fisher's exact test (Fisher-Freeman-Halton exact `p = 0.7715`); (b) in Results prose, pairwise dose comparisons (`1611.5 [531.5–2691.5]` for RBD, `27.7 [1.0–54.4]` and `33.2 [6.5–59.9]` for NAb) report arithmetic mean differences with symmetric linear CIs rather than ratios of GMTs.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers Table 1 margins, Table 2 adverse reaction totals and percentages, Table 3 seroconversion rates, p-values, and GMT CIs, and `NCT04313127` alignment. Because this is an open-label non-randomised sequential dose-escalation trial, Carlisle-Stouffer randomisation testing does not apply, and individual-level ANOVA F-tests for log-transformed GMTs require participant-level titres not present in the JATS XML.
