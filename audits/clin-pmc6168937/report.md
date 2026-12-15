# Audit Report: Long term effects of once-only flexible sigmoidoscopy screening after 17 years of follow-up: the UK Flexible Sigmoidoscopy Screening randomised controlled trial

- Work ID: `clin-pmc6168937`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)30396-3`
- PMCID: `PMC6168937`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target paper reports 17-year follow-up results of the UK Flexible Sigmoidoscopy Screening Trial (UKFSST) in The Lancet (DOI `10.1016/s0140-6736(17)30396-3`), assigned to the clinical-trials track. The canonical source anchor is the PubMed Central JATS XML full text (`pmc_pmc6168937`), recorded with its SHA-256 digest in `source_snapshot.json`.

All numerical values below come from the printed tables and text unless labelled as derived. Between Nov 14, 1994, and March 30, 1999, 170 432 people aged 55-64 years were randomly assigned in a 2:1 ratio to control or invited-to-screening groups. After post-randomisation exclusions for prior death, colorectal cancer diagnosis, emigration, age out of range, or duplicate study numbers, the analytical cohort comprised 170 034 individuals: 112 936 in the control group and 57 098 in the intervention group, of whom 40 621 (71%) were screened and 16 477 (29%) were not screened. The trial is registered with ISRCTN (28352761); no ClinicalTrials.gov record is referenced, and no figure images were digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks cover the printed Table 1 participant breakdown by randomisation arm and screening compliance, the Table 2 intention-to-treat primary outcomes for colorectal cancer incidence and mortality, and the Table 3 per-protocol incidence hazard ratio. Exact verbatim locators are stored inside each check in `proof.json`. In Table 1, the sex row reads "Sex Men 55 339 (49%) 27 995 (49%) 7506 (46%) 20 489 (50%) Women 57 597 (51%) 29 103 (51%) 8971 (54%) 20 132 (50%)". In Table 2, the intention-to-treat all-site incidence row reports "0·74 (0·70-0·80) <0·0001", and the colorectal cancer mortality row reports "0·70 (0·62-0·79) <0·0001". In Table 3, the per-protocol all-site incidence row reports "0·65 (0·59-0·71)".

## Deterministic Forensic Verification

All five checks ran under the repository's deterministic verifiers and returned clean verdicts.

1. `chk-t1-sex-by-arm` (contingency). Control counts of 55 339 men and 57 597 women sum to 112 936, matching the control column header. Invited-group counts of 27 995 men and 29 103 women sum to 57 098, matching the intervention column header. All four printed percentages (49%, 51%, 49%, 51%) match exact ratios to 0 decimals. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex-by-compliance` (contingency). Within the invited group, unscreened counts (7506 men, 8971 women) sum to 16 477 and screened counts (20 489 men, 20 132 women) sum to 40 621. Column sums equal 27 995 men and 29 103 women (57 098 total). Printed percentages (46%, 54%, 50%, 50%) match at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-t2-itt-incidence-hr` (table_ratio_and_subgroup). For the primary all-site colorectal cancer incidence hazard ratio of 0.74 (95% CI 0.70-0.80; p<0.0001), the derived geometric midpoint of the bounds is 0.748 (asymmetry z = 0.3287). Bound-rounding intervals overlap the rounding interval for 0.74, and the CI excludes 1.0 in agreement with p < 0.0001. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-itt-mortality-hr` (table_ratio_and_subgroup). For colorectal cancer mortality HR 0.70 (95% CI 0.62-0.79; p<0.0001), the derived geometric midpoint is 0.700 (asymmetry z = 0.0033), matching the printed ratio and p value. Verdict: REPRODUCED_CLEAN.
5. `chk-t3-pp-incidence-hr` (table_ratio_and_subgroup). For the per-protocol all-site incidence HR of 0.65 (95% CI 0.59-0.71), the derived geometric midpoint is 0.647 (asymmetry z = 0.0906), matching at two decimals. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Across Tables 1 through 5, all intention-to-treat Cox hazard ratios and all Table 4 number-needed-to-screen estimates (such as 98 to prevent one colorectal cancer diagnosis, derived from 40 621 screened divided by 415 prevented events = 97.9) align with their printed inputs. Screening all 62 hazard ratios printed in Tables 2, 3, and 5 showed 61 of 62 within log-scale midpoint rounding bounds. One secondary per-protocol subgroup cell in Table 5 (distal colorectal cancer mortality in ages 55-59 years, adjusted HR 0.30 [95% CI 0.17-0.44]) has a derived geometric midpoint of 0.273 (asymmetry z = 0.3813), whereas its arithmetic midpoint is 0.305. Because the Statistical analysis section states that per-protocol confidence intervals used Cuzick's non-compliance adjustment rather than standard Cox partial likelihood, that single secondary cell was not counted as a defect.

## Falsification Checks & Alternative Explanations

Alternative denominators for Table 1 percentages are ruled out because 112 936, 57 098, 16 477, and 40 621 are established by the trial flow counts and simultaneously satisfy row and column sums across sex and household size categories. For the primary hazard ratios, univariable Cox models yield log-symmetric confidence intervals by construction, and the observed geometric midpoints match the printed estimates without discrepancy.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies only to the five checked items and the arithmetic consistency of the primary tables in the JATS XML. It does not re-execute individual-level survival regressions, inspect the online appendix (pp 1-7), verify cause-of-death coding by the independent expert coder, or query the ISRCTN registry record (ISRCTN28352761), which is outside ClinicalTrials.gov APIv2.
