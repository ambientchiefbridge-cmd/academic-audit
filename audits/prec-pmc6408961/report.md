# Audit Report: Neoadjuvant anti-PD-1 immunotherapy promotes a survival benefit with intratumoral and systemic immune responses in recurrent glioblastoma.

- Work ID: `prec-pmc6408961`
- Track: `preclinical-bio`
- DOI: `10.1038/s41591-018-0337-7`
- PMCID: `PMC6408961`
- Journal: Nature medicine

## Target Work & Canonical Source Anchors

- `pmc_pmc6408961` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6408961&retmode=xml` (SHA-256: `6ad776cd71323041bcbb8327344d63bf1aa6b16edfa28b72cdd4351d6c060dc3`)
- `ctgov_nct02550249` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02550249` (SHA-256: `5d2129614213d76b119504c070771c31ef78e5f71d460ac1f0d430883e528ae8`)

The target is a randomized open-label pilot of pembrolizumab in recurrent, resectable glioblastoma at seven institutions. The paper reports 35 patients randomized (16 neoadjuvant, 19 adjuvant-only; printed). Its survival, safety and tumour-tissue analyses use subsets of these patients, including 14 neoadjuvant and 15 adjuvant tumours for the transcriptional comparison (printed in the Methods).

The registry record for NCT02550249 was used only for dates. Its first-submission date falls about 45 days after the recorded start date (computed from the registry fields; the start date is recorded only to the month), which is below the 90-day threshold the audit uses for a retrospective registration flag, so no flag is raised.

Denominators used in the audit that are not printed as counts are marked. The adverse-event denominators of 15 and 15 are derived from the printed percentages of 67 percent and 47 percent (10 of 15 and 7 of 15 give 66.7 and 46.7 percent; 10 of 16 would give 62.5 percent, which does not match the printed figure). No supplementary table was available in the cache, so no check depends on it.

## Audited Claims & Verbatim Quotes

The audited claims are the adverse-event comparison (printed P = 0.46 by Fisher exact test), the cell-cycle comparison of 3 of 14 neoadjuvant and 11 of 15 adjuvant tumours (printed P = 0.01), the comparison of the study-wide cell-cycle fraction with two public cohorts (printed P = 0.8 and P = 0.7), and three hazard ratios with 95% CIs (overall survival 0.39 (0.17 to 0.94), progression-free survival 0.43 (0.20 to 0.90), and the subgroup overall survival 0.35 (0.14 to 0.88)).

Short quotations used in this audit (full locators are stored in the proof file):

1. Adverse events: "two-sided P = 0.46, Fisher exact test" (printed).
2. Overall survival: "hazard ratio of 0.39 compared to the adjuvant-only group" (printed).
3. Cell cycle: "by one-sided Fisher exact test" (printed, Methods). The Results give the same comparison as "two-sided P = 0.01, Fisher exact test" (printed).
4. Figure 4 legend: "GSVA score ≤ 0.2" (printed); the Methods define positive enrichment as "GSVA score ≥ 0.2" (printed).

## Deterministic Forensic Verification

Each claim below was run through the audit kernel with the printed counts or intervals. Values marked computed are this audit's results.

- Adverse events: 10 of 15 versus 7 of 15 (derived denominators). Computed two-sided Fisher p = 0.462 and odds ratio 2.29, against printed P = 0.46. Kernel verdict: REPRODUCED_CLEAN.
- Cell cycle: 3 of 14 versus 11 of 15 (printed). Computed two-sided Fisher p = 0.0092 and one-sided p = 0.0070, against printed P = 0.01. Both tails round to 0.01, so the printed value does not identify the tail. Kernel verdict: REPRODUCED_CLEAN.
- Study-wide cell-cycle fraction: 14 of 29 against 11 of 20 in the GSE79671 cohort (printed in the Figure 4 legend). Computed two-sided Fisher p = 0.773, against printed P = 0.8. Kernel verdict: REPRODUCED_CLEAN.
- Overall survival hazard ratio: printed 0.39 with CI 0.17 to 0.94. Geometric midpoint of the CI is 0.3997 (computed). Rounding bounds on the bounds give a midpoint range of 0.3928 to 0.4067 (computed), which overlaps the rounding interval of the printed value. Kernel verdict: REPRODUCED_CLEAN.
- Progression-free survival hazard ratio: printed 0.43 with CI 0.20 to 0.90. Geometric midpoint 0.4243 (computed), rounding range 0.4178 to 0.4307 (computed), which overlaps the printed value's rounding interval. Kernel verdict: REPRODUCED_CLEAN.
- Subgroup hazard ratio: printed 0.35 with CI 0.14 to 0.88. Geometric midpoint 0.3510 (computed), rounding range 0.3437 to 0.3582 (computed). Kernel verdict: REPRODUCED_CLEAN.

Discrepancies observed but not counted in the verdict:

- Correlation P values. The text reports P = 0.0002, 0.0003, 0.00004 and 0.0005 for rs = 0.86, 0.84, 0.89 and 0.83 with n = 25 under an asymptotic t approximation. The standard t approximation at n = 25 gives two-sided P of 3.6e-8, 1.5e-7, 2.6e-9 and 2.9e-7 (computed). The printed values are larger, so they are conservative relative to this approximation, but the test variant or sample size that produces them is not stated. Not counted.
- Mann-Whitney P for the interferon-gamma comparison. The text gives P = 0.03 and the Figure 3 legend gives P = 0.025, both with U = 49. The group sizes are not printed in the legend (n = 28 in total). A normal approximation with 14 per group gives two-sided P of about 0.024 (computed, assuming an equal split). Not counted, because the split is not stated.
- Legend tail label. The Figure 4 legend reports "one-sided Fisher exact test P = 0.01 and P = 0.05" for the neoadjuvant comparisons. The one-sided P for 3 of 14 versus 11 of 20 is 0.053 (computed), which rounds to the printed 0.05. The Results call the same cell-cycle comparison two-sided.
- Legend threshold sign. The Figure 4 legend states "GSVA score ≤ 0.2" for positive enrichment, while the Methods and the bracket label in the figure image use "≥ 0.2".
- TCGA percentage. The Figure 4 legend prints 41 percent for the TCGA set. The printed count of 73 of 166 gives 43.98 percent (computed). The Fisher p for 14 of 29 against 73 of 166 is 0.690 (computed).

The precheck flagged three pairs of figure regions as duplicated (two pairs in one multi-panel image and one pair of full heatmap images). Each was inspected by eye. In the multi-panel image, the two box-plot panels show visibly different distributions, and the two correlation heatmaps show different coefficient values. The two heatmap images use the same colour scale and row structure but contain different samples (29 plus 20 samples, and a TCGA set). These are shared layouts, not repeated data, and no values were read off the images for any verdict-bearing check. The flags are not counted.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The diagram shows the path used by each check: printed counts or intervals are recomputed into p-values or midpoints and compared with the printed statistics.

Sensitivity to the adverse-event denominators. The printed 67 and 47 percent figures imply denominators of 15 and 15, and those denominators reproduce P = 0.46 (computed). Using the randomized group sizes of 16 and 19 would give percentages of 62.5 and 36.8 (computed), which do not match the printed percentages, so the printed percentages favour 15 per group.

Sensitivity to the test tail. The cell-cycle P of 0.01 is reproduced under either tail (two-sided 0.0092 and one-sided 0.0070, computed), so the reported value does not decide between the two tests the paper names.

Sensitivity to rounding. Each hazard-ratio interval has a rounding half-width of 0.005 on each bound. The computed midpoint ranges above show that the printed overall-survival, progression-free-survival and subgroup values are each consistent with their intervals within rounding. No counterfactual value was needed to reproduce a printed statistic.

## Falsification Checks & Alternative Explanations

The required falsification fields for each REPRODUCED_CLEAN check were completed as recorded in the proof file. The alternatives considered were the following.

1. Tail choice. The adverse-event, cell-cycle and cohort comparisons were each run with the tail named in the paper. The cell-cycle P is reproduced under both tails.
2. Denominator choice. The adverse-event denominators were derived from the printed percentages and were checked against the alternative of 16 and 19 group sizes.
3. Rounding. Each hazard ratio was tested against rounding bounds on its CI bounds.
4. Figure duplication. The automated flags were tested visually. The layouts are similar, but the plotted data differ, so no duplication is recorded.
5. Test variant for correlations. The printed correlation P values are not reproduced by the standard t approximation at n = 25. A different test or sample size could explain this, and the paper does not state which. This is recorded as unresolved and not counted.

Overall, the reproduced statistics are consistent with their printed values, and the unresolved items are text-level conflicts or unstated test details rather than numeric failures in the checked statistics.

## Limitations & Scope of Verdict

The verdict REPRODUCED_CLEAN covers the six checks listed above, all of which are Fisher exact tests or hazard-ratio CI midpoints. The following were not recomputed: the Cox hazard ratios and R-squared values, the Benjamini-Hochberg corrected mass-cytometry comparisons, the GSVA scores and their batch-corrected inputs, the TCR overlap and clone-expansion statistics, and the Wilcoxon statistics, because the individual-level records were not in the cache. The supplementary tables were not available.

Figure-level comparisons were made by eye, and no value was read from any figure image for a verdict-bearing check. The clinical registry record was used only for the start and first-submission dates.

This report states only what the printed numbers reproduce and what they do not. It makes no statement about intent.
