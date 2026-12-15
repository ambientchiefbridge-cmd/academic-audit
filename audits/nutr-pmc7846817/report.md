# Audit Report: Global variation in postoperative mortality and complications after cancer surgery: a multicentre, prospective cohort study in 82 countries

- Work ID: `nutr-pmc7846817`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(21)00001-5`
- PMCID: `PMC7846817`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The audited article is the GlobalSurg 3 international multicentre prospective cohort study published in *The Lancet* (DOI `10.1016/s0140-6736(21)00001-5`, PMCID `PMC7846817`), categorized under the `nutrition-epi` track. Canonical anchors are the NCBI PMC JATS full-text XML (`pmc_pmc7846817`) and the ClinicalTrials.gov registry record `NCT03471494` (`ctgov_nct03471494`), both pinned by SHA-256 checksums in `source_snapshot.json`.

Between April 1, 2018, and Jan 31, 2019, 16 838 patient records were submitted across 428 hospitals in 82 countries, of which 880 did not meet inclusion criteria, leaving 15 958 patients in the final analysis (9106 from high-income countries, 2721 from upper-middle-income countries, and 4131 from low-income or lower-middle-income countries). No external appendix PDF or figure images were parsed; all checks evaluate printed text, Table 1 counts and percentages, and the registry JSON.

## Audited Claims & Verbatim Quotes

Six deterministic checks were anchored to verbatim strings in the JATS XML. From Table 1 (`.//table-wrap[@id='tbl1']`), the cancer-type strata block reports `High (n=9106) Upper-middle (n=2721) Low and lower-middle (n=4131) Total (N=15 958)` with `Breast 4220 (46·3%) 1319 (48·5%) 2867 (69·4%) 8406 (52·7%)`, `Colorectal (colon or rectum) 4174 (45·8%) 1113 (40·9%) 928 (22·5%) 6215 (38·9%)`, and `Gastric 712 (7·8%) 289 (10·6%) 336 (8·1%) 1337 (8·4%)`. The sex block reports `Male 2864 (31·5%) 791 (29·1%) 723 (17·5%) 4378 (27·4%)`, `Female 6231 (68·4%) 1928 (70·9%) 3406 (82·4%) 11565 (72·5%)`, and `Missing 11 (0·1%) 2 (0·1%) 2 (0%) 15 (0·1%)`.

From Methods (`.//sec[@id='cesec20']`), the registration statement reads `This trial was prospectively registered with ClinicalTrials.gov, NCT03471494.` From Results (`.//sec[@id='cesec100']`), the primary multilevel logistic regression estimates report gastric 30-day mortality `adjusted OR [aOR] 3·72, 95% CI 1·70–8·16`, colorectal 30-day mortality `4·59, 2·39–8·80` in low-income or lower-middle-income countries, and mortality after major complication `6·15, 3·26–11·59`.

## Deterministic Forensic Verification

1. `chk-t1-cancer-type` (`contingency`): Row sums equal 9106, 2721, and 4131; column sums equal 8406, 6215, and 1337; grand total equals 15 958. All 12 one-decimal percentages match exact ratios. Verdict: REPRODUCED_CLEAN.
2. `chk-t1-sex` (`contingency`): Row sums equal 9106, 2721, and 4131; column sums equal 4378, 11565, and 15; grand total equals 15 958. All checked percentages match exact ratios. Verdict: REPRODUCED_CLEAN.
3. `chk-registry-nct03471494` (`registry_diff`): Registry submission on 2018-03-09 preceded study start on 2018-04-01 by 23 days. Actual enrollment in `NCT03471494` is 15 958, matching the analyzed cohort exactly (ratio 1.0000). Registered primary endpoints (30-day mortality and 30-day major complication) match the paper's endpoints. Verdict: REPRODUCED_CLEAN.
4. `chk-aor-gastric-mortality` (`table_ratio_and_subgroup`): Log-scale midpoint of `(1.70, 8.16)` is 3.724 versus printed 3.72. Verdict: REPRODUCED_CLEAN.
5. `chk-aor-colorectal-mortality` (`table_ratio_and_subgroup`): Log-scale midpoint of `(2.39, 8.80)` is 4.586 versus printed 4.59. Verdict: REPRODUCED_CLEAN.
6. `chk-aor-rescue-mortality` (`table_ratio_and_subgroup`): Log-scale midpoint of `(3.26, 11.59)` is 6.147 versus printed 6.15. Verdict: REPRODUCED_CLEAN.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Table 1 checks are invariant to rounding assumptions except at the 0.05 percentage-point half-ULP boundary: for example, `712 / 9106 = 7.819%` rounds to `7.8%` under both half-up and half-even rounding, and `11 565 / 15 958 = 72.471%` rounds to `72.5%`. For the multilevel odds ratios, bound-rounding perturbations of plus or minus 0.005 on both CI endpoints produce geometric midpoint intervals of `[3.713, 3.736]` for `3.72`, `[4.579, 4.593]` for `4.59`, and `[6.141, 6.153]` for `6.15`, each enclosing the printed point estimate.

## Falsification Checks & Alternative Explanations

Prospective registration was verified against `NCT03471494`, which explicitly classifies the design as an observational prospective cohort study (`studyType: OBSERVATIONAL`). Although the registry's `lastUpdatePostDate` (`2024-06-07`) occurs 2049 days after `primaryCompletionDate` (`2018-10-31`), no pre-completion Wayback snapshot was required because the enrollment count and primary endpoints match the published report without discrepancy. Notice also that The Lancet middle-dot decimal notation (`46·3%`) and space-separated thousands (`15 958`) were preserved when matching XML quotes and parsed accurately as `46.3%` and `15958` in numeric checks.

## Limitations & Scope of Verdict

This audit is limited to the six deterministic checks performed on the JATS XML main text, Table 1, and `NCT03471494`. It does not re-estimate the three-level logistic regression models or three-way mediation decomposition from patient-level microdata, which are available only by application to the study team, nor does it inspect the online appendix (pages 1–51) or figure images. Within the verified scope, all checked counts, percentages, odds-ratio intervals, and registry fields reproduce cleanly.
