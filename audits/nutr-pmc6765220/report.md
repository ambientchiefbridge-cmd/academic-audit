# Audit Report: Viral bronchiolitis

- Work ID: `nutr-pmc6765220`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)30951-5`
- PMCID: `PMC6765220`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is *The Lancet* clinical Seminar reviewing the epidemiology, diagnosis, management, and prognosis of acute viral bronchiolitis (2017; DOI `10.1016/s0140-6736(16)30951-5`, PMCID `PMC6765220`). The canonical source anchor is the full-text JATS XML (`pmc_pmc6765220`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov identifier applies because this work is an invited narrative review article (`cesec200`) rather than a primary trial.

Although the Seminar is primarily clinical synthesis (`table` compares international clinical practice guidelines qualitatively), it quotes exact trial, meta-analysis, and cohort statistics in the Imaging (`cesec80`), Nebulised hypertonic saline (`cesec130`), Corticosteroids (`cesec140`), and Prognosis (`cesec180`) sections that are directly testable via deterministic verifiers.

## Audited Claims & Verbatim Quotes

Four deterministic checks verify printed ratio CIs, NHST Z-statistics, and cohort proportions:

1. Hypertonic saline meta-analysis RR (`cesec130`): `"In seven trials, hypertonic saline reduced the risk of admission to hospital by 20% (risk ratio 0·8; 95% CI 0·67-0·96) compared with 0·9% saline."`
2. Corticosteroids Cochrane review Z-tests (`cesec140`): `"Test for heterogeneity in studies assessing admission at day 1 demonstrated very low inconsistency between the ten studies ( I 2 =0%; p=0·55) and the summary effect was not significant ( Z =1·05; p=0·30), and studies assessing admission at day 7 demonstrated low inconsistency between the six studies ( I 2 =32%; p=0·21) and the summary effect was not significant ( Z =1·38; p=0·17)."`
3. Taiwan asthma prognosis cohort counts and HR (`cesec180`): `"A large study from Taiwan that followed up 1981 children admitted with bronchiolitis before age 3 years found that by age 10 years, 351 (17·7%) of 1981 children with bronchiolitis had a diagnosis of asthma compared with 2159 (11·7%) of 18 527 controls (hazard ratio 1·58; 95% CI 1·41-1·71)."`
4. Search strategy scope (`cesec200`): `"We searched the Cochrane Collaboration Library for systematic reviews and PubMed for scientific articles in English only from Jan 1, 2005, to Jan 31, 2016"`

## Deterministic Forensic Verification

1. `chk-hypertonic-saline-rr-ci` (`table_ratio_and_subgroup`): For the seven-trial pooled risk reduction of hospital admission (`RR 0.8`, `95% CI 0.67–0.96`), the geometric midpoint of the bounds is `0.8020` (`asymmetry z = 0.0272`), matching `0.8` cleanly. Verdict: `REPRODUCED_CLEAN`.
2. `chk-cochrane-day7-nhst` (`nhst`): In the Cochrane corticosteroid outpatient meta-analysis (`cesec140`), `Z = 1.38` yields a two-tailed `p = 0.1676`, matching the printed `p = 0.17` exactly. Likewise, the Day 1 summary effect (`Z = 1.05`) yields `p = 0.2937`, matching `p = 0.3` in prose (rounding within `0.006` of `p = 0.30` in Figure 4's caption). Verdict: `REPRODUCED_CLEAN`.
3. `chk-taiwan-asthma-contingency` (`contingency`): In the Taiwan cohort (`cesec180`), `351` of `1981` bronchiolitis cases (`17.72%`) and `2159` of `18 527` controls (`11.65%`) developed asthma by age `10`, matching the printed `17.7%` and `11.7%` (`chi2 p < 0.0001`). Verdict: `REPRODUCED_CLEAN`.
4. `chk-taiwan-asthma-hr-ci` (`table_ratio_and_subgroup`): The printed `hazard ratio 1.58 (95% CI 1.41–1.71)` yields a log-scale midpoint of `1.553` (`asymmetry z = 0.353`), remaining symmetric well within statistical tolerance. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

We also evaluated other cited counts and intervals in the Seminar (not counted separately): in `cesec80`, `17 (7%) of 246` equals `6.91%` (`7%`); in `cesec180`, `18 (39%) of 46` equals `39.13%` (`39%`) and `8 (9%) of 92` equals `8.70%` (`9%`); and in `cesec130`, mean difference bounds around `-0.45 (-0.82 to -0.08; p=0.01)` and `-0.36 (-0.50 to -0.22; p<0.001)` are exact arithmetic midpoints (`-0.45` and `-0.36`).

## Falsification Checks & Alternative Explanations

We checked whether any cited Z-statistic (`1.05`, `1.38`) or ratio (`RR 0.8`, `HR 1.58`) reflected one-sided vs two-sided conventions or non-Wald confidence bounds. Two-sided normal P values and symmetric log-scale bounds reconcile all audited statistics directly without alternative distributional assumptions.

## Limitations & Scope of Verdict

This audit assesses only the quantitative statistics reprinted inside the JATS XML text of this Seminar; it does not retrieve or audit primary source datasets from the cited meta-analyses (`91`, `92`, `96`) or cohort studies (`115`, `118`). Within these boundaries, all tested ratios, contingency proportions, and NHST Z-tests reproduce cleanly.
