# Audit Report: The Impact of Milk on Gut Permeability, Fecal 16S rRNA Gene Microbiota Profiling, and Fecal Metabolomics in Children with Moderate Malnutrition in Sierra Leone: A Double-Blind, Randomized Controlled Trial.

- Work ID: `nutr-pmc11600093`
- Track: `nutrition-epi`
- DOI: `10.1016/j.ajcnut.2024.09.018`
- PMCID: `PMC11600093`
- Journal: The American journal of clinical nutrition

## Target Work & Canonical Source Anchors



- `pmc_pmc11600093` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=11600093&retmode=xml` (SHA-256: `fcb04deb128d9ac418ae5a444d72e97a977831d91139700cf57f915ffff17345`)
- `ctgov_nct04216043` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT04216043` (SHA-256: `1efccdb545d5e005a0568a1de6e0c3c5dcb8efe57d15e86143ffe2f7f8a37e89`)

The paper reports a double-blind randomized trial of four supplementary foods for children with moderate acute malnutrition in Pujehun, Sierra Leone. The Results print 1067 children enrolled and fed, of whom 413 had enrollment MUAC of 12.1 cm or less and provided specimens. The sampled cohort is the source of the permeability, microbiome and metabolome results. The registry record NCT04216043 lists the primary outcomes as percent lactulose excretion and 16S rRNA relative abundance, which matches the primary outcomes the paper states. The paper also reports that the original registration had named recovery and weight gain as primary outcomes and that this was corrected before submission. The registry enrollment count of 1102 was not compared with the 1067 children enrolled and fed, because the two counts are not stated to describe the same set. The JATS full text was the source for every table value.

## Audited Claims & Verbatim Quotes

The audited claims are the Table 2 baseline percentages for each of the four arms. The arm sizes come from the table header, quoted as: "Milk protein Milkcarbohydrate ( n = 268)", "Milk protein vegetablecarbohydrate ( n = 267)", "Vegetable protein milkcarbohydrate ( n = 272)" and "Vegetable protein vegetablecarbohydrate ( n = 260)". The Results sentence that gives the enrolled total is quoted as: "Of the 1067 children enrolled and fed". The table footnote that defines the reported format is quoted as: "Values are mean ± SD or n (%) unless otherwise indicated." The primary outcome claims in the first Results paragraph were located with `desk.py quote`, but they cannot be recomputed without raw data, so they are not sealed checks.

## Deterministic Forensic Verification

Four contingency checks were run and sealed, one per arm. Each check covers the twelve categorical rows of Table 2 for that arm (female sex, lactating, mother is primary caregiver, father in the home, metallic roof, household owns motorbike, animals sleep in the home, water drawn from river or stream, LAZ less than -2, fever, diarrhea and cough). For each row the count is taken from the printed cell, the denominator is the printed arm size, and the check tests whether the printed percentage reproduces at its printed decimal place.

All 48 printed percentages reproduce. Rows and results for each arm are listed here. MPMC (n = 268): 59, 77, 91, 67, 84, 24, 15, 13, 70, 47, 14 and 36 percent. MPVC (n = 267): 55, 79, 93, 78, 84, 27, 13, 9.7, 70, 54, 11 and 40 percent. VPMC (n = 272): 56, 78, 91, 74, 86, 26, 17, 9.6, 66, 51, 11 and 38 percent. VPVC (n = 260): 61, 74, 90, 74, 86, 28, 15, 13, 72, 48, 9.2 and 35 percent. The four arm sizes sum to 1067, which matches the printed enrolled total.

Rows that sit near a rounding boundary are listed here. Animals sleep in the home for MPVC gives 36 of 267, or 13.48 percent, which rounds to the printed 13 and is 0.02 below the 13.5 boundary. Water drawn from river or stream for MPVC gives 26 of 267, or 9.74 percent, against the printed 9.7. Lactating for VPVC gives 192 of 260, or 73.85 percent, against the printed 74.

Table 1 ingredient rows were also summed by hand. For each formulation, the ingredient rows (peanuts, canola oil, palm oil, maize flour, sugar, soy flour, skim milk powder or whey, whey protein isolate or whey permeate, vitamin premix, and hydrogenated soy oil) sum to 100.0 g per 100 g. Milk protein and lactose were excluded from these sums because the table lists them as constituents of the milk ingredients. The decimal values fall outside the integer-count format of the contingency check, so this sum was not sealed.

Rows run: 48 printed percentage cells in Table 2 and 4 arm totals. Rows sealed: 48 cells in four checks. Continuous rows of Table 2 and the protein and energy values of Table 1 were not recomputable.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism shown is the reconciliation path from the printed arm counts to the printed percentages. Each denominator is a printed arm size, and each percentage is tested against its rounding interval at the printed decimal place. No percentage needed a different denominator to reproduce. The printed values are the counts, the percentages, the arm sizes and the enrolled total of 1067. The derived values are the sums of the four arm sizes and the ingredient sums in Table 1. No figure image was read for values, so no value was taken from a figure.

Under the printed decimal place, the reproduction would have failed only if a percentage lay outside its rounding interval. None did. The closest rows are listed above, and the nearest one lies 0.02 from a rounding boundary.

## Falsification Checks & Alternative Explanations

Each check was run under the printed arm sizes, which is the only denominator the paper gives for these rows. An alternative denominator was not needed, because every percentage reproduces under the printed value. The Results text states 57 percent female and 70 percent stunted at enrollment. The pooled counts from Table 2 give 614 of 1067 female children, or 57.5 percent, and 741 of 1067 children with LAZ below -2, or 69.4 percent. The Results sentence cites Table 2 for these figures. Both text figures sit just outside their whole-percent rounding intervals: the pooled 57.54 percent is 0.04 points above the interval for the printed 57, and the pooled 69.45 percent is 0.05 points below the interval for the printed 70. These are rounding-level gaps in a text restatement (for example, truncation of 57.54, or rounding of 69.45 in two steps, would give the printed values), and they are not sealed as checks, because the sealed checks test the table cells themselves. The registry enrollment count of 1102 is a separate figure from the 1067 enrolled and fed, and the paper does not say whether they refer to the same children, so that comparison was also not made.

## Limitations & Scope of Verdict

The verdict is REPRODUCED_CLEAN on four contingency checks of Table 2 percentages, which together cover 48 printed cells. The checks confirm that the printed counts and percentages are internally consistent with the printed arm sizes. They do not test the primary outcome. The lactulose excretion mean differences, the Wilcoxon rank-sum analyses, the bootstrapped confidence intervals, the 16S rRNA beta-diversity comparisons and the metabolomic analyses all depend on raw data that the paper does not print, so none of them was recomputed. The supplemental enrollment figure was not examined. The scope of the verdict is limited to the baseline table reconciliation and does not assess the trial's conclusions.
