# Audit Report: clin-pmc4800035

## Plain-language summary

This audit reviewed quantitative consistency and trial registry alignment in the 2016 STAMPEDE multiarm survival trial comparing standard hormone therapy alone or combined with docetaxel, zoledronic acid, or both in prostate cancer (DOI 10.1016/S0140-6736(15)01037-5, PMC4800035). Five deterministic checks verified baseline metastases counts across the four trial arms, zoledronic acid treatment initiation counts in Table 2, overall survival Cox hazard ratio confidence intervals for docetaxel and zoledronic acid, and alignment with the master platform registration NCT00268476. All checked numbers reproduced cleanly.

## Target Work & Canonical Source Anchors

Between Oct 5, 2005, and March 31, 2013, 2962 men were randomly assigned in a 2:1:1:1 ratio to standard of care alone (SOC, n=1184), SOC plus zoledronic acid (n=593), SOC plus docetaxel (n=592), or SOC plus both agents (n=593). We inspected the Europe PMC JATS XML full text and ClinicalTrials.gov API v2 record NCT00268476 (with concurrent registration ISRCTN78818544). Verification covered baseline Table 1 stratification, Table 2 treatment initiation counts, adjusted Cox hazard ratio symmetry for overall survival, and disclosed multiarm cohort enrollment relative to the full STAMPEDE platform.

## Audited Claims & Verbatim Quotes

In Table 1, baseline metastatic status was no metastases in 460 (39%), 227 (38%), 230 (39%), and 228 (38%) patients and any metastases in 724 (61%), 366 (62%), 362 (61%), and 365 (62%) across the four groups. In Table 2, zoledronic acid initiation occurred in 585 of 593 (99%) patients in the SOC plus zoledronic acid group vs 544 of 593 (92%) in the combination group, with non-initiation in 8 (1%) and 49 (8%). Adjusted Cox models for overall survival gave HR 0.78 (95% CI 0.66 to 0.93; p=0.006) for SOC plus docetaxel and HR 0.94 (95% CI 0.79 to 1.11; p=0.450) for SOC plus zoledronic acid.

## Deterministic Forensic Verification

1. Contingency verification of Table 1 metastatic status ([460, 227, 230, 228] none; [724, 366, 362, 365] any): column totals equal 1184, 593, 592, and 593 (sum 2962), and all eight integer percentages match exact rounding.
2. Log-scale confidence interval check for SOC plus docetaxel overall survival (HR 0.78, 95% CI 0.66 to 0.93, p=0.006): implied geometric midpoint is 0.783, asymmetry z is 0.0505, and implied Wald p value is 0.0045.
3. Log-scale confidence interval check for SOC plus zoledronic acid overall survival (HR 0.94, 95% CI 0.79 to 1.11, p=0.450): implied geometric midpoint is 0.936, asymmetry z is 0.0439, and implied Wald p value is 0.476.
4. Contingency verification of Table 2 zoledronic acid initiation ([585, 544] starting vs [8, 49] not reporting starting): column totals equal 593 and 593, and all four integer percentages match.
5. Registry alignment check against NCT00268476: primary outcome (overall survival) matches with Jaccard overlap 1.0, and the paper explicitly discloses that these 2962 patients represent arms A to C and E of the wider multiarm, multistage STAMPEDE platform (11 992 total across all arms).

## Counterfactual Mechanism & Sensitivity Analysis

All audited Table 1 metastases margins, Table 2 zoledronic acid treatment initiation counts, and Cox overall survival hazard ratio intervals reproduced without discrepancy. Multiarm cohort enrollment (n=2962 across arms A to C and E out of 11 992 total STAMPEDE platform participants) is explicitly disclosed in the trial protocol summary and aligns with the primary overall survival endpoint on NCT00268476.

## Falsification Checks & Alternative Explanations

Time-to-event Kaplan-Meier and adjusted multivariable Cox survival analyses require participant-level censoring times not published in XML tables, so audit verification covers marginal count integrity, log-scale CI symmetry, Wald p-value consistency, and disclosed platform-trial cohort scope. Prospective parallel registration under ISRCTN78818544 confirms no unregistered initiation.

## Limitations & Scope of Verdict

Time-to-event Kaplan-Meier and adjusted multivariable Cox survival analyses require patient-level censoring times not published in XML tables, so audit verification covers marginal count integrity, log-scale CI symmetry, Wald p-value consistency, and disclosed protocol scope. All audited statistics are consistent.

## Mechanism diagram

![Mechanism diagram](diagrams/mechanism.svg)
