# Audit Report: Comparison of amitriptyline supplemented with pregabalin, pregabalin supplemented with amitriptyline, and duloxetine supplemented with pregabalin for the treatment of diabetic peripheral neuropathic pain (OPTION-DM): a multicentre, double-blind, randomised crossover trial

- Work ID: `clin-pmc9418415`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(22)01472-6`
- PMCID: `PMC9418415`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the OPTION-DM multicentre, double-blind, randomised crossover trial published in The Lancet in 2022 (DOI `10.1016/s0140-6736(22)01472-6`, PMCID `PMC9418415`, cited 283 times). The canonical source anchor is the JATS full-text XML (`pmc_pmc9418415`), recorded with its SHA-256 digest in `source_snapshot.json`. The trial is registered at ISRCTN (`ISRCTN17545443`) and EudraCT (`2016-003146-89`).

Values in this section are printed unless labelled otherwise. Between Nov 14, 2017, and July 29, 2019, 252 patients were screened, 140 were randomly assigned across six treatment sequences, and 130 were included in the intention-to-treat analysis (77 completers and 53 non-completers). Across pathways, 104 started amitriptyline supplemented with pregabalin (A-P), 100 started duloxetine supplemented with pregabalin (D-P), and 107 started pregabalin supplemented with amitriptyline (P-A). The JATS file contains four tables and two figures. No figure image or supplementary appendix page was read.

## Audited Claims & Verbatim Quotes

Five claims across Table 1, Table 2, and Table 4 were audited against verbatim JATS locators stored in `proof.json`. In Table 1, sex counts read `"Female 22 (29%) 12 (23%) 34 (26%) Male 55 (71%) 41 (77%) 96 (74%)"`; glycated haemoglobin reads `"HbA 1c , mmol/mol 65·4 (13·2) 68·4 (17·2) 66·6 (15·0)"`; and baseline pain reads `"NRS pain * 6·7 (1·5) 6·5 (1·4) 6·6 (1·5)"`. In Table 2, week-16 responder proportions (>30% pain reduction) read `"68 (65%) 68 (68%) 68 (64%)"`. In Table 4, monotherapy dry-mouth adverse events read `"Dry mouth 22 (21%) 5 (5%) 10 (9%) 0·036"`.

## Deterministic Forensic Verification

Five deterministic checks were run and all five returned `REPRODUCED_CLEAN`.

1. `chk-t1-sex-by-completion` (`contingency`). Sex counts across completers (22 + 55 = 77) and non-completers (12 + 41 = 53) sum to 34 female (26%), 96 male (74%), and 130 total participants, with all subgroup percentages (29%, 71%, 23%, 77%) reproducing at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-hba1c-conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). Combining completers (`n=77, mean=65.4, sd=13.2`) and non-completers (`n=53, mean=68.4, sd=17.2`) yields a weighted mean of `66.623` mmol/mol (printed `66.6`) and an ANOVA within-plus-between pooled SD of `14.99` mmol/mol (printed `15.0`). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-nrs-conservation` (`table_ratio_and_subgroup`, mode `subgroup_weighted_mean_conservation`). Combining completers (`n=77, mean=6.7, sd=1.5`) and non-completers (`n=53, mean=6.5, sd=1.4`) yields a weighted mean of `6.618` (printed `6.6`) and an ANOVA pooled SD of `1.46` (within rounding/tolerance of printed `1.5`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t2-wk16-responders` (`contingency`). Under the disclosed non-responder imputation denominator (`104, 100, 107`), `68/104 = 65.38%`, `68/100 = 68.00%`, and `68/107 = 63.55%` match the printed `65%`, `68%`, and `64%`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-dry-mouth` (`contingency`). Monotherapy dry-mouth counts (`22/104 = 21.15%`, `5/100 = 5.00%`, `10/107 = 9.35%`) reproduce the printed `21%`, `5%`, and `9%`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how Table 1 subgroup weighted means and ANOVA pooled SDs conserve exactly across completers (`n=77`) and non-completers (`n=53`), and how Table 2 and Table 4 counts conserve against intention-to-treat pathway denominators (`104, 100, 107`). Other continuous variables in Table 1 (`BMI 31.7` and `duration of diabetes 14.9 vs 15.6 -> 15.1` and `duration of neuropathic pain 4.8 vs 5.0 -> 4.9`) also lie within maximum one-decimal rounding bounds (`0.085 <= 0.10`).

## Falsification Checks & Alternative Explanations

In Table 2, the week-6 mean NRS pain (`3.8, 3.9, 4.1`) subtracted from baseline (`6.6`) does not equal the printed change from baseline (`2.9, 2.8, 2.5`) by `0.1` in the first two arms. The Table 2 `Participants` row explains this: week-6 averages are computed over `100, 95, 104` participants with diary entries rather than all `130` at baseline. Similarly, the pairwise contrast `P-A vs A-P` at week 6 prints `0.3 (-0.1 to 0.8), p=0.049`; because Table 2 reports Bonferroni-adjusted `98.3%` confidence intervals (`alpha = 0.05/3 = 0.0167`), a `98.3%` interval crossing zero alongside `p = 0.049` is mathematically consistent.

## Limitations & Scope of Verdict

The `REPRODUCED_CLEAN` verdict applies to the five checked Table 1, Table 2, and Table 4 quantities. Mixed-effects crossover regression models, multiple-imputation sensitivity analyses, and supplementary appendix tables were not recomputed from patient-level data. Prospective registration at ISRCTN (`ISRCTN17545443`) and EudraCT (`2016-003146-89`) is noted without a cached registry JSON file.
