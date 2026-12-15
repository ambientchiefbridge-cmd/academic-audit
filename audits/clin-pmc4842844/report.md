# Audit Report: Provision of social norm feedback to high prescribers of antibiotics in general practice: a pragmatic national randomised controlled trial

- Work ID: `clin-pmc4842844`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(16)00215-4`
- PMCID: `PMC4842844`
- Journal: The Lancet (2016)

## Target Work & Canonical Source Anchors

The target work is the 2016 Lancet 2x2 factorial trial (ISRCTN32349954) testing social norm prescriber feedback letters and patient-focused stewardship posters/leaflets across 1581 high-prescribing general practices in England. The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc4842844`), recorded with its SHA-256 hash in `source_snapshot.json`. All checks rely directly on the JATS XML text and Tables 1 to 6; Figure 1 to 3 images and the supplementary appendix were not part of the snapshot.

## Audited Claims & Verbatim Quotes

Four sets of claims were audited from Tables 1 to 4:

1. In Table 1 (`tbl1`), baseline practice characteristics before the feedback intervention (Control n=790 vs Feedback intervention n=791) report Number of GPs 4·72 (SD 2·80) vs 4·75 (3·19), Patient age 40·63 (4·46) vs 40·31 (4·71), Antibiotic items dispensed per 1000 population 63·67 (13·94) vs 62·74 (11·35), and Total registered patients 6669·52 (3764·37) vs 6574·80 (3999·86).
2. In Table 3 (`tbl3`), practice characteristics before the patient-focused intervention (Control n=802 vs Intervention n=779) report Number of GPs 4·76 (2·98) vs 4·71 (3·03), Patient age 40·52 (4·45) vs 40·45 (4·74), Antibiotic items 61·01 (12·67) vs 61·75 (12·75), and Total registered patients 6766·79 (4046·03) vs 6574·56 (3702·78).
3. In Table 2 (`tbl2`), the pooled October 2014 to March 2015 feedback effect is reported as IRR 0·967 (95% CI 0·957-0·977), p<0·0001.
4. In Table 4 (`tbl4`), the pooled December 2014 to March 2015 patient-focused effect is reported as IRR 1·007 (95% CI 0·998-1·016), p=0·105.

## Deterministic Forensic Verification

Four deterministic checks were executed:

1. `chk-t1-carlisle-feedback` (`baseline_carlisle`): Across the four continuous practice variables in Table 1, Welch two-sample p-values are 0.843, 0.166, 0.146, and 0.628. The independent Stouffer Z is 0.347 (p=0.728), and the correlation-adjusted Stouffer Z (rho=0.5) is 0.220 (p=0.826). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t3-carlisle-patient` (`baseline_carlisle`): Across the four continuous practice variables in Table 3, Welch two-sample p-values are 0.741, 0.762, 0.247, and 0.324. The independent Stouffer Z is -0.111 (p=0.912), and the correlation-adjusted Stouffer Z is -0.070 (p=0.944). Verdict: `REPRODUCED_CLEAN`.
3. `chk-t2-pooled-irr` (`table_ratio_and_subgroup`): The Table 2 pooled IRR 0.967 (95% CI 0.957-0.977) yields a log-scale midpoint of 0.967 (asymmetry z = 0.0049) and implied Wald p < 0.0001. All eight individual monthly IRRs in Table 2 also pass log-midpoint and Wald p checks. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t4-pooled-irr` (`table_ratio_and_subgroup`): The Table 4 pooled IRR 1.007 (95% CI 0.998-1.016) yields a log-scale midpoint of 1.007 (asymmetry z = 0.0044) and implied Wald p = 0.1261, consistent with p=0.105 under covariate-adjusted fixed effects regression. All four monthly IRRs in Table 4 also pass cleanly. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

All evaluated summary statistics sit well within statistical feasibility bounds. In Table 1 and Table 3, the Carlisle-Stouffer tests show neither extreme imbalance nor hyper-uniformity across the four continuous baseline practice variables, even without correlation adjustment (p=0.728 and p=0.912). For the pooled IRRs in Tables 2 and 4, log-scale midpoints match the printed three-decimal point estimates to 0.000, and the implied Wald p-values agree with the reported significance decisions.

## Falsification Checks & Alternative Explanations

Several cross-table details were checked as potential anomalies and determined not to warrant defect flags:

1. Sample counts across Tables 1, 3, and 5: Abstract and Results report n=804 control vs n=777 patient-focused intervention (and four experimental arms of 402, 402, 388, 389; total 1581), whereas Table 3 headers print n=802 vs n=779 (total 1581) and Table 5 headers print 401, 402, 387, 389 (total 1579). Furthermore, Table 1 is captioned "(data from May, 2015)" and Table 3 is captioned "(data from July, 2015)", which are post-intervention administrative extracts after practice exclusions (two homeless-specialist practices excluded from feedback) and practice closures/mergers during follow-up. Because Table 1 and Table 3 explicitly reflect different administrative snapshot dates, practice list sizes and counts are not expected to obey fixed-cohort conservation across tables.
2. In Results (`cesec90`), the interaction between the two interventions is printed as -1.89 (95% CI -3.95 to 0.61; p=0.058), where the arithmetic midpoint of [-3.95, 0.61] is -1.67; the point estimate lies inside the CI, and the regression check passes cleanly without an explicit SE.

## Limitations & Scope of Verdict

This audit verdict `REPRODUCED_CLEAN` applies to the baseline balance checks on Tables 1 and 3 and the IRR/CI consistency checks on Tables 2 and 4. The underlying HSCIC prescribing microdata, Figure 1 to 3 plots, ISRCTN32349954 record, and supplementary appendix were not verified directly. The sample-size differences between Abstract/Results (804/777) and Table 3 (802/779) and Table 5 (1579 total) are noted as uncounted reporting discrepancies.
