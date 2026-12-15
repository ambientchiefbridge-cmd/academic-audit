# Audit Report: Levetiracetam versus phenytoin for second-line treatment of paediatric convulsive status epilepticus (EcLiPSE): a multicentre, open-label, randomised trial

- Work ID: `clin-pmc6551349`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(19)30724-x`
- PMCID: `PMC6551349`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the EcLiPSE open-label multicentre randomised trial comparing intravenous levetiracetam against phenytoin for second-line treatment of paediatric convulsive status epilepticus across 30 UK emergency departments (286 modified intention-to-treat participants), published in The Lancet in 2019 (DOI `10.1016/s0140-6736(19)30724-x`). The canonical source anchor is the JATS full-text XML (`pmc_pmc6551349`) with its SHA-256 hash recorded in `source_snapshot.json`.

The trial was prospectively registered with ISRCTN (`ISRCTN22567894`, submitted August 13, 2014; registered August 27, 2015; enrolment from July 17, 2015 to April 7, 2018) with time from randomisation to seizure cessation as primary outcome. The JATS file contains four tables (Tables 1 to 4) and two figures; figure images were not digitized.

## Audited Claims & Verbatim Quotes

Four deterministic checks were run on Tables 1 and 3 and the Abstract:

1. Table 3 (`tbl3`) rapid sequence induction (RSI) row: `RSI to terminate an ongoing seizure 44 (30·0%) 47 (35·1%) 0·83 (0·59-1·16) 0·27`.
2. Table 1 (`tbl1`) baseline sex counts: `Sex Male 75 (49%) 72 (54%) Female 77 (51%) 62 (46%)` under `n=152` and `n=134`.
3. Table 3 (`tbl3`) need for further anticonvulsants row: `Need for further anticonvulsants * 57 (37·5%) 50 (37·3%) 1·01 (0·74-1·36) 0·97`.
4. Primary outcome hazard ratio: `hazard ratio 1·20, 95% CI 0·91-1·60; p=0·20`.

## Deterministic Forensic Verification

One check confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY` in Table 3, and three checks returned `REPRODUCED_CLEAN`.

1. `chk-t3-rsi-pct` (contingency -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Table 3, `RSI to terminate an ongoing seizure` reports `44 (30·0%)` in the levetiracetam group (`n=152`) and `47 (35·1%)` in the phenytoin group (`n=134`). Dividing `44` by `152` gives `28.947%` (`28.9%` at one decimal place), not `30.0%` (`1.05` percentage points lower). Moreover, no integer denominator `D` yields `30.0%` from `44` at one decimal place: `44/147 = 29.93%` (`29.9%`) and `44/146 = 30.14%` (`30.1%`). The phenytoin proportion (`47/134 = 35.07% -> 35.1%`) and chi-square p value (`0.267 -> 0.27`) match cleanly.
2. `chk-t1-sex` (contingency -> `REPRODUCED_CLEAN`): Baseline sex counts sum to `152` and `134` (`286` total), and all four percentages (`49%`, `51%`, `54%`, `46%`) match exact rounding.
3. `chk-t3-further-anticonvulsants` (contingency -> `REPRODUCED_CLEAN`): Counts `57/152 = 37.50%` (`37.5%`) and `50/134 = 37.31%` (`37.3%`) and chi-square `p=0.974` (`0.97`) reproduce cleanly.
4. `chk-primary-hr` (table_ratio_and_subgroup -> `REPRODUCED_CLEAN`): The geometric midpoint of `[0.91, 1.60]` is `1.2066`, within bound-rounding tolerance of `1.20`, and the implied Wald p (`0.20`) matches `p=0.20`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All surrounding quantities confirm that `44` and `152` are the True count and denominator for the levetiracetam RSI cell. The Results text explicitly reports `44 (29%) participants in the levetiracetam group and 47 (35%) in the phenytoin group were given an RSI due to ongoing convulsive status epilepticus (RR 0·83 [95% CI 0·59–1·16]; p=0·27; table 3)`, where `28.95%` rounds to `29%`. Likewise, `(44/152) / (47/134) = 0.8253`, which rounds to the printed `RR 0.83`, and its Wald 95% CI is `(0.59, 1.16)`. By contrast, `30.0% / 35.1%` would imply `RR = 0.855`.

## Falsification Checks & Alternative Explanations

We checked whether any missing-data exclusion applied to the RSI row. In Table 3, footnote `‡` (`Excludes nine participants with unavailable data`) applies only to the preceding row (`Need for further anticonvulsants for a subsequent seizure (within 24 h)†‡`) and not to the RSI row; furthermore, even if `5` participants had been missing from the levetiracetam arm (`152 - 5 = 147`), `44/147 = 29.93%` (`29.9%`), still failing to produce `30.0%`. Notice also that `46 (30%)` participants in the levetiracetam arm were censored for RSI *for any reason* before seizure cessation (`46/152 = 30.26% -> 30%`), whereas `44` was for ongoing convulsive status epilepticus (`44/152 = 28.95%`). Thus, `30.0%` is an isolated transcription error in Table 3.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies strictly to the `30.0%` percentage error in the levetiracetam RSI cell of Table 3. It does not alter the RSI relative risk (`0.83, p=0.27`), the primary time-to-seizure-cessation hazard ratio (`1.20, p=0.20`), all remaining rows in Tables 1 to 4, or the trial's conclusion that levetiracetam is an appropriate alternative to phenytoin.
