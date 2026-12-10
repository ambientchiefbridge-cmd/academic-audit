# Audit Report: ml-pmc8005925

## Target Work & Canonical Source Anchors

This audit examines Matthew James Page, David Moher, Patrick M. Bossuyt, Isabelle Boutron, Tammy Hoffmann, Cynthia D. Mulrow, Larissa Shamseer, Jennifer Tetzlaff, Elie A. Akl, Sue Brennan, Roger Chou, Julie Glanville, Jeremy Grimshaw, Asbjørn Hróbjartsson, Manoj Mathew Lalu, Tianjing Li, Elizabeth Loder, Evan Mayo-Wilson, Steve J McDonald, Luke Aidan McGuinness, Lesley A. Stewart, James Thomas, Andrea C. Tricco, Vivian Andrea Welch, Penny F. Whiting, and Joanne E. McKenzie, PRISMA 2020 explanation and elaboration: updated guidance and exemplars for reporting systematic reviews, BMJ 2021;372:n160 (`DOI: 10.1136/bmj.n160`, `PMCID: PMC8005925`, accepted `2021-01-04`, published `2021-03-29`, cited 16,443 times in OpenAlex). In the audit priority queue (`rank 6`, `priority_score 63.38`), this guideline shares co-author Elizabeth Loder (`0000-0003-1501-2947`) and institution Harvard University (`ror: 03vek6s52`) with `appl-pmc8546498` (STROBE-MR explanation and elaboration, BMJ 2021) and `clin-pmc5884496`, as well as Oregon Health & Science University (`ror: 009avj582`) with `psyc-pmc7790395`. Although several co-authors hold editorial appointments at BMJ and other journals disclosed in the competing-interests section, all 26 JATS XML contributor nodes are `contrib-type="author"` and none acted as handling editor of this manuscript, so `editors` is recorded as empty.

Four canonical NCBI PMC JATS XML records are SHA-256-pinned in `source_snapshot.json`:

- Target article (`pmc_pmc8005925`, `PMC8005925`): SHA-256 `66b9fdd481d798af0b45eff0b8106d750b7915857c702367699db0e1aa1936b5`.
- Upstream source of Item 20b exemplar `boxac` (`pmc_pmc6827248`, Gelbenegger et al., BMC Med 2019;17:198): SHA-256 `973bdaf15b3f2afef2f66e180027e96582d548d1a8bebd9cd8c80933582514ec`.
- Upstream source of Item 2 exemplar `boxc` (`pmc_pmc7029417`, Keynejad et al., Lancet Psychiatry 2020;7:173-190): SHA-256 `4ee071089e3d5eeffd2fe5a889450d91d54b58b749c5a535fa1c1ead370c3ebb`.
- Upstream source of Table 2 (`pmc_pmc7044955`, Barker et al., BMJ Open 2020;10:e026876): SHA-256 `f25131cfb5388d2bf9ab0c27d8aa6b3fe7ec61ad2ec8524a9bd6155c4fbbfc03`.

## Audited Claims & Verbatim Quotes

We systematically screened all three structured tables, all 49 boxes, and all 811 paragraphs of `PMC8005925` for contingency sums, percentages, effect estimates with 95% confidence intervals, and p-values, anchoring five deterministic kernel checks across four primary quantitative exemplar boxes:

- Check 1 (`c1_boxaf_chau_patient_counts_clean`, XPath `//boxed-text[@id='boxaf']/p`, Item 21 exemplar quoting Chau et al. 2015): `"183 patients (89 on latrepirdine and 94 on placebo) favouring latrepirdine following the 26-week primary endpoint (MD -0.60, 95% CI -0.89 to -0.31, P<0.001)"`.
- Check 2 (`c2_boxab_neufeld_rob_counts_clean`, XPath `//boxed-text[@id='boxab']/p`, Item 20a exemplar quoting Neufeld et al. 2019): `"Nine randomized controlled trials (RCTs) directly compared delirium incidence between haloperidol and placebo groups [9 studies cited]... Five of the trials were low risk of bias [5 studies cited], three had unclear risk of bias [3 studies cited], and one had high risk of bias owing to lack of blinding and allocation concealment [1 study cited]."`
- Check 3 (`c3_boxac_gelbenegger_rr_ci_clean`, XPath `//boxed-text[@id='boxac']/p`, Item 20b exemplar quoting Gelbenegger et al. 2019): `"risk ratio 1.46; 95% CI, 1.30-1.64; p < 0.00001; I 2 = 31%; absolute risk increase 0.077%; number needed to treat to harm 1295"`.
- Check 4 (`c4_boxad_sterne_imv_ror_ci_clean`, XPath `//boxed-text[@id='boxad']/p`, Item 20c exemplar quoting Sterne et al. 2020): `"ratio of odds ratios (ORs), 4.34 [95% CI, 1.46-12.91]; P = 0.008"`.
- Check 5 (`c5_boxaf_chau_md_ci_clean`, XPath `//boxed-text[@id='boxaf']/p`, Item 21 exemplar): `"MD -0.60, 95% CI -0.89 to -0.31, P<0.001"`.

## Deterministic Forensic Verification

Running `tools/forensics/stat_consistency.py` (`verify_contingency`) and `tools/forensics/regression_consistency.py` (`verify_regression_parameter`) against the SHA-256-verified JATS XML of `PMC8005925` confirms `REPRODUCED_CLEAN` on all five anchored checks with zero anomalies:

- Check 1 (`c1_boxaf_chau_patient_counts_clean`): `89 + 94 = 183`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 2 (`c2_boxab_neufeld_rob_counts_clean`): `5 + 3 + 1 = 9`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 3 (`c3_boxac_gelbenegger_rr_ci_clean`): `beta = 1.46`, `ci_low = 1.30`, `ci_high = 1.64`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 4 (`c4_boxad_sterne_imv_ror_ci_clean`): `beta = 4.34`, `ci_low = 1.46`, `ci_high = 12.91`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.
- Check 5 (`c5_boxaf_chau_md_ci_clean`): `beta = -0.60`, `ci_low = -0.89`, `ci_high = -0.31`, `anomalies = []`, `feasible = true`, `verdict_code = REPRODUCED_CLEAN`.

All five XPath quote anchors verify verbatim against `PMC8005925_fullText.xml`.

![Mechanism diagram](diagrams/mechanism.svg)

## Counterfactual Mechanism & Sensitivity Analysis

Beyond point-estimate containment and integer totals, log-scale symmetry and Wald p-value reconstructions across every statistical exemplar box confirm tight internal consistency:

- In `boxac` (Gelbenegger et al. 2019, `PMC6827248`), the geometric mean of `1.30` and `1.64` is `1.4601`, matching `RR = 1.46` to four significant digits; the implied `SE(ln RR) = 0.05927` yields `|z| = 6.385` (`P = 1.71e-10 < 0.00001`). The reported number needed to harm (`1295`) implies an unrounded absolute risk increase of `1 / 1295 = 0.07722%`, matching the printed `0.077%`. Every figure matches pinned upstream `PMC6827248` verbatim.
- In `boxad` (Sterne et al. 2020, `PMC7489434`), all seven reported OR and ratio-of-OR intervals pass containment and Wald consistency: invasive mechanical ventilation `ROR 4.34 [1.46, 12.91]` (geometric midpoint `4.3415`, `|z| = 2.640`, `P = 0.0083` vs printed `0.008`); age `>60` `OR 0.69 [0.51, 0.93]` (`n = 880`) and `<=60` `OR 0.67 [0.48, 0.94]` (`n = 821`, sum `1,701`) with within-trial `ROR 1.02 [0.63, 1.65]` (`|z| = 0.081`, `P = 0.936` vs printed `0.94`); and men `OR 0.66 [0.51, 0.84]` (`n = 1,215`) and women `OR 0.66 [0.43, 0.99]` (`n = 488`, sum `1,703`) with within-trial `ROR 1.07 [0.58, 1.98]` (`|z| = 0.216`, `P = 0.829` vs printed `0.84`). The two-patient difference between age (`1,701`) and sex (`1,703`) subgroup totals reflects two participants without recorded age in the underlying WHO REACT meta-analysis.
- In `boxaf` (Chau et al. 2015, `PMC7388906`), both the 26-week endpoint (`MD -0.60 [-0.89, -0.31]`, midpoint `-0.6000`, `|z| = 4.055`, `P = 5.01e-5 < 0.001`) and the 52-week endpoint (`MD -0.70 [-1.01, -0.39]`, midpoint `-0.7000`, `|z| = 4.426`, `P = 9.61e-6 < 0.001`) are symmetric to four decimal places.
- In `boxc` (Keynejad et al. 2020, `PMC7029417`), all four `dSMD` confidence intervals (`0.31 [0.04, 0.57]`, `0.14 [-0.06, 0.33]`, `0.10 [-0.04, 0.25]`, and `0.07 [-0.05, 0.18]`) are symmetric within two-decimal rounding (`0.005` midpoint difference).

## Falsification Checks & Alternative Explanations

Two potential false positives were investigated and resolved against pinned upstream JATS XML before assigning `REPRODUCED_CLEAN`. First, `boxc` prints `"psychological distress (four interventions, n=1591; 0.07, -0.05 to 0.18, I2=0.0%, p=0.681)"`, whereas a Wald test of `dSMD = 0.07` with `SE = 0.0587` gives `P = 0.233`. Inspecting pinned upstream `PMC7029417` confirms that `p = 0.681` is copied verbatim next to `I2 = 0.0%` as the heterogeneity Q-test p-value rather than the pooled effect p-value. Second, Table 2 (`tbl2`) reproduces 11 study rows from Barker et al. (2020, `PMC7044955`, Table 1) verbatim across sample sizes, ages, and sex percentages (`N = 519,390` across the 11 printed rows) while omitting the final row (`Williams et al. 2011`, nested case-control, `n = 1,344`); this is an editorial abridgement of an exemplar table rather than a mathematical error. Europe PMC search confirms no erratum or correction for `10.1136/bmj.n160`, precheck confirms zero spinbot tortured phrases, and the funding and ICMJE competing-interests disclosures explicitly report public fellowships, editorial appointments, and Jennifer Tetzlaff's salary from Evidence Partners Inc.

## Limitations & Scope of Verdict

This `REPRODUCED_CLEAN` verdict covers all machine-readable prose, boxes, and structured XML tables in `PMC8005925`. Figures 2 and 3 (forest plots reproduced from Feng et al. 2019, `PMC6613201`) are embedded as raster images rather than JATS XML tables and were not subjected to optical character recognition. Similarly, external supplementary examples hosted on `bmj.com` (`supplementary table S1`) and OSF (`https://osf.io/r8a24/`, belonging to the cited Ritchie and Tucker-Drob 2018 exemplar rather than PRISMA 2020 itself) fall outside the canonical JATS XML scope.

## License & AI-Assistance Disclosure

Audit narrative, proof JSON, source snapshot, and SVG diagram are dedicated to the public domain under `CC0-1.0`. Verification code in `tools/` is licensed under `Apache-2.0`. This audit bundle was prepared with AI assistance (`antigravity-hourly`) and verified deterministically against SHA-256-pinned NCBI PMC XML records.
