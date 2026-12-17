# Audit Report: Myelopreservation with the CDK4/6 inhibitor trilaciclib in patients with small-cell lung cancer receiving first-line chemotherapy: a phase Ib/randomized phase II trial.

- Work ID: `nutr-pmc6857609`
- Track: `nutrition-epi`
- DOI: `10.1093/annonc/mdz278`
- PMCID: `PMC6857609`
- Journal: Annals of oncology : official journal of the European Society for Medical Oncology

## Target Work & Canonical Source Anchors

- `pmc_pmc6857609` (`jats_xml`): `https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=6857609&retmode=xml` (SHA-256: `dbdd04c382108cb18a7186bac10f3e912d53650c212e9cd7b65c48c755bd4fe7`)
- `ctgov_nct02499770` (`clinicaltrials_json`): `https://clinicaltrials.gov/api/v2/studies/NCT02499770` (SHA-256: `dc196790ab00f676af690e3f9e4d37b19fade9aa7f3f9c2e62fe3a4e75e76921`)

The target study is a 2019 multicenter phase Ib/II trial of trilaciclib added to etoposide and carboplatin in extensive-stage small-cell lung cancer. Part 1 was an open-label dose-finding phase in two cohorts (N = 10 and N = 9). Table 1 reports 77 Part 2 patients, 38 on placebo and 39 on trilaciclib, each with chemotherapy. The text and abstract report 122 patients enrolled, and the abstract states that 19 Part 1 and 75 Part 2 patients received study drug. The registry record NCT02499770 lists 122 as actual enrollment. The JATS XML contains one data table, Table 1 (demographics and baseline characteristics). Its cells are printed as text in the XML, not as an image. Supplementary tables and figures are not in the cached sources, so this audit uses the JATS XML and the ClinicalTrials.gov record only.

## Audited Claims & Verbatim Quotes

The audited claim is that the Table 1 counts and percentages agree with the printed group sizes. Each sealed check quotes its own Table 1 block in `source_locator`. The column headers print the group sizes (N = 10, 9, 38, 39 and 77). The Part 2 total column (N = 77) is the placebo and trilaciclib columns combined, and the printed total counts agree with that sum.

Nine blocks were sealed: sex, age group, ECOG score, brain metastases (present), baseline LDH, prior radiation, smoking status, weight loss (yes), and weight loss within the yes group (above 5% versus 5% or less). Where a block has no printed "absent" or "no" row, that row was derived as the group size minus the printed count. The derived rows appear in each check table and are identified in this report; they are not printed values. The methods quote in each check is the sentence stating that baseline characteristics were compared across the treatment groups.

## Deterministic Forensic Verification

Nine `contingency` checks in `reported_percentages` mode were sealed, each with claimed verdict REPRODUCED_CLEAN. Together they cover 50 printed Part 2 cells. For every block the summed counts equal the printed column totals (38, 39 and 77, or 14, 16 and 30 for the weight-loss-within-yes block), and every printed percentage reproduces at one decimal. Nothing in these nine checks fails.

I also ran every Part 1 cohort cell that carries a printed percentage (24 cells across sex, age group, weight loss, brain metastases, LDH, prior radiation and smoking). All 24 reproduce. The Part 1 cohort columns were not sealed as separate checks, because the Part 2 blocks already meet the two-check minimum.

Four derived statistics were computed outside the kernel, since no kernel mode covers them. The Part 2 total age mean of 65 equals the weighted mean of the two arm means (65 and 65). The pooled age SD from the arm SDs (9.5 with N = 38, 8.4 with N = 39) is 8.90, which matches the printed 8.9. The total body surface area mean of 1.90 equals the weighted mean of 1.91 (N = 38) and 1.89 (N = 39), which is 1.8999. The pooled body surface area SD from 0.210 and 0.223 is 0.2155, against a printed 0.216. Over the rounding ranges of the printed inputs (means to 0.01, SDs to 0.001), the pooled SD runs from 0.2148 to 0.2163, so 0.216 lies within the bounds. The precheck GRIM flags on the body surface area means were not run as GRIM checks, because body surface area is continuous and GRIM assumes integer-valued data.

## Counterfactual Mechanism & Sensitivity Analysis

![Mechanism diagram](diagrams/mechanism.svg)

The mechanism is a single arithmetic chain: printed count divided by printed denominator, rounded to one decimal. For each printed percentage, exactly one integer count reproduces it at the printed denominator. For example, over 77 patients, 49.4% implies 38 patients (38/77 = 49.35 rounds to 49.4), while 37 gives 48.1 and 39 gives 50.6. The printed count of 38 therefore agrees with the printed percentage.

Sensitivity is set by the kernel tolerance. A cell flags only when the derived and printed values differ by more than 2 x half-unit, which is 0.10 points at one decimal. The largest absolute difference across the 50 Part 2 cells is 0.049 points, in the total LDH-above-ULN cell (38/77 = 49.3506, printed 49.4). No Part 2 cell is within the flag threshold. Cells that sit closest to a rounding boundary are listed below, with the distance to the boundary in points:

- Total LDH above ULN, 38/77 = 49.3506, printed 49.4, 0.0006 above the 49.35 boundary.
- Total age under 65, 37/77 = 48.0519, printed 48.1, 0.0019 above the 48.05 boundary.
- Total age 65 or over, 40/77 = 51.9481, printed 51.9, 0.0019 below the 51.95 boundary.
- Placebo brain metastases, 8/38 = 21.0526, printed 21.1, 0.0026 above the 21.05 boundary.
- Placebo female sex, 11/38 = 28.9474, printed 28.9, 0.0026 below the 28.95 boundary.

None of these cells misses its printed value.

## Falsification Checks & Alternative Explanations

1. Denominator choice in the text. The adverse-event and dose-modification sentences use denominators of 38 (trilaciclib) and 37 (placebo). On those denominators, 15/38 = 39.5%, 25/37 = 67.6%, 3/38 = 7.9%, 13/37 = 35.1%, 11/38 = 28.9% and 9/37 = 24.3%, which match the printed values. On the Table 1 denominators (39 and 38), the same counts give 38.5%, 65.8%, 7.7% and 34.2%. The cardiovascular sentence (7/38 = 18.4%; 15/39 = 38.5%) uses the Table 1 denominators. The abstract states that 75 Part 2 patients received study drug, and 38 plus 37 is 75, so these sentences appear to use the treated population. The body text does not state the arm split, so no check was sealed on these sentences. The Table 1 blocks reproduce on their own printed group sizes.

2. Stratified significance tests. The methods state that binary endpoints were analyzed with a stratified exact Cochran-Mantel-Haenszel model adjusted for ECOG. The stratum counts are not printed, so the stated p-values cannot be recomputed. For the cycle-delay comparison (P = 0.0170) and the dose-reduction comparison (P = 0.0033), the unstratified two-by-two tests on the text counts give different values. Cycle delays (15/38 versus 25/37) give 0.0208 (Fisher), 0.0148 (uncorrected chi-square) and 0.0273 (Yates). Dose reductions (3/38 versus 13/37) give 0.0049 (Fisher), 0.0040 (uncorrected chi-square) and 0.0094 (Yates). Because the stated method is the stratified test, these values are not a substitute, and no p-value check was sealed. The objective response comparison (66.7% versus 56.8%, P = 0.3831) has no printed denominators, and the implied counts of 22/33 and 21/37 are inferred.

3. Participant flow. The text and abstract report 122 enrolled and 94 patients who received study drug (19 in Part 1 and 75 in Part 2). Table 1 uses 77 randomized Part 2 patients, so two Part 2 patients appear in the Table 1 group sizes but not in the treated total. The body text does not explain this gap, and the participant flow in Supplementary Figure S2 is not in the cached sources, so it is unresolved here.

4. Registry comparison. Registry record NCT02499770 lists Part 1 dose-limiting toxicity and adverse-event primary outcomes and, for Part 2, duration of grade 4 neutropenia as a primary outcome. The paper's stated primary objective is recommended-dose definition and safety. The amendment history was not retrieved, so no registry check was sealed.

5. ECOG footnote. The placebo ECOG 2 count (3, 7.9%) carries a footnote about one patient's data discrepancy. The printed value reproduces with the footnote in place, and no check depends on the footnote.

## Limitations & Scope of Verdict

The REPRODUCED_CLEAN verdict covers the internal arithmetic of Table 1 only: the count-to-percentage and count-to-total reconciliations for nine Part 2 blocks (50 cells), with 24 further Part 1 cells run. It does not test the trial's efficacy or safety results, its stratified p-values, its hazard ratios, or its supplementary tables, none of which can be recomputed from the cached sources. The values in this report are printed (Table 1 cells, text percentages, group sizes, and the printed p-values quoted above), derived (complement rows, column totals, recomputed percentages, and pooled statistics), or read from the text. No value was read off a figure image. The verdict describes the printed arithmetic and does not assess the study's conclusions.
