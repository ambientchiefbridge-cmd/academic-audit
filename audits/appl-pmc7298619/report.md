# Audit Report: Spending and quality after three years of Medicare's bundled payments for medical conditions: quasi-experimental difference-in-differences study.

- Work ID: `appl-pmc7298619`
- Track: `applied-econ`
- DOI: `10.1136/bmj.m1780`
- PMCID: `PMC7298619`
- Journal: BMJ (Clinical research ed.)

## Target Work & Canonical Source Anchors

The target is a quasi-experimental difference-in-differences study of US hospitals that participated in model 2 of the Bundled Payments for Care Improvement (BPCI) initiative for four medical conditions (acute myocardial infarction, congestive heart failure, COPD and pneumonia), compared with propensity-matched hospitals that did not participate. The primary outcomes are 90-day episode spending and 90-day mortality.

The canonical source is the PubMed Central JATS XML full text for PMC7298619, retrieved from the efetch endpoint and recorded in the bundle's source snapshot (SHA-256 `904e872e6cc185b57a4d26199b0cec81f5df51c2e0be771f50de377a5b52c191`). The appendix tables and figures that the paper cites are not downloaded, so no statement in this report depends on them.

The printed sample is 238 BPCI hospitals and 1415 non-BPCI hospitals before matching, and 226 BPCI hospitals matched to 700 non-BPCI hospitals after matching. Table 1 prints the counts and percentages that this report recalculates. Every figure below labelled "printed" is copied from the paper, and every figure labelled "derived" was computed from printed counts.

- `pmc_pmc7298619` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=7298619&retmode=xml`

## Audited Claims & Verbatim Quotes

The audited claims are the hospital counts and percentages in the "No of hospitals" block of Table 1, which the paper describes as the counts used for propensity score matching. The table note states: "Hospital, beneficiary, and episode counts are shown, along with characteristics used for propensity score matching (except geographic distribution". The printed row for the pre-matching hospital totals reads "No of hospitals 238 1415 NA 226 700 NA", and the printed acute myocardial infarction row reads "Acute myocardial infarction 96 (40) 1148 (81) NA 89 (39) 257 (37) NA".

The abstract's text on this sample ("238 hospitals participating in ... and 1415 non-BPCI hospitals. 226 BPCI hospitals were matched to 700 non-BPCI hospitals") agrees with the printed totals in Table 1. The adjusted estimates in the abstract and results (for example total episode spending, -1.2%, 95% CI -2.3% to -0.2%) are reported with confidence intervals only, with no standard error or test statistic, so they are not recomputed.

The geographic distribution rows of Table 1 are also audited. The printed row for the North east reads "North east 77 (32.3) 103 (7.3) 0.7 74 (32.7) 69 (9.9) 0.6", and the row for the West reads "West 41 (17.2) 292 (20.6) 37 (16.4) 179 (25.9)". The table footnote says of this block: "Not used in propensity score matching."

## Deterministic Forensic Verification

Five contingency checks were sealed. Two fail and three reproduce.

The two failing checks concern hospital location, with the printed hospital totals as denominators. Before matching, 77 of 238 BPCI hospitals in the North east is 32.353% (derived), which rounds to 32.4 and is printed as 32.3. After matching, 179 of 700 non-BPCI hospitals in the West is 25.571% (derived), which rounds to 25.6 and is printed as 25.9. In both columns the four region counts add exactly to the printed total (derived), and the other three percentages reproduce. A third location check covers the remaining two columns, and all 8 of its cells reproduce.

Two further sealed contingency checks cover the eight pre-matching cells and the eight post-matching cells of the "No of hospitals" block, 16 cells in total. Each check takes the printed counts as its table, the printed hospital totals (238 and 1415 before matching; 226 and 700 after matching) as denominators, and the printed whole-number percentages as the reported values, with no rounding slack. All 16 cells reproduce. The pre-matching check reproduces 8 of 8 cells and the post-matching check reproduces 8 of 8 cells. All three passing checks are substantive because the printed percentages reproduce from the counts.

Other rows were recomputed by hand and were not sealed, because their denominators are printed with a space as a thousands separator (for example "261 163" or "329 221") and no two printed counts add to them, so the binding gate cannot tie them to the source. These rows are listed below with the reason for each.

- Table 1 beneficiary and episode blocks: 32 cells (derived). All reproduce on the printed totals 329 221, 587 295, 301 413, 244 165, 387 963, 695 249, 354 725 and 289 851. Not sealed: space-separated totals.
- Table 1 BPCI hospital characteristics (ownership, urban status, teaching): 7 printed percentages reproduce on the printed category sum of 558 (derived). Not sealed: the total of 558 is not printed, and it is a sum of three counts, which the binding format cannot express.
- Table 1 non-BPCI hospital characteristics: 7 printed percentages. Five reproduce on the category sum of 5294 (derived): government 17.5, not-for-profit 62.2, major teaching 6.7, minor teaching 29.1 and non-teaching 64.2. Two miss on that sum, and both are listed as unsealed. For-profit is printed 20.3, and the sum gives 20.2493, which rounds to 20.2. Urban status is printed 64.9, and the sum gives 64.8470, which rounds to 64.8. The paper prints no total for these rows, so the denominator is not stated, and the rows are not sealed.
- Table 2 race, sex, dual-eligibility and disability percentages: 24 printed percentages reproduce on the episode totals 261 163, 93 562, 211 208 and 78 643 (derived). Not sealed: space-separated totals.
- Table 2 unadjusted difference-in-differences values: white -1.3 (derived -1.257), black 0.9 (derived 0.909), men -0.01 (derived -0.008) and disabled 0.9 (derived 0.868) reproduce. Two miss. The printed "Other" value is 0.4, and the derived value is 0.348 (0.348 rounds to 0.3). The printed "Dual eligibility" value is 0.5, and the derived value is 0.447 (rounds to 0.4). Both misses are listed as unsealed, because no kernel mode computes a difference-in-differences from counts and totals. The episode totals themselves are printed in the table. The paper states that these are unadjusted models, so the derivation is from the means alone.
- Table 2 age: the printed difference-in-differences of -0.3 years reproduces from the printed means (derived: BPCI 77.2 to 77.4, non-BPCI 75.7 to 76.2).
- Table 3 categorical outcomes (mortality, 90-day readmission, emergency department visit, any institutional post-acute use, and discharge to skilled nursing facility): all 20 printed percentages reproduce (derived). For each row the difference-in-differences reproduces (mortality -0.7, readmission 0.1, emergency department -0.5, post-acute 0.2, skilled nursing discharge -0.03). The printed percent-change column equals the difference divided by the BPCI baseline rate (derived: mortality -5.8, readmission 0.2, emergency department -2.2, post-acute 0.9, skilled nursing discharge -0.2). The paper does not print this formula, so it is recorded as derived.
- Table 3 mean total episode spending: the printed difference-in-differences of -172 dollars and the percent change of -0.9% reproduce (derived: -172 divided by the baseline mean 18 995 is -0.905%).

Wording note: the text reports the Elixhauser change as "-0.09 percentage points". The Elixhauser index is a score, not a percentage. The printed table value is -0.1, and the text value is consistent with it at the printed precision, so this is a wording point, not a kernel failure.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows how the sealed checks were assembled from the printed table. Each cell's denominator is a printed hospital total, and each percentage is a whole number, so the rounding slack is at most half a unit.

For the sealed North east cell, no whole-number denominator gives 32.3 for a count of 77: the printed total of 238 gives 32.353 and 239 gives 32.218 (derived). For the sealed West cell, the printed 25.9 needs 181 hospitals of 700 (25.857%, derived) rather than the printed 179, or a denominator of 690 to 692 rather than the printed 700; neither appears in the table, and the four region counts already add to 700.

For the unsealed rows that do not reproduce, the sensitivity question is which denominator the paper used. For the two non-BPCI Table 1 rows, a denominator of 5293 would give 64.9 for urban status and 20.3 for for-profit. However, a denominator of 5293 cannot also give the printed 62.2 for not-for-profit, which needs 5294 or more. No single denominator reproduces all three rows in that block, so the block cannot be read as one printed denominator without the missing-data count, which the paper does not print.

For the two Table 2 difference-in-differences misses, the value that would reproduce the printed figure is a value between 0.35 and 0.45 for "Other" and between 0.45 and 0.55 for "Dual eligibility". The derived values (0.348 and 0.447) lie just outside the printed ranges, so the discrepancy is small, and a different treatment of the denominator or the weighting would be needed to reconcile it.

## Falsification Checks & Alternative Explanations

The methods statement that the counts shown in Table 1 are the counts used for propensity score matching was checked against the printed rows, and all sealed checks use the same printed totals. The alternative explanation that the printed percentages use a different denominator from the one printed was tested: for the 16 hospital-count cells and 14 of the 16 location cells, the printed totals reproduce every percentage, so no alternative denominator is needed. For the two failing location cells, missing location data is ruled out because the region counts add to the printed totals. Rounding is ruled out because the kernel compares the exact share with the printed decimal.

For the unsealed Table 1 non-BPCI rows, the alternative explanation is missing data in the ownership and urban-status variables. The paper states that complete-case analysis was used for the models, but it does not print a count of hospitals with missing characteristics. The rows are therefore listed as unsealed rather than treated as findings.

For the Table 2 difference-in-differences misses, the alternative explanations are a different episode weighting, a different denominator for the categorical outcomes, or a rounding path in the authors' software. None is stated in the paper. These rows are listed as unsealed and are not treated as findings.

## Limitations & Scope of Verdict

The verdict is FINDING_CONFIRMED on two Table 1 location percentages. The North east cell is a tier 3 rounding slip and the West cell is a tier 2 table arithmetic error of 0.3 points. Neither affects the headline results, because location was not used for matching. The sealed checks cover the sixteen Table 1 hospital-count cells and the sixteen location cells. It does not cover the adjusted models, the spending results, the sensitivity analyses, the appendix tables or the figures, because those values are reported with confidence intervals only or are printed in supplements that were not retrieved.

The space-separated episode and beneficiary totals cannot be bound by the current gate, so the Table 2 and Table 3 rows are recomputed by hand and listed as unsealed. Their derived values are given above. Two Table 2 difference-in-differences values (Other and Dual eligibility) and two Table 1 non-BPCI values (for-profit and urban status) do not reproduce at the printed precision on the derivable denominators. They are reported here as unsealed discrepancies, not as sealed findings. For the two Table 1 values, the denominator is not printed. For the two Table 2 values, the denominators are printed, but no kernel mode computes the quantity.

Checks run: 32 cells in the sealed checks, and 74 percentage cells and 18 difference-in-differences values recalculated by hand in total. Checks sealed: 5 contingency checks, 2 failing and 3 reproducing. Checks left unsealed: the rows listed above, each with its reason.
