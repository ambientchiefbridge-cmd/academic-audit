# Audit Report: Clinical course and risk factors for mortality of adult inpatients with COVID-19 in Wuhan, China: a retrospective cohort study

- Work ID: `nutr-pmc7270627`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)30566-3`
- PMCID: `PMC7270627`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the retrospective multicentre cohort study of 191 adult COVID-19 inpatients in Wuhan (54 non-survivors, 137 survivors) published in The Lancet (DOI 10.1016/s0140-6736(20)30566-3, PMCID PMC7270627). The canonical source anchored in `source_snapshot.json` is the NCBI PMC JATS XML full text (`pmc_pmc7270627`). Although the Discussion mentions ongoing external trials (ChiCTR2000029308, NCT04257656, and NCT04252664), this paper itself is a retrospective observational cohort study and not a clinical trial, so trial-registration checks do not apply.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to Tables 1 and 3 in the JATS XML. In Table 1 (`Total n=191`, `Non-survivor n=54`, `Survivor n=137`), comorbidity is `91 (48%) 36 (67%) 55 (40%) 0·0010` and admission D-dimer subcategories (`n=172`) are `≤0·5 55/172 (32%) 4 (7%) 51/118 (43%) <0·0001*`, `>0·5 to ≤1 45/172 (26%) 6 (11%) 39/118 (33%)`, and `>1 72/172 (42%) 44 (81%) 28/118 (24%)`. In Table 3, the multivariable logistic regression odds ratios (`n=171`) are `Age, years* 1·10 (1·03–1·17) 0·0043`, `SOFA score 5·65 (2·61–12·23) <0·0001`, and `D-dimer > 1 18·42 (2·64–128·55) 0·0033`.

## Deterministic Forensic Verification

1. `chk-t1-comorbidity-by-survival` (`contingency`): **REPRODUCED_CLEAN**. Counts (`36 + 55 = 91`) and denominators (`54`, `137`, `191`) reproduce `67%`, `40%`, and `48%`, with uncorrected chi-squared `p = 0.0009` matching `0.0010`.
2. `chk-t1-ddimer-subcategories` (`contingency`): **REPRODUCED_CLEAN**. Subcategory counts sum to `54` non-survivors, `118` survivors, and `172` total; all six percentages (`7%`, `11%`, `81%`, `43%`, `33%`, `24%`) and `p < 0.0001` reproduce cleanly.
3. `chk-t3-multi-age-or` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. Multivariable age OR `1.10 (1.03–1.17)` has geometric midpoint `1.0978` and Wald `p = 0.0034`, consistent with `p = 0.0043`.
4. `chk-t3-multi-sofa-or` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. Multivariable SOFA OR `5.65 (2.61–12.23)` has geometric midpoint `5.6498` and Wald `p < 0.0001`.
5. `chk-t3-multi-ddimer-gt1-or` (`table_ratio_and_subgroup`): **REPRODUCED_CLEAN**. Multivariable D-dimer `>1` OR `18.42 (2.64–128.55)` has geometric midpoint `18.4221` and exact Wald `p = 0.0033`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In addition to the five formal kernel checks, all categorical percentages across Table 1 and Table 2 reconcile to `54`, `137`, and `191` (or printed `n/N` denominators), and all 14 dichotomous univariable odds ratios in Table 3 (`0.61`, `2.23`, `5.40`, `21.40`, `2.85`, `3.05`, `8.89`, `2.87`, `4.39`, `45.43`, `2.56`, `80.07`, `4.62`, `9.10`) match the crude odds ratios computed directly from Table 1 counts to two decimal places.

## Falsification Checks & Alternative Explanations

In Table 2, the `Antibiotics` row (`53/54` vs `128/137`) reports `p = 0.15`, whereas Pearson's uncorrected chi-squared gives `p = 0.1875` and Fisher's exact test gives `p = 0.2870`; a likelihood-ratio G-test gives `p = 0.1476` (`0.15`), and neither threshold flips statistical significance. All multivariable regression estimates and intervals align internally across Abstract, text, and Table 3.

## Limitations & Scope of Verdict

This audit is restricted to the JATS XML main text and Tables 1–3; patient-level hospital records and the online appendix were not examined. Within the audited scope, all checked contingency tables and regression estimates reproduce cleanly.
