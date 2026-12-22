# Audit Report: Finerenone in heart failure and chronic kidney disease with type 2 diabetes: FINE-HEART pooled analysis of cardiovascular, kidney and mortality outcomes.

- Work ID: `clin-pmc11645272`
- Track: `clinical-trials`
- DOI: `10.1038/s41591-024-03264-4`
- PMCID: `PMC11645272`
- Journal: Nature medicine (2024)

## Target Work & Canonical Source Anchors

- `pmc_pmc11645272` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11645272&retmode=xml` (SHA-256: `be0d9b2ef6b7c41efeb4cc72eab8384eb49116eb56f652cb0f475059ce64fa2b`)
- `ctgov_nct02540993` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02540993` (SHA-256: `c7346458a5ce14aa02efe072e8b98667902497b63598ccfd57f099e340593e4c`)
- `ctgov_nct02545049` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02545049` (SHA-256: `609617417a24b6cf73bc3b68720d25b79bac13c62383725d609e3a54b9f0a267`)
- `ctgov_nct04435626` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04435626` (SHA-256: `0e982ab73f3eb31232664fd31a8393f3bdfa30aef3e387c0d4b6771f31280181`)

The paper is a participant-level pooled analysis of three finerenone trials (FIDELIO-DKD, FIGARO-DKD and FINEARTS-HF), with 18,991 participants in total: 9,501 on finerenone and 9,490 on placebo. The primary outcome is cardiovascular death. The printed hazard ratios use a stratified Cox model. The JATS full text and the ClinicalTrials.gov records for the three source trials were used. A Crossref correction dated 2024-10-28 is recorded in `proof.json` under `prior_scrutiny`.

## Audited Claims & Verbatim Quotes

The audited claims are the baseline composition of the pooled population, which is printed in Table 1 and summarized in the Results as "Baseline clinical profiles and treatment patterns are summarized for the overall pooled population (Table 1)", and the region and race breakdowns that Table 1 prints for each arm. The race footnote states that "Participants choosing not to disclose race or who self-identified as multiple races are included in the 'Other' category for descriptive purposes." Two checks were sealed: the region breakdown and the race breakdown, each of which is a partition of the arm sizes.

The efficacy claims (cardiovascular death 421 (4.4%) versus 471 (5.0%), HR 0.89 (95% CI 0.78 to 1.01), P = 0.076; all-cause death 1,042 (11.0%) versus 1,136 (12.0%), HR 0.91 (0.84 to 0.99), P = 0.027; and the kidney composite HR 0.80 (0.72 to 0.90)) were examined and are reported below, but they are not counted as verified checks in this bundle.

## Deterministic Forensic Verification

Two Table 1 blocks were verified as contingency count-sum reconciliations against the printed arm sizes of 9,501 and 9,490. The region rows (five categories) sum exactly to both arm sizes, and all ten printed percentages reproduce at one decimal. The race rows (four categories, with non-disclosing and multiple-race participants placed in Other by the footnote) also sum exactly to both arm sizes, and all eight printed percentages reproduce at one decimal. Both checks were sealed with the printed count, denominator and percentage tokens bound to their source cells.

Sibling blocks in the same table were run the same way, as the conservation rule requires. The eGFR category block does not reproduce: the category counts sum to 9,500 for finerenone and 9,488 for placebo, one and two short of the printed arm sizes (9,501 and 9,490). The printed eGFR percentages reproduce on those category-sum denominators. The albuminuria category block does not reproduce either: the counts sum to 9,397 and 9,385, which are 104 and 105 short of the arm sizes, and the printed percentages reproduce only on those smaller denominators. The sum of albuminuria categories across the two arms is 18,782, and the text's percentages of 30.8% (A2) and 49.2% (A3) also reproduce on that denominator. The footnotes of Table 1 do not declare any missing eGFR or albuminuria data. These sibling failures are listed here and were not sealed.

The Table 2 cause-specific counts sum exactly to the all-cause death totals (1,042 and 1,136) and to the total column (2,178), and the cardiovascular death total of 421 and 471 matches the text. Table 2 prints no percentages, and person-years are not printed, so the rates per 100 person-years cannot be recomputed. The table is treated as count-only and is not counted as a conservation check.

Table 3 potassium rows (above 5.5, above 6.0 and below 3.5 mmol/L) reproduce only if the denominator is a central-laboratory subset of about 9,284 to 9,331 participants in the finerenone arm and 9,241 to 9,333 in the placebo arm. Those subset sizes are not printed, so this is not counted. Two Table 3 rows, systolic blood pressure below 100 mmHg, are off by 0.08 point (finerenone, 10.97% recomputed on 9,482 against 11.1% printed) and 0.12 point (placebo, 6.88% against 7.0%). Both differences are below 0.2 point and are not counted.

Rows run through the kernel: 2. Rows sealed: 2. Rows checked and not sealed: 15 hazard-ratio rows from the Results and the subgroup text, run through the log-scale CI check, which tests symmetry and CI and P decisions only; the two sibling Table 1 blocks that fail; the Table 2 count sums; and the Table 3 rows. For the hazard ratios, the log-scale CI midpoints and decisions are consistent with the printed values, apart from the typographic subgroup entry described below. The implied Wald P values are 0.077 for cardiovascular death (printed 0.076), 0.020 for the sensitivity analysis (printed 0.025), 0.024 for all-cause death (printed 0.027), 0.017 for any hospitalization (printed 0.025), and 0.001 for all-cause death or hospitalization (printed 0.007). Every implied P is within the rounding of the printed HR and CI, and none changes a significance decision, so the P mismatches are recorded here and not counted.

Rows near a threshold: all-cause death P (0.024 implied, 0.027 printed); any hospitalization P (0.017 implied, 0.025 printed); the Table 3 potassium rows (denominator-dependent); and the two Table 3 systolic blood pressure rows (0.08 and 0.12 point).

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For the region and race checks, the printed percentages were recomputed as count divided by the printed arm size and rounded to one decimal. Derived values are labelled here: the 9,500 and 9,488 eGFR totals and the 9,397 and 9,385 albuminuria totals are derived by summing printed category counts. The implied potassium denominators of 9,284 to 9,331 are derived from the printed counts and percentages, and they are a range, not a finding about any single count. The mechanism diagram shows only the check flow. No values were read from figures, and Extended Data Figures 4 and 5 were not used.

For the eGFR gaps, a one-unit change in any finerenone eGFR category count closes the finerenone gap of one, and a single-digit change in any placebo eGFR category count closes the placebo gap of two (for example 94 to 96). Several cells would close each gap, so the cell cannot be identified from the printed values. No rounding-bound result depends on which cell is changed.

## Falsification Checks & Alternative Explanations

The region and race checks are sensitive to the assumption that each category is a partition. The region categories are geographic and mutually exclusive by construction. The race categories are partitioned by the footnote's rule for non-disclosing and multiple-race participants. The albuminuria and eGFR blocks show that some participants lack a printed category, but the paper does not say so, so the alternative explanation is an undeclared missing-data denominator. That alternative accounts for the percentages exactly, and it is recorded as an unexplained denominator difference rather than as an error in any printed cell.

The potassium rows are explained by a laboratory subset denominator, which the paper's Table 3 footnote names ("Based on central laboratory measurements of potassium levels") without printing its size. The subset explanation accounts for all three potassium rows in each arm. The systolic blood pressure rows differ by less than 0.2 point and are consistent with the same kind of denominator difference.

The text contains one typographic error in the subgroup results: the CKM one-condition subgroup is printed as "95% CI: 0.65–0.1.33". The value 1.33 is consistent with HR 0.93 on the log scale, so the error is typographic.

The hazard-ratio P values were checked against log-scale CI midpoints. Those checks test symmetry and the agreement of CI and P decisions. They do not reproduce the Cox model, and they cannot show whether the adjusted estimates match the stratified model. Because a symmetry check on a single ratio does not establish a substantive recomputation, the hazard-ratio rows are reported and not counted.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN, based on two sealed checks: the Table 1 region breakdown and the Table 1 race breakdown. Both are count-sum reconciliations with printed percentages, and both reproduce exactly. The verdict covers only those two checks and the printed values in the cached JATS text. It does not verify the Cox hazard ratios, the subgroup interaction P values, the kidney composite components, or the Extended Data tables. The Extended Data table bodies are not present in the cached text, only their titles, so they were not examined. Patient-level data were not available, and no person-time counts are printed, so no rate or hazard ratio was recomputed from raw data. The trial-level registrations were not compared in this run. The paper has a published correction (Crossref, 2024-10-28), whose text was not reviewed for this audit.
