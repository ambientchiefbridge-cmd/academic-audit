# Audit Report: Age-specific risks, severity, time course, and outcome of bleeding on long-term antiplatelet treatment after vascular events

- Work ID: `nutr-pmc5537194`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(17)30770-5`
- PMCID: `PMC5537194`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit evaluates the Oxford Vascular Study (OXVASC) prospective cohort report on long-term antiplatelet bleeding risks published in The Lancet (DOI `10.1016/s0140-6736(17)30770-5`, PMCID `PMC5537194`). The canonical source anchor is the full-text JATS XML (`pmc_pmc5537194`), hashed in `source_snapshot.json`.

The study followed 3166 consecutive patients receiving antiplatelet medication after transient ischaemic attack, ischaemic stroke, or myocardial infarction between 2002 and 2012, with follow-up through 2013. The JATS XML contains three tables and three figure entries. Table 1 compares baseline characteristics and 10-year bleeding risks between patients younger than 75 years (`n=1584`) and 75 years or older (`n=1582`). Table 2 reports age-stratified bleeding ascertainment and administrative coding details across four age groups and a Total column. Table 3 reports univariate, age-and-sex-adjusted, and multivariable Cox hazard ratios for major bleeding and major upper gastrointestinal bleeding.

## Audited Claims & Verbatim Quotes

Five deterministic anchors were extracted verbatim from Tables 1, 2, and 3:

1. Table 2 (`tbl2`) row 1 reads: `"Bleeds requiring medical attention 95/856 84/728 149/1005 77/577 405/3116"`.
2. Table 1 (`tbl1`) sex counts read: `"Male 1030 (65%) 687 (43%) NA .. Female 554 (35%) 895 (57%)"`.
3. Table 1 (`tbl1`) post-event antiplatelet counts read: `"Post-event antiplatelet treatment .. .. .. 0·0137 Aspirin-based 1529 (97%) 1498 (95%) NA .. Non-aspirin-based 54 (3%) 82 (5%)"`.
4. Table 1 (`tbl1`) overall bleeding hazard ratio reads: `"All bleeds 179/7545 226/4509 1·76 (1·44–2·14) <0·0001"`.
5. Table 3 (`tbl3`) multivariable age hazard ratio for major bleeds reads: `"Age (per 10 years) 1·68 (1·47–1·93) <0·0001 1·72 (1·50–1·97) <0·0001 1·72 (1·47–2·02) <0·0001"`.

## Deterministic Forensic Verification

1. `chk-t2-bleeds-denominator` (`contingency`): In Table 2 row 1, the four age-stratum fractions are `95/856` (<65 years), `84/728` (65–74 years), `149/1005` (75–84 years), and `77/577` (>=85 years). The event numerators sum to `95 + 84 + 149 + 77 = 405`, matching the printed `405`. However, the four stratum denominators sum to `856 + 728 + 1005 + 577 = 3166`, which equals the 3166-patient cohort (`1584 + 1582`) in Table 1 and Results, whereas the printed Total denominator is `3116`. Using the printed Total `405/3116` yields an implied non-bleeding total of `2711` against the actual row-summed non-bleeding total of `2761`, a 50-patient discrepancy. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t1-sex-by-age` (`contingency`): Sex counts sum to `1584` and `1582` (`3166` total), all four rounded percentages (`65%`, `35%`, `43%`, `57%`) match at zero decimals, and the recomputed chi-square p value (`4.99e-34`) agrees with `<0.0001`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-post-event-antiplatelet` (`contingency`): Treatment counts sum to `1583` (<75 years, 1 missing) and `1580` (>=75 years, 2 missing), all four percentages (`97%`, `3%`, `95%`, `5%`) match, and the uncorrected Pearson chi-square p value is `0.01368`, rounding to the printed `0.0137`. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-all-bleeds-hr` (`table_ratio_and_subgroup`): The geometric midpoint of `1.44` and `2.14` is `1.755`, rounding to `1.76`, with implied Wald `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t3-mv-age-hr` (`table_ratio_and_subgroup`): The geometric midpoint of `1.47` and `2.02` is `1.723`, rounding to `1.72`, with implied Wald `p < 0.0001`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In Table 2, the younger two strata sum to `856 + 728 = 1584`, matching `<75 years (n=1584)` in Table 1, and the older two strata sum to `1005 + 577 = 1582`, matching `>=75 years (n=1582)` in Table 1. That exact correspondence confirms that the four age-band denominators partition all 3166 cohort patients, and the printed `3116` in the Total column reflects a 50-patient transcription or typesetting difference (`3166` versus `3116`, differing only in the tens digit).

A secondary scan across all other Table 2 sub-rows (`314/405`, `197/405`, `73/187`, `114/187`, and the four sub-categories summing to `28 + 25 + 2 + 18 = 73`) found exact numerator, denominator, and percentage agreement across every other row. Similarly, all 22 hazard ratios in Table 1 and all 46 hazard ratios with p values in Table 3 were scanned for log-midpoint symmetry and Wald p-value agreement, with no margin or ratio errors found.

## Falsification Checks & Alternative Explanations

We checked Table 2's footnotes (`*` and `†`) and text for any declared 50-patient exclusion between age-stratified counts and the Total column. The footnotes explain only non-admitted patients (`n=91`) and related-diagnosis coding (`†`), with no exclusion from the `3166` cohort denominator. Results explicitly report `3166 eligible patients` (`1094 + 2072 = 3166`), and Findings likewise report `3166 patients`. No alternative denominator of `3116` appears anywhere else in the text or tables.

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the `405/3116` denominator discrepancy in row 1 of Table 2 (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). Because `405/3116` has no printed percentage and does not enter any Cox regression or risk estimate, the study's main hazard ratios, 10-year bleeding risks, NNT calculations, and clinical conclusions are unaffected by this isolated cell error. Individual-patient time-to-event data from OXVASC are not included in the XML and were not re-estimated.
