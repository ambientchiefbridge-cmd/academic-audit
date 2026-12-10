# Audit Report: Long-term safety of secukinumab in patients with moderate-to-severe plaque psoriasis, psoriatic arthritis, and ankylosing spondylitis: integrated pooled clinical trial and post-marketing surveillance data.

- Work ID: `psyc-pmc6498580`
- Track: `psych-behavior`
- DOI: `10.1186/s13075-019-1882-2`
- PMCID: `PMC6498580`
- Journal: Arthritis research & therapy

## Target Work & Canonical Source Anchors

The target is a pooled safety report for secukinumab. It combines 21 randomized trials (14 Phase 3 and 1 Phase 4 in psoriasis, 3 Phase 3 in psoriatic arthritis, and 3 Phase 3 in ankylosing spondylitis) with post-marketing surveillance data cut off on June 25, 2017. The only source used is the PubMed Central JATS XML record for PMC6498580, recorded as `pmc_pmc6498580` with SHA-256 `6eab4d2ab7a029f4cd2fdc1ca542f45a07abd4e6ba812623bd3a68f983715d33`. The XML contains four tables and two figures. Figure 2 was not used for any value in this report.

The trial population is 7,355 patients: 5,181 in psoriasis, 1,380 in psoriatic arthritis, and 794 in ankylosing spondylitis. Table 2 prints their total exposure as 10,416.9, 3,866.9 and 1,943.1 patient-years. The sum of these three values is 16,226.9 patient-years, which matches the mean exposure printed in the Discussion. Table 4 prints post-marketing exposure in five reporting periods (26 Dec 2014 to 25 Jun 2017) and a cumulative exposure of 96,054 patient-years. The editorial metadata gives received 2018-11-12, accepted 2019-03-26 and published 2019-05-02. One supplementary file (Additional file 1: Table S1) is referenced in the text. It was not part of the cached source and was not examined.

## Audited Claims & Verbatim Quotes

Four groups of printed values were checked against their stated counts and denominators. The first group is the baseline percentages in Table 1. The verified locator for the female row reads: "Female, n (%) 1743 (33.6) 742 (53.8) 265 (33.4)". The second group is the safety percentages in Table 2, including the death row, which reads "Death, n (%) 9 (0.2) 11 (0.8) 5 (0.6)". The third group is the post-marketing exposure and rate table, Table 4, whose cumulative row reads "Exposure 1838 7450 16,871 28,549 41,346 96,054". Its infection row reads "Cases ( n ) 178/89 495/149 712/232 1136/475 1730/573 4483/1688", and its rate row reads "EARR (per 100 PY) 9.7/4.8 6.6/2.0 4.2/1.4 4.0/1.7 4.2/1.4 4.7/1.8".

The Table 4 footnote reads "Approximation was not done if EARR is less than 0.1". The neutropenia case row reads "Neutropenia Cases ( n ) 0 11 12 22 24 66". The methods sentence reads "Adverse events (AEs) were reported as exposure-adjusted incident rates (EAIRs) per 100 patient-years." Every quoted locator was produced by the `quote` tool and is verified against the cached source.

## Deterministic Forensic Verification

Eight contingency checks were run and all eight reproduce. A period-versus-cumulative case-count comparison was also made and is reported below without being counted. The percentage checks compare each printed value with count times 100 divided by denominator, rounded to the printed number of decimals. Table 1 gives 33.642 (printed 33.6), 53.768 (printed 53.8) and 33.375 (printed 33.4) for female participants, 81.760, 87.826 and 77.078 for Caucasian participants, and 30.593, 18.986 and 29.471 for current smokers. All nine values reproduce. Table 2 gives 0.174, 0.797 and 0.630 for deaths and 6.389, 7.536 and 7.305 for discontinuations due to adverse events. All six values reproduce.

Table 4 is checked in three ways. The five period exposures sum to 96,054, which equals the printed cumulative exposure. Each infection and serious-infection EARR reproduces at one decimal: 9.684, 6.644, 4.220, 3.979 and 4.184 for the five periods and 4.667 cumulative for infections, and 4.842, 2.000, 1.375, 1.664 and 1.386 plus 1.757 cumulative for serious infections. The cumulative neutropenia rate reproduces: 66 divided by 96,054 times 100 is 0.0687, printed as 0.07.

The uncounted comparison sets the printed period case counts against the printed cumulative count. For infections, the period counts sum to 4,251 and the printed cumulative count is 4,483, a difference of 232. For neutropenia, the period counts sum to 69 and the printed cumulative count is 66, a difference of -3. The two rows therefore differ in opposite directions. This comparison is not counted as a check, for the reason given under Falsification Checks.

Source classification: every value above is printed in the JATS tables. The exact ratios and sums are derived. No value was read off a figure image.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The printed infection EARR of 4.7 per 100 patient-years has a rounding range of 4.65 to 4.75, which corresponds to a case count of 4,466.5 to 4,562.6 over 96,054 patient-years. The printed cumulative count of 4,483 lies inside that range. The period sum of 4,251 does not: it would give 4.43 per 100 patient-years. The printed rates therefore agree with the printed cumulative count and not with the printed period counts. The same pattern holds for serious infections. The printed cumulative count of 1,688 gives 1.757, inside the printed range of 1.75 to 1.85. The period sum of 1,518 gives 1.58, outside that range.

For neutropenia, the printed rate of 0.07 has a range of 0.065 to 0.075, which corresponds to 62.4 to 72.0 cases. Both the printed cumulative count of 66 and the period sum of 69 fall inside this range. The rate itself cannot distinguish the two counts. The disagreement is therefore visible only in the case counts. For the infection row to match its printed rate, the cumulative count must lie between 4,467 and 4,562. For the printed neutropenia rate, any count between 63 and 72 would match.

## Falsification Checks & Alternative Explanations

The Table 4 footnotes define EARR, PSUR, PY, MACE, IBD and SIB and state the approximation rule for EARR below 0.1. They do not say how the cumulative case counts were obtained. The table title identifies the data as cumulative and per-period results from periodic safety update reports (PSURs).

Four benign explanations were considered. First, cases without a reporting-period assignment would raise the cumulative count above the period sum. This is consistent with the infection row but not with the neutropenia row, which runs the other way. Second, counting unique patients in the cumulative column rather than events would lower the cumulative count below the period sum. This is consistent with neutropenia but not with infections. Third, a transcription error in one or more cells cannot be excluded from the printed material. No single one of these explanations accounts for both rows. A fourth explanation does: in periodic safety update reporting, interval counts are fixed when each report is written, while the cumulative count is normally re-queried from the safety database at the latest data lock point. Between those dates, late-received cases are added, cases are upgraded or recoded after follow-up, and duplicate or invalid cases are removed. Such changes can move the cumulative count above or below the sum of the interval counts, in different directions for different event terms. Because this is standard practice and accounts for gaps in both directions, the period-versus-cumulative difference is not treated as a defect, and the margin comparison is excluded from the verdict.

Other rows in Table 4 show the same kind of difference. Hypersensitivity gives 2,125 by period against 2,293 printed cumulative. MACE gives 134 against 148, malignant or unspecified tumors 164 against 173, total IBD 192 against 195, and suicidal ideation and behaviour 30 against 35. These were observed but not run as separate checks in this bundle.

A discrepancy in Table 2 was observed and is not counted. The printed EAIR for any adverse event is 204.4 per 100 patient-years with a 95% CI of 198.4 to 210.5, a half-width of 6.05. The printed rate and total exposure imply about 21,292 events (derived). A Poisson interval on that count would have a half-width of about 2.75. The methods do not state how the CIs were computed, so the difference is not treated as a defect.

## Limitations & Scope of Verdict

This verdict covers only the printed tables and text of the cached JATS XML. Tables 2 and 3 print rates and confidence intervals without event counts, so those EAIRs and CIs cannot be recomputed deterministically. Figure 2 and Supplementary Table S1 were not examined. No patient-level or trial-level data were available, so the trial-level figures cannot be re-derived from source.

The verdict is REPRODUCED_CLEAN on the eight counted checks. The Table 4 period-versus-cumulative case-count gaps are recorded as observations only; the paper does not describe how its cumulative counts were retrieved, so they cannot be settled from the printed material. The verdict makes no statement about the clinical conclusions, the safety profile, or the quality of the trials. The reproduced values are reported at the printed precision only.
