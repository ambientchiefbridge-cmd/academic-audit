# Audit Report: Haemorrhoidal artery ligation versus rubber band ligation for the management of symptomatic second-degree and third-degree haemorrhoids (HubBLe): a multicentre, open-label, randomised controlled trial

- Work ID: `clin-pmc4956910`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)30584-0`
- PMCID: `PMC4956910`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the HubBLe multicentre open-label randomised controlled trial (ISRCTN41394716) comparing haemorrhoidal artery ligation (HAL, n=161 analysed) against rubber band ligation (RBL, n=176 analysed) for symptomatic grade II and III haemorrhoids. The paper notes an online correction dated July 21, 2016. The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4956910`), recorded with its SHA-256 digest in `source_snapshot.json`. All checks rely on the XML text and Tables 1 to 4.

## Audited Claims & Verbatim Quotes

Five claims were verified from the XML:

1. Table 1 (`tbl1`) prints previous treatment status under RBL (n=176) and HAL (n=161) as "Previous treatment No (%) 124 (70%) 124 (70%) Yes (%) 52 (30%) 36 (22%) Missing 0 1 (0·6%)".
2. Table 2 (`tbl2`) prints "Self-reported recurrence 37/130 (29% † ) 34/124 (29% † )", with footnote dagger stating "Denominator is the number of patients returning the questionnaire (or form)."
3. Results (`cesec90`) states for the Vaizey faecal incontinence score: "The improvement was maintained at 1 year, with a difference of 0·5 (95% CI -0·7 to -1·8; p=0·38)."
4. Results (`cesec90`) reports the primary 12-month recurrence outcome as "adjusted odds ratio [aOR] 2·23, 95% CI 1·42-3·51, ICC=0·000; p=0·0005".
5. Table 4 (`tbl4`) reports the cost difference as "1027 (124) 782-1272 <0·0001".

## Deterministic Forensic Verification

Five deterministic checks were executed:

1. `chk-t1-prev-tx-hal` (`contingency`): In the HAL group (n=161), 124 + 36 + 1 = 161, and 36/161 = 22.36% (22%) and 1/161 = 0.62% (0.6%). However, 124/161 = 77.02% (rounds to 77%), contradicting the printed 70% (which corresponds to 124/176 = 70.45% in the RBL column). Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-t2-self-reported-rec` (`contingency`): Under the explicitly printed fractions, 37/130 = 28.46% (rounds to 28%) and 34/124 = 27.42% (rounds to 27%), contradicting the printed 29% in both columns. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
3. `chk-vaizey-1y-ci` (`regression_consistency`): The printed difference of 0.5 (95% CI -0.7 to -1.8) has an inverted interval (-0.7 > -1.8) and places the positive point estimate 0.5 outside [-1.8, -0.7]. Verdict: `REGRESSION_CI_STAT_IMPOSSIBILITY`.
4. `chk-primary-rec-or` (`table_ratio_and_subgroup`): The primary recurrence aOR 2.23 (95% CI 1.42-3.51) yields a log-scale midpoint of 2.233 (asymmetry z = 0.0049) and implied Wald p = 0.00049 against printed p = 0.0005. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-cost-diff` (`regression_consistency`): The mean cost difference £1027 (SE £124) implies a 95% t-interval of [783.1, 1270.9], matching the printed 782-1272. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each confirmed error has an identifiable arithmetic mechanism. In Table 1, both arms have the identical numerator 124 for no previous treatment, and 124/176 = 70% was duplicated into the HAL column instead of recomputing 124/161 = 77%. In Results, replacing the second minus sign in "-0.7 to -1.8" with "+1.8" produces a symmetric interval [-0.7, +1.8] whose midpoint is 0.55, consistent with the printed difference 0.5 and p=0.38. In Table 2, 29% for 34/124 cannot arise from any rounding rule (27.42%); if an earlier questionnaire count of 117 or 118 had been used while the printed denominator was updated to 124, 34/117 = 29.06%, though this cannot be verified from the XML alone.

## Falsification Checks & Alternative Explanations

Table footnotes were inspected for all contingency checks. Table 1 footnote states "Data are n (%) or median (IQR)" without any alternative denominator for HAL previous treatment. Table 2 footnote explicitly specifies that the denominator is the number of patients returning the form, matching the printed /130 and /124 fractions. Several additional uncounted discrepancies were observed in the paper: Table 1 prints RBL BMI SD as "28·0 (557)" against range 17·4-44·9 (missing decimal point for 5·57, as the maximum possible SD on [17.4, 44.9] is 13.75); Table 1 prints RBL same-day treatment as 114 (63%) where 114/176 = 64.77%; and the Research in context panel reports further treatment rates of 31% vs 15% whereas Abstract, Results, and Table 2 report 32% (57/176) vs 14% (23/161).

## Limitations & Scope of Verdict

This audit checks internal consistency of the published JATS XML text and Tables 1 to 4. Individual participant-level records, ISRCTN41394716 records, and the supplementary appendix were not examined. None of the confirmed reporting errors affect the primary 12-month recurrence endpoint, post-procedural pain scores, or cost-effectiveness conclusions.
