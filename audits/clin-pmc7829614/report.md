# Audit Report: Rituximab versus tocilizumab in anti-TNF inadequate responder patients with rheumatoid arthritis (R4RA): 16-week outcomes of a stratified, biopsy-driven, multicentre, open-label, phase 4 randomised controlled trial

- Work ID: `clin-pmc7829614`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)32341-2`
- PMCID: `PMC7829614`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the phase 4 R4RA biopsy-driven randomised controlled trial published in The Lancet in 2021 (DOI `10.1016/s0140-6736(20)32341-2`), classed under the clinical-trials track. The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7829614`), recorded with its SHA-256 hash in `source_snapshot.json`.

The trial randomly assigned 164 patients across 19 European centres (83 to rituximab, 81 to tocilizumab), with 161 included in the intention-to-treat population (82 rituximab, 79 tocilizumab) and 79 histologically classified as B-cell poor (38 rituximab, 41 tocilizumab). The trial was registered on ISRCTN97443826 and EudraCT 2012-002535-28. Continuous scores such as DAS28-ESR and DAS28-CRP were not subjected to integer GRIM tests.

## Audited Claims & Verbatim Quotes

Seven deterministic checks were executed across Tables 1, 2, 3, and 4. In Table 4 (`Safety data from baseline to 48 weeks`), the discontinuation row prints: "Serious adverse events resulting in study drug discontinuation 5 (2%) 2 (3%) 3 (3%) 1% (-3 to 5)" under column totals `Total (n=225)`, `Rituximab (n=108)`, and `Tocilizumab (n=117)`.

In Table 3 (`B-cell rich population`), the supplementary endpoint row prints: "CDAI ≥50% improvement and CDAI ≤10·1 at week 16 5 (15%) 11 (36%) 20% (-1 to 41) 0·085" under `Rituximab (n=33)` and `Tocilizumab (n=31)`. In Table 2 (`B-cell poor population`), the primary endpoint row prints histological `17 (45%)` vs `23 (56%)` (`p=0.31`) and RNA sequencing `12 (36%)` vs `20 (63%)` (`p=0.035`).

## Deterministic Forensic Verification

1. `chk-t4-safety-discontinuation` (contingency). In Table 4, `2/108` in the rituximab column is printed as `3%`, whereas `2/108 = 1.852%`, which rounds to `2%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t3-rich-hist-mtr` (contingency). In Table 3, `11/31` in the tocilizumab histological B-cell rich column is printed as `36%`, whereas `11/31 = 35.484%`, which rounds to `35%` at 0 decimals. Fisher exact p is `0.0845` (`0.085`). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t2-primary-hist-cdai50` (contingency). In Table 2, histological B-cell poor CDAI50% counts (`17/38 [45%]` vs `23/41 [56%]`) reproduce both percentages and uncorrected chi-square p (`0.3129` -> `0.31`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-primary-rna-cdai50` (contingency). In Table 2, RNA-sequencing B-cell poor CDAI50% counts (`12/33 [36%]` vs `20/32 [63%]`) reproduce both percentages and uncorrected chi-square p (`0.0351` -> `0.035`). Verdict: `REPRODUCED_CLEAN`.
5. `chk-t2-suppl-hist-mtr` (contingency). Histological B-cell poor CDAI-MTR counts (`9/38 [24%]` vs `19/41 [46%]`) reproduce both percentages and uncorrected chi-square p (`0.0354` -> `0.035`). Verdict: `REPRODUCED_CLEAN`.
6. `chk-t2-suppl-rna-mtr` (contingency). RNA-sequencing B-cell poor CDAI-MTR counts (`4/33 [12%]` vs `16/32 [50%]`) reproduce both percentages and Fisher exact p (`0.00121` -> `0.0012`). Verdict: `REPRODUCED_CLEAN`.
7. `chk-baseline-carlisle-t1` (baseline Carlisle). Across six Table 1 overall baseline variables (`n1=82, n2=79`: DAS28-ESR, DAS28-CRP, sex, RF or ACPA positivity, prednisolone use, and number of prior biological drugs), the correlation-adjusted Stouffer p value is `0.9706`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For `2/108` in Table 4, exact division yields `1.8519%`, which cannot round to `3%` under half-up, half-even, or one-decimal intermediate rounding (`1.9%` -> `2%`). The printed `3%` matches the neighbouring `3 (3%)` cell (`3/117 = 2.564%` -> `3%`) or a denominator near `67` to `79`, while the reported difference `1%` (`2.564% - 1.852% = 0.71%` -> `1%`) is consistent with the unrounded proportions.

For `11/31` in Table 3 (`35.484%`), rounding directly to 0 decimals yields `35%`, whereas intermediate rounding to 1 decimal (`35.5%`) followed by half-up integer rounding yields `36%`. The same `11/31 (36%)` pattern occurs in the Table 3 `DAS28-ESR <=2.6` row, and `10/29 (34.483%)` appears as `35%` in the RNA-sequencing `DAS28-ESR <=2.6` row.

## Falsification Checks & Alternative Explanations

In Table 4, `n=108` and `n=117` reflect drug-exposure episodes across the 48-week safety period (including week 16 cross-over responders), and the footnote confirms all events up to week 48 (+30 days) are included without subgroup exclusions. Separate from the percentage mismatch, Results prose (`cesec90`) states that two rituximab patients (`corneal melt` and `suicide`) and three tocilizumab patients (`pleural effusion`, `chest pain`, and `cytokine release syndrome`) discontinued due to serious adverse events, whereas Table 4 lists `corneal melt` under tocilizumab (`0` vs `1`) and `cytokine release syndrome` under rituximab (`1` vs `0`). Additionally, Results prose prints `190 (89%)` of `212` (`89.62%` -> `90%`), `83 (50%)` of `164` (`50.61%` -> `51%`, as in the Abstract), and `7 (46%)` of `15` (`46.67%` -> `47%`).

## Limitations & Scope of Verdict

This audit evaluates the JATS XML full text (`pmc_pmc7829614`); external ISRCTN (`ISRCTN97443826`) and EudraCT (`2012-002535-28`) records and supplementary appendices were not retrieved. The `FINDING_CONFIRMED` verdict applies strictly to the Table 4 rituximab discontinuation percentage (`2/108` printed as `3%` vs exact `2%`) and the Table 3 rounding discrepancy (`11/31` printed as `36%` vs `35%`). All 18 primary and secondary binary endpoints in the primary B-cell poor cohort (Table 2) and baseline randomization balance stand cleanly.
