# Audit Report: HIV incidence after pre-exposure prophylaxis initiation among women and men at elevated HIV risk: A population-based study in rural Kenya and Uganda

- Work ID: `clin-pmc7872279`
- Track: `clinical-trials`
- DOI: `10.1371/journal.pmed.1003492`
- PMCID: `PMC7872279`
- Journal: PLoS medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc7872279` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7872279&retmode=xml` (SHA-256 recorded in the cached bundle manifest)
- `ctgov_nct01864603` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT01864603`

The target is an observational population-based study within the SEARCH cohort in 16 rural communities in Kenya and Uganda. Among 74,541 people who tested negative, 15,632 were assessed as elevated risk and 5,447 started PrEP. Incidence among PrEP initiators is compared with propensity-matched recent historical controls from 8 communities in the year before PrEP was available, using Poisson regression with cluster-robust standard errors. The cached JATS XML contains two tables (Table 1, the PrEP initiators, and Table 2, the 25 incident infections by sex) with footnotes, and the abstract and results text. The supplementary files (S1 to S4 figures and S1 to S5 tables) were not in the cached source, and no value was read from them.

## Audited Claims & Verbatim Quotes

The audit addressed four groups of claims. First, the adjusted incidence rate ratios in the abstract: overall aIRR 0.26 (95% CI 0.09 to 0.75; p = 0.013), women aIRR 0.24 (95% CI 0.07 to 0.79; p = 0.019), and men aIRR 0.60 (95% CI 0.12 to 3.05; p = 0.54). Second, the baseline counts in Table 1 for the 5,447 PrEP initiators. Third, the breakdown of the 25 incident infections in Table 2 by age, education and region. Fourth, the abstract incidence statement of 0.35 per 100 person-years over 7,150 person-years.

The abstract quote used as an anchor for the overall ratio reads "adjusted incidence rate ratio [aIRR] 0.26, 95% CI 0.09-0.75; p = 0.013." The Table 1 sex row reads "Sex Female 2,674 (49.1%) Male 2,773 (50.9%)."

## Deterministic Forensic Verification

Printed values are the numbers in the cached tables and the abstract. Derived values are computed by the audit from printed values. No value was read from a figure or from the supplementary tables.

Table 1 denominator reconciliations. Every categorical row of the PrEP-initiator table was run as a count-sum reconciliation against its printed N, with each declared missing count taken from the table's footnote. The sex, age, region, and serodifferent-partner rows sum to 5,447 with no declared missing count (chk-1, chk-2, chk-3, chk-10). The education, occupation, marital status, alcohol use and mobility rows sum to 5,447 once the footnoted missing counts are added: 663 (footnote a), 347 (footnote b), 347 (footnote c), 658 (footnote e) and 381 (footnote f). These are checks chk-4, chk-5, chk-6, chk-8 and chk-9. The circumcision row, which is among men only (N = 2,773), sums to 2,435 and reconciles with footnote d's 338 missing (chk-7). All these rows reproduce their printed percentages at one decimal except footnote c, recorded below.

Table 2 reconciliations. The overall, women and men columns (25, 17 and 8 participants) were run. The age row (chk-11) sums to 25 with no declared missing count. The education row (chk-12) sums to 21 with 4 missing declared in the footnote (1 male, 3 female), which reconciles to 25. The region rows sum to 17 for women (chk-13) and 8 for men (chk-14). The printed percentages in these rows reproduce.

Sibling runs. Every categorical row in both tables was run, not only the rows sealed. All of them reconcile to their stated N once the footnoted missing counts are included. No conservation failure was found, so no sibling split was excluded from counting.

Ratio checks. The three aIRR confidence intervals were checked on the log scale by midpoint symmetry and the implied Wald p-value (chk-15, chk-16, chk-17). Derived log-scale midpoints: overall 0.2600 (printed 0.26), women 0.2352 (printed 0.24), men 0.6049 (printed 0.60). Derived Wald p-values: overall 0.0127 (printed 0.013), women 0.0192 (printed 0.019), men 0.543 (printed 0.54). All three pass.

Summary of the verification. Rows run: 10 Table 1 rows, 4 Table 2 rows, and 3 abstract ratios, for 17 checks, all sealed. Rows sealed: 17. Each sealed check is either a denominator reconciliation of printed counts or a log-scale midpoint check on a printed ratio with a reported p-value.

## Counterfactual Mechanism & Sensitivity Analysis

![Audit mechanism diagram](diagrams/mechanism.svg)

The headline comparison is PrEP initiators against matched historical controls, not against a contemporaneous untreated group. The printed ratios therefore depend on the matching and on the choice of pre-PrEP comparison year. The audit cannot reproduce the propensity matching or the Poisson model, because the patient-level data are not in the cached source. The sealed checks test only the internal arithmetic of the printed ratios and counts.

The incidence rate is 25 infections over 7,150 person-years, which is 0.3497 per 100 person-years (printed 0.35). The printed 95% CI of 0.22 to 0.49 does not match the exact Poisson interval (0.226 to 0.516) or the Wald interval (0.213 to 0.487). No method is named, so this is recorded below and not counted.

The text's trend-adjusted sensitivity analysis states an incidence of 0.32 per 100 person-years for PrEP initiators. The supplementary table that would print this figure (S5) is not in the cached source, so the value cannot be checked. The arithmetic 1 - 0.32/0.85 = 62.4% reproduces the printed 62% as arithmetic only.

## Falsification Checks & Alternative Explanations

The following printed values were compared with their recomputed values and were not counted as checks. Each is recorded because it falls under the non-finding rules, a method is not named, or the value depends on an unavailable source.

1. Footnote c, marital status: "Missing data for 347 (6.3%) individuals." The count 347 over 5,447 is 6.37%, which rounds to 6.4%. Footnote b prints 6.4% for the same count. The difference is 0.07 points, below the 0.2-point threshold.
2. Incidence CI, abstract: 0.35 per 100 person-years (95% CI 0.22 to 0.49). The exact Poisson interval for 25 events over 7,150 person-years is 0.226 to 0.516, and the Wald interval is 0.213 to 0.487. The printed interval matches neither, and no method is named. Not counted.
3. Text, "nearly 90%" of PrEP initiators started ART within 7 days. The table counts give 21 of 24, which is 87.5%. The difference is text rounding and is not counted.
4. Trend-adjusted control incidence and the 62% reduction. The 0.32 per 100 person-years figure for PrEP initiators is not printed in the cached text, and the supplement that would show it is not cached. Not counted.
5. Abstract and text statements on matched-control incidence (0.92 per 100 person-years, 95% CI 0.49 to 1.41) cannot be recomputed, because the control person-time and event counts are not printed.
6. Table 1 denominators for PrEP initiators reconcile only after adding the footnoted missing counts. Where a row sums short of 5,447 without a footnote, the audit did not infer a missing count from the same sum. In this table every short row has a footnote count, so no inferred count was used.

Alternative explanations for the ratio and incidence values are not testable from printed material. The matching model, the cluster-robust variance, and the historical control period are described in the text only, and the patient-level data that would test them are not cached.

## Limitations & Scope of Verdict

The verdict covers arithmetic on printed tables, footnotes and abstract statistics only. Patient-level data, the propensity-matching model, the Poisson regression and the supplementary tables (S1 to S5) were not available, so no model was refit and no rate was recomputed beyond the printed counts and person-time. The comparison is with recent historical controls rather than a contemporaneous untreated group, and the paper discloses this limitation. The registry record (NCT01864603) was not compared with the paper, because registry_diff was not run for this paper. The REPRODUCED_CLEAN verdict means that the sealed checks reproduce within rounding. It does not assess whether the matching is adequate, whether the historical comparison is valid, or whether the causal interpretation is warranted.
