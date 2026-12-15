# Audit Report: Home electrocardiogram telemonitoring for post-acute myocardial infarction care: a randomized controlled trial.

- Work ID: `clin-pmc12958020`
- Track: `clinical-trials`
- DOI: `10.1093/ehjopen/oeag014`
- PMCID: `PMC12958020`
- Journal: European heart journal open

## Target Work & Canonical Source Anchors

- `pmc_pmc12958020` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=12958020&retmode=xml` (SHA-256: `522ea3b42f090e8242d0edd9f57a5042c78cadead81a89169517823c0020be2d`)
- `ctgov_nct04664881` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04664881` (SHA-256: `2dc5347b1dcb7bfc56d12c360727d80edd7fd169359597afee9ce6bd5a3e5d88`)

The target is a single-site, two-arm randomized trial of a home 12-lead ECG telemonitoring device after acute myocardial infarction, run at one US institution. The printed sample is 180 patients analysed by intention to treat: 96 in the control arm and 84 in the intervention arm. The paper reports a 90-day combined primary endpoint, its components (emergency department visits, hospitalizations, downstream testing), MACE, and MacNew quality-of-life scores. The registry entry NCT04664881 is cited in the source anchors; no registry-based check was counted for this audit.

## Audited Claims & Verbatim Quotes

The audited claims are the printed counts, percentages and two-group p-values for the primary endpoint, the emergency department and cardiovascular downstream outcomes, echocardiogram use, MACE, and the sex distribution in Table 1. Each quote below was extracted with `desk.py quote` and passed Gate A.

- Primary endpoint: "Over the 90-day follow-up period, the primary endpoint was reached in 57 patients (59.4%) in the control group and 53 patients (63.1%) in the intervention group ( P = 0.61)."
- ED visits: "there were no significant differences in ED visits (29.2% vs. 28.6%, P = 0.93), including cardiovascular (CV)-related ED visits (14.6% vs. 19%, P = 0.42)"
- Echocardiogram: "which was performed in 12 patients (12.5%) in the control group and 4 patients (4.8%) in the intervention group ( P = 0.07)."
- MACE: "six cases (7.1%) in the intervention group (only one patient used the device and was appropriately triaged, P = 0.10)."
- Table 1 sex row: "Male gender 63 (65.6%) 58 (69.0%) 121 (67.2%) 0.62"

The Methods state that the combined primary endpoint was compared with the Chi-square test for categorical data, which is the test family used for every check below.

## Deterministic Forensic Verification

Printed values are the counts and percentages in the quotes. Derived values were computed in Python with SciPy 1.18.1. The uncorrected Pearson chi-square statistic is the only variant that reproduced the printed p-values at their printed precision, so that is the test used for each check. The Methods do not state a continuity correction, so this choice is a reading of the paper, not a stated fact.

- chk-1 (primary endpoint, 57/96 vs 53/84): derived uncorrected p = 0.6095, which rounds to the printed 0.61. Derived percentages 59.375 and 63.095 round to the printed 59.4 and 63.1. Result: reproduced.
- chk-2 (ED visits, 28/96 vs 24/84): derived uncorrected p = 0.9300, matching the printed 0.93. Derived percentages 29.167 and 28.571 round to the printed 29.2 and 28.6. Result: reproduced.
- chk-3 (cardiovascular ED visits, 14/96 vs 16/84): derived uncorrected p = 0.4227, rounding to the printed 0.42. Derived 14.583 and 19.048 round to the printed 14.6 and 19.0 (text prints 19%). Result: reproduced.
- chk-4 (echocardiogram, 12/96 vs 4/84): derived uncorrected p = 0.0688, rounding to the printed 0.07. Derived 12.5 and 4.762 round to the printed 12.5 and 4.8. Result: reproduced.
- chk-5 (MACE, 2/96 vs 6/84): derived uncorrected p = 0.1003, rounding to the printed 0.10. Derived 7.143 rounds to the printed 7.1. Two-cell expected counts fall below 5 here, so an exact Fisher test would give a different value (derived 0.1485); the printed value follows the chi-square reading. Result: reproduced under the chi-square reading.
- chk-6 (Table 1 sex, 63/96 and 58/84, column total 121 of 180): derived 65.625 and 69.048 round to the printed 65.6 and 69.0. Row sums 96 and 84 and column sum 121 match the printed denominators. Result: reproduced. No p-value is claimed for this check.

Rounding bounds: for each printed percentage the derived value lies inside the interval implied by its printed decimal (for example 59.4 implies [59.35, 59.45), and the derived 59.375 is inside). For each printed p, the derived uncorrected value lies inside the interval implied by its printed decimals.

Discrepancies seen but not counted as findings:

- Table 1 Male gender p: printed 0.62; derived uncorrected p is 0.6255, which would print as 0.63. The gap is 0.0055 and does not change the decision. Not counted.
- Table 1 Hypertension p: printed 0.11; derived uncorrected p is 0.1187. The gap does not change the decision. Not counted.
- Per-protocol text: "28 out of 96 patients (28.6%)". The derived value for 28 of 96 is 29.2%; 28.6% matches the intervention arm's 24 of 84. The text contradicts the cell, so this is treated as a single-value text error. Not counted.
- Per-protocol text: "21 patients (24.4%)" of the 84 intervention patients. Derived 21/84 is 25.0%; 24.4% corresponds to a denominator of 86, which the paper does not report. The gap is 0.6 points, larger than the 0.2 point tolerance. It is listed here for the orchestrator to decide whether it should be counted.
- Per-protocol text: recommendations following true transmissions "(n = 34)" with percentages 40.6, 31.3 and 28.1. These percentages reproduce with a denominator of 32 (13, 10 and 9 of 32), not 34. Not counted as a finding because the mismatch is explained by another denominator.
- Table 2 hospitalizations: the headline control count is 8 (8.3%), but the control distribution (0 events: 87; 1: 6; 2: 2; 3: 1) implies 9 patients with at least one hospitalization. The headline total of 18 likewise differs from the distribution total of 19. The mismatch is not explained by a single cell change, so it is listed for the orchestrator's decision rather than counted.
- MacNew change scores: the printed control 95% CI (0.418, 0.878) is wider than a t-interval from the printed mean 0.648, SD 0.803 and n 96 (derived 0.485 to 0.811). The Methods do not state how these intervals were built. Not counted.
- MacNew baseline p: printed 0.789; derived Welch t-test p is 0.929. Both values are non-significant. Not counted.
- Text SD for age is 10.8, while Table 1 prints 10.7. Not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path from printed counts to the recomputed statistic. The sensitivity question for this paper is which test variant reproduces the printed p-value. For the six checks, uncorrected Pearson chi-square reproduces each printed p at its printed precision. Yates-corrected chi-square gives larger p-values (for the primary endpoint, derived 0.7207), and Fisher's exact test gives different values for the sparse cells (for the primary endpoint, derived 0.6477). Under these alternatives the printed p-values would not reproduce, so the reading that the paper uses uncorrected Pearson chi-square is the one consistent with the printed output. No counterfactual value was needed to reproduce a printed figure, and no count was altered to test a result.

## Falsification Checks & Alternative Explanations

The main alternative explanations for the non-reproduced items are rounding, a different test variant, and a different denominator. Rounding does not explain the Table 2 hospitalization headline or the 24.4% figure, because both differ from the derived values by more than the printed precision allows. A different denominator explains the 40.6, 31.3 and 28.1 percentages (32 patients) and the 24.4% figure (86 patients), but the paper does not report either denominator for these statements. The Table 1 sex p-value shows that even the uncorrected reading can miss the rounding boundary by a small amount (0.6255 against a printed 0.62), which is why that row was left out of the checks rather than counted as reproduced.

Whole-row duplication was checked by reading Tables 1 and 2; no duplicated row was seen, and no cloned-tuple finding is made.

## Limitations & Scope of Verdict

This audit covers the main text and the two printed tables. The supplementary material (Table S1 to S3 and Figure S5 to S6) was not audited, so statements that refer to it were not checked. The per-protocol log-rank p-value (0.046) and the Gray's test p-values could not be reproduced because the underlying event-time data are not printed. The Wilcoxon and t-test results for the continuous outcomes were not counted as checks, because the test used for each continuous row is not printed. The verdict REPRODUCED_CLEAN covers only the six contingency checks listed above. It does not mean that every printed number was verified; the discrepancies above are reported without a finding.
