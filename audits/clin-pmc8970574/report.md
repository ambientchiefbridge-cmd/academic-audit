# Audit Report: Efficacy, safety, and immunogenicity of the DNA SARS-CoV-2 vaccine (ZyCoV-D): the interim efficacy results of a phase 3, randomised, double-blind, placebo-controlled study in India

- Work ID: `clin-pmc8970574`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)00151-9`
- PMCID: `PMC8970574`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the phase 3 interim efficacy and safety report of the ZyCoV-D DNA SARS-CoV-2 vaccine published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)00151-9`, PMCID `PMC8970574`, cited 282 times). The canonical source anchor is the JATS full-text XML (`pmc_pmc8970574`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial is registered with Clinical Trial Registry India (`CTRI/2021/01/030416`).

Values in this section are printed unless labelled otherwise. Between Jan 16 and June 23, 2021, 33 194 individuals were screened and 27 703 were randomly assigned 1:1 to ZyCoV-D (n=13 851) or placebo (n=13 852). The per-protocol efficacy analysis included 12 350 ZyCoV-D and 12 320 placebo recipients with 20 vs 61 COVID-19 cases (vaccine efficacy 66.6%, 95% CI 47.6–80.7). The JATS file contains four tables and four figures. No figure image or supplementary appendix file was read.

## Audited Claims & Verbatim Quotes

Five claims across Table 1, Table 3, and the Results safety prose were audited against verbatim JATS locators stored in `proof.json`. In Table 1, antibody-test status reads `"Participant test for detection of antibody performed No NA 2 (0·01%) 2 (0·01%) Yes 12 043 (86·95%) 12 020 (86·77%) 24 063 (86·86%) Missing 1808 (13·05%) 1803 (13·21%) 3638 (13·13%)"`. In Results, dose-3 solicited adverse events read `"possibly related (test group; dose 1: 118 [37·70%], dose 2: 56 [32·94%], dose 3: 35 [17·86%], placebo group; dose 1: 118 [37·58%], dose 2: 75 [41·21%], dose 3: 29 [23·39%])"`. In Table 3, neutralising-antibody seroconversion reads `"Day 84 No 6 (12·00%) 27 (57·45%) .. Yes 44 (88·00%) 20 (42·55%) <0·0001"` and `"Day 56 No 12 (24·00%) 25 (53·19%) .. Yes 38 (76·00%) 22 (46·81)% 0·0031"`. In Table 1, age reads `"Mean (SD) 36·4 (13·83) 36·6 (13·76) 36·5 (13·79)"`.

## Deterministic Forensic Verification

Five deterministic checks were run: two confirmed arithmetic discrepancies (`CONTINGENCY_MARGIN_IMPOSSIBILITY`) and three returned `REPRODUCED_CLEAN`.

1. `chk-t1-antibody-missing` (`contingency`). In Table 1 (`Participant test for detection of antibody performed`), placebo counts `2 + 12 020 + 1803` sum to `13 825` rather than `13 852` (a 27-participant deficit), the `Missing` row counts `1808 + 1803` sum to `3611` rather than the printed `3638` (also a 27-participant deficit), and `1803 / 13 852` equals `13.016%` rather than the printed `13.21%`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-dose3-possibly-related` (`contingency`). For ZyCoV-D dose-3 solicited adverse events (`140` total events), `35 / 140` equals `25.00%` rather than the printed `17.86%`, whereas sibling dose-3 categories (`37/140 = 26.43%` probably related, `50/140 = 35.71%` definitely related) match denominator `140`. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-t3-seroconv-d84` (`contingency`). Table 3 Day 84 seroconversion (`44/50 = 88.00%` vs `20/47 = 42.55%`) yields uncorrected chi-square `22.24`, `p = 0.0000024`, consistent with printed `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-seroconv-d56` (`contingency`). Table 3 Day 56 seroconversion (`38/50 = 76.00%` vs `22/47 = 46.81%`) yields uncorrected chi-square `8.726`, `p = 0.00314`, matching printed `p = 0.0031`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t1-age-conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). Combining ZyCoV-D (`n=13 851, 36.4, SD 13.83`) and placebo (`n=13 852, 36.6, SD 13.76`) reproduces overall mean `36.500` and ANOVA pooled SD `13.795` (printed `36.5 [13.79]`). Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 1, substituting `1830` (a two-digit transposition of `1803`) simultaneously resolves all three constraints: `2 + 12 020 + 1830 = 13 852`, `1808 + 1830 = 3638`, and `1830 / 13 852 = 13.211%` (matching `13.21%`). In Results, `17.86%` of `140` dose-3 events corresponds to `25 / 140 = 17.857%`, whereas `35 / 140 = 25.00%` (`35` vs `25` is a single-digit discrepancy).

## Falsification Checks & Alternative Explanations

An alternative denominator of `13 649` (`1803 / 13 649 = 13.210%`) for placebo missing antibody tests would contradict the printed `12 020 / 13 852 = 86.774%` and `2 / 13 852 = 0.014%` on the same variable and leaves the `3638` overall missing total (`1808 + 1803 = 3611`) unexplained. Similarly, `140` events for ZyCoV-D dose 3 is explicitly stated in the preceding sentence and confirmed by `37/140 = 26.43%` and `50/140 = 35.71%`.

An uncounted prose-versus-table discrepancy was also observed: Results prose describes Day 84 placebo PRNT50 GMT as `30.40 (16.35–56.53)` and GMFR as `5.74 (3.14–10.48)` while citing Table 4, whereas Table 4 prints `26.99 (14.48–50.32)` and `5.40 (2.90–10.06)`.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies to the Table 1 digit transposition (`1803` vs `1830`), the dose-3 solicited adverse-event percentage mismatch (`35 [17.86%]` of `140`), and the noted Day 84 placebo PRNT50 prose-versus-table discrepancy. The primary vaccine efficacy estimate (`66.6%`) and Table 3 neutralising-antibody seroconversion comparisons remain intact. Registry record `CTRI/2021/01/030416` was not cached as JSON.
