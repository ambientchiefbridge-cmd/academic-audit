# Audit report: appl-pmc8023848

## Target Work & Canonical Source Anchors

This audit examines "Aflatoxin exposure and child nutrition: measuring anthropometric and long-bone growth over time in Nepal" by Johanna Y. Andrews-Trevino, Patrick Webb, Gerald Shively, Ahmed Kablan, Kedar Baral, Dale Davis, Krishna Paudel, Robin Shrestha, Ashish Pokharel, Sudikshya Acharya, Jia-Sheng Wang, Kathy S. Xue, and Shibani Ghosh, published in The American Journal of Clinical Nutrition (online March 1, 2021; issue April 2021; volume 113, issue 4, pages 874 to 883; DOI 10.1093/ajcn/nqaa397; PMID 33677532; PMCID PMC8023848). The paper reports longitudinal results from the AflaCohort birth cohort of 1,675 mother-infant dyads in Banke district, Nepal, funded by USAID under grant AID-OAA-L-10-00006.

All thirteen JATS `<contrib>` entries carry `contrib-type="author"`, with zero handling editors encoded in the XML metadata; the recorded review timeline spans 110 days (received August 6, 2020; accepted November 24, 2020; epub March 1, 2021). Two authors list ORCID identifiers in the JATS XML: Patrick Webb (0000-0002-9857-3354) and Shibani Ghosh (0000-0001-5893-6774). A Europe PMC search returned no published erratum or correction linked to PMC8023848 or PMID 33677532 as of December 24, 2026 (Central Time).

Two canonical public sources are pinned in `source_snapshot.json`:

- NCBI PMC JATS full-text XML (`PMC8023848`), 128,357 bytes, SHA-256 `5db4afc58b4b8032169fef7bab1c47c13c121d419fb5d2166fa6a6faaad08ead`.
- ClinicalTrials.gov API v2 record (`NCT03312049`), 14,324 bytes, SHA-256 `4004e149a8e5b893b4dcc09be28ae37896bf007bf94a16d51b09c853b053d785`.

Prior catalog linkage identifies `ml-pmc10277807` (Nature Food 2022, DOI 10.1038/s43016-022-00594-9) on `origin/main` as sharing middle co-author Patrick Webb (ORCID 0000-0002-9857-3354) and Tufts University affiliation. That audit confirmed `CONTINGENCY_MARGIN_IMPOSSIBILITY`, `REGRESSION_CI_STAT_IMPOSSIBILITY`, and `CLAIM_CONSISTENCY_MISMATCH`. This factual cross-audit link is recorded solely because both articles exhibit table-margin or reporting inconsistencies across distinct datasets and co-author teams.

## Audited Claims & Verbatim Quotes

Primary claim 1 (Table 2, row 6, 18 to 22 months, `/pmc-articleset/article/body/sec[3]/table-wrap[2]/table/tbody/tr[6]`):

> 18–22 mo 733 79.30 ± 3.53 736 9.34 ± 1.20 736 21.90 ± 1.26 732 −1.76 ± 1.11 732 −1.63 ± 1.02 733 −1.03 ± 0.94 733 42.1

Table 2 footnote 1 (`/pmc-articleset/article/body/sec[3]/table-wrap[2]/table-wrap-foot`) defines stunting strictly from length-for-age z-score:

> 1Stunting was defined as having a length-for-age z-score more than two standard deviations below the WHO Child Growth Standards median.

Control rows in Table 4 (`/pmc-articleset/article/body/sec[3]/table-wrap[4]/table/tbody/tr[2]` and `tr[5]`):

> 1.18 1.05–1.32 0.005

> 1.22 1.12–1.32 <0.001

Additional quantitative note (Table 4, tbody row 9, lagged-1 AFB1 model for WAZ, `/pmc-articleset/article/body/sec[3]/table-wrap[4]/table/tbody/tr[9]`):

> −0.04 −0.08 to 0.003 0.052

Methods justification for the cluster-robust degrees of freedom (`/pmc-articleset/article/body/sec[2]/sec[4]/p[4]`):

> The SEs in all fixed-effects models were adjusted for the lack of independence between observations in the same child using regressions with robust SEs (using the cluster option in Stata).

Registry anchor (Abstract, `/pmc-articleset/article/front/article-meta/abstract/sec[5]/p`):

> This trial was registered at clinicaltrials.gov as NCT03312049

## Deterministic Forensic Verification

Four deterministic checks were run through the repository kernel (`tools/verify_audit.py`), yielding one confirmed defect code (`ARITHMETIC_IMPOSSIBILITY`) and three clean control checks (`REPRODUCED_CLEAN`).

First, `chk_tbl2_18_22mo_stunting_grim_733` (`grim`, verdict `ARITHMETIC_IMPOSSIBILITY`) models the 18 to 22 month stunting percentage (42.1%) as the sample mean (0.421, 3 decimal places) of a binary `{0, 1}` indicator across `n = 733` children. Exact Decimal arithmetic shows that 308/733 equals 0.420191 (rounding to 0.420, or 42.0%) and 309/733 equals 0.421555 (rounding to 0.422, or 42.2%). Zero integer sums in `[0, 733]` round to 0.421 under standard half-up or half-even rounding.

Three control checks reproduce cleanly (`REPRODUCED_CLEAN`): Table 2 18 to 22 month stunting evaluated against the valid `LAZ n = 732` denominator (308/732 = 0.420765, rounding to 0.421, or 42.1%); Table 4 contemporary `(ln) AFB1` stunting odds ratio symmetry (OR = 1.18, 95% CI 1.05 to 1.32, P = 0.005; geometric midpoint 1.1773); and Table 4 contemporary `(ln) AFB1/weight` stunting odds ratio symmetry (OR = 1.22, 95% CI 1.12 to 1.32, P < 0.001; geometric midpoint 1.2159).

Three additional quantitative observations are documented without issuing standalone kernel verdict codes because the paper omits raw standard errors or panel-level observation lists:

- Table 4, lagged-1 `(ln) AFB1` WAZ reports beta = -0.04, 95% CI -0.08 to 0.003, P = 0.052 across 3,161 observations and 1,394 children (cluster-robust df = 1,393). The midpoint CI-implied SE is `(0.003 - (-0.08)) / (2 * 1.96167) = 0.021155`, giving `t = -1.8908` and two-sided `P = 0.05886`. Across the full rounding box allowed by printed precision (beta in `[-0.045, -0.035]`, lower bound in `[-0.085, -0.075]`, upper bound in `[0.0025, 0.0035]`), every symmetric Wald interval produces `P` in `[0.06459, 0.07420]`, at least 0.0126 above the reported 0.052.
- Table 4, lagged-1 `(ln) AFB1` stunting lists 4,731 observations and 1,548 children, exceeding the sum of all four child serum AFB1 waves in Table 3 (1,363 + 1,297 + 1,329 + 699 = 4,688) by 43 observations and exceeding all other lagged-1 columns (3,149 to 3,223 observations, 1,393 to 1,399 children) by more than 1,500 observations.
- Table 4, lagged-1 `(ln) AFB1/weight` stunting reports OR = 1.26, 95% CI 1.11 to 1.40, P < 0.001. Strict log-scale midpoint symmetry fails across 2-decimal rounding (minimum gap 0.00269; maximum exp midpoint 1.2516 vs minimum OR 1.255).

![Verification mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

For Table 2, comparing every wave's printed `Stunting n` against `Length, cm n` and `LAZ n` reveals an exact column-copy pattern across all seven rows:

- Birth: Length n = 1,483, Stunting n = 1,483, LAZ n = 1,483 (difference 0).
- 3 mo: Length n = 1,464, Stunting n = 1,464, LAZ n = 1,463 (difference +1).
- 6 mo: Length n = 1,427, Stunting n = 1,427, LAZ n = 1,425 (difference +2).
- 9 mo: Length n = 1,447, Stunting n = 1,447, LAZ n = 1,442 (difference +5).
- 12 mo: Length n = 1,437, Stunting n = 1,437, LAZ n = 1,422 (difference +15).
- 18 to 22 mo: Length n = 733, Stunting n = 733, LAZ n = 732 (difference +1).
- 24 to 26 mo: Length n = 1,182, Stunting n = 1,182, LAZ n = 1,162 (difference +20).

At five of the six mismatched waves, rounding ranges overlap between the two denominators (for example, 392/1,437 = 27.28% and 388/1,422 = 27.29% both round to 27.3%). Only at 18 to 22 months do the valid integer rounding bands diverge cleanly, exposing the denominator copy-over arithmetically.

For the descriptive Table 4 WAZ observation, testing a dropped-zero counterfactual on the upper CI bound shows that replacing `0.003` with `0.0003` yields midpoint SE = 0.020467, `t = -1.9543`, and two-sided `P = 0.05086`, with the full rounding box spanning `P = 0.05136` to `0.05216`. That interval reproduces the published `P = 0.052` exactly.

## Falsification Checks & Alternative Explanations

Before finalizing the verdict, five falsification checks were applied:

1. Table 2 footnotes and Methods confirm stunting is strictly `LAZ < -2` with WHO outlier exclusions (`LAZ < -6 or > 6`), ruling out length-only classification without LAZ.
2. No weighted sampling design is used in Table 2 descriptive counts, ruling out survey-weight non-integer numerators.
3. For Table 4 lagged-1 `(ln) AFB1` WAZ, normal (`z`) versus `t(1,393)` critical values differ by less than 0.0017 and cannot bring `P = 0.0646` down to `0.052`. A one-sided test would halve P to approximately 0.030, inconsistent with all other models in Table 4 and the stated alpha = 0.05 threshold.
4. For `NCT03312049`, the raw lexical Jaccard score between "Change in Height for Age Z-scores (HAZ)" and "length-for-age z-score (LAZ)" is 0.1667. Because WHO standards measure recumbent length (LAZ) rather than standing height (HAZ) in children under 24 months, this difference reflects terminology rather than an endpoint switch.
5. For the descriptive Table 4 notes, lagging maternal pregnancy AFB1 (n = 1,652) into the 3-month wave would yield a theoretical ceiling of 4,857 observations (1,464 + 1,363 + 1,297 + 733), so 4,731 cannot be ruled out purely from marginal counts. Similarly, the lagged-1 `(ln) AFB1/weight` stunting OR interval `[1.11, 1.40]` around 1.26 matches a linear-scale delta-method CI (`1.255 +/- 1.96 * 1.255 * 0.05895 = [1.110, 1.400]`).

Two registry-metadata observations remain notable for transparency: `NCT03312049` was first submitted September 11, 2017 (more than two years after actual start on July 6, 2015, and 14 months after enrollment ended in July 2016) and lists `ipdSharing: "NO"`, whereas the manuscript Data Availability section commits to posting data at `https://data.usaid.gov/` after primary manuscripts are published. All observed Table 2 and Table 4 discrepancies appear consistent with minor table-assembly or transcription slips; none changes the study's central reported findings on contemporary aflatoxin associations.

## Limitations & Scope of Verdict

This audit is limited to the cached PMC JATS full-text XML (`PMC8023848`) and the ClinicalTrials.gov API v2 record (`NCT03312049`). The manuscript states that individual-level data and Stata code will be released at `https://data.usaid.gov/` only after all original-question manuscripts are published; consequently, raw-data re-execution was not possible. The audit does not evaluate laboratory HPLC chromatograms, anthropometric measurement reliability, unmeasured time-varying confounding, citation integrity, or textual overlap. The Table 1 HFIAS (1,165 + 282 + 170 + 39 = 1,656) and maternal education (615 + 322 + 583 + 144 = 1,664) rows were verified descriptively and reproduce all printed percentages. All findings describe observable arithmetic and reporting discrepancies in published tables and make no inference about author intent or conduct.

## License & AI-Assistance Disclosure

This audit record (`report.md`, `proof.json`, `source_snapshot.json`, `manifest.json`, and `diagrams/mechanism.svg`) is dedicated to the public domain under CC0-1.0. Any repository verification or reproduction scripts used to validate this bundle are licensed under Apache-2.0. Automated extraction, statistical computation, drafting, and schema validation were assisted by the AI workflow `antigravity-hourly` operating on public canonical XML and registry records. Every quoted anchor, hash, and mathematical output passed deterministic verification in `tools/verify_audit.py` before publication.
