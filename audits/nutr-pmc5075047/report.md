# Audit Report: Does happiness itself directly affect mortality? The prospective UK Million Women Study

- Work ID: `nutr-pmc5075047`
- Track: `nutrition-epi`
- DOI: `10.1016/s0140-6736(15)01087-9`
- PMCID: `PMC5075047`
- Journal: The Lancet

## Target Work & Canonical Source Anchors

The target work is the Million Women Study analysis of subjective happiness and cause-specific mortality by Liu and colleagues, published in The Lancet in February 2016 (DOI 10.1016/s0140-6736(15)01087-9). The canonical source anchor is the PubMed Central JATS XML (`pmc_pmc5075047`), recorded with its SHA-256 hash in `source_snapshot.json`.

All numerical figures cited below come directly from the XML tables and text unless labelled as derived. After excluding 125 769 women with pre-existing heart disease, stroke, cancer, or chronic obstructive airways disease, the main cohort comprised 719 671 women followed for 10 years (SD 2), during which 31 531 deaths occurred.

## Audited Claims & Verbatim Quotes

Five claims were verified: the Table and Results counts and percentages of women and deaths across happiness categories, the Table and Results counts and percentages across self-rated health strata, the age-adjusted all-cause mortality rate ratio comparing unhappy women to women happy most of the time (1.29, 95% CI 1.25-1.33), the fully adjusted rate ratio (0.98, 95% CI 0.94-1.01), and the mortality rate ratio comparing fair or poor self-rated health to good or excellent health (1.67, 95% CI 1.63-1.71). Verbatim quotes and XPaths are recorded in `proof.json`.

## Deterministic Forensic Verification

Five deterministic checks were executed via the repository kernel:

1. `chk-t1-happiness-mortality` (`contingency`). Cohort counts across the three happiness groups (121 178 unhappy, 315 874 usually happy, and 282 619 happy most of the time) sum to 719 671, deaths (6052, 13 720, and 11 759) sum to 31 531, and the printed shares (17%, 44%, 39%, and 4% overall mortality) reproduce at zero decimals. Verdict: `REPRODUCED_CLEAN`.
2. `chk-t1-srh-distribution` (`contingency`). Subgroup counts across happiness categories sum to 134 727 for fair or poor health and 550 737 for good or excellent health (total 685 464), matching the printed 20% and 80% shares. Verdict: `REPRODUCED_CLEAN`.
3. `chk-t1-age-adj-rr` (`table_ratio_and_subgroup`). The geometric midpoint of 1.25 and 1.33 is 1.2894, matching 1.29. Verdict: `REPRODUCED_CLEAN`.
4. `chk-t1-full-adj-rr` (`table_ratio_and_subgroup`). The geometric midpoint of 0.94 and 1.01 is 0.9744, overlapping the printed 0.98 rounding interval under two-decimal bound rounding. Verdict: `REPRODUCED_CLEAN`.
5. `chk-srh-poor-vs-good-rr` (`table_ratio_and_subgroup`). The geometric midpoint of 1.63 and 1.71 is 1.6695, matching 1.67. Verdict: `REPRODUCED_CLEAN`.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

Every one of the 18 mortality rate ratios in the main Table and the 4 additional rate ratios in the Abstract and Results matches the log-scale geometric midpoint of its printed 95% confidence interval within 0.0087. The largest gap occurs for ischaemic heart disease mortality in the Abstract (0.97, 95% CI 0.87-1.10; geometric midpoint 0.9783) and for usually happy women in the poor-or-fair-health subgroup (0.97, 95% CI 0.93-1.03; midpoint 0.9787), both explained by two-decimal rounding of the confidence bounds.

## Falsification Checks & Alternative Explanations

We checked the apparent gap between the sum of the two self-rated health strata (134 727 + 550 737 = 685 464) and the total cohort (719 671). The difference of 34 207 women (4.8%) is explicitly accounted for in the Table footnote ("the numbers for all women include the few who did not answer the question on self-rated health at baseline"). Similarly, death counts in the two self-rated health strata (9606 + 20 073 = 29 679) leave 1852 deaths among non-respondents to the self-rated health item.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers only the printed counts, percentages, and rate-ratio confidence intervals in the JATS XML. Individual-level Million Women Study records, Cox regression proportional-hazards assumptions, and appendix tables (pp 4-19) were not audited.
