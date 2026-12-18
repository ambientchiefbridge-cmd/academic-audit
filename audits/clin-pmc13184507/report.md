# Audit Report: The association between 10-year cardiovascular risk and fracture incidence in postmenopausal women: a prospective analysis from the Women's Health Initiative.

- Work ID: `clin-pmc13184507`
- Track: `clinical-trials`
- DOI: `10.1016/j.lana.2026.101440`
- PMCID: `PMC13184507`
- Journal: Lancet regional health. Americas

## Target Work & Canonical Source Anchors

The canonical source is the PMC JATS full text (`pmc_pmc13184507`, SHA-256 `fdb5c0e08ea42799ca2eb0f63030e6db318d23e97fdb276a7107b25884ee7d16`), retrieved 2026-12-18. The study is a Women's Health Initiative cohort of 21,300 postmenopausal women analysed with Cox models for any clinical, major osteoporotic (MOF) and hip fracture. The paper has three tables (baseline characteristics, incidence rates, and hazard ratios) and two figures. Precheck found no retraction, expression of concern, or PubPeer entry, so no `prior_scrutiny` object is recorded. The citation-integrity lookup returned HTTP 429 (rate limited), so reference-level retraction status was not completed. Precheck located one supplement file, which was not reviewed.

Values in this report are labelled as printed (copied from the JATS table or abstract text), derived (computed by the auditor from printed values), or read from a figure image (none were used).

## Audited Claims & Verbatim Quotes

The audited statements are the group counts and percentages in the abstract, the baseline table (Table 1), the crude incidence rates (Table 2), and the hazard ratios and confidence intervals in Table 3. The abstract's MOF and hip-fracture ratios (intermediate and high risk groups) were compared with the Model 4 column of Table 3 and agree.

Verbatim anchors for the sealed checks are the Table 1 rows for age, systolic and diastolic blood pressure, eGFR, total cholesterol, HDL, WHI component, race, education and income. Each was located with `desk.py quote` and is stored in `proof.json`. No prose claim about mechanism is audited.

## Deterministic Forensic Verification

Rows run and sealed. Eleven rows were sealed as substantive checks: six weighted-mean conservation rows (age, SBP, DBP, eGFR, total cholesterol, HDL; raw group means and SDs with the ANOVA pooled-SD identity) and five count-sum flow rows (WHI component, age categories, race, education including its printed 186 missing, and income including its printed 1,299 missing).

Rows run and not sealed. I also ran the other Table 1 categorical blocks on their total column (hispanic ethnicity, alcohol, waist circumference, parental fracture history, falls, hormone therapy, aspirin, smoking, antihypertensive use, type-2 diabetes, statins). Sums and total-column percentages reproduce for all of them except the alcohol row below. Table 3 log-scale CI midpoints were run as a secondary screen on all 36 printed hazard ratios, and all pass. They were not sealed, and the verdict does not rest on them. Table 2 crude person-time, implied by events divided by printed rates, was additive across risk groups for all three outcomes within rounding intervals (derived; not sealed).

Derived weighted means, printed value in parentheses: age 63.750 (63.7); SBP 129.847 (129.9); DBP 76.346 (76.3); eGFR 87.436 (87.5); total cholesterol 230.320 (230.3); HDL 54.083 (54.1). The age row sits on the rounding edge. The eGFR row differs from the printed value by 0.064, inside the kernel tolerance of two half-units (0.10) but close to it.

Discrepancies not counted. (1) Alcohol intake: the printed category counts 15,588 + 3,799 + 1,852 sum to 21,239, and the printed missing count is 62, giving 21,301 against N = 21,300. The printed percentages (73.4, 17.9, 8.7) reproduce on a denominator of 21,238 (21,300 minus 62). The table therefore has one unit of disagreement, which cannot be assigned to a cell from the table alone. (2) Hispanic ethnicity, unknown row: 139 / 21,300 = 0.65 percent, printed 0.6 percent. The miss is 0.05 point, below the 0.2 point threshold. (3) Group-level percentages within the Low, Borderline, Intermediate and High columns reproduce only if group-specific missing counts are subtracted. The paper prints missing counts only for the total, so these were not verified.

Sibling variables. Five continuous rows with printed missing data (physical activity, calcium, vitamin D, BMI, LDL) cannot be run by the weighted-mean kernel, which refuses missing-data-disclosed inputs. They are inconclusive, not failures.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

For a weighted mean, each printed group mean carries a half-unit rounding error of 0.05 at one decimal, and the weights sum to one, so the implied total mean can move by up to 0.05 (derived). A row is flagged only when the derived and printed totals differ by more than 0.10. Under that rule the age row would flag only if the printed total were below 63.65 or above 63.85, and the eGFR row only if it were below 87.34 or above 87.54. Neither condition holds for the printed values of 63.7 and 87.5.

For the alcohol row, the printed percentages reproduce on a denominator of 21,238, while the three printed cells sum to 21,239. A single cell one unit lower would reconcile both the sum and the percentages. For example, 15,587 gives 73.4 percent, and 1,851 gives 8.7 percent. The table does not identify which cell is affected, so this is a counterfactual only.

## Falsification Checks & Alternative Explanations

The main alternative for the Table 1 means is that they are weighted, because Table 3 applies inverse probability weighting. The table does not state that its descriptive values are weighted. The counts are integers whose percentages reproduce on raw denominators, so raw means were assumed, and the mean rows are not claimed to test weighted means. A second alternative is a complete-case denominator, which the education and income percentages use. Both reconcile with printed missing counts and were sealed on that basis. A third alternative for the alcohol row is a missing count of 61 rather than 62, which would reconcile the sum with N = 21,300 and conflict with the printed footnote. This is left open. The hispanic-unknown percentage is consistent with rounding of 0.65 to 0.6 and is not counted.

## Limitations & Scope of Verdict

The verdict covers only the eleven sealed checks on Table 1. Table 2 adjusted rates, Table 3 p-trend values, and model-adjusted estimates cannot be recomputed from the printed values, because person-time, covariates and weights are not printed. The supplement was not reviewed. The citation-integrity step was not completed because of the HTTP 429 response. The verdict is REPRODUCED_CLEAN for the sealed rows and does not address any row outside them.
