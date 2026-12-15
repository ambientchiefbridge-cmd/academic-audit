# Audit Report: Comparison of [18F]flortaucipir and [18F]MK6240 for the detection of tau pathology in Alzheimer's disease (HEAD): a multicentre, prospective, cross-sectional, within-participant study

- Work ID: `clin-pmc13656316`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(26)00417-4`
- PMCID: `PMC13656316`
- Journal: Lancet (London, England)

## Target Work & Canonical Source Anchors

The target is the HEAD multicentre, prospective, cross-sectional, within-participant head-to-head comparison of `[18F]flortaucipir` and `[18F]MK6240` tau PET imaging across eight North American sites, published in The Lancet (DOI 10.1016/s0140-6736(26)00417-4). Canonical source anchors are the PMC JATS XML full text (`pmc_pmc13656316`) and ClinicalTrials.gov record NCT05361382 (`ctgov_nct05361382`), both recorded with SHA-256 digests in `source_snapshot.json`.

All values come from the JATS full text or cached ClinicalTrials.gov JSON unless labelled as derived. Between March 2, 2022, and Aug 27, 2025, 775 participants were enrolled and 682 completed all imaging and clinical procedures (38 young adults, 362 older cognitively unimpaired adults, 183 mild cognitive impairment, 99 dementia). No figure raster was inspected, and precheck reference lookup returned HTTP 429.

## Audited Claims & Verbatim Quotes

Five deterministic checks were run on the cognitively unimpaired Aβ-positive subgroup percentages in Results, Table 1 diagnostic and sex counts, two printed prevalence ratios with 95% CIs, and ClinicalTrials.gov NCT05361382 alignment. Table 1 lists Aβ positivity across the four diagnostic groups as "Aβ positivity 0·0 (0·0%) 77 (21%) 108 (59%) 87 (88%)" for n=38, 362, 183, and 99. Results paragraph 1 repeats "Among the older adults, 362 (53%) were cognitively unimpaired (aged 50-87 years; 21% Aβ-positive)". Results paragraph 3 reports medial temporal lobe (MTL) tau positivity in the same cognitively unimpaired group as "14 (16%) and 34 (39%) cognitively unimpaired Aβ-positive individuals, with [ 18 F]flortaucipir and [ 18 F]MK6240 respectively, displayed MTL tau positivity, corresponding to a prevalence ratio of 2·43 (1·50-3·94; p=0·0003; figure 2A ; appendix p 10)." In cognitively impaired Aβ-positive adults, neocortical positivity prevalence ratio reads "1·74, 95% CI 1·32-2·29; p<0·0001".

## Deterministic Forensic Verification

Five forensic kernel checks were executed against the canonical sources.

1. `chk-results-cu-abpos-mtl-pct` (`contingency`). Table 1 and Results paragraph 1 establish n=77 Aβ-positive cognitively unimpaired adults (77 / 362 = 21.27%, printed 21%), with zero missing Aβ values reported in Table 1 footnotes. In Results paragraph 3, all 362 cognitively unimpaired participants are partitioned into Aβ-negative (9 and 20) and Aβ-positive (14 and 34), summing exactly to the overall cognitively unimpaired totals of 23 (6%) and 54 (15%). However, 14 and 34 are printed as 14 (16%) and 34 (39%). Against Table 1's denominator n=77, derived percentages are 14 / 77 = 18.18% (18%) and 34 / 77 = 44.16% (44%), conflicting with 16% and 39%. Verdict: CONTINGENCY_MARGIN_IMPOSSIBILITY.
2. `chk-t1-sex-by-diagnosis` (`contingency`). Table 1 sex counts across the four diagnostic groups (23/38, 220/362, 82/183, 48/99 female; 15/38, 142/362, 101/183, 51/99 male) sum to 38, 362, 183, and 99 (grand total 682; 373 female, 309 male), and all eight percentages (61%, 39%, 61%, 39%, 45%, 55%, 48%, 52%) reproduce at 0 decimals. Verdict: REPRODUCED_CLEAN.
3. `chk-pr-cu-abpos-mtl` (`table_ratio_and_subgroup`). The MTL tau positivity prevalence ratio in cognitively unimpaired Aβ-positive adults is 2.43 (95% CI 1.50–3.94, p=0.0003). The derived geometric midpoint is 2.431 (asymmetry z=0.0018), and derived Wald p is 0.00031 against printed p=0.0003. Verdict: REPRODUCED_CLEAN.
4. `chk-pr-ci-abpos-neocort` (`table_ratio_and_subgroup`). The neocortical tau positivity prevalence ratio in cognitively impaired Aβ-positive adults is 1.74 (95% CI 1.32–2.29, p<0.0001). The derived geometric midpoint is 1.739 (asymmetry z=0.0056), and derived Wald p is 0.000081 (<0.0001). Verdict: REPRODUCED_CLEAN.
5. `chk-registry-nct05361382` (`registry_diff`). NCT05361382 is a non-randomised Phase 1 diagnostic PET imaging study (start 2022-03-02, first submitted 2022-04-29, 57 days post-start, within 90 days; actual enrollment 822 vs 682 analyzed [ratio 0.8297], with 775 enrolled and ongoing longitudinal follow-up to 2027-05-31). The paper explicitly presents the cross-sectional baseline report of the registered cross-sectional tau PET SUVR and cognitive association endpoints (`disclosed_in_paper: true`). Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All six metrics printed in Results paragraph 3 for cognitively unimpaired Aβ-positive participants—14 (16%), 34 (39%), 6.3 scanned per flortaucipir-positive case, 2.6 scanned per MK6240-positive case, 23 additional cases per 100, and NND 4.4—reconcile simultaneously to an unprinted denominator of n=88 (14/88 = 15.91% [16%]; 34/88 = 38.64% [39%]; 88/14 = 6.29 [6.3]; 88/34 = 2.59 [2.6]; 20/88 = 22.7% [23 per 100]; 88/20 = 4.40) or n=87 (14/87 = 16.09%, 34/87 = 39.08%, 87/20 = 4.35). Thus, Results paragraph 3 uses 87 or 88 Aβ-positive cognitively unimpaired adults whereas Table 1 and Results paragraph 1 report 77 (21% of 362), an unexplained discrepancy of 10–11 participants.

## Falsification Checks & Alternative Explanations

Methods state that participants were classified as Aβ-positive based on visual reads or Centiloid > 20, with sensitivity analyses using quantitative criteria alone or visual reads alone. One plausible explanation is that Table 1 printed Centiloid-based positivity (77/362 = 21%) while Results paragraph 3 used combined visual-or-Centiloid positivity (88/362 = 24%), or excluded participants differently; however, neither Table 1, its footnote, nor Results paragraph 3 discloses any change in definition or sample size between 77 and 88. Two minor observations were also noted without being counted: Results paragraph 1 prints 99 (14%) for dementia out of 682 (derived 14.52%, adjusted to sum to 100%), and MCI/dementia NND counts reflect 1–2 scan differences (107 vs 108 MCI Aβ+, 85 vs 87 dementia Aβ+).

## Limitations & Scope of Verdict

This FINDING_CONFIRMED verdict applies solely to the undisclosed denominator discrepancy between Table 1 (77 cognitively unimpaired Aβ-positive participants) and Results paragraph 3 (implying 87–88 participants). All diagnostic group totals, sex distributions, AUC discrimination estimates, prevalence ratios (2.22, 2.43, 1.19, 1.74), Centiloid staging analyses, and the study's conclusion of higher `[18F]MK6240` sensitivity remain intact. The supplementary appendix was not part of the source snapshot.
