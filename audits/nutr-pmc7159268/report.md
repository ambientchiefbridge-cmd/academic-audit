# Audit Report: MERS-CoV outbreak following a single patient exposure in an emergency room in South Korea: an epidemiological outbreak study

- Work ID: `nutr-pmc7159268`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(16)30623-7`
- PMCID: `PMC7159268`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is the 2016 epidemiological outbreak investigation by Cho and colleagues in *The Lancet* (DOI `10.1016/s0140-6736(16)30623-7`), tracing 1576 contacts and 82 confirmed MERS-CoV infections following exposure to a single index patient (Patient 14) at Samsung Medical Center in Seoul, South Korea. The canonical source anchor is the PMC JATS full-text XML (`pmc_pmc7159268`), recorded with its SHA-256 hash in `source_snapshot.json`.

The JATS XML contains two tables (`tbl1`, `tbl2`) and four figure captions. No clinical trial registration applies to this observational outbreak study, and no figure image was read.

## Audited Claims & Verbatim Quotes

Five deterministic checks examined Table 1 contact counts and percentages, Results attack rates, and Table 2 logistic regression odds ratios. In Table 1 under `Patients (n=33)*` (`Dates of stay in emergency room`), the six mutually exclusive stay categories print "8/30 (26%)", "1/30 (3%)", "0", "14/30 (46%)", "7/30 (23%)", and "0". Elsewhere in Table 1, Group A, Group B, and Group C counts print "117 (17%)", "58 (9%)", and "500 (74%)" for patients (`n=675`) and "122 (18%)", "58 (8%)", and "503 (74%)" for visitors (`n=683`), while confirmed Group A patients print "23/30 (77%)". In the Results, attack rates print "4% (30 of 675)", "20% [23 of 117]", "5% (three of 58)", and "1% (four of 500)". Table 2 prints "1·43 (0·62–3·28) 0·71" for age >60 years and "25·59 (8·22–111·39) * <0·0001 *" for Group A vs C.

## Deterministic Forensic Verification

1. `chk-t1-confirmed-patient-stay-dates-pct` (contingency). In Table 1 (`Patients (n=33)*`), the six stay-date counts (8, 1, 0, 14, 7, 0) sum exactly to the 30 initially traced patient cases. However, 8/30 equals 26.67% (which rounds to 27%, printed as 26%) and 14/30 equals 46.67% (which rounds to 47%, printed as 46%). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-all-contacts-location` (contingency). All patient (117+58+500=675) and visitor (122+58+503=683) location counts and percentages reproduce cleanly, and 23/30 (76.67%) in the confirmed patient column prints as 77%. Verdict: REPRODUCED_CLEAN.
3. `chk-results-attack-rates` (contingency). Patient attack rates across exposure groups (23/117 = 20%, 3/58 = 5%, 4/500 = 1%, overall 30/675 = 4%) reproduce cleanly. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-or-age-gt60` (table_ratio_and_subgroup). The geometric midpoint of 0.62 and 3.28 is 1.426, matching the printed OR of 1.43 and agreeing with p=0.71. Verdict: REPRODUCED_CLEAN.
5. `chk-t2-or-group-a-vs-c` (table_ratio_and_subgroup). Under the disclosed likelihood-ratio logistic regression and Bonferroni adjustment (footnote *), the OR of 25.59 (95% CI 8.22-111.39*, p<0.0001*) is consistent across CI and p-value. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

With denominator `n=30`, `8/30 = 26.667%` and `14/30 = 46.667%` lie 0.67 percentage points away from 26% and 46% and only 0.33 percentage points from 27% and 47%. Printing 26% and 46% makes the four non-zero percentages sum to `26 + 3 + 46 + 23 = 98%` instead of `27 + 3 + 47 + 23 = 100%`. Standard half-up rounding is confirmed inside the exact same column just five rows higher (`23/30 = 76.67%`, printed as `77%`) and across all other 50+ `n (%)` cells in Table 1 (`12/38 = 31.58% -> 32%`, `20/38 = 52.63% -> 53%`). Thus `26%` and `46%` appear to be isolated 1-percentage-point rounding or truncation slips on `.67%` values rather than a systematic column-wide convention.

## Falsification Checks & Alternative Explanations

We checked Table 1 footnotes for an alternative denominator (`n=33` vs `n=30`). Footnote `*` states: "Three patients and three visitors with confirmed infection were not included in the initial contact investigation ( appendix p 5 )." That explains why the denominator is 30 (`33 - 3`) rather than 33, and the printed fractions explicitly specify `/30`, ruling out denominator ambiguity. In Table 2, asymmetric CIs (`4.32 [1.22-24.49]*`, `25.59 [8.22-111.39]*`, `5.62 [1.25-36.84]*`) are explicitly linked in the Methods to likelihood-ratio logistic regression and Bonferroni correction (marked `*` in Table 2), so they are not flagged as log-symmetry errors.

## Limitations & Scope of Verdict

The confirmed discrepancy is strictly confined to two percentage cells (`8/30 [26%]` and `14/30 [46%]`) in one sub-column of Table 1 and does not affect any underlying case counts, attack rates, or regression results. The online appendix and individual-level contact tracing timestamps were not audited.
