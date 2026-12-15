# Audit Report: Effectiveness and cost-effectiveness against malaria of three types of dual-active-ingredient long-lasting insecticidal nets (LLINs) compared with pyrethroid-only LLINs in Tanzania: a four-arm, cluster-randomised trial

- Work ID: `clin-pmc8971961`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)02499-5`
- PMCID: `PMC8971961`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited work is the four-arm, parallel, superiority cluster-randomised trial evaluating three dual-active-ingredient LLINs (pyriproxyfen, chlorfenapyr, and piperonyl butoxide) against pyrethroid-only LLINs in Misungwi district, northwest Tanzania, reported by Mosha and colleagues in The Lancet (DOI `10.1016/s0140-6736(21)02499-5`, 2022). Canonical verification uses the PMC JATS full-text XML (`pmc_pmc8971961`) and the ClinicalTrials.gov APIv2 study record `NCT03554616` (`ctgov_nct03554616`), both hashed in `source_snapshot.json`.

Across 84 clusters (21 per arm) comprising 39 307 households, 147 230 LLINs were distributed between Jan 26 and Jan 28, 2019. Cross-sectional surveys measured malaria infection prevalence by rapid diagnostic test in children aged 6 months to 14 years at baseline (4403 tested) and at 12, 18, and 24 months (4988 tested at 24 months in intention-to-treat analysis). Active case-incidence follow-up accrued 1380.7 to 1398.5 child-years per arm over 2 years.

## Audited Claims & Verbatim Quotes

Four core efficacy, incidence, baseline, and registration claims were anchored in `proof.json`:

1. Primary 24-month malaria prevalence comparison for chlorfenapyr versus pyrethroid-only LLINs in Table 2 (`tbl2`): "24 months 326/1272 (25·6%) 0·45 (0·30–0·67) 0·0001".
2. Overall 24-month clinical malaria incidence comparison for chlorfenapyr versus pyrethroid-only LLINs in Table 3 (`tbl3`): "Overall 327 1394·4 0·23 0·56 (0·37–0·86) 0·0072".
3. Baseline malaria infection prevalence across all four arms in Table 1 (`tbl1`): "Malaria infection prevalence in selected children 519/1130 (45·9%) 516/1118 (46·2%) 469/1099 (42·7%) 444/1056 (42·0%)".
4. Prospective trial registration in the Abstract (`ceab10`): "This study is registered with ClinicalTrials.gov ( NCT03554616 ), and is ongoing but no longer recruiting."

## Deterministic Forensic Verification

All four deterministic checks returned `REPRODUCED_CLEAN`:

1. `chk-tbl2-chlorfenapyr-24m-itt` (`table_ratio_and_subgroup`) verified the primary 24-month chlorfenapyr intention-to-treat adjusted odds ratio (`0.45`, 95% CI `0.30–0.67`, `p = 0.0001`). The log-scale geometric midpoint of `[0.30, 0.67]` is `0.4483` (rounds to `0.45`) and the implied Wald test gives `p = 0.0001`, matching the printed value exactly.
2. `chk-tbl3-chlorfenapyr-overall` (`table_ratio_and_subgroup`) verified the overall 24-month chlorfenapyr adjusted incidence rate ratio (`0.56`, 95% CI `0.37–0.86`, `p = 0.0072`). The geometric midpoint of `[0.37, 0.86]` is `0.5641` (rounds to `0.56`) and the implied Wald p-value is `0.0070`, consistent with the mixed-effects negative binomial regression p-value `0.0072`.
3. `chk-tbl1-baseline-prevalence` (`contingency`) verified all four baseline prevalence numerators, denominators, and one-decimal percentages (`519/1130 = 45.93%`, `516/1118 = 46.15%`, `469/1099 = 42.68%`, `444/1056 = 42.05%`).
4. `chk-registry-nct03554616` (`registry_diff`) verified prospective registration: `NCT03554616` was first submitted on April 26, 2018, 281 days before the Feb 1, 2019 study start date. The registered primary outcome (malaria infection prevalence in children 6 months to 14 years at 24 months) matches the paper's primary outcome, and the registered enrollment of `4200` corresponds to `84` clusters times `50` children per cross-sectional survey (`4988` achieved at 24 months).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

An exhaustive auxiliary scan across every printed ratio, 95% CI, p-value, and `n/N (%)` cell in Tables 1 through 4 confirmed exact internal arithmetic. Across all 45 adjusted odds ratios, incidence rate ratios, and density ratios in Tables 2, 3, and 4, every point estimate fell within `0.017` of its log-scale CI geometric midpoint and every mixed-effects Wald p-value aligned with the printed CI width. In Table 3, crude incidence rates also divide cleanly (`643/1398.5 = 0.4598` -> `0.46`; `327/1394.4 = 0.2345` -> `0.23`).

## Falsification Checks & Alternative Explanations

Three checks for alternative interpretations were evaluated. First, the registry enrollment figure of `4200` versus `4988` children tested at 24 months reflects the protocol sample-size target (`21 clusters x 4 arms x 50 children/cluster = 4200`) relative to actual households randomly sampled with up to two eligible children per household (`4988` at 24 months); this design structure is fully disclosed in Methods. Second, Table 2 defines `p < 0.017` as the Bonferroni-adjusted significance threshold for three pairwise comparisons against the control arm, and the primary chlorfenapyr result (`p = 0.0001`) clears both `0.05` and `0.017`. Third, no percentage mismatch or table margin discrepancy was detected in any `n/N (%)` cell in Tables 1–4.

## Limitations & Scope of Verdict

This audit is limited to deterministic verification of printed summary statistics, ratios, CIs, p-values, and ClinicalTrials.gov metadata in the canonical XML and registry JSON. Individual-level cluster data, cost-effectiveness microsimulation inputs, and supplementary appendix tables (pp 1–20) were not evaluated. Within the audited scope, all quantitative claims and registration records are verified clean.
