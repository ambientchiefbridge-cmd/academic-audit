# Audit Report: Intraoperative ketamine for prevention of postoperative delirium or pain after major surgery in older adults: an international, multicentre, double-blind, randomised clinical trial.

- Work ID: `clin-pmc5644286`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(17)31467-8`
- PMCID: `PMC5644286`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The audited article is the PODCAST international multicentre double-blind randomised clinical trial published in *The Lancet* (DOI `10.1016/s0140-6736(17)31467-8`, PMCID `PMC5644286`, NIHMS author-accepted manuscript). Canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc5644286`) and ClinicalTrials.gov record `NCT01690988` (`ctgov_nct01690988`), both recorded with SHA-256 checksums in `source_snapshot.json`.

Between Feb 6, 2014, and June 26, 2016, 1360 patients were assessed and 672 were randomly allocated across three arms: placebo (`n=222`), low-dose ketamine `0.5 mg/kg` (`Lo-K`, `n=227`), and high-dose ketamine `1 mg/kg` (`Hi-K`, `n=223`). Eighteen patients lacked postoperative delirium assessments, leaving 654 patients for primary delirium incidence analysis (`Table 3`).

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to exact JATS XML strings. In Results (`.//sec[@id='S17']`), the postoperative nausea and vomiting (PONV) sentence reads `The overall proportion of patients who complained of postoperative nausea or vomiting over three postoperative days was high (285/672 [42.4%]), but there was no significant difference in the incidence of this complication across the three groups (P=92/222 [41.4%], Lo-K=90/227 [39.6%], Hi-K=83/223 [37.2%]; p=0.66).` and the mixed-effects model sentence ends with `and median opioid consumption (F [2,399]=0.75, p=0.47).` In Table 3 (`.//table-wrap[@id='T3']`), cumulative delirium incidence reads `Any Postoperative Day ... Either (n =654) 128(20%) 43(20%) 39(18%) 46(21%)`. In Table 2 (`.//table-wrap[@id='T2']`), adjusted logistic regression estimates read `Lo-K Study Arm −0.106 0.686 0.900 0.539 1.501` and `Hi-K Study Arm −0.028 0.914 0.973 0.587 1.611`. In Methods (`.//sec[@id='S7']`), registration reads `(The PODCAST trial is registered in clinicaltrials.gov; NCT01690988)`.

## Deterministic Forensic Verification

1. `chk-ponv-margin-impossibility` (`contingency`): The three randomized arm totals (`222 + 227 + 223`) sum exactly to 672, and their PONV numerators (`92`, `90`, `83`) reproduce the printed arm percentages (`41.4%`, `39.6%`, `37.2%`) and yield uncorrected chi-squared p = 0.6581 (matching printed `p=0.66`). However, `92 + 90 + 83 = 265` (`39.4%` of 672), which contradicts the printed overall count of `285/672 [42.4%]` by 20 events (3.0 percentage points). Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t3-delirium-either` (`contingency`): Delirium counts across Placebo (`43/217`), Lo-K (`39/221`), and Hi-K (`46/216`) sum to 128 cases out of 654 assessed participants (`672 - 18`). Verdict: REPRODUCED_CLEAN.
3. `chk-t2-or-lok` (`table_ratio_and_subgroup`): Log-scale midpoint of `(0.539, 1.501)` is 0.8995 versus printed 0.900. Verdict: REPRODUCED_CLEAN.
4. `chk-t2-or-hik` (`table_ratio_and_subgroup`): Log-scale midpoint of `(0.587, 1.611)` is 0.9724 versus printed 0.973. Verdict: REPRODUCED_CLEAN.
5. `chk-nhst-opioid-f` (`nhst`): Analytical `F(2, 399) = 0.75` yields `p = 0.4730`, matching printed `p=0.47`. Verdict: REPRODUCED_CLEAN.
6. `chk-registry-nct01690988` (`registry_diff`): Registration submitted on 2012-08-07 preceded 2014-02-01 study start by 543 days; randomized sample (`672`) vs registered enrollment (`746`, ratio 0.9008) and primary delirium outcome match. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

To test whether the `285` overall PONV total could reflect a single-arm typo while preserving `285`, we added 20 events to each arm in turn: adding 20 to Placebo (`112/222`) yields `50.5%` and `chi2 p=0.011`; adding 20 to Lo-K (`110/227`) yields `48.5%` and `chi2 p=0.051`; adding 20 to Hi-K (`103/223`) yields `46.2%` and `chi2 p=0.350`. None of those alternatives reproduces either the printed arm percentages or the printed `p=0.66`, whereas `92 + 90 + 83 = 265` (`39.4%`) satisfies all three arm percentages and `p=0.66` simultaneously.

## Falsification Checks & Alternative Explanations

We checked whether an extra subgroup, missing-data denominator, or fourth arm could explain `285/672`. No fourth arm exists (`222 + 227 + 223 = 672`), and the denominator in `(285/672 [42.4%])` is explicitly 672. Note that `285/672 = 42.41%` rounds to `42.4%`, showing that `42.4%` was computed directly from `285/672` rather than from a transcription error in the percentage alone.

We also verified other printed figures before finalizing the verdict: hallucinations (`40/222`, `45/227`, `62/223`; `p=0.01`) and nightmares (`18/222`, `27/227`, `34/223`; `p=0.03`) were tested per Methods with the 1-df Cochran-Armitage trend test rather than a 2-df chi-squared test and are consistent with that method. Separately, as an uncounted observation in Table 5 (`T5`), the row for `Post-Operative Day 3 AM -Pain level when taking a deep breath` (`n=517`, medians `35`, `34`, `34.5`, `35.5`) repeats verbatim the exact `n=517` and all four arm medians and IQRs from `Post-Operative Day 2 AM -Pain level when taking a deep breath`, even though Day 3 AM rest (`n=487`) and moving (`n=488`) have smaller sample sizes.

## Limitations & Scope of Verdict

This audit evaluates printed prose and tables in the PMC author-accepted JATS XML (`PMC5644286`) and ClinicalTrials.gov record `NCT01690988`. It does not examine the supplementary online appendix or patient-level REDCap records, nor does it check whether the final typeset journal PDF amended the PONV sum or Table 5 Day 3 AM row. As summarized in `what_still_stands`, the primary delirium findings, Table 2 odds ratios, opioid outcomes, and hallucination/nightmare safety results remain intact.
