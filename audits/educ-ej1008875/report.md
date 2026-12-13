# Audit Report: educ-ej1008875

- Work ID: `educ-ej1008875`
- Track: `education-policy`
- Stratum: `community_added`
- Journal: Turkish Online Journal of Educational Technology - TOJET (Vol. 12, Issue 1, January 2013, pp. 131-138, ISSN 1303-6521)
- Authors: Cenk Kesan and Sevdane Caliskan
- Canonical PDF: `https://files.eric.ed.gov/fulltext/EJ1008875.pdf`

## Target Work & Canonical Source Anchors

This audit examines Kesan and Caliskan (2013), "The Effect of Learning Geometry Topics of 7th Grade in Primary Education with Dynamic Geometer's Sketchpad Geometry Software to Success and Retention." All inspected text, tables, and test statistics are anchored to the open-access ERIC PDF recorded in `source_snapshot.json`:

- `pdf_educ-ej1008875` (`oa_pdf`): `https://files.eric.ed.gov/fulltext/EJ1008875.pdf` (8 pages, 105,469 bytes, SHA-256 `a8ace3ee8b5aab52382d46993dda7e23a1f0f099149eca1b63622a09e5f2f5e2`, created in Acrobat Distiller 9.5.1 on January 14, 2013).

The study evaluates two intact 7th-grade classes at a primary school in Yildirim, Bursa during the first term of the 2006-2007 academic year (`N = 42` students total): class 7B assigned as the experimental group (`n = 21`; 15 female, 6 male) receiving Geometer's Sketchpad computer-aided geometry instruction on Angles and Polygons, and class 7C assigned as the control group (`n = 21`; 13 female, 8 male) receiving traditional instruction from the same instructor. Baseline equivalence was checked with a 25-item 6th-grade mathematics achievement test (SFBS 2005). Outcomes were measured with a 30-item multiple-choice Geometry Achievement Test selected from a 44-item pilot (`KR-20 = 0.911`, average difficulty `0.50`, piloted on 370 students) administered immediately after instruction and again 1 month later as a retention test. Because group sizes were under 30, the authors report SPSS 13.0 non-parametric Mann-Whitney U tests between groups and Wilcoxon Signed-Ranks tests within groups at significance level `alpha = 0.05`.

## Audited Claims & Verbatim Quotes

Eleven deterministic checks in `proof.json` anchor directly to extracted PDF pages (verified via `verify_quote_anchor`):

1. Methodology and analysis rule (Page 4, `p4_methods`):
   > `SPSS 13.0 and Iteman program was used to analyze the data. Because the number of the subjects is less than 30, non-parametric statistics were used.`
2. Table 5 post-test between-group comparison (Page 5, `chk_table5_posttest_exp_rank_mean`):
   > `Table 5: The comparison of geometry achievement test scores of students in experimental and control group after the application Group n Mean Total U p Level of Significance Experimental Group 21 25,71 540,00 132,00 0,025 p <0,05 The difference is significant Control Group 21 17,29 363,00`
3. Table 6 retention between-group comparison (Page 5, `chk_table6_retention_exp_rank_mean`):
   > `Table 6: The comparison of retention test scores of the students in experimental and control group 1 month after the application Group n Mean Total U p Level of Significance Experimental Group 21 25,74 540,00 131,50 0,025 p <0,05 The difference is significant Control Group 21 17,26 362,50`
4. Table 7 experimental group retention versus post-test comparison (Page 5, `chk_table7_exp_wilcoxon_nhst`, `chk_table7_exp_neg_rank_mean`, `chk_table7_exp_pos_rank_mean`):
   > `Table 7: The comparison of the scores of post-test and retention test of the experimental group Retention Test- Post Test n Mean Total z p Level of Significance Negative Sequence 6 8,00 48,00 1,900 0,125 p> 0,05 The difference is not significant Positive Sequence 13 10,92 142,00 Equal 2 - - Total 21`
5. Table 8 control group retention versus post-test comparison (Page 6, `chk_table8_ctrl_neg_rank_mean`, `chk_table8_ctrl_pos_rank_mean`, `chk_table8_ctrl_wilcoxon_nhst`):
   > `Table 8: The comparison of the scores of post-test and retention test of the control group Retention Test- Post Test n Mean Total z p Level of Significance Negative Sequence 6 8,64 60,50 1,402 0,161 p> 0,05 The difference is not significant Positive Sequence 13 10,79 129,50 Equal 2 - - Total 21`
6. Tables 10 and 12 gender subgroup checks (Pages 6-7, `chk_table10_ctrl_gender_post_female`, `chk_table12_ctrl_gender_ret_female`):
   > `Table 10: The comparison of the scores of post-test, geometry achievement test, in terms of gender in control group The Experimental Group n Mean Total U p Level of Significance Female 13 12,77 166,00 29,00 0,094 p >0,05 The difference is not significant Male 8 8,13 65,00`
   > `Table 12: The comparison of retention test scores in terms of gender in control group Experimental Group n Mean Total U p Level of Significance Female 13 11,65 151,50 43,50 0,535 p >0,05 The difference is not significant Male 8 9,94 79,50`
7. Abstract design statement (Page 1, `chk_llm_prompt_residue`):
   > `In the experimental group, dynamic geometer's sketchpad geometry software adapted to Computer assisted instruction; and in the control group, traditional teaching method was used.`

## Deterministic Forensic Verification

Running the repository's deterministic NHST, GRIM, and text-integrity kernels confirms three distinct defects (`FINDING_CONFIRMED`) alongside eight clean checks (`REPRODUCED_CLEAN`), plus four editorial copy-paste slips across surrounding tables:

- Confirmed NHST p-value drift in Table 7 (`chk_table7_exp_wilcoxon_nhst`, verdict `MINOR_NHST_DRIFT`): Table 7 prints Wilcoxon `z = 1.900` and two-tailed `p = 0.125`. Under the normal distribution used for SPSS asymptotic significance, `2 * (1 - Phi(1.900)) = 0.05743312`, which falls `0.06756688` below the printed `0.125`. Neither `0.05743` nor `0.125` crosses `alpha = 0.05`, so `decision_flip` is `false` and the null finding (`p > 0.05`) stands.
- Confirmed rank-mean arithmetic impossibilities in Table 8 (`chk_table8_ctrl_neg_rank_mean` and `chk_table8_ctrl_pos_rank_mean`, verdict `ARITHMETIC_IMPOSSIBILITY`): In an unweighted Wilcoxon signed-ranks procedure assigning average midranks to ties across `19` non-zero differences, every individual rank is an integer or half-integer (`k + (t - 1)/2` for any tie multiplicity `t >= 1`, so `items_per_score = 2`). For `n = 6`, valid mean ranks are multiples of `1/12`, placing the nearest feasible 2-decimal values at `8.5833` (`8.58`) and `8.6667` (`8.67`), making the printed `Mean = 8.64` mathematically impossible (`min_abs_delta = 0.02667`). For `n = 13`, valid mean ranks are multiples of `1/26`, placing the nearest feasible values at `10.7692` (`10.77`) and `10.8077` (`10.81`), making `Mean = 10.79` impossible (`min_abs_delta = 0.01769`). Directly multiplying the printed columns confirms the break: `6 * 8.64 = 51.84` against `Total = 60.50`, and `13 * 10.79 = 140.27` against `Total = 129.50`.
- Clean companion statistical and text checks (eight checks, verdict `REPRODUCED_CLEAN`): In Table 8, `z = 1.402` yields `p = 0.16092`, matching reported `p = 0.161` within `0.00009`. All tested rank means in Tables 5, 6, 7, 10, and 12 (and the remaining rows in Tables 3, 4, 9, 11, and 12 checked out of bundle) satisfy `items_per_score = 2` cleanly, and the full 8-page text contains zero conversational LLM prompt or refusal artifacts.
- Additional manual table-conservation and labeling anomalies across Tables 3 through 12: Table 3 (page 3) and Table 4 (page 4) tabulate the identical baseline SFBS Mann-Whitney test twice (`495.00`, `408.00`, `U = 177.00`, `p = 0.267`). In Table 6 (page 5), `Mean = 25.74` for `n = 21` requires `Total = 540.50` (`1081 / 42 = 25.7381`), and `540.50 + 362.50 = 903.00 = 42 * 43 / 2` with `U = 441 + 231 - 540.50 = 131.50`; Table 6 instead prints `Total = 540.00` copied from Table 5 (`540.00 + 362.50 = 902.50 != 903.00`). Finally, prose below Table 7 refers to `"the control group's academic achievement"`, Table 10 and Table 12 label control-group rows as `"The Experimental Group"` / `"Experimental Group"`, and prose below Table 12 repeats Table 11's experimental-group gender means (`11.93` and `8.67`) instead of Table 12's tabulated `11.65` and `9.94`.

## Counterfactual Mechanism & Sensitivity Analysis

![Forensic mechanism diagram](diagrams/mechanism.svg)

Both confirmed discrepancies have exact closed-form arithmetic mechanisms and do not arise from rounding or software instability:

1. Table 7 rank-sum constraint on `p = 0.125`: With `N_eff = 19` non-zero pairs (`21` subjects minus `2` ties) and `T- = 48.00`, `T+ = 142.00` (`48 + 142 = 190 = 19 * 20 / 2`), the no-tie Wilcoxon expectation is `95.00` and standard deviation is `sqrt(19 * 20 * 39 / 24) = 24.84955`. This gives a minimum possible `|z| = |48 - 95| / 24.84955 = 1.89138`, asymptotic `p = 0.05857`, and exact discrete permutation two-tailed `p = 0.06021`. Adding tied absolute differences strictly lowers `Var(T)` and increases `|z|`. For instance, a tie sum `sum(t^3 - t)` between `264` and `270` reduces `SD(T)` to `24.7386` and produces exact `|z| = 1.900` (`p = 0.05743`). Reaching `p = 0.125` would require `|z| = 1.53412`, corresponding to `T- = 56.9` or `T- = 56.5`, which is incompatible with both the printed rank sums and the printed `z = 1.900`.
2. Table 8 transposed count template: Dividing Table 8's printed rank totals by its printed mean ranks gives `60.50 / 8.64286 = 7.00` negative differences and `129.50 / 10.79167 = 12.00` positive differences (`7 + 12 + 2 ties = 21`). Reversing this (`60.50 / 7 = 8.6429 -> 8.64`; `129.50 / 12 = 10.7917 -> 10.79`) matches Table 8 to two decimal places and satisfies `60.50 + 129.50 = 190.00`, matching SPSS's printed `z = 1.402` and `p = 0.161` under a moderate tie sum (`sum(t^3 - t) ~ 574`). Thus SPSS executed correctly on `(n_neg = 7, n_pos = 12, ties = 2)`, and the published Table 8 carried over `(n_neg = 6, n_pos = 13)` from Table 7 directly above it on Page 5.

## Falsification Checks & Alternative Explanations

All taxonomy falsification predicates were tested against the Methods and Results sections:

1. Multiplicity correction or one-tailed testing (`chk_table7_exp_wilcoxon_nhst`, `model_adjustment_checked = true`, `tailedness_verified = true`): The Methods section on Page 4 states unadjusted SPSS non-parametric testing at `alpha = 0.05` with no Bonferroni or Holm adjustment mentioned anywhere in the paper. Moreover, dividing an unadjusted `p = 0.05743` by `2` for a one-tailed test yields `0.02872`, widening the gap from `0.125` and crossing `alpha = 0.05` in the opposite direction. Even exact permutation testing (`p = 0.06021` without ties; slightly lower with ties) stays near `0.058`, not `0.125`.
2. Alternative tie-handling or fractional weighting (`chk_table8_ctrl_neg_rank_mean`, `chk_table8_ctrl_pos_rank_mean`, `instrument_items_per_score_verified = true`, `unweighted_sample_confirmed = true`): SPSS 13.0 `NPAR TESTS /WILCOXON` assigns unweighted students integer or half-integer midranks (`0.5 * Z`), confirmed by Table 8's own half-integer totals `60.50` and `129.50` (`60.50 + 129.50 = 190.00`). No weighted or continuous scoring scheme exists in a 21-student Wilcoxon signed-ranks test, and even treating rank sums as arbitrary real numbers violates `n * Mean = Total` (`6 * 8.64 = 51.84 != 60.50`; `13 * 10.79 = 140.27 != 129.50`) directly in the printed table.

## Limitations & Scope of Verdict

This audit is confined to deterministic verification of published summary statistics, rank tables, and text integrity extracted from the 8-page ERIC PDF (`EJ1008875`). Individual student test scores (`N = 42`), item-level Iteman outputs, worksheets, and interview forms were not archived with the article, so raw-data re-execution of Mann-Whitney U and Wilcoxon rank assignments was not possible. Cross-document text comparison against external papers and Turkish theses was out of scope for this bundle, and figures and data plots do not appear in the manuscript. The `consigliere` MCP server was inactive in the runtime environment during this cycle, so sovereign authority gating was not queried automatically. Within the verified scope, the paper's core qualitative conclusions (baseline group similarity on SFBS `p = 0.267`, post-test and 1-month retention gains with Geometer's Sketchpad at `p = 0.025`, and non-significant within-group and gender differences) remain directionally intact, while Table 7 contains an unexplained p-value drift (`0.125` vs `0.05743`) and Table 8, Table 6, Table 10, and Table 12 show unedited template copy-paste errors.
