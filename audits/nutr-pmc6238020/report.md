# Audit Report: Adverse outcomes after arthroscopic partial meniscectomy: a study of 700 000 procedures in the national Hospital Episode Statistics database for England

- Work ID: `nutr-pmc6238020`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(18)31771-9`
- PMCID: `PMC6238020`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target is an observational cohort study of 699 965 isolated arthroscopic partial meniscectomies in 666 442 patients in England (April 1, 1997 to March 31, 2017) using linked Hospital Episode Statistics and Office for National Statistics mortality records, published in The Lancet in November 2018 (DOI 10.1016/s0140-6736(18)31771-9). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc6238020`), verified by SHA-256 hash in `source_snapshot.json`. No ClinicalTrials.gov trial registration applies to this retrospective administrative database study.

The JATS XML contains four tables (`tbl1` demographics and serious complication rates, `tbl2` 90-day complication counts and rates, `tbl3` crude and adjusted multivariable logistic-regression odds ratios, and `tbl4` matched comparisons against general-population risk) and two figure entries. No figure image was digitized.

## Audited Claims & Verbatim Quotes

Five deterministic checks were anchored to exact XML quotes:

1. Table 1 sex counts and percentages (`tbl1`): 453 726 (64.82%) male with 1545 (0.34%) serious complications and 246 239 (35.18%) female with 673 (0.27%) serious complications out of 699 965 procedures (2218 total serious complications, 0.32%).
2. Table 1 age-group counts and percentages (`tbl1`): five mutually exclusive age strata (<20, 20–39, 40–59, 60–79, and >=80 years) totaling 699 965 procedures and 2218 serious complications.
3. Table 3 adjusted odds ratio for female sex (`tbl3`): adjusted OR 0.640 (95% CI 0.580–0.705) for serious complications.
4. Results adjusted odds ratio for age per decade (`cesec80`): adjusted OR 1.247 (95% CI 1.208–1.288).
5. Table 4 pulmonary embolism risk ratio (`tbl4`): risk ratio 12.99 (95% CI 10.35–16.31) comparing study cohort risk (0.078%) to general-population risk (0.006%).

## Deterministic Forensic Verification

All five kernel checks returned `REPRODUCED_CLEAN`:

1. `chk-t1-sex-complications` (`contingency`). Row totals sum to 453 726 + 246 239 = 699 965 and column totals sum to 2218 + 697 747 = 699 965. All four tested percentages reproduce to two decimal places. From the 2x2 table, the derived crude odds ratio for female versus male serious complications is 0.8022 (derived), matching Table 3's printed crude OR of 0.802 (95% CI 0.733–0.878). Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-age-complications` (`contingency`). The five age-group counts (21 798 + 172 636 + 330 752 + 167 287 + 7492) sum to 699 965, complication counts (32 + 356 + 988 + 766 + 76) sum to 2218, and all five stratum proportions reproduce at two decimal places. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t3-female-aor` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 0.580 and 0.705 is 0.6395 (derived), consistent with the printed 0.640 within rounding bounds. Verdict: `REPRODUCED_CLEAN`.
4. `chk-res-age-decade-aor` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 1.208 and 1.288 is 1.2474 (derived), matching 1.247. Verdict: `REPRODUCED_CLEAN`.
5. `chk-t4-pe-rr` (`table_ratio_and_subgroup`, `log_ratio_ci_midpoint`). The geometric midpoint of 10.35 and 16.31 is 12.9926 (derived), matching 12.99. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Exhaustive off-kernel verification across all remaining rows of Tables 1 to 4 confirmed the same arithmetic precision. Every Table 1 subgroup with missing categories (index of multiple deprivation: 5360 missing; rurality: 2624 missing; ethnicity: 95 451 missing) sums to 699 965, and all reported 90-day complication rates in Table 2 equal `count / 699 965` to three decimal places (for example, 4239/699 965 = 0.6056%, printed 0.606%; 944/699 965 = 0.1349%, printed 0.135%). All crude and adjusted odds ratios in Table 3 and risk ratios in Table 4 satisfy log-scale symmetry. In Table 4, dividing study pulmonary embolism risk (546/699 965 = 0.078004%) by general-population risk (0.006%) yields an attributable risk difference of 0.072004% and a reciprocal number needed to harm of 1388.8 (derived), consistent with the printed 1390.

## Falsification Checks & Alternative Explanations

In Table 1, serious complication cells for deprivation, rurality, and ethnicity omit the missing-category complication counts (`..`), leaving 10, 2, and 188 serious complications in those missing categories respectively; the Methods explicitly state that missing non-essential fields were excluded only from adjusted models, explaining why `2208`, `2216`, and `2030` appear across complete-case rows. No unexplained discrepancies were found.

## Limitations & Scope of Verdict

This audit evaluates internal arithmetic conservation of printed counts, percentages, ratios, and confidence intervals in the published JATS XML. It does not access restricted NHS Digital Hospital Episode Statistics patient-level records, external Office for National Statistics reference tables, or the Stata 15.1 regression scripts used to fit the adjusted models.
