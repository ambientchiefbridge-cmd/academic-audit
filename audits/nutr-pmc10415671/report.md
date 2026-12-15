# Audit Report: The risk of sexual transmission of HIV in individuals with low-level HIV viraemia: a systematic review

- Work ID: `nutr-pmc10415671`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(23)00877-2`
- PMCID: `PMC10415671`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the 2023 systematic review by Broyles and colleagues in The Lancet evaluating sexual HIV transmission at low-level viraemia (DOI 10.1016/s0140-6736(23)00877-2, PMCID PMC10415671). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc10415671`), hashed in `source_snapshot.json`.

Because the systematic review synthesizes descriptive study counts, proportions, and individual transmission events rather than pooling a frequentist meta-analysis effect size, verification focuses on PRISMA selection arithmetic, cohort couple totals across Table 1, and in-text proportion checks.

## Audited Claims & Verbatim Quotes

Three deterministic checks anchor to verbatim XML quotes in `proof.json`: (1) PRISMA study selection in Results (`cesec80`), where 241 initial records yielded 31 included studies after excluding 174 studies lacking comparator/threshold evaluations and 36 studies for other criteria; (2) HPTN 052 treatment-failure counts ("45 (5%) of the 886 participants in the early-ART group and five (3%) of the 184 participants in the delayed-ART group"); and (3) total serodiscordant couple counts ("7762 serodiscordant couples") across the eight studies in Table 1.

## Deterministic Forensic Verification

All three kernel checks returned clean results:

1. `chk-prisma-screening-241` (contingency): The 31 included studies, 174 excluded studies lacking low-level viraemia evaluation, and 36 studies excluded for other criteria sum exactly to 241 (`31 + 174 + 36 = 241`).
2. `chk-hptn052-failure-pct` (contingency): HPTN 052 failure proportions compute to `5·08%` (`45/886`, rounded to `5%`) and `2·72%` (`5/184`, rounded to `3%`), matching the printed whole percentages.
3. `chk-couples-conservation-7762` (economics_forensics, cross_table_sample_conservation): The eight Table 1 study couple counts (`358 + 1763 + 1022 + 1573 + 415 + 1166 + 972 + 493`) sum to `7762`, matching the Abstract and Results text with zero discrepancy.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We additionally verified every study-level count and proportion reported in the Results narrative against Table 1. In the Abstract's reference to four prospective studies with transmission events, the total of 323 events reconciles exactly to the sum of linked transmissions in Cohen et al. (`46`), Fideli et al. (`129`), Mujugira et al. (`55 + 3 = 58`), and Quinn et al. (`90`), where `46 + 129 + 58 + 90 = 323`. Within HPTN 052, `3 + 43 = 46` linked infections matches Table 1. In the Rakai study, `5/90 = 5·56%` rounds to `6%`; in the Zambia nested case-control study, `96/104 = 92·31%` rounds to `92%`; and in the Thailand cross-sectional study, `218/493 = 44·22%` rounds to `44%`. All reported integer percentages match standard rounding rules without ambiguity.

## Falsification Checks & Alternative Explanations

Notice that the Abstract states "244 studies were identified and eight were included in the analysis," whereas the Results section states "The initial search for the comprehensive review identified 241 potential studies... Content experts and citation review identified three additional papers... A total of eight papers... were included." Adding the three content-expert papers (`241 + 3 = 244`) reconciles the Abstract's `244` count to the Results flow (`31` original review studies, of which 7 addressed HIV transmission and 2 were vertical transmission leaving `5` sexual-transmission studies, plus `3` added studies = `8` included papers). No discrepancy remains.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the screening flow arithmetic, couple-count conservation across Table 1, and in-text study percentages within the JATS XML. It does not independently verify primary study extractions against the eight underlying source publications or inspect the supplementary PRISMA checklist PDF.
