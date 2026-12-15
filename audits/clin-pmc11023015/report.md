# Audit Report: Anthracycline-containing and taxane-containing chemotherapy for early-stage operable breast cancer: a patient-level meta-analysis of 100 000 women from 86 randomised trials

- Work ID: `clin-pmc11023015`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(23)00285-4`
- PMCID: `PMC11023015`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the Early Breast Cancer Trialists' Collaborative Group (EBCTCG) individual-patient-level meta-analysis published in The Lancet in 2023 (DOI `10.1016/s0140-6736(23)00285-4`, PMCID `PMC11023015`, cited 297 times). The canonical source anchor is the JATS full-text XML (`pmc_pmc11023015`), recorded with its SHA-256 digest in `source_snapshot.json`.

Values in this section are printed unless labelled otherwise. For the primary comparison of taxane regimens with versus without anthracycline, 15 of 23 eligible trials provided participant-level records covering 18 103 (93.2%) of 19 434 women. Across 44 eligible trials of anthracycline with versus without taxane, 35 trials provided data on 52 976 women. The JATS file contains zero inline XML tables and six figures; all audited numbers appear in the Abstract and Results text. No figure images or supplementary appendix pages were read.

## Audited Claims & Verbatim Quotes

Five claims were audited against verbatim JATS locators stored in `proof.json`. In the Results safety paragraph for USOR 06-090 and NSABP B-46-I, the paper prints `"toxicity, adverse events of grade 3 or worse were similar with and without anthracycline (580 [50·1%] of 1148 participants vs 581 [49·7%] of 1170 participants for any toxicity, 289 [25·2%]"`. In the Abstract, four primary meta-analysis rate ratios were audited: all 15 trials (`"RR 0·86, 95% CI 0·79-0·93; p=0·0004"`), concurrent anthracycline plus docetaxel plus cyclophosphamide (`"RR 0·58, 0·47-0·73; p<0·0001"`), sequential schedules (`"RR 0·94, 0·83-1·06; p=0·30"`), and adding taxane to same-dose anthracycline (`"RR 0·87, 0·82-0·93; p<0·0001"`).

## Deterministic Forensic Verification

Five deterministic checks were executed: one returned a confirmed arithmetic discrepancy (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and four returned `REPRODUCED_CLEAN`.

1. `chk-tox-grade3-pct` (`contingency`). In the two-trial grade 3 or worse toxicity comparison, `581/1170` equals `49.658%` (reproducing `49.7%`), whereas `580/1148` equals `50.523%` (`50.5%` at one decimal), disagreeing with the printed `50.1%` by 0.423 percentage points. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-rr-all-trials` (`table_ratio_and_subgroup`). For the 15-trial recurrence rate ratio `0.86 (0.79–0.93)`, the derived geometric midpoint is `0.8571` and implied Wald `p = 0.00029`, consistent with printed `0.86` and `p = 0.0004`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-rr-concurrent` (`table_ratio_and_subgroup`). For concurrent anthracycline (`0.58, 0.47–0.73`), the geometric midpoint is `0.5857` (within 2-decimal bound rounding of `0.58`) and implied Wald `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-rr-sequential` (`table_ratio_and_subgroup`). For sequential anthracycline (`0.94, 0.83–1.06`), the geometric midpoint is `0.9380` and implied Wald `p = 0.321`, consistent with printed `0.94` and `p = 0.30`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-rr-taxane-same-dose` (`table_ratio_and_subgroup`). For adding taxane to same-dose anthracycline (`0.87, 0.82–0.93`), the geometric midpoint is `0.8733` and implied Wald `p = 0.00001`, consistent with printed `0.87` and `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram isolates the single percentage discrepancy (`580/1148` printed as `50.1%` instead of `50.5%`) from the clean primary meta-analysis rate ratios. Under exact decimal arithmetic, `50.1%` at one decimal requires either a numerator of `575` (`575/1148 = 50.087%`) or a denominator of `1158` (`580/1158 = 50.086%`). Neither integer truncation (`50%` or `50.5%`) nor double-rounding produces `50.1%` from `580/1148 = 50.5226%`.

## Falsification Checks & Alternative Explanations

An alternative explanation would be a different denominator for the overall-toxicity endpoint (`n=1158`) than for the component toxicities. The Results sentence rules this out because it explicitly writes `"580 [50·1%] of 1148 participants"` and then lists four sibling proportions in the same anthracycline group—neutropenia (`289 [25·2%]`), neutropenic sepsis (`84 [7·3%]`), fatigue (`80 [7·0%]`), and grade 2 or worse neuropathy (`71 [6·2%]`)—every one of which equals `count / 1148` to one decimal place (`25.174%`, `7.317%`, `6.969%`, and `6.185%`). Thus `1148` is confirmed as the exact denominator across the group, leaving `580 [50.1%]` as an unresolved transcription or arithmetic slip (`580` vs `575`, or `50.5%` vs `50.1%`).

Separately, the Results cohort description reports `9731 (53%)` lymph-node-positive and `12 244 (67%)` ER-positive out of `18 103` women, where exact ratios are `53.75%` and `67.64%`; those were not counted as findings because they reflect integer truncation (`floor`) rather than an impossible percentage.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict is strictly bounded to the `0.42` percentage-point discrepancy in `580 [50.1%] of 1148` for secondary any-toxicity events in two trials. All primary efficacy rate ratios, confidence intervals, and log-rank p values audited from the Abstract reproduced cleanly. Forest-plot trial-level numbers embedded in Figures 1–6 and tables in the supplementary appendix were not extracted or audited.
