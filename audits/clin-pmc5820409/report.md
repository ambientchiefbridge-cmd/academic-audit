# Audit Report: Adjunctive rifampicin for Staphylococcus aureus bacteraemia (ARREST): a multicentre, randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc5820409`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)32456-x`
- PMCID: `PMC5820409`
- Journal: The Lancet (2018)

## Target Work & Canonical Source Anchors

This audit examines the ARREST randomised, double-blind, placebo-controlled trial of adjunctive rifampicin for Staphylococcus aureus bacteraemia published in The Lancet in 2018 (PMCID PMC5820409). The canonical source anchor is the Europe PMC JATS full-text XML (`pmc_pmc5820409`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial was registered with ISRCTN (`ISRCTN37666216`); an automated fetch of the ISRCTN webpage returned a cookie-verification gate rather than study JSON, so no external registry file was included in `source_snapshot.json`.

A total of 770 participants were randomised across 29 UK hospital groups, and 12 randomised in error who never received trial drug were excluded, leaving 758 analysed participants (`388` placebo, `370` rifampicin). The JATS XML contains four tables and three figure entries. No figure images were digitized or inspected.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored directly to verbatim substrings in the JATS XML: (1) Table 1 sex counts (`246 [63%]` of `388` vs `249 [67%]` of `370`, total `495 [65%]` of `758`); (2) Table 3 primary bacteriological failure/recurrence/death totals (`71 [18%]` vs `62 [17%]`); (3) Table 4 overall grade 3–4 adverse events (`131 [34%]` vs `129 [35%]`, total `260 [34%]`, Fisher exact `p=0·76`); (4) Table 4 renal and urinary grade 3–4 adverse events (`9 [2%]` vs `19 [5%]`, total `28 [4%]`, Fisher exact `p=0·053`); and (5) the primary outcome hazard ratio `0·96, 0·68-1·35, p=0·81`.

## Deterministic Forensic Verification

1. `chk-t1-sex-by-arm` (contingency). Male counts (`246` and `249`) sum to `495`, arm denominators sum to `758`, and all three percentages (`63%`, `67%`, `65%`) reproduce exact division (`63.40%`, `67.30%`, `65.30%`). Verdict: REPRODUCED_CLEAN.
2. `chk-t3-bact-components` (contingency). Primary endpoint counts (`71/388 = 18.30%`, `62/370 = 16.76%`) match `18%` and `17%` and equal the sum of mutually exclusive failure, recurrence, and death-without-either rows (`5+16+50 = 71`; `4+3+55 = 62`). Verdict: REPRODUCED_CLEAN.
3. `chk-t4-grade34-any` (contingency). Counts (`131`, `129`, `260`) and percentages (`34%`, `35%`, `34%`) conserve totals, and exact two-sided Fisher test gives `p = 0.7595`, matching printed `0.76`. Verdict: REPRODUCED_CLEAN.
4. `chk-t4-grade34-renal` (contingency). Counts (`9`, `19`, `28`) and percentages (`2%`, `5%`, `4%`) conserve totals, and exact two-sided Fisher test gives `p = 0.0528`, matching printed `0.053`. Verdict: REPRODUCED_CLEAN.
5. `chk-primary-hr` (table_ratio_and_subgroup). The geometric midpoint of `0.68` and `1.35` is `0.9581`, matching `HR 0.96` at two decimal places, and the implied Wald p-value (`0.814`) agrees with printed `p=0.81`. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five checks test deterministic identities: Table 1–4 sums and percentages, exact two-sided Fisher p-values across all 22 rows of Table 4, and log-scale symmetry of the Cox/log-rank hazard ratio. In an independent scan of all 22 rows of Table 4, every row sum, percentage, and Fisher exact p-value matched the printed values within rounding tolerance.

## Falsification Checks & Alternative Explanations

In Table 1, one rifampicin participant withdrew immediately after randomisation without baseline forms, so asterisked rows use `n=369` (`757` total); in Table 3, the Endpoint Review Committee subsection sums (`1+17+3=21`, `0+3+4=7`, `3+38+7=48`, `1+24+6=31`, `1+21+10=32`, `3+18+15=36`) match the printed totals because "Death a consequence of late presentation" is a non-exclusive attribute rather than a fourth partition row. In Statistical analysis, the protocol amendment changing 14-day mortality from co-primary to secondary outcome and revising target sample size from 940 to 770 is explicitly disclosed.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict applies strictly to the five verified deterministic checks and full Table 4 Fisher-exact scan on the JATS XML. Competing-risks regression models, laboratory curves in the appendix, and the ISRCTN registry page were not inspected.
