# Audit Report: Reducing surgical site infections in low-income and middle-income countries (FALCON): a pragmatic, multicentre, stratified, randomised controlled trial

- Work ID: `clin-pmc8586736`
- Track: `clinical-trials`
- DOI: `10.1016/s0140-6736(21)01548-8`
- PMCID: `PMC8586736`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited work is the FALCON 2x2 factorial, pragmatic, stratified, multicentre randomised trial evaluating alcoholic chlorhexidine versus povidone-iodine skin preparation and triclosan-coated versus non-coated fascial closure sutures across 5788 patients in seven low-income and middle-income countries (DOI `10.1016/s0140-6736(21)01548-8`, 2021). Canonical sources in `source_snapshot.json` are the PMC JATS full-text XML (`pmc_pmc8586736`) and the ClinicalTrials.gov APIv2 study record `NCT03700749` (`ctgov_nct03700749`).

Patients were stratified into clean-contaminated (`n = 3091`) and contaminated or dirty (`n = 2697`) wound strata. Among randomised patients who underwent abdominal surgery (`n = 3051` clean-contaminated; `n = 2662` contaminated or dirty), Tables 2 and 3 report perioperative and intraoperative details and Tables 4 and 5 report secondary outcomes across the two factorial comparisons.

## Audited Claims & Verbatim Quotes

Five claims across Tables 2, 4, and 5, primary outcome results, and trial registration were anchored:

1. Table 5 SSI at discharge (`tbl5`): "SSI at discharge Yes 52 (5·6%) 105 (7·1%) 0·79 (0·60–1·03)".
2. Table 2 malignant disease indication (`tbl2`): "Malignant disease 31 (8·7%) 126 (8·3%) 130 (8·6%) 127 (8·4%)".
3. Table 4 30-day readmission (`tbl4`): "Readmission within 30 days of surgery Yes 29 (2·0%) 40 (2·7%) 0·72 (0·45–1·15)".
4. Primary clean-contaminated SSI result (`cesec100`): "clean-contaminated stratum, there was no evidence of a difference in the risk of SSI with alcoholic chlorhexidine versus povidone–iodine (15·3% [223/1455] vs 15·7% [231/1468]; relative risk 0·97, 95% CI 0·82–1·14, p=0·71)".
5. Prospective registration in the Abstract (`ceab10`): "This trial is registered with ClinicalTrials.gov , NCT03700749 ."

## Deterministic Forensic Verification

Five deterministic checks were run:

1. `chk-tbl5-ssi-discharge` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In Table 5 (clean-contaminated coated suture, `n = 1535`), the printed cells `Yes = 52 (5.6%)`, `No = 1383 (94.4%)`, and `Missing = 70` sum to `1505` instead of `1535` (30-patient deficit). Using the printed denominator `52 + 1383 = 1435`, `52 / 1435 = 3.62%` (not `5.6%`) and `1383 / 1435 = 96.38%` (not `94.4%`).
2. `chk-tbl2-malignant-disease` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In Table 2 (clean-contaminated chlorhexidine, `n = 1521`), `31 + 549 + 12 + 812 + 17 = 1421` instead of `1521` (100-patient deficit), and `31 / 1404 = 2.21%` (or `31 / 1504 = 2.06%`) rather than `8.7%`.
3. `chk-tbl4-readmission-and-opening` (`contingency`) returned `CONTINGENCY_MARGIN_IMPOSSIBILITY`. In Table 4 (clean-contaminated readmission), `29 + 1423 + 64 = 1516` instead of `1521` and `40 + 1427 + 52 = 1519` instead of `1530`.
4. `chk-primary-ssi-clean-contam` (`contingency`) returned `REPRODUCED_CLEAN`. Primary SSI counts (`223/1455 = 15.3%` vs `231/1468 = 15.7%`) match exactly.
5. `chk-registry-nct03700749` (`registry_diff`) returned `REPRODUCED_CLEAN`. `NCT03700749` was submitted Aug 23, 2018 (98 days prior to Nov 29, 2018 start), and its primary outcome and `5788` enrollment match.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Each table defect has a direct arithmetic reconstruction. In Table 2, restoring the dropped leading digit `1` (`131` instead of `31`) brings the chlorhexidine column sum to `131 + 549 + 12 + 812 + 17 = 1521`, gives `131 / 1504 = 8.71%` (`8.7%`), and reconciles the stratum malignant-disease total across both factorial splits (`131 + 126 = 257 = 130 + 127`). In Table 5, restoring `82` instead of `52` gives `82 + 1383 + 70 = 1535`, `82 / 1465 = 5.60%` (`5.6%`), `1383 / 1465 = 94.40%` (`94.4%`), and reconciles SSI at discharge across both factorial splits (`82 + 105 = 187 = 93 + 94` from Table 4). In Table 4, `64 + 52 = 116` missing readmissions is 16 below the `79 + 53 = 132` missing in Table 5 (`5 + 11 = 16`). One additional percentage rounding mismatch was noted in Table 4 (`Unplanned wound opening`, contaminated/dirty povidone-iodine: `876 / 1164 = 75.26%`, printed `75.8%` vs `288 / 1164 = 24.74%`).

## Falsification Checks & Alternative Explanations

Missing-data footnotes in Tables 2, 4, and 5 explicitly state that percentages exclude missing rows and provide exact `Missing` counts per column, so excluded patients cannot explain row sums falling short of `n = 1521`, `1530`, or `1535`. Cross-table factorial margin conservation across the same `3051` clean-contaminated abdominal-surgery cohort independently confirms the `131` and `82` reconstructions.

## Limitations & Scope of Verdict

This audit inspected the canonical JATS XML and ClinicalTrials.gov metadata; supplementary appendices (pp 1–30) were not examined. What still stands: all primary 30-day SSI outcomes (`22.0%` overall; clean-contaminated RR `0.97` and `0.90`; contaminated/dirty RR `0.98` and `0.98`), Table 1 baseline balance across `5788` patients, 30-day mortality (`314/5788 [5.4%]`), and prospective `NCT03700749` registration remain unaffected.
