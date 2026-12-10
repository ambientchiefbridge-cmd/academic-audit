# Audit Report: Probiotic and Oxytocin Pilot Trial in ASD (clin-pmc8147925)

![Mechanism diagram](diagrams/mechanism.svg)

## Target Work & Canonical Source Anchors

This audit evaluates "Probiotic and Oxytocin Combination Therapy in Patients with Autism Spectrum Disorder: A Randomized, Double-Blinded, Placebo-Controlled Pilot Trial" by Xue-Jun Kong, Jun Liu, Kevin Liu, Madelyn Koh, Yiqing Song, and colleagues, published in Nutrients on 2021-05-05 (DOI 10.3390/nu13051552, PMCID PMC8147925, NCT03337035; received 2021-04-09, accepted 2021-05-02). Primary sources are PubMed Central JATS XML (`pmc_pmc8147925`, SHA-256 `75bc301915fdaf26afb902c0b1ec23625219156f1eb77e262e2c99270c7117a5`), ClinicalTrials.gov record `nct_nct03337035` (`3a7a045fd8c350b8dcd3bd98c1ca3ce0e4c6f536355d3643161463b3af09b186`), and OpenAlex JSON snapshots.

In the cross-audit graph (priority score 49.38), this trial links via co-authors Jun Liu and Kevin Liu (`same_team`) to previously audited work `clin-pmc9491115`, which carried confirmed contingency and registered-endpoint findings.

## Audited Claims & Verbatim Quotes

Table 1 (`/pmc-articleset/article/floats-group/table-wrap[1]`) declares `Placebo (n = 17)` and `Probiotic (n = 18)`. Its sole footnote states: "* Continuous data was evaluated for p-values via the Wilcoxon rank-sum test while categorical data was evaluated for intergroup differences via the Pearson's chi2-test with Yates' continuity correction."

Audited Table 1 rows:
- Stool Type: "Type 1&2 (Constipated) 1 (5.9%) 1 (5.6%) 1.00", "Type 3&4 (Normal) 12 (70.6%) 13 (72.2%)", "Type 5, 6, 7 (Loose Stool) 3 (17.6%) 3 (16.7%)".
- Ethnicity: "Asian 14 (82.4%) 14 (77.8%) 0.62", "Hispanic 0 1 (5.5%)", "White 3 (17.6%) 3 (16.7%)".
- Sex control: "Male 11 (64.7%) 15 (83.3%) 0.38", "Female 6 (35.3%) 3 (16.7%)".

## Deterministic Forensic Verification

Two Table 1 contingency checks failed deterministic verification while three controls reproduced cleanly:
- `c1_table1_stool_type_margin_deficit`: Placebo stool counts sum to 16 (1+12+3, 94.1%) instead of 17, and Probiotic counts sum to 17 (1+13+3, 94.5%) instead of 18, while percentages use denominators 17 and 18 (`1/17 = 5.88%`, `1/18 = 5.56%`).
- `c2_table1_ethnicity_hispanic_pct`: In Probiotic (`n = 18`), `1/18 = 5.556%` rounds to `5.6%`, not reported `5.5%`. Five rows lower in the same column, `1/18` is reported as `5.6%`.
- `c3_table1_sex_control`: Sex counts sum to 17 and 18, percentages match exact division, and Yates chi-square yields p = 0.3825 (matching 0.38).
- `c4_ref1_citation_forensics` and `c5_ref2_citation_forensics`: Both citations matched OpenAlex (title Jaccard 1.00), consistent with zero mismatches across 49 screened DOIs.

## Counterfactual Mechanism & Sensitivity Analysis

The Stool Type deficit implies one subject per arm lacked a baseline Bristol Stool category while remaining in the denominator; adding a `Missing` row (`1` per arm) restores exact totals (17, 18) and keeps p at 1.00 (0.9997 versus 0.9952). Shifting Hispanic `5.5%` to `5.6%` aligns with standard rounding and row 13, raising the rounded ethnicity sum to 100.1%.

## Falsification Checks & Alternative Explanations

Inspection of Table 1 footnotes, Section 2.5, and Section 3.1 found zero mentions of "missing" and no disclosure of uncollected baseline stool records. While `5.5%` may reflect forced 100.0% rounding (`77.8+5.5+16.7`), the two-subject Stool Type margin deficit cannot arise from rounding or weights. Comparing NCT03337035 against the text confirmed matching primary outcomes (SRS and ABC at 0, 16, and 28 weeks) and enrollment (`N = 35`) after the disclosed stage-1 extension, though CGI-I was unregistered, registered MRI and eye-tracking outcomes were omitted, and published doses (`6 x 10^10` CFU, 32 IU oxytocin) exceeded registry doses (200 million CFU, 24 IU).

## Limitations & Scope of Verdict

Confirmed defects are confined to Table 1 baseline contingency margins and percentages. Because participant-level data were not deposited, Table 2 Wilcoxon tests and Figure 2 CGI-I proportions were not recomputed from raw observations.

License and provenance: Audit report released under CC0-1.0, verification code under Apache-2.0, generated within antigravity-batch50.
