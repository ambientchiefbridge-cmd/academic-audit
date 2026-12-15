# Audit Report: Adding 6 months of androgen deprivation therapy to postoperative radiotherapy for prostate cancer (RADICALS-HD)

- Work ID: `clin-pmc7616360`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(24)00548-8`
- PMCID: `PMC7616360`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited target is the phase 3, international, multicentre, open-label randomised controlled trial comparing postoperative radiotherapy alone (no ADT, n=737) against radiotherapy plus 6 months of short-course androgen deprivation therapy (short-course ADT, n=743) in 1480 patients with localised prostate cancer after radical prostatectomy, published in The Lancet (DOI 10.1016/s0140-6736(24)00548-8). Canonical sources are the PubMed Central JATS XML (`pmc_pmc7616360`) and ClinicalTrials.gov record NCT00541047 (`ctgov_nct00541047`), both hashed in `source_snapshot.json`.

No figure image was read, and no supplementary appendix file was parsed.

## Audited Claims & Verbatim Quotes

Four claims were verified against verbatim locators in `proof.json`:

1. Table 2 primary metastasis-free survival hazard ratio (`T2`): 142 vs 126 events, HR 0.886 (95% CI 0.688-1.140), log-rank p=0.35.
2. Table 2 secondary clinical progression-free survival hazard ratio (`T2`): 210 vs 131 events, HR 0.544 (95% CI 0.433-0.684), log-rank p<0.0001.
3. Table 1 baseline positive surgical margins (`T1`): Absent 285 (39%) vs 271 (36%) [total 556]; Present 452 (61%) vs 472 (64%) [total 924].
4. ClinicalTrials.gov registration (`abstract`): NCT00541047 (and ISRCTN40814031).

## Deterministic Forensic Verification

All four checks passed under the repository kernel with zero discrepancies:

1. `chk-t2-mfs-hr` (table_ratio_and_subgroup): Geometric midpoint of 0.688 and 1.140 is 0.8856 (printed 0.886), and the implied Wald p-value is 0.3472 (printed 0.35). Verdict: REPRODUCED_CLEAN.
2. `chk-t2-cpfs-hr` (table_ratio_and_subgroup): Geometric midpoint of 0.433 and 0.684 is 0.5442 (printed 0.544), and the implied Wald p-value is <0.0001 (printed <0.0001). Verdict: REPRODUCED_CLEAN.
3. `chk-t1-margins-contingency` (contingency): Row totals 737 and 743 and column totals 556 and 924 sum to 1480. Exact percentages (38.67%, 61.33%, 36.47%, 63.53%) match all four printed integers (39%, 61%, 36%, 64%). Verdict: REPRODUCED_CLEAN.
4. `chk-registry-nct00541047` (registry_diff): NCT00541047 was submitted on 2007-10-05 before the 2007-11 start date. Both the 2019 protocol amendment changing the primary endpoint from disease-specific survival to metastasis-free survival (following ICECaP surrogate validation) and the analysis of 1480 none-vs-short patients out of the 4236-patient RADICALS protocol are explicitly disclosed in Methods. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All five hazard ratios in Table 2 (0.886, 0.882, 0.816, 0.544, and 0.543) match their geometric CI midpoints within 0.001, and their Wald p-values agree with the printed stratified log-rank p-values (0.35, 0.42, 0.24, <0.0001, <0.0001). Table 1 percentages across Gleason score, T stage, lymph node involvement, CAPRA-S score, and Charlson Comorbidity Index match available-case denominators after subtracting the printed missing counts.

## Falsification Checks & Alternative Explanations

In Table 3 (RTOG maximum toxicity), the footnote states that data were missing for 6 participants in the no ADT group and 9 in the short-course ADT group (complete-case denominators 731 and 734). Table 3 percentages use the total arm denominators (737 and 743, e.g., 407/737 = 55.2% -> 55%, 442/743 = 59.5% -> 59%), whereas the Results prose reports "121 (17%) of 737" and "100 (14%) of 743" using the complete-case percentages (121/731 = 16.55% -> 17%, 100/734 = 13.62% -> 14%). Because missingness of 6 and 9 participants is explicitly disclosed in the Table 3 footnote, this is a denominator-convention difference rather than an error.

## Limitations & Scope of Verdict

This REPRODUCED_CLEAN verdict applies only to the four deterministic checks above and does not verify appendix tables, individual-level Cox or competing-risks models, or figures. Crossref citation-integrity checks returned HTTP 429 during precheck.
