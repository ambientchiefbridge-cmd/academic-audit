# Audit Report: Use of effective contraception following provision of the progestogen-only pill for women presenting to community pharmacies for emergency contraception (Bridge-It)

- Work ID: `clin-pmc7661838`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31785-2`
- PMCID: `PMC7661838`
- Journal: The Lancet (2020)

## Target Work & Canonical Source Anchors

The target is the Bridge-It pragmatic cluster-randomised crossover trial across 29 UK community pharmacies evaluating pharmacist provision of a 3-month supply of progestogen-only pill plus rapid sexual and reproductive health clinic access, published in The Lancet (DOI `10.1016/s0140-6736(20)31785-2`, PMCID `PMC7661838`, OpenAlex cited-by count 46). Between Dec 19, 2017, and June 26, 2019, 636 women were recruited (316 intervention, 320 control), three were excluded post-randomisation, and 406 provided 4-month follow-up data (198 intervention, 208 control). The canonical anchor in `source_snapshot.json` is the JATS XML full text (`pmc_pmc7661838`), verified by SHA-256. The trial was registered with ISRCTN (`ISRCTN70616901`), so no ClinicalTrials.gov JSON record is present. Three tables and two figure captions appear in the XML; no values were extracted from figure images.

## Audited Claims & Verbatim Quotes

Four claims across the Abstract, Results (`cesec90`), Table 1 (`tbl1`), and Table 3 (`tbl3`) were verified against the JATS XML:

1. Abstract Findings participant flow (`abstract`): `"636 women were recruited to the intervention group (316 [49·6%], mean age 22·7 years [SD 5·7]) or the control group (320 [50·3%], 22·6 years [5·1]). Three women (one in the intervention group and two in the control group) were excluded after randomisation. 4-month follow-up data were available for 406 (64%) participants, 25 were lost to follow-up, and two participants no longer wanted to participate in the study."`.
2. Results clinic attendance (`cesec90`): `"the intervention group (137 [69%] of 198) could recall receiving the rapid access card, but only 31 (19%) attended the local sexual and reproductive health clinic ... Of 31 (16%) women in the intervention group who attended the sexual and reproductive health clinic, only two used the rapid access card within 1 month"`.
3. Table 1 ethnic background counts (`tbl1`): `"White 157 (68·6%) 60 (69·8%) 98 (60·9%) 114 (72·6%)"` across the four group-period columns (`N=229`, `86`, `161`, `157`).
4. Table 3 hierarchical sensitivity model (`tbl3`): `"Fixed effects for cluster (n=397) 112/198 (56·6%) 85/208 (40·9%) 1·93% § (1·21 to 3·09) 0·0058"`.

## Deterministic Forensic Verification

Two checks confirmed prose accounting and percentage contradictions, while Table 1 and Table 3 reproduced cleanly:

1. `chk-abstract-flow` (`clinical_psych_algebra`, `META_ANALYSIS_OR_SURVIVAL_IMPOSSIBILITY`): Starting from 636 recruited participants and subtracting 3 post-randomisation exclusions, 25 reported lost to follow-up, and 2 withdrawals (30 total) leaves 606 expected participants rather than 406, an accounting deficit of 200 participants.
2. `chk-results-clinic-pct` (`contingency`, `CONTINGENCY_MARGIN_IMPOSSIBILITY`): In Results (`cesec90`), 31 of 198 intervention-arm respondents equals `15.66%` (`16%` at 0 decimals), matching the later statement `"31 (16%) women"` while contradicting the preceding `"31 (19%)"` printed without a separate denominator.
3. `chk-t1-ethnicity` (`contingency`, `REPRODUCED_CLEAN`): Ethnic background counts across all four group-period columns sum cleanly to 229, 86, 161, and 157 (total 633 after 3 post-randomisation exclusions), and printed 1-decimal percentages match exact values.
4. `chk-t3-hierarchical-or` (`table_ratio_and_subgroup`, `REPRODUCED_CLEAN`): Table 3 hierarchical fixed-effects odds ratio `1.93 (95% CI 1.21–3.09; p=0.0058)` has geometric midpoint `1.9336` (asymmetry z=0.008) and implied Wald p `0.00598`, matching the printed p-value.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the Abstract Findings, `636 - 3 = 633` included participants, and `406 / 633 = 64.14%` (`64%`), which matches the printed follow-up count. The remaining `633 - 406 = 227` participants consist of `2` withdrawals plus `225` lost to follow-up; printing `"25 were lost to follow-up"` omits the leading digit `2`, creating a 200-participant gap (`406 + 25 + 2 = 433`). In Results (`cesec90`), the two clinic-attendance sentences refer to the same 31 intervention-group women who attended a sexual and reproductive health clinic. Out of the `198` intervention-arm 4-month respondents (`137 [69%] of 198` recalled the card), `31 / 198 = 15.66%` (`16%`). A percentage of `19%` would require a reduced denominator near `163` (`31 / 163 = 19.0%`), which is not disclosed anywhere in the text.

## Falsification Checks & Alternative Explanations

We checked whether `"25 were lost to follow-up"` could refer to a different stage of follow-up. No other section of the JATS text mentions 25 lost participants, whereas `cesec90` explicitly breaks down the 406 respondents as `198 (63%) of 315` in the intervention group and `208 (65%) of 318` in the control group (`117 + 110 = 227` non-respondents total). Two minor typographical anomalies were also observed and not counted separately: the Abstract prints `316 [49·6%]` of `636` (exact `49.69%`, truncated rather than rounded to `49.7%`), and Table 3 prints a stray percent symbol next to the hierarchical odds ratio (`1·93%§`, where footnote `§` defines `Odds ratio`).

## Limitations & Scope of Verdict

The `FINDING_CONFIRMED` verdict applies strictly to the Abstract participant-flow deficit (`25` vs `225` lost to follow-up) and the internal `31 (19%)` vs `31 (16%)` contradiction in `cesec90`. It does not inspect Figure 2 flowchart graphics, pharmacy-level cluster means in Tables 2–3, or supplementary appendix tables (pp 1–9). As detailed in `what_still_stands`, the primary cluster-level linear models (`20.1%` increase, `p=0.011`), baseline tables, and hierarchical sensitivity OR (`1.93, p=0.0058`) all remain unaffected.
