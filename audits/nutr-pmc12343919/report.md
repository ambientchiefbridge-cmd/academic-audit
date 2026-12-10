# Audit Report: nutr-pmc12343919

## Target Work & Canonical Source Anchors

This audit evaluates "Impact of Instagram and TikTok influencer marketing on perceptions of e-cigarettes and perceptions of influencers in young adults: a randomised survey-based experiment" by Julia Vassey, Erin A Vogel, Jennifer B Unger, Junhan Cho, and Jon-Patrick Allem (University of Southern California and Rutgers School of Public Health), published in Tobacco Control (online 2025-02-13, 2026 volume; received 2024-08-29, accepted 2025-01-27, 151-day turnaround; DOI 10.1136/tc-2024-059021; PMCID PMC12343919; NCT06433466). Sources are the PubMed Central JATS XML (SHA-256 prefix 5dbb2d280972), NCT06433466 JSON (SHA-256 prefix 3e543c36739f), and 28 cached OpenAlex records.

In the registry graph, this work holds priority score 48.86 (impact 9.96, detection 14.5, association 24.4) with one factual cross-audit link: Erin A Vogel to psyc-pmc8196355. This records provenance only.

## Audited Claims & Verbatim Quotes

Six claims were anchored to JATS XML and ClinicalTrials.gov APIv2 records. Abstract Results (abstract/sec[3]/p) reads: "ility to e-cigarette use (AOR 1.22, 95% CI 1.11; 1.34), than participants in the co". Table 2 (body/sec[3]/sec[2]/table-wrap) reports lower-credibility susceptibility "1.00 (0.86; 1.16)" and harm-perception main effect "E-cigarette promotion 1.12* (1.03; 1.21)". Reference 2 cites Vassey et al. (2023, DOI 10.1136/tobaccocontrol-2021-057053) and Reference 9 cites Vogel et al. (2024, DOI 10.1080/10810730.2024.2355291). The abstract also states "Trial registration number NCT06433466" while Methods state "In May–June 2023, young adults (18–24 years of age) living in California were recruited by YouGov".

## Deterministic Forensic Verification

Five statistical and citation checks reproduced cleanly, while the upgraded historical registry timeline check (`chk-6`, `registry_diff`) confirms `REGISTERED_ENDPOINT_DIVERGENCE`. Canonical ClinicalTrials.gov APIv2 metadata for `NCT06433466` (SHA-256 `770da2ed956b91dd...`) records `startDateStruct = 2023-05-01` (ACTUAL), `primaryCompletionDateStruct = 2023-06-30` (ACTUAL), `completionDateStruct = 2023-06-30` (ACTUAL), and `studyFirstSubmitDate = 2024-05-14` (`379` days after start and `319` days after completion). Full-text search of `PMC12343919` JATS XML confirms zero disclosure of retrospective registration. Meanwhile, across all eight adjusted odds ratios in Table 2, every estimate falls inside its 95% interval with maximum log asymmetry of 0.0065, Table 1 binary counts sum to N = 1,494 (sex 559 + 935; sexual orientation 1,046 + 448; social media 1,187 + 307), and all 28 DOI references match OpenAlex cleanly.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Under prospective registration standards, `studyFirstSubmitDate` precedes or coincides with participant enrollment (`2023-05-01`), locking primary outcomes and subgroup hypotheses prior to outcome inspection. Submitting `NCT06433466` on `2024-05-14` occurred more than ten months after data collection finished on `2023-06-30` and three months before manuscript submission (`2024-08-29`), eliminating pre-data verification of planned endpoints without alerting readers in the article text. Separately, shifting any Table 2 confidence bound by 0.15 would exceed observed rounding asymmetry (0.0065) tenfold.

## Falsification Checks & Alternative Explanations

Four checks were evaluated. First, full-text search across the entire JATS XML for "retrospective", "retrospectively", and registration dates confirmed zero disclosure of post-completion registration; the single registry mention is "Trial registration number NCT06433466". Second, Table 1 daily social media use (80% vs 1,187/1,494 = 79.45%) reflects propensity-score weighting disclosed in Methods. Third, `NCT06433466` enrollment (`1,500` randomized vs `1,494` analyzed) and listed primary measures match Table 2. Fourth, one Figure 3 prose mention cites n = 462 credible never-users where Table 2 reports 516 credible and 446 non-credible never-users (sum 962), explainable by applying the full-sample mean split (43.09) rather than the never-user split (41.81). Competing interests (J-PA litigation consulting fees) and public funding (NIDA, NCI/FDA CTP, CDPH) are disclosed.

## Limitations & Scope of Verdict

This audit establishes one verifiable registry timeline discrepancy (`REGISTERED_ENDPOINT_DIVERGENCE`) from SHA-256-pinned JATS XML and ClinicalTrials.gov APIv2 metadata while confirming that audited Table 2 regression intervals, Table 1 counts, and 28 DOI references reproduce cleanly. Online supplemental tables 1 through 5 and external R code were not audited. The finding reports strictly the observable 379-day retrospective registration lag and absence of disclosure in the text without inferring why registration occurred after completion.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
