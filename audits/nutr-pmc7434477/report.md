# Audit Report: Effects of a major deletion in the SARS-CoV-2 genome on the severity of infection and the inflammatory response: an observational cohort study

- Work ID: `nutr-pmc7434477`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(20)31757-8`
- PMCID: `PMC7434477`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the observational cohort study on SARS-CoV-2 ORF8 382-nucleotide deletion infections in Singapore published in The Lancet (DOI `10.1016/s0140-6736(20)31757-8`, PMCID `PMC7434477`). The canonical source anchor is the PubMed Central JATS full-text XML (`pmc_pmc7434477`), recorded with its SHA-256 digest in `source_snapshot.json`. No ClinicalTrials.gov trial identifier applies because this is an observational cohort study nested in the PROTECT clinical characterisation study rather than an interventional clinical trial.

The JATS document contains two tables (`tbl1` and `tbl2`) and three figures. No figure image was digitized; all audited counts, percentages, and test p values were extracted directly from `tbl1` and the Methods section. The cohort comprises 131 hospitalised patients with clinical data: 29 infected with the deletion variant only, 10 with mixed deletion and wild-type virus, and 92 with wild-type virus only.

## Audited Claims & Verbatim Quotes

Three categorical rows in Table 1 (`tbl1`) with their three-group comparison p values (`p value*`) were audited against the JATS XML:

1. `Fever`: `17 (59%)` for deletion-only (`n=29`), `1 (10%)` for mixed infection (`n=10`), and `72 (78%)` for wild-type only (`n=92`), with `p value*` printed as `0·054` and `p value†` printed as `0·05`.
2. `Hypoxia requiring supplemental oxygen` (primary endpoint): `0 (0%)`, `3 (30%)`, and `26 (28%)`, with `p value*` printed as `0·0050` and `p value†` printed as `0·0013`.
3. `Intensive care unit admission`: `0 (0%)`, `3 (30%)`, and `15 (16%)`, with `p value*` printed as `0·025` and `p value†` printed as `0·021`.

The Table 1 footnote states that p values come from the Kruskal-Wallis test for continuous variables or the chi-square test for categorical variables, and the Methods state that all statistical tests were two-sided with p values less than 0.05 considered statistically significant.

## Deterministic Forensic Verification

Three contingency checks were run using the repository forensic kernel (`contingency`):

1. `chk-t1-fever-chi2`: For the printed Fever table `[[17, 12], [1, 9], [72, 20]]` across denominators `29`, `10`, and `92`, all three percentages (59%, 10%, 78%) reproduce at zero decimals. However, the uncorrected Pearson chi-square statistic is `21.3061` (`df = 2`), yielding `p = 0.0000236` (`< 0.05`). Because the printed `p = 0.054` lies above `0.05` while the exact recomputed p value lies far below `0.05`, the significance decision reverses across `alpha = 0.05`. Verdict: `DECISION_P_MISMATCH`.
2. `chk-t1-hypoxia-chi2`: For `[[0, 29], [3, 7], [26, 66]]`, row totals match `29`, `10`, and `92`, percentages reproduce (0%, 30%, 28%), and Pearson chi-square gives `p = 0.005004`, matching the printed `0·0050`. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-icu-chi2`: For `[[0, 29], [3, 7], [15, 77]]`, row totals match `29`, `10`, and `92`, percentages reproduce (0%, 30%, 16%), and Pearson chi-square gives `p = 0.02516`, matching the printed `0·025`. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive counterfactual testing of integer Fever counts `x` out of `10` for the mixed-infection group (`[[17, 12], [x, 10 - x], [72, 20]]`) shows that `x = 9` (`90%`) is the unique value yielding a three-group chi-square p value near `0.054` (`p = 0.05396`, rounding to `0.054` at three decimal places). All values `x <= 5` yield `p < 0.035`.

Table 1 reports baseline median body temperature in the mixed-infection group as `37·8 °C (IQR 37–38·5)`, slightly above the wild-type group median of `37·7 °C (37·2–38·3)` where 78% of patients had fever. Printing `1 (10%)` instead of `9 (90%)` is consistent with transcribing the afebrile complement (`1`) in place of the febrile count (`9`).

## Falsification Checks & Alternative Explanations

Alternative test variants do not resolve the discrepancy. An exact 3x2 Fisher-Freeman-Halton test on `[[17, 12], [1, 9], [72, 20]]` yields `p = 0.0000261`, still reversing the printed `0.054`. All other 13 categorical rows in Table 1 were checked: 12 reproduce Pearson chi-square p values to two or three significant digits (`Sex` 0.6062 vs 0.61; `Chinese` 0.9216 vs 0.92; `Diabetes` 0.2220 vs 0.22; `Cough` 0.9772 vs 0.98; `Dyspnoea` 0.1797 vs 0.18; `Sore throat` 0.5033 vs 0.50; `Rhinorrhoea` 0.4180 vs 0.42; `Pneumonia` 0.9954 vs 1.00; `Hypoxia` 0.0050 vs 0.0050; `ICU` 0.0252 vs 0.025; `IMV` 0.0203 vs 0.020; `Death` 0.6502 vs 0.65), and all 51 Table 1 percentages match exact integer ratios.

Two non-counted observations were noted in the tables: (a) Table 1 reports `Duration of symptoms, days` for the mixed group as `6 (5–98)`, where `98` lies far above the wild-type upper quartile of `7`; and (b) Table 2 uses exact logistic regression with median-unbiased estimates because of zero hypoxia events in the deletion-only group (`0/29`), so symmetric log-scale CI midpoint checks were not applied to Table 2.

## Limitations & Scope of Verdict

This `FINDING_CONFIRMED` verdict applies solely to the Table 1 baseline `Fever` row (`DECISION_P_MISMATCH`). The study's primary clinical outcome (`Hypoxia requiring supplemental oxygen`), ICU admission, mechanical ventilation, mortality, and multivariable exact logistic regression headline finding are unaffected and reproduce cleanly. Online appendix figures and cytokine heatmap data were not included in the JATS XML snapshot and were not audited.
