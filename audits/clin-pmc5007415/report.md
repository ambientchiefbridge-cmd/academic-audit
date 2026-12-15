# Audit Report: Cost and Outcome of Behavioural Activation versus Cognitive Behavioural Therapy for Depression (COBRA): a randomised, controlled, non-inferiority trial

- Work ID: `clin-pmc5007415`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)31140-0`
- PMCID: `PMC5007415`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the COBRA non-inferiority trial (ISRCTN27473954) comparing behavioural activation (BA, n=221) delivered by junior mental health workers against cognitive behavioural therapy (CBT, n=219) delivered by accredited therapists for adults with major depressive disorder. The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5007415`), recorded with its SHA-256 hash in `source_snapshot.json`. All checks rely on the XML text and Tables 1 to 4.

## Audited Claims & Verbatim Quotes

Four claims were verified from the XML:

1. Table 1 (`tbl1`) reports ethnicity across BA (n=221), CBT (n=219), and All (n=440) as "White British 204 (92%) 197 (90%) 402 (91%) Other 17 (8%) 22 (10%) 38 (9%)".
2. Results (`cesec90`) reports 12-month anxiety diagnoses as "BA 43 (28%) of 153; CBT 43 (27%) of 161 (mITT population; χ 2 0·08; p=0·78)".
3. Tables 1 and 2 (`tbl1`, `tbl2`) report baseline continuous measures for BA (n=221) and CBT (n=219): age 43.9 (SD 14.1) vs 43.0 (14.1), number of episodes 7.0 (15.0) vs 6.3 (13.8), onset age 27.2 (15.0) vs 26.3 (13.5), PHQ-9 17.7 (4.8) vs 17.4 (4.8), and GAD-7 12.7 (5.1) vs 12.6 (5.1).
4. Table 3 (`tbl3`) reports mITT SCID depression at 12 months as "37/163 (23%) 31/154 (20%) 0·9 (0·5-1·6) 0·71".

## Deterministic Forensic Verification

Four deterministic checks were run:

1. `chk-t1-ethnicity-margins` (`contingency`): In the Table 1 ethnicity rows, BA sums to 204 + 17 = 221 and CBT sums to 197 + 22 = 219, matching the arm headers. Summing across arms yields 204 + 197 = 401 White British and 17 + 22 = 39 Other, whereas the All (n=440) column prints 402 (91%) and 38 (9%), a 1-participant column-total mismatch. Verdict: `CONTINGENCY_MARGIN_IMPOSSIBILITY`.
2. `chk-nhst-anxiety-diag` (`nhst`): Recomputing the 1-df chi-square test from stat = 0.08 yields p = 0.7773, matching printed p = 0.78. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-carlisle-baseline` (`baseline_carlisle`): Across five continuous baseline characteristics, two-sample Welch p-values range from 0.504 to 0.837, giving an independent Stouffer Z of -0.593 (p=0.553) and correlation-adjusted Stouffer Z of -0.342 (p=0.732). Verdict: `REPRODUCED_CLEAN`.
4. `chk-t3-scid-or` (`table_ratio_and_subgroup`): The SCID depression mITT OR 0.9 (95% CI 0.5-1.6) has a log-scale midpoint of 0.894 (asymmetry z = 0.021) and implied Wald p = 0.729 against printed p = 0.71. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Checking all 27 categorical variables in Table 1 confirms that 26 of 27 satisfy exact horizontal conservation (BA + CBT = All). Only Ethnicity deviates by +1 in White British (402 vs 401) and -1 in Other (38 vs 39), preserving the vertical sum 402 + 38 = 440. Because 401/440 = 91.14% and 402/440 = 91.36% both round to 91%, and 39/440 = 8.86% and 38/440 = 8.64% both round to 9%, the printed percentages are unaffected by this 1-participant total error.

## Falsification Checks & Alternative Explanations

Missing data cannot explain the Table 1 ethnicity discrepancy because both BA (204 + 17 = 221) and CBT (197 + 22 = 219) sum to 100% of their randomised group totals (total 440), leaving zero missing observations. Two additional uncounted observations were noted in Tables 2 and 3: in Table 3, the observed-data Depression response rows print 1·0 (0·9-1·1), p=0·73 (mITT) and 0·9 (0·9-1·0), p=0·64 (PP), which are much narrower than the imputed-data odds ratios next to them (0·9 [0·6-1·4] and 0·9 [0·5-1·4]) and numerically resemble risk ratios rather than odds ratios; in Table 2, mITT GAD-7 prints a mean difference of -0·1 (-1·0 to 1·3) where the interval midpoint is +0·15.

## Limitations & Scope of Verdict

This audit checks internal consistency of the published JATS XML text and Tables 1 to 4. Individual participant records, ISRCTN27473954 records, and the supplementary appendix were not examined. The confirmed finding is a minor 1-participant off-by-one discrepancy in the Table 1 pooled Ethnicity total (402/38 vs 401/39) and does not alter the primary non-inferiority result or cost-effectiveness conclusions.
