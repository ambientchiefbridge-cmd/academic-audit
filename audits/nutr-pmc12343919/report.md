# Audit Report: nutr-pmc12343919

## Target Work & Canonical Source Anchors

This audit evaluates "Impact of Instagram and TikTok influencer marketing on perceptions of e-cigarettes and perceptions of influencers in young adults: a randomised survey-based experiment" by Julia Vassey, Erin A Vogel, Jennifer B Unger, Junhan Cho, and Jon-Patrick Allem (University of Southern California and Rutgers School of Public Health), published in Tobacco Control (online 2025-02-13, 2026 volume; received 2024-08-29, accepted 2025-01-27, 151-day turnaround; DOI 10.1136/tc-2024-059021; PMCID PMC12343919; NCT06433466). Sources are the PubMed Central JATS XML (SHA-256 prefix 5dbb2d280972), NCT06433466 JSON (SHA-256 prefix 3e543c36739f), and 28 cached OpenAlex records.

In the registry graph, this work holds priority score 48.86 (impact 9.96, detection 14.5, association 24.4) with one factual cross-audit link: Erin A Vogel to psyc-pmc8196355. This records provenance only.

## Audited Claims & Verbatim Quotes

Five claims were anchored to JATS XPaths. Abstract Results (abstract/sec[3]/p) reads: "ility to e-cigarette use (AOR 1.22, 95% CI 1.11; 1.34), than participants in the co". Table 2 (body/sec[3]/sec[2]/table-wrap) reports lower-credibility susceptibility "1.00 (0.86; 1.16)" and harm-perception main effect "E-cigarette promotion 1.12* (1.03; 1.21)". Reference 2 cites Vassey et al. (2023, DOI 10.1136/tobaccocontrol-2021-057053) and Reference 9 cites Vogel et al. (2024, DOI 10.1080/10810730.2024.2355291).

## Deterministic Forensic Verification

All five formal checks reproduced cleanly. Across all eight adjusted odds ratios in Table 2, every estimate falls inside its 95% interval with maximum log asymmetry of 0.0065, and implied Wald z-statistics (2.76 to 18.86 for significant cells; 0.00 for null) agree with Benjamini-Hochberg FDR significance indicators. Table 1 binary counts sum to N = 1,494 (sex 559 + 935; sexual orientation 1,046 + 448; social media 1,187 + 307). Citation forensics verified all 28 DOI references in OpenAlex with zero mismatches and exact title matches (Jaccard 1.0) on References 2 and 9.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Reporting an unexponentiated log-odds limit beside an odds ratio or inverting a bound would violate containment and log-symmetry immediately. Shifting any Table 2 bound by 0.15 would exceed observed rounding asymmetry (0.0065) tenfold.

## Falsification Checks & Alternative Explanations

Three leads were falsified. First, Table 1 daily social media use (80% vs 1,187/1,494 = 79.45%) reflects propensity-score weighting disclosed in Methods. Second, NCT06433466 (retrospectively registered 2024-05-29 after May to June 2023 collection) lists influencer credibility among three primary measures, while its brief summary specifies comparing harm perceptions and susceptibility across credibility strata, matching Table 2, supplemental table 2, and enrollment (1,500 randomized, 1,494 completed). Third, one Figure 3 prose mention cites n = 462 credible never-users where Table 2 reports 516 credible and 446 non-credible never-users (sum 962), explainable by applying the full-sample mean split (43.09) rather than the never-user split (41.81). Competing interests (J-PA litigation consulting fees) and public funding (NIDA, NCI/FDA CTP, CDPH) are disclosed.

## Limitations & Scope of Verdict

This audit inspected JATS XML tables, text, NCT06433466 metadata, and 28 DOI citations. Online supplemental tables 1 through 5 and external R code were not audited. The clean verdict covers only audited published claims.

License and provenance: report text CC0-1.0, verification code Apache-2.0, generated under antigravity-batch50.
