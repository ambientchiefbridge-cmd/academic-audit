# Audit Report: An outbreak of severe Kawasaki-like disease at the Italian epicentre of the SARS-CoV-2 epidemic: an observational cohort study

- Work ID: `nutr-pmc7220177`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31103-x`
- PMCID: `PMC7220177`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an observational cohort study in The Lancet (DOI 10.1016/s0140-6736(20)31103-x; PMCID PMC7220177; 2591 citations in OpenAlex) comparing 19 children diagnosed with Kawasaki disease before the SARS-CoV-2 epidemic (group 1, Jan 1, 2015 to Feb 17, 2020) against ten children presenting with Kawasaki-like disease during the local epidemic (group 2, Feb 18 to April 20, 2020) at Hospital Papa Giovanni XXIII in Bergamo, Italy. The canonical source anchor is the NCBI PMC JATS full text (`pmc_pmc7220177`), recorded with its SHA-256 digest in `source_snapshot.json`. No clinical trial registry identifier is present because this is a retrospective observational cohort study.

The JATS XML contains two tables (`tbl1`, individual clinical and laboratory features of the ten group 2 patients; `tbl2`, group 1 versus group 2 comparisons) and one figure. No figure image was read, and all audited values are printed in the JATS XML text and tables.

## Audited Claims & Verbatim Quotes

Five categorical comparisons from Table 2 (`tbl2`) were audited alongside their corresponding sentences in the Abstract and Results (`cesec90`). In Table 2, the adjunctive steroid treatment row reads "Adjunctive steroid treatment 4/19 (16%) 8/10 (80%) 0·0045", and the Results text states "Adjunctive steroid treatment was required in four (16%) of 19 patients in group 1 versus eight (80%) of ten patients in group 2". By contrast, the Abstract Summary states "need for adjunctive steroid treatment (three of 19 vs eight of ten; all p<0·01)". Four sibling Table 2 rows were also checked: sex ("Female 12 3 NA Male 7 7 NA", p=0.13), Kobayashi score >=5 ("2/19 (10%) 7/10 (70%) 0·0021"), abnormal echocardiography ("2/19 (10%) 6/10 (60%) 0·0089"), and inotropes treatment ("0/19 (0%) 2/10 (20%) 0·11").

## Deterministic Forensic Verification

Five `contingency` checks were run against the JATS XML text:

1. `chk-t2-steroid-pct-mismatch` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Using the Table 2 and Results counts `[[4, 15], [8, 2]]` with row totals 19 and 10, `4/19` equals 21.05% (derived), which rounds and truncates to 21% rather than the printed 16% (a 5.05 percentage-point gap). Recomputing the two-sided Fisher exact test on `[[4, 15], [8, 2]]` yields `p = 0.00452`, matching the printed `0.0045`. By contrast, the Abstract count of three of 19 (`3/19 = 15.79%`, rounding to 16%) yields a Fisher exact two-sided `p = 0.00131` against `8/10`.
2. `chk-t2-sex` (`REPRODUCED_CLEAN`). Counts `[[12, 7], [3, 7]]` sum to 19 and 10, and the two-sided Fisher exact test gives `p = 0.1281`, matching the printed `0.13`.
3. `chk-t2-kobayashi` (`REPRODUCED_CLEAN`). Counts `[[2, 17], [7, 3]]` sum to 19 and 10; `7/10` equals 70%, and the two-sided Fisher exact test gives `p = 0.00214`, matching the printed `0.0021`.
4. `chk-t2-echo` (`REPRODUCED_CLEAN`). Counts `[[2, 17], [6, 4]]` sum to 19 and 10; `6/10` equals 60%, and the two-sided Fisher exact test gives `p = 0.00891`, matching the printed `0.0089`.
5. `chk-t2-inotropes` (`REPRODUCED_CLEAN`). Counts `[[0, 19], [2, 8]]` sum to 19 and 10; `0/19` (0%) and `2/10` (20%) match exactly, and the two-sided Fisher exact test gives `p = 0.1108`, matching the printed `0.11`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism linking the three text locations (Abstract, Results, and Table 2) is consistent with a count update from three of 19 to four of 19 that left the percentage and Abstract text unadjusted. Under `3/19`, the rounded percentage is 16% (matching the parenthetical 16% printed in Table 2 and Results), and the Fisher exact test against `8/10` gives `p = 0.00131`. Under `4/19`, the percentage rises to 21.05% (21%), and the Fisher exact test against `8/10` gives `p = 0.00452`, which matches the printed `p = 0.0045` in Table 2 and Results. This leaves the printed `p = 0.0045` tied to `4/19` while the printed `16%` and Abstract `three of 19` match `3/19`.

## Falsification Checks & Alternative Explanations

Rounding and truncation rules were checked across Table 2. For two other group 1 proportions in Table 2, `6/19 (31%)` (`31.58%`) and `2/19 (10%)` (`10.53%`), the printed integers match floor truncation rather than half-up rounding, so those rows were not counted as defects. For `4/19`, however, both floor truncation and half-up rounding yield 21%, never 16%. Alternative denominators were also checked: 16% requires `3/19` (`15.79%`) or `4/25` (`16.0%`), neither of which reconciles with the printed `p = 0.0045` and `N = 19`.

Two additional observations from cross-checking Table 1 against Table 2 were recorded without being counted as kernel defects. First, Patient 1 in Table 1 prints `CRP >=10 mg/dL | Yes (0·9)`, whereas the group 2 mean (SD) CRP in Table 2 is `25 (15·3)` mg/dL; using `0.9` gives a sample mean of `24.0` (SD `16.56`), whereas using `10.9` gives `25.00` (SD `15.26`), consistent with a dropped leading digit `1` in Table 1. Second, Table 2 reports `0/10 (0%)` for group 1 MAS and KDSS (`p = 0.021`, matching Barnard exact `0.02139`), whereas the Abstract reports `zero of 19`.

## Limitations & Scope of Verdict

This audit is limited to the five categorical checks in Table 2 and cross-checks against Table 1, Abstract, and Results in the JATS XML. Continuous t-test comparisons in Table 2 depend on unprinted individual values for group 1 and were not submitted as deterministic checks. The verified `CONTINGENCY_MARGIN_IMPOSSIBILITY` finding does not overturn the study's main clinical conclusion: under both `3/19` (`p = 0.0013`) and `4/19` (`21.1%`, `p = 0.0045`), adjunctive steroid use was substantially higher in group 2 (`8/10`, `80%`), alongside higher incidence, older age at onset, and greater cardiac and inflammatory severity during the Bergamo SARS-CoV-2 outbreak.
