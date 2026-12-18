# Audit Report: Association of paternal age with perinatal outcomes between 2007 and 2016 in the United States: population based cohort study

- Work ID: `nutr-pmc6207919`
- Track: `nutrition-epi`
- DOI: `10.1136/bmj.k4372`
- PMCID: `PMC6207919`
- Journal: The BMJ (`BMJ (Clinical research ed.)`, 2018-10-31; accepted 2018-10-02)
- Contributor model: `antigravity-hourly`
- License: `CC0-1.0` (audit bundle) / `Apache-2.0` (verification tools)

## Target Work & Canonical Source Anchors

Khandwala, Baker, Shaw, Stevenson, Lu, and Eisenberg analyzed 40,529,905 US live birth certificates from the National Vital Statistics System (2007 to 2016) to estimate associations between paternal age and maternal or neonatal morbidity. Their primary analysis fits multivariate linear and logistic regression models across five paternal age groups (<25, 25-34 reference, 35-44, 45-54, and >=55 years), adjusts for maternal age, race, education, prenatal visits, smoking status, year, and marital status, and uses inverse probability weighting to account for 6,240,981 birth certificates lacking paternal age. All regression analyses report 99% confidence intervals in the Methods, Figure 1, and Tables 1 to 3, whereas Table 4 reports 95% confidence intervals for population attributable risk fractions.

We verified two canonical open-access sources pinned by SHA-256: the PubMed Central JATS XML (`pmc_pmc6207919`, SHA-256 `aeb4395a0a3092a6266eff163982d35282f4f3979a306e7d70acefc75744ba92`) and the published BMJ supplement PDF from the PMC Open Access S3 bucket (`supp_pdf`, `khay044966.ww1.pdf`, 9 pages, 429,662 bytes, SHA-256 `013132f34db055d49424cc93a59d85e3435b60f6e512a5e23c9cc05ac27e19ae`). Notice that the starter queue metadata listed five authors and `NIDDK NIH HHS` from PubMed indexing (`T32 DK007357`), whereas the canonical JATS XML lists six authors (adding Ying Lu) and states `Funding: None` alongside ICMJE declarations of no organization support for the submitted work. NIH RePORTER maps `T32DK007357` to a Stanford nephrology and urology training program led by Glenn Chertow; that grant is trainee institutional support, not study sponsorship. This work shares only that `NIDDK NIH HHS` agency label with an unrelated clinical trial audit (`clin-pmc5876407`, Martens et al., `NCT02921659`, disjoint authors and study design). Crossref records no errata or retractions (`10.1136/bmj.k4372`), PubPeer returned no post-publication feedback, PubMed lists only an accompanying BMJ editorial comment (`PMID 30381463`), and all 45 PMID-indexed references passed PubMed `esummary` screens with zero retractions or errata.

## Audited Claims & Verbatim Quotes

Five discrepant reporting entries and three clean sibling estimates were anchored to verbatim text and exact table rows:

1. Table 2, Adjusted assisted ventilation at paternal age 45-54 (`tbl2_assisted_ventilation_45_54`): `"Assisted ventilation: Unadjusted 1.06 (1.05 to 1.07) Reference 1.02 (1.02 to 1.03) 1.17 (1.15 to 1.18) 1.27 (1.21 to 1.32) Adjusted 1.04 (1.02 to 1.05) Reference 1.00 (0.99 to 1.01) 1.06 (1.04 to 1.16) 1.10 (1.04 to 1.16)"`.
2. Abstract Results confidence level (`abstract_vs_methods_seizures_ci_level`): `"After adjustment for maternal age, infants born to fathers aged 45 years or older had 14% higher odds of premature birth (odds ratio 1.14, 95% confidence interval 1.13 to 1.15), independent of gestational age, and 18% higher odds of seizures (1.18, 0.97 to 1.44) compared with infants of fathers aged 25 to 34 years."` Compare Methods (`"Statistical tests were two sided and 99 per cent confidence intervals were provided for precision of the estimates."`) and Table 2 (`"Values are linear regression coefficients or logistic regression odds ratios with 99% confidence intervals"`, where Seizures Adjusted 45-54 is `1.18 (0.97 to 1.44)` and Premature birth Adjusted 45-54 is `1.14 (1.13 to 1.15)`).
3. Supplemental Table 2, term births (`supp_t2_birth_weight_lt25`, `khay044966.ww1.pdf` page 2), Birth Weight (g) for paternal age <25 years: `"-22.4 [-23.4, -23.4] 5.38 [4.6, 6.2] -9.3 [-11.2, -7.4] -30.0 [-35.7, -24.4]"`.
4. Supplemental Table 4a, 2007 births (`supp_t4a_assisted_ventilation_45_54`, `khay044966.ww1.pdf` page 4), Assisted Ventilation for paternal age 45-54 years: `"1.05 [1.03, 1.07] 1.02 [1.00, 1.04] 1.20 [1.13, 1.19] 1.25 [1.18, 1.26]"`.
5. Supplemental Table 2, term births (`supp_t2_nicu_35_44`, `khay044966.ww1.pdf` page 2), NICU admission for paternal age 35-44 years: `"1.02 [1.00, 1.03] 1.01 [1.00, 102] 1.16 [1.14, 1.18] 1.37 [1.31, 1.44]"`.
6. Clean sibling checks: Table 2 Adjusted Premature birth (<37 weeks) at ages 45-54 (`1.14 (1.13 to 1.15)`), Table 2 Adjusted Gestational diabetes at ages >=55 (`1.34 (1.29 to 1.38)`), and Supplementary Table 5 complete-data Assisted Ventilation at ages 45-54 (`"1.04 [1.03, 1.05] 0.99 [.98, 1.00] 1.06 [1.04, 1.08] 1.11 [1.05, 1.17]"`).

## Deterministic Forensic Verification

All eight kernel checks pass verbatim quote anchoring, cell-level input binding, and base-branch kernel execution.

In main Table 2, `tbl2_assisted_ventilation_45_54` produces `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` because the point estimate `1.06` is inconsistent with the log-midpoint of `(1.04 to 1.16)` (`1.098`, asymmetry `z = 1.6772`) under Wald logistic regression CIs. Adjacent column `>=55` prints `1.10 (1.04 to 1.16)`, whose symmetric log-midpoint matches `1.10` (`1.098`) and matches the main Results text (`1.10, 99% confidence interval 1.04 to 1.16`). In the complete-data sensitivity model (Supplementary Table 5, `supp_t5_assisted_ventilation_45_54_clean`), `45-54` is `1.06 [1.04, 1.08]` (implied midpoint `1.060`, `z = 0.0243`, `REPRODUCED_CLEAN`), confirming a likely copy-paste of the `(1.04 to 1.16)` bounds across the last two columns in main Table 2.

In `abstract_vs_methods_seizures_ci_level`, matched claim comparison triggers `CLAIM_CONSISTENCY_MISMATCH` on the confidence-level qualifier (`"95% confidence interval"` in Abstract Results vs `"99% confidence intervals"` in Methods and Table 2). Every OR and interval bound in that Abstract sentence (`1.14 (1.13 to 1.15)` for premature birth, `1.18 (0.97 to 1.44)` for seizures, and `1.34 (1.29 to 1.38)` for gestational diabetes) comes verbatim from Table 2's 99% CI columns. Main Results prose even quotes premature birth `1.14` with the identical bounds `(1.13 to 1.15)` as a `"99% confidence interval"`.

Across the supplement PDF (`khay044966.ww1.pdf`), three additional deterministic arithmetic failures were confirmed:
- In Supplemental Table 2 (`supp_t2_birth_weight_lt25`, page 2), Birth Weight for fathers `<25` reports `-22.4 [-23.4, -23.4]`, triggering `REGRESSION_CI_STAT_IMPOSSIBILITY` (`point_estimate_outside_ci`) because `-22.4` lies above the degenerate upper bound `-23.4`.
- In Supplemental Table 4a (`supp_t4a_assisted_ventilation_45_54`, page 4), Assisted Ventilation for fathers `45-54` reports `1.20 [1.13, 1.19]`, triggering `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` (implied log-midpoint `1.16`, `z = 3.4091`) because `1.20` exceeds `1.19`.
- In Supplemental Table 2 (`supp_t2_nicu_35_44`, page 2), NICU for fathers `35-44` reports `1.01 [1.00, 102]`, triggering `RATIO_CI_OR_SUBGROUP_ARITHMETIC_IMPOSSIBILITY` (`implied_log_midpoint_ratio = 10.1`, `z = 2.5647`) due to a missing decimal point in `1.02`.

Two clean main-paper primary rows (`tbl2_premature_birth_45_54_clean` `1.14 (1.13 to 1.15)`, `z = 0.0113`; `tbl2_gestational_diabetes_gt55_clean` `1.34 (1.29 to 1.38)`, `z = 0.329`) and Supplementary Table 5's `45-54` Assisted Ventilation (`1.06 [1.04, 1.08]`, `z = 0.0243`) reproduce cleanly (`REPRODUCED_CLEAN`).

Separately, direct Python recomputation of Table 1 and Table 3 counts identified two percentage-transcription mismatches recorded in `examination_inventory` with `status: "unavailable"` because kernel `contingency` `input_bindings` does not parse space-delimited BMJ integer tokens:
- Table 1 (`35-44` column, `Birth certificates = 8 476 310`): `Assisted ventilation` prints `259 905 (3.7)`, whereas `259,905 / 8,476,310 = 3.066%` (`3.1%`, a `0.634` percentage-point gap). In the same column, `Married` prints `6 958 644 (82.2)` vs exact `82.095%` (`82.1%`). All six column birth counts sum to `40,529,905`.
- Table 3 (`>=55` column, `60,795 + 64,848 = 125,643`): prints `48.8`% women and `51.2`% men, whereas the exact percentages are `48.387%` (`48.4%`) and `51.613%` (`51.6%`). Columns `<25` through `45-54` reproduce within rounding.

## Counterfactual Mechanism & Sensitivity Analysis

![Forensic discrepancy map for PMC6207919](diagrams/mechanism.svg)

A reader treating the Abstract's `"95% confidence interval"` label literally reaches the wrong statistical conclusion for infant seizures. Under Stata's two-sided Wald interval formula used in Table 2, `1.18 (99% CI 0.97 to 1.44)` implies `SE(ln OR) = (ln 1.44 - ln 0.97) / (2 * 2.5758) = 0.0767`, `z = ln(1.18) / 0.0767 = 2.158`, and `P = 0.031 < 0.05` (consistent with Table 4's `P = 0.04`). The true 95% confidence interval is `1.01 to 1.37`, which excludes `1.00`. Printing `0.97 to 1.44` under a 95% CI label reverses that boundary inference. In addition, the Abstract describes `1.14` and `1.18` as applying to `"fathers aged 45 years or older"`, although those exact values belong to the `45-54` stratum (`>=55` estimates are `1.25` and `1.30`), while `1.34 (1.29 to 1.38)` comes from `>=55` (`"oldest partners"`).

Supplemental Figure 1 (`khay044966.ww1.pdf` page 6) displays the same interval-label drift, describing its error bars as `"95% confidence intervals"` while Figure 1 in the main article states `"99% confidence intervals"`. Across Supplemental Tables 2 and 4a, other uncorrected formatting anomalies visible in text extraction include `Birth Weight (g)` `45-54` at `-14.2 [-16.1, 4.1]` (upper half-width `+18.3` g vs lower half-width `-1.9` g) and Table 4 `Premature birth` weighted counts (`4,409,654 + 198,597 = 4,608,251` vs `4,608,250`, consistent with 1-unit weighted integer rounding).

## Falsification Checks & Alternative Explanations

We tested four alternative explanations before sealing each finding:
1. Asymmetric confidence intervals from profile likelihood, exact binomial, or bootstrap methods: rejected for Table 2 (`log_ratio_ci_midpoint`), because Methods specifies standard two-sided Stata logistic regression with large sample sizes (at least 111,130 births per non-missing stratum), sibling rows across Table 2 (`Premature birth`, `Low birth weight`, `Gestational diabetes`) satisfy exact log-midpoint symmetry, and Supplemental Table 5 recovers a symmetric `1.06 [1.04, 1.08]` for the identical `45-54` Assisted Ventilation model. No asymmetric CI method can put `1.20` outside `[1.13, 1.19]` or `-22.4` outside `[-23.4, -23.4]`.
2. Intentional 95% CI recalculation in the Abstract: rejected, because all three Abstract point estimates and bounds match Table 2's 99% CI columns identically to two decimal places (`1.14 [1.13, 1.15]`, `1.18 [0.97, 1.44]`, `1.34 [1.29, 1.38]`), and main Results text prints `1.14 (1.13 to 1.15)` as `"99% confidence interval"`.
3. Alternative denominators for Table 1 and Table 3 percentages: for Table 1 `35-44` `Assisted ventilation`, all adjacent outcomes in column `35-44` (`Premature birth` `993,011 -> 11.7%`, `NICU` `563,784 -> 6.7%`, `Postpartum antibiotics` `134,836 -> 1.6%`) use `8,476,310` with zero mismatch, leaving `3.7%` vs `3.066%` as an isolated digit misprint (`7` vs `1`). For Table 3 `>=55`, `60,795 + 64,848 = 125,643` partitions the male and female births verbatim, ruling out missing-sex denominators for those percentages (`48.8/51.2` repeats the nearby `35-44` values).
4. Grant or prior-scrutiny discrepancy: PubMed's `T32 DK007357` annotation records a general Stanford institutional training grant led by Glenn Chertow, not an undisclosed industry tie or study grant, and Crossref, PubPeer, and all 45 reference PMIDs show no retractions, errata, or expressions of concern.

## Limitations & Scope of Verdict

All findings rest on published summary tables, regression coefficients, confidence limits, and verbatim text in the JATS XML and S3 supplement PDF. Individual-level NVSS natality microdata and the Stata `.do` scripts generating the inverse-probability weights were not released with the article, so model covariate adjustment, IPW weights (`40,525,854` total in Tables 3 and 4 vs `40,529,905` birth certificates in Table 1, a `4,051` difference), and exact Table 4 PAR confidence intervals could not be re-executed from raw birth records. Because the core perinatal associations for premature birth (`aOR 1.14`), gestational diabetes (`aOR 1.34`), low birth weight (`aOR 1.14`), and unchanged secondary sex ratio (`aOR 1.00`) reproduce cleanly and the confirmed table defects do not alter the paper's headline conclusions, the overall verdict is `FINDING_CONFIRMED` with severity `tier2_table_arithmetic` and `does_not_affect_headline`.
