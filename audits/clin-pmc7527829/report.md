# Audit Report: Gabapentin for chronic pelvic pain in women (GaPP2): a multicentre, randomised, double-blind, placebo-controlled trial

- Work ID: `clin-pmc7527829`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(20)31693-7`
- PMCID: `PMC7527829`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the GaPP2 multicentre, randomised, double-blind, placebo-controlled trial by Horne and colleagues across 39 UK hospitals evaluating gabapentin versus placebo in 306 women with chronic pelvic pain (The Lancet 2020; DOI `10.1016/s0140-6736(20)31693-7`). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc7527829`), hashed and recorded in `source_snapshot.json`. Methods state registration with the ISRCTN registry (printed in Methods as `ISCRTN77451762`).

Values cited below are as printed in the JATS XML unless marked derived. Randomisation assigned 153 participants to gabapentin and 153 to placebo via minimisation on dysmenorrhoea, psychological distress, hormonal contraceptive use, and hospital centre. Primary outcomes used a Bonferroni-adjusted two-sided alpha of 0.025 (97.5% CIs); secondary and adverse-effect outcomes report 99% CIs.

## Audited Claims & Verbatim Quotes

Four deterministic checks were executed across Tables 1, 3, and 4:

1. **Table 3 Patient global impression of change (`chk-t3-pgic-placebo-denom`)**: Under `Patient global impression of change`, row 1 (`Very marked or marked improvement`) reads `34/112 (30%)` (gabapentin) and `22/108 (20%)` (placebo; RR `1·48 [99% CI 0·80 to 2·73]`), and row 2 (`Minimal improvement or worsening‡`) reads `78/112 (70%)` (gabapentin) and `86/112 (80%)` (placebo).
2. **Table 1 baseline distribution (`chk-t1-carlisle-baseline`)**: Seven continuous baseline measures with printed mean (SD) and sample size (`GHQ total score`, `Age`, `BMI`, `Pain score during periods`, `PUF symptom score`, `PUF bother score`, and `PUF total score`).
3. **Table 4 dizziness risk ratio (`chk-t4-dizzy-rr`)**: `Dizzy 66/122 (54%) | 32/114 (28%) | 1·91 (1·22–2·99) | 0·0002`.
4. **Table 4 drowsiness risk ratio (`chk-t4-drowsy-rr`)**: `Drowsy 64/124 (52%) | 34/116 (29%) | 1·71 (1·09–2·68) | 0·002`.

## Deterministic Forensic Verification

1. **`chk-t3-pgic-placebo-denom` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`)**: In the gabapentin arm, `34 + 78 = 112`, matching denominator `112` and percentages `30%` and `70%`. In the placebo arm, the complementary counts `22` (`Very marked or marked improvement`) and `86` (`Minimal improvement or worsening`) sum to `108` rather than `112`. Using the printed denominator `112` in `86/112 (80%)` yields `86/112 = 76.79%` (rounding to `77%`, not `80%`), whereas `86/108 = 79.63%` rounds to `80%`. Both the row total (`112` printed vs `108` derived) and the percentage (`80%` printed vs `77%` derived from `86/112`) fail arithmetic conservation.
2. **`chk-t1-carlisle-baseline` (`baseline_carlisle` -> `REPRODUCED_CLEAN`)**: Correlation-adjusted Carlisle-Stouffer testing across the 7 continuous baseline variables returns `REPRODUCED_CLEAN`, consistent with proper randomisation with minimisation.
3. **`chk-t4-dizzy-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: At the 99% confidence level (`z = 2.5758`), the geometric midpoint of `1.22` and `2.99` is `1.9099` (matching `1.91`), and the Wald p value is `0.00020` (matching `0.0002`).
4. **`chk-t4-drowsy-rr` (`table_ratio_and_subgroup` -> `REPRODUCED_CLEAN`)**: At the 99% confidence level, the geometric midpoint of `1.09` and `2.68` is `1.7092` (matching `1.71`), and the Wald p value is `0.0021` (matching `0.002`).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five risk ratios in Table 3 (`1.38`, `1.12`, `1.84`, `1.36`, `1.48`) and all nine risk ratios and p values in Table 4 reproduce cleanly on the 99% log-scale Wald check. The Table 3 `86/112 (80%)` mismatch arises directly from a denominator entry of `112` (the gabapentin arm's respondent count) instead of `108` (`22 + 86 = 108`) in the placebo `Minimal improvement or worsening` cell. Because `22/108 = 20.37%` (`20%`) and `86/108 = 79.63%` (`80%`), replacing `112` with `108` restores `100%` column conservation and exact percentage consistency.

## Falsification Checks & Alternative Explanations

We checked Table 3 footnotes to see whether four additional placebo respondents lacked improvement status (`Minimal improvement or worsening` only) while being included in the denominator. The Table 3 footnote specifies that Patient global impression of change comprises a binary partition (`Very marked or marked improvement` versus `Minimal improvement, no change, minimal worsening, marked worsening and very marked worsening`), making an asymmetric denominator between the two complementary categories impossible.

Two minor non-defect observations were noted in the text and Table 1: (a) in Table 1, placebo `Asian` ethnicity is printed as `4 (2%)` out of `153`, where `4/153 = 2.61%` (rounded down so the ethnicity percentages `97% + 2% + 1%` sum to `100%`), and (b) Methods prints the trial identifier as `"ISCRTN77451762"` (transposing letters in `"ISRCTN"`).

## Limitations & Scope of Verdict

This audit inspected only the canonical PubMed Central JATS XML (`pmc_pmc7527829`). Supplementary appendix pages (`pp 1-9`) and external ISRCTN records were not fetched into the snapshot. The `FINDING_CONFIRMED` verdict applies strictly to the Table 3 placebo denominator and percentage mismatch `86/112 (80%)` (`CONTINGENCY_MARGIN_IMPOSSIBILITY`). The dual primary pain outcomes and overall trial conclusion remain unaffected.
