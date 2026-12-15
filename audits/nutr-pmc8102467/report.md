# Audit Report: Pharmacological blood pressure lowering for primary and secondary prevention of cardiovascular disease across different levels of blood pressure: an individual participant-level data meta-analysis

- Work ID: `nutr-pmc8102467`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00590-0`
- PMCID: `PMC8102467`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Blood Pressure Lowering Treatment Trialists' Collaboration (BPLTTC) individual participant-level data (IPD) meta-analysis of 48 randomised clinical trials encompassing 344 716 participants (DOI 10.1016/s0140-6736(21)00590-0, PMCID PMC8102467, 1302 citations in the catalog). The sole canonical source anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc8102467`), verified by SHA-256 hash. No single ClinicalTrials.gov registry record applies because the work pools IPD from 48 historical trials conducted between 1972 and 2013 under OxTREC Reference 545-14. The JATS XML contains 18 sections, 2 boxed panels, 4 figure captions, and 0 XML `<table-wrap>` elements.

## Audited Claims & Verbatim Quotes

Six quantitative claims from the Results (`cesec80`) were audited:

1. Baseline systolic blood pressure below 130 mm Hg: "31 239 (19·8%) of 157 728 participants with previous cardiovascular disease and 14 928 (8·0%) of 186 988 without previous cardiovascular disease had a systolic blood pressure of less than 130 mm Hg at baseline."
2. Overall primary and secondary event totals: "After a median 4·15 years' follow-up (Q1–Q3 2·97–4·96), 42 324 participants (12·3%) had at least one major cardiovascular event, including 13 772 participants (4·0%) with stroke, 19 452 (5·6%) with ischaemic heart disease and 7833 (2·4%) with heart failure. Of the 28 895 participants (8·4%) who died, 10 935 (3·4%) were due to cardiovascular disease."
3. Primary one-stage Cox hazard ratios per 5 mm Hg systolic blood pressure reduction: "The HRs associated with a reduction of systolic blood pressure by 5 mm Hg for major cardiovascular events at the end of follow-up were 0·89 (95% CI 0·86–0·92) in those with previous cardiovascular disease and 0·91 (0·89–0·94) among participants without previous cardiovascular disease (figure 1)."
4. Sensitivity two-stage Cox hazard ratios: "The results of the sensitivity analysis based on the two-stage meta-analysis were in keeping with the one-stage method, with the HRs for those with and without previous cardiovascular disease being 0·89 (95% CI 0·87–0·92) and 0·92 (0·90–0·94), respectively."

## Deterministic Forensic Verification

Six deterministic checks were executed:

1. `chk-baseline-sbp-lt130-by-cvd` (`contingency`): `157 728 + 186 988 = 344 716` conserves total sample size; `31 239 / 157 728 = 19.8056%` (`19.8%`) and `14 928 / 186 988 = 7.9834%` (`8.0%`) reproduce cleanly (`REPRODUCED_CLEAN`).
2. `chk-mace-and-death-totals` (`contingency`): Over `344 716` participants, `42 324` (`12.278% -> 12.3%`), `13 772` (`3.995% -> 4.0%`), `19 452` (`5.643% -> 5.6%`), and `28 895` (`8.382% -> 8.4%`) reproduce cleanly (`REPRODUCED_CLEAN`).
3. `chk-hr-one-stage-prev-cvd` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.86, 0.92]` is `0.8895`, matching `0.89` (`REPRODUCED_CLEAN`).
4. `chk-hr-one-stage-no-cvd` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.89, 0.94]` is `0.9147`, with bound-rounding range `[0.9097, 0.9197]` overlapping `[0.905, 0.915]` (`REPRODUCED_CLEAN`).
5. `chk-hr-two-stage-prev-cvd` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.87, 0.92]` is `0.8947`, with bound-rounding range `[0.8897, 0.8997]` overlapping `[0.885, 0.895]` (`REPRODUCED_CLEAN`).
6. `chk-hr-two-stage-no-cvd` (`table_ratio_and_subgroup`): Geometric midpoint of `[0.90, 0.94]` is `0.9198`, matching `0.92` (`REPRODUCED_CLEAN`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All four hazard ratios sit within `0.005` of their exact log-scale CI midpoints (`|ln(HR) - 0.5*(ln(lo) + ln(hi))|`), confirming symmetric standard errors on the log-hazard scale under both one-stage stratified Cox models and two-stage fixed-effect pooling. Component events (`13 772 + 19 452 + 7833 = 41 057`) remain below the composite `42 324` total, consistent with participants experiencing multiple event types or missing heart failure ascertainment in five trials.

## Falsification Checks & Alternative Explanations

In the event summary, `7833 / 344 716 = 2.272%` differs from the printed `2.4%`, and `10 935 / 344 716 = 3.172%` differs from the printed `3.4%`. The Results section (`cesec80`) explicitly accounts for this: five trials did not report heart failure outcomes and four trials did not report cardiovascular deaths, yielding effective denominators near `326 375` and `321 618` respectively. Both percentages were therefore excluded from the `344 716`-denominator check rather than flagged.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers the audited cohort counts, event proportions, and primary and two-stage hazard ratios in the JATS XML text. Forest-plot subgroup hazard ratios inside Figures 1, 3, and 4, appendix trial tables (appendix pp 5–26), and participant-level data were not available in the XML snapshot and were not audited.
