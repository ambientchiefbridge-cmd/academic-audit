# Audit Report: Shared decision making in patients with low risk chest pain: prospective randomized pragmatic trial.

- Work ID: `clin-pmc5152707`
- Track: `clinical-trials`
- DOI: `10.1136/bmj.i6165`
- PMCID: `PMC5152707`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

- `pmc_pmc5152707` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=5152707&retmode=xml` (SHA-256: `1a2aaff09e6e6657663b7cddd12306125c25f6336515a97b8f97df5615e5ca42`)
- `ctgov_nct01969240` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01969240` (SHA-256: `02a636c322cba4ab167f758e13e7267672b396f4a7e06448d70fc10703a9255e`)

Hess et al. (2016) report a multicenter pragmatic parallel randomized controlled trial across six US emergency departments evaluating the "Chest Pain Choice" shared decision-making aid against usual care in adults presenting with low-risk chest pain. Out of 3236 screened individuals from October 2013 to August 2015, 913 were randomized; 13 post-randomization exclusions and 2 consent withdrawals left 898 analyzed participants (451 decision aid, 447 usual care) and 361 participating clinicians. The article was accepted on 2016-11-03 and published on 2016-12-05. ClinicalTrials.gov record NCT01969240 was submitted on 2013-10-17 (16 days after the month-precision start date 2013-10) and lists actual enrollment of 898, primary completion in 2015-08, study completion in 2015-12, and results submission on 2016-10-27.

## Audited Claims & Verbatim Quotes

Three numerical inconsistencies and five reproducing benchmarks were anchored directly to the canonical JATS XML (`pmc_pmc5152707`) and ClinicalTrials.gov record (`ctgov_nct01969240`):

1. **Observation unit admission 95% CI vs. 30-day cardiac stress testing 95% CI (Results, body text and Table 3):**
   > "observation unit for cardiac stress testing or CCTA (decision aid, 37.3% v usual care, 52.1%; absolute difference 14.8%, 95% confidence interval 1.1% to 13.9%), and a significantly lower proportion underwent cardiac stress testing within 30 days (decision aid, 38.1% v usual care, 45.6%; 7.5%, 1.1% to 13.9%; table 3 )."

   In Table 3, observation unit admission is `225 (52.1)` for usual care and `165 (37.3)` for decision aid (`P < 0.001`), while 30-day cardiac stress testing is `204 (45.6)` for usual care and `172 (38.1)` for decision aid (`P = 0.013`).

2. **Table 1 annual income respondent counts vs. header sample size (`tbl1`):**
   > "Annual income ($) (n=850): <20 000 84 (18.8) 92 (20.4) 20 000-30 000 39 (8.7) 36 (8.0) 30 000-40 000 46 (10.3) 44 (9.8) 40 000-60 000 65 (14.5) 56 (12.4) 60 000-80 000 59 (13.2) 58 (12.9) 80 000-100 000 37 (8.3) 50 (11.1) >100 000 93 (20.8) 100 (22.2)"

3. **Clinician recommendation count in Results prose vs. Table 2 (`body` and `tbl2`):**
   > "Most (n=217, 62.7%) clinicians would recommend the decision aid to others, and 62.9% (n=273) would want to use a decision aid for other decisions."

   Table 2 ("Would recommend to others: Yes (1-2)") reports `175 (41.9)` for usual care and `271 (62.7)` for decision aid (`P < 0.001`).

4. **Reproducing benchmarks:** Table 2 primary knowledge outcome (`3.6 (1.5)` vs. `4.2 (1.5)`, mean difference `0.66`, 95% CI `0.46 to 0.86`), Table 3 shared management decision distribution (`432` usual care and `442` decision aid responses, `P < 0.001`), 11 Table 1 baseline covariates, and the `"Clarification of primary outcome"` disclosure (`NCT01969240`).

## Deterministic Forensic Verification

- **`chk_obs_unit_ci_containment` (`regression_consistency` -> `REGRESSION_CI_STAT_IMPOSSIBILITY`):** Testing `beta = 14.8` against `ci_low = 1.1` and `ci_high = 13.9` (`df_resid = 872`) yields `point_estimate_outside_ci`. A reported difference of `14.8%` lies `0.9` percentage points above the upper bound of `[1.1%, 13.9%]`.
- **`chk_table1_income_margin` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`):** Summing the seven mutually exclusive income rows yields `423` in usual care and `436` in decision aid, for a grand total of `859` against `stated_subject_n = 850` (`pseudoreplicated_table_exceeds_subject_n`, ratio `1.0106`, excess `+9`).
- **`chk_clinician_recommend_text_count` (`contingency` -> `CONTINGENCY_MARGIN_IMPOSSIBILITY`):** In the decision aid arm of Table 2 (`271 + 148 + 13 = 432` clinician responses), testing the prose count `217` against denominator `432` yields `50.23%`, contradicting the reported `62.7%` (`percentage_mismatch`, delta `12.47` percentage points).
- **`chk_stress_test_30d_ci` (`regression_consistency` -> `REPRODUCED_CLEAN`):** For 30-day cardiac stress testing (`204/447 = 45.64%` vs. `172/451 = 38.14%`), `beta = 7.5%` and `se = 3.2835%` produce `expected_ci = [1.0557, 13.9443]`, matching `1.1% to 13.9%`.
- **`chk_knowledge_primary_ci` (`regression_consistency` -> `REPRODUCED_CLEAN`):** For the eight-item knowledge score (`3.6 (SD 1.5)` vs. `4.2 (SD 1.5)`), `beta = 0.66` and `se = 0.1001` produce `[0.4635, 0.8565]`, matching `0.46 to 0.86`.
- **`chk_table3_shared_decision_contingency` (`contingency` -> `REPRODUCED_CLEAN`):** All eight cell percentages in the `4x2` shared management decision block match column totals `432` and `442`, with Pearson chi-square `33.9884` (`P = 2.0e-7 < 0.001`).
- **`chk_baseline_carlisle_table1` (`baseline_carlisle` -> `REPRODUCED_CLEAN`):** Across 11 Table 1 covariates (4 continuous, 7 categorical), independent Stouffer `Z = 0.7982` (`P = 0.4248`), correlation-adjusted `Z = 0.3259` (`rho = 0.5`, `P = 0.7445`), and Fisher combined `P = 0.4496`.
- **`chk_registry_alignment_nct01969240` (`registry_diff` -> `REPRODUCED_CLEAN`):** Registry actual enrollment (`898`) matches analyzed `N = 898` (`ratio = 1.0`), day-1 evaluation timeframe matches, and the primary-outcome wording difference is explicitly explained in the paper.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For observation unit admission (`225/432 = 52.083%` usual care vs. `165/442 = 37.330%` decision aid), the raw difference is `14.753%` (`14.8%`), with binomial standard error `3.327%` and an unadjusted Wald 95% CI of `8.23% to 21.27%` (`8.2% to 21.3%`). The published text instead prints `(1.1% to 13.9%)`, which is identical to two decimal places (`1.06% to 13.94%`) to the unadjusted Wald 95% CI of the immediately following outcome in the same sentence: 30-day cardiac stress testing (`45.64% - 38.14% = 7.50%`). Replacing `1.1% to 13.9%` with `8.2% to 21.3%` restores point-estimate containment and leaves the qualitative finding (`P < 0.001`) unchanged.

For Table 1 annual income, the bracket counts sum to `859` (`423 + 436`), while Table 1 uses total arm sizes (`447` and `451`) as percentage denominators (`84/447 = 18.8%`, `92/451 = 20.4%`). Changing the header label from `(n=850)` to `(n=859)` resolves the count mismatch, as `850` vs. `859` is consistent with a single-digit header transcription error (`0` vs. `9`). Similarly, in Results clinician acceptability, replacing `n=217` with Table 2's `271` restores `271/432 = 62.73%` (`62.7%`).

## Falsification Checks & Alternative Explanations

We tested benign explanations for each confirmed discrepancy and for other numerical differences in the paper:

1. **Model adjustment and clustering:** Methods state that linear and multinomial logistic models included study site indicators. While site adjustment explains why the Table 3 p-value for 30-day cardiac stress testing (`P = 0.013`) differs from an unadjusted `2x2` chi-square (`P = 0.0227`)—so we did not flag `0.013` as an error—no site-adjusted regression model can produce a 95% CI `[1.1%, 13.9%]` whose upper bound lies below its own `14.8%` point estimate.
2. **Rounding and table footnotes:** Table 3 contains no footnote defining an asymmetric or one-sided interval for observation unit admission. Table 1 footnotes define currency conversion and risk tools and do not indicate multi-select income brackets (`859` vs. `850`), whereas the adjacent education block (`n=881`) sums to `440 + 441 = 881` without excess.
3. **Transposition vs. missingness in clinician acceptability:** In Results, `271` cannot become `217` through subgroup exclusion because `217 / 0.627 = 346.1` does not correspond to any denominator in Table 2, whereas `271 / 432 = 62.73%` matches Table 2 directly (`n=217` is a two-digit transposition of `271`).
4. **Registration timing:** Although `precheck_leads.json` noted a 16-day registration lag, `NCT01969240` records start date as month-precision `2013-10` (defaulted to `2013-10-01`) and submission on `2013-10-17`, well inside prospective norms, and the `2018-08-06` post-completion update reflects posting of trial results.

## Limitations & Scope of Verdict

This audit relies exclusively on summary statistics in the published JATS XML (`PMC5152707`), the public ClinicalTrials.gov APIv2 JSON (`NCT01969240`), and the study's reported analytical methods. Individual participant-level microdata, site-level stratified regression outputs, and the separate healthcare utilization manuscript were not part of the canonical source bundle, so site-adjusted confidence intervals for observation unit admission could not be recomputed directly from raw data. The confirmed discrepancies are isolated reporting and transcription errors—one copy-pasted 95% CI, one table header count mismatch (`n=850` vs. `859`), and one two-digit prose transposition (`217` vs. `271`)—while the primary knowledge outcome, Table 3 shared decision proportions, baseline randomization balance, and trial registry alignment reproduced cleanly.
