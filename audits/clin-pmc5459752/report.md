# Audit Report: Extended and standard duration weight-loss programme referrals for adults in primary care (WRAP): a randomised controlled trial

- Work ID: `clin-pmc5459752`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30647-5`
- PMCID: `PMC5459752`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

This audit examines the WRAP multi-centre three-arm randomised controlled trial by Ahern and colleagues published in The Lancet in June 2017 (`10.1016/s0140-6736(17)30647-5`, `PMC5459752`). The trial randomised 1269 adults with BMI >= 28 kg/m2 across 23 English primary care practices (2:5:5) to brief intervention (N=211), 12-week behavioural weight-loss programme referral (N=528), or 52-week referral (N=528; 1267 analysed after two pre-intervention exclusions). The canonical source anchored in `source_snapshot.json` is the PMC JATS full-text XML (`pmc_pmc5459752`). The trial is registered at ISRCTN (`ISRCTN82857232`); no ClinicalTrials.gov NCT record is associated with this trial.

## Audited Claims & Verbatim Quotes

Four claims spanning Table 1 baseline counts, Table 1 continuous randomization balance, Table 3 relative risks, and Table 5 attendance counts were anchored verbatim:

1. **Table 1 Education distribution**: Column headers give "Brief intervention (N=211) 12-week programme (N=528) 52-week programme (N=528)". For Education, the seven rows read "Higher degree or equivalent 23 (11%) .. 79 (15%) .. 68 (13%)", "University degree or equivalent 48 (23%) .. 108 (20%) .. 97 (18%)", "Post-secondary education 10 (5%) .. 14 (3%) .. 10 (2%)", "A-levels or equivalent 53 (25%) .. 95 (18%) .. 110 (21%)", "GCSEs or equivalent 55 (26%) .. 153 (29%) .. 155 (29%)", "None 7 (3%) .. 25 (5%) .. 27 (5%)", and "Missing or prefer not to say 15 (7%) .. 54 (10%) .. 60 (11%)".
2. **Table 1 continuous baseline characteristics**: 16 continuous variables across the 12-week and 52-week arms, starting with "Age (years) 211 51·9 (14·1) 528 53·6 (13·3) 528 53·3 (14·0)".
3. **Table 3 12-month >=5% weight loss**: Prints "2·01 (1·51-2·67) <0·0001" for combined behavioural programmes versus brief intervention.
4. **Table 5 3-month attendance questionnaire returns**: Prints "Attendance questionnaire returned 132 (63%) 382 (72%) 436 (83%)".

## Deterministic Forensic Verification

Three checks returned clean results, while Table 1 Education failed exact row-total conservation:

1. `chk-t1-education-sum` (`contingency`): Summing the seven mutually exclusive Education rows (which explicitly include "Missing or prefer not to say") gives 211 in the Brief intervention arm (exact) and 528 in the 12-week arm (exact), but 68 + 97 + 10 + 110 + 155 + 27 + 60 = 527 in the 52-week arm—one participant short of the printed N=528. All 21 rounded percentages are compatible with denominators 211, 528, and 528. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-baseline-carlisle` (`baseline_carlisle`): Comparing all 16 continuous baseline measures between the 12-week and 52-week arms yields correlation-adjusted Stouffer Z = -0.563 (p=0.574 at rho=0.5), consistent with balanced random assignment. Verdict: REPRODUCED_CLEAN.
3. `chk-t3-rr-5pct-12mo` (`table_ratio_and_subgroup`): Relative risk 2.01 (95% CI 1.51-2.67) has geometric midpoint 2.008 (rounds to 2.01) and Wald p < 0.0001. Verdict: REPRODUCED_CLEAN.
4. `chk-t5-attendance-3mo` (`contingency`): 3-month questionnaire return percentages (132/211 = 62.6% -> 63%; 382/528 = 72.3% -> 72%; 436/528 = 82.6% -> 83%) reproduce cleanly. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

In the 52-week arm of Table 1, Sex (359 + 169 = 528), Gross household income (138 + 137 + 123 + 130 = 528), and Ethnicity (15 + 6 + 7 + 475 + 7 + 18 = 528) all account for every one of the 528 randomized participants, using the explicit "Missing or prefer not to say" row for unreported values. In Education, however, the sum is 527, indicating a 1-participant omission or transcription typo in one of the seven Education counts (note that 60/528 = 11.36% and 61/528 = 11.55% -> 12%, whereas 68/528 = 12.88% and 69/528 = 13.07% both round to 13%). All eight relative risks and 95% CIs in Table 3 also satisfy log-scale midpoint symmetry, and all percentages in Table 5 reproduce cleanly.

## Falsification Checks & Alternative Explanations

Table 1 has no footnote stating that one participant was omitted from the Education tabulation, and the presence of a dedicated "Missing or prefer not to say" row excludes missing-category omission as an explanation. The JATS text notes a post-publication online correction on May 17, 2017; the archived XML examined here retains the 527 sum in Table 1.

## Limitations & Scope of Verdict

What still stands: the primary 12-month weight-loss findings (-6.76 kg vs -4.75 kg vs -3.26 kg; p<0.0001), secondary metabolic and anthropometric outcomes, Table 3 relative risks, Table 5 attendance counts, and Table 1 continuous randomization balance stand intact. The confirmed finding is a single-person margin deficit in the Table 1 Education breakdown of the 52-week group.
